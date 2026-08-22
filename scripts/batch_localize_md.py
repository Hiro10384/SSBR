"""Batch-localize small bilingual Markdown files with delimiter parsing."""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from localize_bilingual_md import (  # noqa: E402
    CACHE_DIR,
    PROJECT_ROOT,
    _cache_key,
    _find_english_root,
    _load_dotenv,
    _openai_client,
    _split_front_matter,
    _target_language_is_current,
    _update_front_matter,
    build_tasks,
)
from utils.env import load_project_env  # noqa: E402


def _read_body(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    return _split_front_matter(text)


def _make_batches(tasks: list, *, batch_files: int, batch_chars: int) -> list[list]:
    batches: list[list] = []
    current: list = []
    current_chars = 0
    for task in tasks:
        _front, body = _read_body(task.source_path)
        size = len(body)
        if current and (len(current) >= batch_files or current_chars + size > batch_chars):
            batches.append(current)
            current = []
            current_chars = 0
        current.append(task)
        current_chars += size
    if current:
        batches.append(current)
    return batches


def _build_gap_repair_tasks(audit_path: Path, *, include_low: bool) -> list:
    from localize_bilingual_md import LocalizationTask

    data = __import__("json").loads(audit_path.read_text(encoding="utf-8"))
    tasks: dict[tuple[str, str, str, str], LocalizationTask] = {}
    allowed_issues = {"large_length_gap"}
    if include_low:
        allowed_issues.add("heading_structure_gap")
    for issue in data["issues"]:
        if issue["issue"] not in allowed_issues:
            continue
        if issue["kb"] != "main":
            continue
        details = issue["details"]
        if issue["issue"] == "large_length_gap":
            cn_score = int(details.get("cn_chars", 0))
            en_score = int(details.get("en_chars", 0))
        else:
            cn_score = int(details.get("cn_headings", 0))
            en_score = int(details.get("en_headings", 0))
        cn_path = Path(issue["cn_path"])
        en_path = Path(issue["en_path"])
        if cn_score >= en_score:
            source_path = cn_path
            target_path = en_path
            target_language = "en"
        else:
            source_path = en_path
            target_path = cn_path
            target_language = "zh"
        tasks[(issue["kb"], issue["doc_id"], issue["filename"], target_language)] = LocalizationTask(
            kb=issue["kb"],
            doc_id=issue["doc_id"],
            filename=issue["filename"],
            target_language=target_language,
            target_path=target_path,
            source_path=source_path,
            reason=issue["issue"],
        )
    return list(tasks.values())


def _parse_batch_response(text: str, expected_count: int) -> dict[int, str]:
    results: dict[int, str] = {}
    pattern = re.compile(r"<<<FILE\s+(\d+)>>>\s*(.*?)\s*<<<END FILE\s+\1>>>", re.DOTALL)
    for match in pattern.finditer(text):
        index = int(match.group(1))
        if 0 <= index < expected_count:
            results[index] = match.group(2).strip()
    return results


def _batch_prompt(tasks: list, target_language: str) -> tuple[str, str]:
    language_name = "简体中文" if target_language == "zh" else "English"
    system_prompt = (
        "You are a precise scientific Markdown localization engine for SSBR rubber literature. "
        f"Translate each marked Markdown fragment into {language_name}. Preserve Markdown structure, "
        "tables, headings, equations, numbers, units, citations, sample IDs, DOI strings, file names, "
        "and chemical names. Do not summarize, omit, or add commentary. "
        "Return only the marked localized fragments. Use exactly these delimiters for each file: "
        "<<<FILE n>>> and <<<END FILE n>>>."
    )
    parts: list[str] = []
    for index, task in enumerate(tasks):
        _front, body = _read_body(task.source_path)
        parts.append(
            f"<<<FILE {index}>>>\n"
            f"Path: {task.kb}/{task.doc_id}/{task.filename}\n\n"
            f"{body.strip()}\n"
            f"<<<END FILE {index}>>>"
        )
    return system_prompt, "\n\n".join(parts)


def _localize_batch(tasks: list, *, model: str, max_tokens: int) -> tuple[int, list[str]]:
    target_language = tasks[0].target_language
    system_prompt, user_prompt = _batch_prompt(tasks, target_language)
    cache_payload = f"{system_prompt}\n\n{user_prompt}"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{_cache_key(cache_payload, target_language, model, mode='batch-localize')}.md"

    if cache_path.exists():
        response_text = cache_path.read_text(encoding="utf-8")
    else:
        client = _openai_client()
        last_error: Exception | None = None
        response_text = ""
        for attempt in range(1, 4):
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    temperature=0.1,
                    max_tokens=max_tokens,
                    extra_body={"enable_thinking": model.lower() == "deepseek-v4-flash-0731"},
                )
                response_text = (response.choices[0].message.content or "").strip()
                if not response_text:
                    raise RuntimeError("empty batch localization response")
                parsed = _parse_batch_response(response_text, len(tasks))
                if len(parsed) != len(tasks):
                    raise RuntimeError(f"parsed {len(parsed)} of {len(tasks)} files")
                cache_path.write_text(response_text, encoding="utf-8")
                break
            except Exception as exc:
                last_error = exc
                time.sleep(2 * attempt)
        if not response_text:
            raise RuntimeError(f"Batch localization failed after retries: {last_error}") from last_error

    parsed = _parse_batch_response(response_text, len(tasks))
    if len(parsed) != len(tasks):
        raise RuntimeError(f"Batch response parse failed: parsed {len(parsed)} of {len(tasks)} files")

    messages: list[str] = []
    for index, task in enumerate(tasks):
        front, _body = _read_body(task.source_path)
        localized_body = parsed[index]
        localized = f"{_update_front_matter(front, localized_body, target_language)}{localized_body.strip()}\n"
        task.target_path.write_text(localized, encoding="utf-8")
        messages.append(f"[OK] {target_language} {task.kb}/{task.doc_id}/{task.filename}")
    return len(tasks), messages


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Batch-localize small Markdown files flagged by the quality audit.")
    parser.add_argument("--audit", type=Path, default=PROJECT_ROOT / "evaluation" / "bilingual_kb_alignment" / "md_quality_audit_latest.json")
    parser.add_argument("--cn-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--en-root", type=Path)
    parser.add_argument("--scope", choices=["summary", "display", "all"], default="display")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--model", default=os.environ.get("LOCALIZATION_MODEL") or os.environ.get("OPENAI_MODEL", "deepseek-v4-flash-0731"))
    parser.add_argument("--batch-files", type=int, default=6)
    parser.add_argument("--batch-chars", type=int, default=18000)
    parser.add_argument("--max-tokens", type=int, default=16000)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument(
        "--repair-gaps",
        choices=["none", "medium", "all"],
        default="none",
        help="Build tasks from audit length/heading gaps instead of language-ratio failures.",
    )
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> int:
    load_project_env()
    _load_dotenv(PROJECT_ROOT / ".env")
    args = parse_args()
    cn_root = args.cn_root.resolve()
    en_root = (args.en_root or _find_english_root(cn_root)).resolve()
    _load_dotenv(en_root / ".env")

    if args.repair_gaps == "none":
        tasks = build_tasks(
            args.audit,
            cn_root=cn_root,
            en_root=en_root,
            scope=args.scope,
            include_extracted_text=False,
        )
        current_tasks = [
            task
            for task in tasks
            if task.filename != "summary.md" and not _target_language_is_current(task.target_path, task.target_language)
        ]
    else:
        current_tasks = _build_gap_repair_tasks(args.audit, include_low=args.repair_gaps == "all")
    if args.limit > 0:
        current_tasks = current_tasks[: args.limit]
    batches = _make_batches(current_tasks, batch_files=args.batch_files, batch_chars=args.batch_chars)
    print(
        f"Batch localization tasks: {len(current_tasks)} files in {len(batches)} batches "
        f"scope={args.scope} model={args.model}"
    )
    for index, batch in enumerate(batches, 1):
        chars = sum(len(_read_body(task.source_path)[1]) for task in batch)
        print(f"[BATCH {index}/{len(batches)}] files={len(batch)} chars={chars}")
        if args.dry_run:
            for task in batch:
                print(f"  - {task.target_language} {task.kb}/{task.doc_id}/{task.filename}")
    if args.dry_run:
        return 0

    translated = 0
    workers = max(1, args.workers)
    if workers == 1:
        for batch in batches:
            count, messages = _localize_batch(batch, model=args.model, max_tokens=args.max_tokens)
            translated += count
            for message in messages:
                print(message, flush=True)
    else:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [executor.submit(_localize_batch, batch, model=args.model, max_tokens=args.max_tokens) for batch in batches]
            for future in as_completed(futures):
                count, messages = future.result()
                translated += count
                for message in messages:
                    print(message, flush=True)
    print(f"Batch translated files: {translated}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
