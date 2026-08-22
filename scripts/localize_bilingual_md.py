"""Localize copied bilingual Markdown files with cached LLM translation."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))

from utils.env import load_project_env  # noqa: E402


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = PROJECT_ROOT / ".cache" / "bilingual_translation"
DISPLAY_FILENAMES = {
    "summary.md",
    "dma.md",
    "dsc.md",
    "mechanical.md",
    "nmr.md",
    "payne.md",
    "stress_strain.md",
    "tem.md",
}
RAW_TRACEABILITY_FILENAMES = {"evidence.md", "extracted_text.md"}


@dataclass(frozen=True)
class LocalizationTask:
    kb: str
    doc_id: str
    filename: str
    target_language: str
    target_path: Path
    source_path: Path
    reason: str


def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def _find_english_root(cn_root: Path) -> Path:
    candidates = [
        path
        for path in cn_root.parent.iterdir()
        if path.is_dir()
        and path.resolve() != cn_root.resolve()
        and (path / "english_literature_kb").exists()
        and (path / "demo" / "app.py").exists()
    ]
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one English SSBR project next to {cn_root}, found {candidates}")
    return candidates[0]


def _split_front_matter(text: str) -> tuple[str, str]:
    match = re.match(r"\A(---\s*\n.*?\n---\s*\n?)(.*)\Z", text, flags=re.DOTALL)
    if not match:
        return "", text
    return match.group(1), match.group(2)


def _first_heading(text: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def _quote_yaml_scalar(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def _update_front_matter(front: str, translated_body: str, target_language: str) -> str:
    if not front:
        return front
    language_value = "zh-CN" if target_language == "zh" else "en"
    title = _first_heading(translated_body)
    lines = front.splitlines()
    output: list[str] = []
    seen_language = False
    seen_title = False
    skip_title_continuation = False
    for line in lines:
        if skip_title_continuation:
            if line.startswith((" ", "\t")):
                continue
            skip_title_continuation = False
        if re.match(r"^\s*language\s*:", line):
            output.append(f"language: {language_value}")
            seen_language = True
            continue
        if title and re.match(r"^\s*title\s*:", line):
            output.append(f"title: {_quote_yaml_scalar(title)}")
            seen_title = True
            skip_title_continuation = True
            continue
        output.append(line)
    if len(output) >= 2 and output[0].strip() == "---":
        insert_at = 1
        if not seen_language:
            output.insert(insert_at, f"language: {language_value}")
            insert_at += 1
        if title and not seen_title:
            output.insert(insert_at, f"title: {_quote_yaml_scalar(title)}")
    return "\n".join(output).rstrip() + "\n"


def _chunk_markdown(text: str, max_chars: int) -> list[str]:
    text = text.strip()
    if not text:
        return []
    blocks = re.split(r"(\n{2,})", text)
    chunks: list[str] = []
    current = ""
    for block in blocks:
        candidate = f"{current}{block}" if current else block
        if len(candidate) <= max_chars:
            current = candidate
            continue
        if current.strip():
            chunks.append(current.strip())
            current = block
        while len(current) > max_chars:
            chunks.append(current[:max_chars].strip())
            current = current[max_chars:]
    if current.strip():
        chunks.append(current.strip())
    return chunks


def _language_ratios(text: str) -> tuple[float, float]:
    visible_chars = max(1, len(re.sub(r"\s+", "", text)))
    chinese_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin_chars = sum(len(word) for word in re.findall(r"[A-Za-z]+", text))
    return chinese_chars / visible_chars, latin_chars / visible_chars


def _target_language_is_current(path: Path, target_language: str) -> bool:
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    chinese_ratio, _latin_ratio = _language_ratios(text)
    if target_language == "zh":
        return chinese_ratio >= 0.08
    return chinese_ratio <= 0.18


def _cache_key(text: str, target_language: str, model: str, *, mode: str = "translate") -> str:
    payload = f"{mode}\n{model}\n{target_language}\n{text}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _openai_client():
    from openai import OpenAI

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required for localization.")
    kwargs = {"api_key": api_key, "timeout": float(os.environ.get("LLM_TIMEOUT", "180"))}
    if os.environ.get("OPENAI_BASE_URL"):
        kwargs["base_url"] = os.environ["OPENAI_BASE_URL"]
    return OpenAI(**kwargs)


def _translate_chunk(client, text: str, *, target_language: str, model: str, max_tokens: int) -> str:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = _cache_key(text, target_language, model)
    cache_path = CACHE_DIR / f"{key}.md"
    if cache_path.exists():
        return cache_path.read_text(encoding="utf-8")

    language_name = "Simplified Chinese" if target_language == "zh" else "English"
    system_prompt = (
        "You are a precise scientific Markdown localization engine for SSBR rubber literature. "
        f"Translate the user's Markdown into {language_name}. Preserve Markdown structure, tables, "
        "headings, equations, numbers, units, citations, sample IDs, DOI strings, file names, "
        "and chemical names. Do not summarize, omit, add commentary, or wrap the answer in code fences. "
        "Return only the localized Markdown fragment."
    )
    last_error: Exception | None = None
    for attempt in range(1, 4):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": text},
                ],
                temperature=0.1,
                max_tokens=max_tokens,
                extra_body={"enable_thinking": model.lower() == "deepseek-v4-flash-0731"},
            )
            output = response.choices[0].message.content or ""
            output = output.strip()
            if not output:
                raise RuntimeError("empty localization response")
            cache_path.write_text(output, encoding="utf-8")
            return output
        except Exception as exc:
            last_error = exc
            time.sleep(2 * attempt)
    raise RuntimeError(f"Localization failed after retries: {last_error}") from last_error


def _front_matter_value(front: str, key: str) -> str:
    match = re.search(rf"^\s*{re.escape(key)}\s*:\s*(.+?)\s*$", front, flags=re.MULTILINE)
    if not match:
        return ""
    value = match.group(1).strip()
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        value = value[1:-1]
    return value.strip()


def _source_excerpt_for_summary(text: str, max_chars: int = 62000) -> str:
    front, body = _split_front_matter(text)
    body = body.strip()
    if len(body) <= max_chars:
        return f"{front}{body}".strip()

    windows: list[str] = []
    head_chars = min(18000, max_chars // 3)
    tail_chars = min(18000, max_chars // 3)
    windows.append(body[:head_chars])

    anchors = [
        "A B S T R A C T",
        "Abstract",
        "Results and discussion",
        "Conclusions",
        "Conclusion",
        "Summary",
        "Table",
        "Fig.",
    ]
    budget = max_chars - head_chars - tail_chars
    seen_ranges: list[tuple[int, int]] = [(0, head_chars), (max(0, len(body) - tail_chars), len(body))]
    for anchor in anchors:
        if budget <= 0:
            break
        match = re.search(re.escape(anchor), body, flags=re.IGNORECASE)
        if not match:
            continue
        start = max(0, match.start() - 2500)
        end = min(len(body), match.start() + 6500)
        if any(not (end <= old_start or start >= old_end) for old_start, old_end in seen_ranges):
            continue
        excerpt = body[start:end]
        if len(excerpt) > budget:
            excerpt = excerpt[:budget]
        windows.append(excerpt)
        seen_ranges.append((start, start + len(excerpt)))
        budget -= len(excerpt)

    windows.append(body[-tail_chars:])
    return f"{front}\n\n" + "\n\n--- SOURCE WINDOW ---\n\n".join(part.strip() for part in windows if part.strip())


def _synthesize_extended_cn_summary(
    text: str,
    *,
    model: str,
    max_tokens: int,
) -> str:
    front, body = _split_front_matter(text)
    title = _front_matter_value(front, "title") or _first_heading(body) or "SSBR 扩展库文献摘要"
    document_id = _front_matter_value(front, "document_id")
    source_pdf = _front_matter_value(front, "source_pdf")
    source_excerpt = _source_excerpt_for_summary(text)

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = _cache_key(source_excerpt, "zh", model, mode="extended-summary-synthesis")
    cache_path = CACHE_DIR / f"{key}.md"
    if cache_path.exists():
        synthesized = cache_path.read_text(encoding="utf-8")
        return f"{_update_front_matter(front, synthesized, 'zh')}{synthesized.strip()}\n"

    client = _openai_client()
    system_prompt = (
        "你是严谨的 SSBR 橡胶文献知识库编辑。请根据用户提供的英文页面证据，"
        "生成简体中文结构化知识摘要。不要逐字翻译整篇页面摘录，不要编造数值。"
        "必须保留关键材料、配方、变量、测试指标、趋势、页码线索、样品名、单位、温度、phr、"
        "tan delta、Payne effect、Mooney、DMA、拉伸等术语。"
        "如果证据不足，明确写出未可靠提取。返回 Markdown 正文，不要代码块。"
    )
    user_prompt = f"""请为 SSBR 扩展库生成中文 summary.md 正文。

文档 ID: {document_id or "未提供"}
英文标题: {title}
原始 PDF: {source_pdf or "未提供"}

输出必须使用以下结构：

# 中文标题

## 扩展库定位
说明本文献属于 SSBR 扩展库、来源类型、适合回答的问题边界。

## 文献信息
用 Markdown 表格给出文档 ID、标题、作者/年份线索、PDF 页数或来源线索。

## 研究对象与实验设计
概括材料体系、配方变量、对比组、测试方法。

## 关键发现
用 5 到 10 条项目符号总结主要结论；保留所有可靠数值、单位、温度和指标。

## 对 SSBR 胎面配方的启示
提炼对 SSBR/BR、白炭黑/硅烷、官能化、填料分散、滚阻/湿抓/磨耗平衡的意义。

## 证据页索引
列出关键证据页，例如 `PDF p.1`、`PDF p.5`，并说明每页支撑什么结论。

## 追溯说明
说明本文件是中文结构化知识摘要；完整页级证据保留在同目录 `evidence.md` 与 `extracted_text.md`，英文版保留源语言页面摘录。

页面证据如下：

{source_excerpt}
"""
    last_error: Exception | None = None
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
            synthesized = (response.choices[0].message.content or "").strip()
            if not synthesized:
                raise RuntimeError("empty extended summary synthesis response")
            cache_path.write_text(synthesized, encoding="utf-8")
            return f"{_update_front_matter(front, synthesized, 'zh')}{synthesized}\n"
        except Exception as exc:
            last_error = exc
            time.sleep(2 * attempt)
    raise RuntimeError(f"Extended summary synthesis failed after retries: {last_error}") from last_error


def localize_text(
    text: str,
    *,
    target_language: str,
    model: str,
    chunk_chars: int,
    max_tokens: int,
) -> str:
    front, body = _split_front_matter(text)
    if not body.strip():
        return text
    client = _openai_client()
    chunks = _chunk_markdown(body, chunk_chars)
    translated = [
        _translate_chunk(
            client,
            chunk,
            target_language=target_language,
            model=model,
            max_tokens=max_tokens,
        )
        for chunk in chunks
    ]
    body_text = "\n\n".join(translated).strip()
    front = _update_front_matter(front, body_text, target_language)
    return f"{front}{body_text}\n"


def _task_paths(kb: str, doc_id: str, filename: str, cn_root: Path, en_root: Path) -> tuple[Path, Path]:
    if kb == "main":
        return (
            cn_root / "dataset" / "interpretations" / doc_id / filename,
            en_root / "english_literature_kb" / "interpretations" / doc_id / filename,
        )
    if kb == "thesis":
        return (
            cn_root / "Thesis" / doc_id / filename,
            en_root / "Thesis" / doc_id / filename,
        )
    return (
        cn_root / "Extended" / doc_id / filename,
        en_root / "english_literature_kb_extended" / "interpretations" / doc_id / filename,
    )


def build_tasks(
    audit_path: Path,
    *,
    cn_root: Path,
    en_root: Path,
    scope: str,
    include_extracted_text: bool,
) -> list[LocalizationTask]:
    data = json.loads(audit_path.read_text(encoding="utf-8"))
    tasks: dict[tuple[str, str, str, str], LocalizationTask] = {}
    allowed_files: set[str] | None
    if scope == "display":
        allowed_files = DISPLAY_FILENAMES
    elif scope == "summary":
        allowed_files = {"summary.md"}
    elif scope == "all":
        allowed_files = None
    else:
        raise ValueError(f"Unknown scope: {scope}")

    for kb in data["knowledge_bases"]:
        for pair in kb["quality_pairs"]:
            filename = pair["filename"]
            if filename == "extracted_text.md" and not include_extracted_text:
                continue
            if allowed_files is not None and filename not in allowed_files:
                continue
            cn_path, en_path = _task_paths(kb["kb"], pair["doc_id"], filename, cn_root, en_root)
            cn = pair["cn"]
            en = pair["en"]
            if cn["chinese_ratio"] < 0.08 and cn["chars"] > 200:
                tasks[(kb["kb"], pair["doc_id"], filename, "zh")] = LocalizationTask(
                    kb=kb["kb"],
                    doc_id=pair["doc_id"],
                    filename=filename,
                    target_language="zh",
                    target_path=cn_path,
                    source_path=en_path,
                    reason="cn_side_not_chinese",
                )
            if en["chinese_ratio"] > 0.18 and en["chars"] > 200:
                tasks[(kb["kb"], pair["doc_id"], filename, "en")] = LocalizationTask(
                    kb=kb["kb"],
                    doc_id=pair["doc_id"],
                    filename=filename,
                    target_language="en",
                    target_path=en_path,
                    source_path=cn_path,
                    reason="en_side_contains_too_much_chinese",
                )
    return list(tasks.values())


def _raw_note(target_language: str) -> str:
    if target_language == "zh":
        return (
            "> **双语知识库说明**：本文件是原始文献证据/全文抽取结果，保留源文献语言以便追溯；"
            "已本地化的知识提取与问答检索内容请以同目录的 `summary.md` 和结构化分项文件为准。\n\n"
        )
    return (
        "> **Bilingual knowledge-base note**: This file contains raw source evidence/extracted text and "
        "keeps the source-document language for traceability. Use `summary.md` and the "
        "structured companion files in this folder for localized retrieval content.\n\n"
    )


def annotate_raw_extracted(tasks: Iterable[LocalizationTask], dry_run: bool) -> int:
    count = 0
    for task in tasks:
        if task.filename not in RAW_TRACEABILITY_FILENAMES:
            continue
        text = task.target_path.read_text(encoding="utf-8-sig", errors="replace")
        note = _raw_note(task.target_language)
        if text.startswith(note) or "Bilingual knowledge-base note" in text[:500] or "双语知识库说明" in text[:500]:
            continue
        count += 1
        if not dry_run:
            task.target_path.write_text(note + text, encoding="utf-8")
    return count


def process_localization_task(
    *,
    index: int,
    total: int,
    task: LocalizationTask,
    args: argparse.Namespace,
) -> tuple[str, str]:
    label = f"{task.target_language} {task.kb}/{task.doc_id}/{task.filename}"
    if task.filename in RAW_TRACEABILITY_FILENAMES and args.annotate_extracted_text:
        return "skipped", f"[SKIP] annotated raw extracted text: {label}"
    if not task.source_path.exists() or not task.target_path.exists():
        return "skipped", f"[SKIP] missing source/target: {task}"
    if _target_language_is_current(task.target_path, task.target_language):
        return "skipped_current", f"[SKIP] already localized: {label}"

    source_text = task.source_path.read_text(encoding="utf-8-sig", errors="replace")
    start_message = f"[{index}/{total}] {label} ({len(source_text)} chars)"
    if args.dry_run:
        return "dry_run", start_message

    if (
        task.kb == "extended"
        and task.filename == "summary.md"
        and task.target_language == "zh"
        and len(source_text) > args.chunk_chars
        and not args.translate_long_extended_summaries
    ):
        localized = _synthesize_extended_cn_summary(
            source_text,
            model=args.model,
            max_tokens=args.max_tokens,
        )
    else:
        localized = localize_text(
            source_text,
            target_language=task.target_language,
            model=args.model,
            chunk_chars=args.chunk_chars,
            max_tokens=args.max_tokens,
        )
    task.target_path.write_text(localized, encoding="utf-8")
    return "translated", start_message


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Localize bilingual Markdown files flagged by the quality audit.")
    parser.add_argument("--audit", type=Path, default=PROJECT_ROOT / "evaluation" / "bilingual_kb_alignment" / "md_quality_audit_latest.json")
    parser.add_argument("--cn-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--en-root", type=Path)
    parser.add_argument("--scope", choices=["summary", "display", "all"], default="display")
    parser.add_argument("--include-extracted-text", action="store_true")
    parser.add_argument("--annotate-extracted-text", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--model", default=os.environ.get("LOCALIZATION_MODEL") or os.environ.get("OPENAI_MODEL", "deepseek-v4-flash-0731"))
    parser.add_argument("--chunk-chars", type=int, default=int(os.environ.get("LOCALIZATION_CHUNK_CHARS", "9000")))
    parser.add_argument("--max-tokens", type=int, default=int(os.environ.get("LOCALIZATION_MAX_TOKENS", "12000")))
    parser.add_argument("--workers", type=int, default=int(os.environ.get("LOCALIZATION_WORKERS", "1")))
    parser.add_argument(
        "--translate-long-extended-summaries",
        action="store_true",
        help="Translate long extended summary.md files verbatim instead of synthesizing Chinese knowledge summaries.",
    )
    return parser.parse_args()


def main() -> int:
    load_project_env()
    _load_dotenv(PROJECT_ROOT / ".env")
    args = parse_args()
    cn_root = args.cn_root.resolve()
    en_root = (args.en_root or _find_english_root(cn_root)).resolve()
    _load_dotenv(en_root / ".env")

    tasks = build_tasks(
        args.audit,
        cn_root=cn_root,
        en_root=en_root,
        scope=args.scope,
        include_extracted_text=args.include_extracted_text or args.annotate_extracted_text,
    )
    if args.limit > 0:
        tasks = tasks[: args.limit]
    print(f"Localization tasks: {len(tasks)} scope={args.scope} model={args.model}")

    annotated = annotate_raw_extracted(tasks, args.dry_run) if args.annotate_extracted_text else 0
    if annotated:
        print(f"Annotated raw extracted_text files: {annotated}")

    translated = 0
    skipped_current = 0
    workers = max(1, args.workers)
    if args.dry_run or workers == 1:
        for index, task in enumerate(tasks, 1):
            status, message = process_localization_task(index=index, total=len(tasks), task=task, args=args)
            print(message)
            if status == "translated":
                translated += 1
            elif status == "skipped_current":
                skipped_current += 1
    else:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [
                executor.submit(process_localization_task, index=index, total=len(tasks), task=task, args=args)
                for index, task in enumerate(tasks, 1)
            ]
            for future in as_completed(futures):
                status, message = future.result()
                print(message, flush=True)
                if status == "translated":
                    translated += 1
                elif status == "skipped_current":
                    skipped_current += 1
    if skipped_current:
        print(f"Skipped already localized files: {skipped_current}")
    print(f"Translated files: {translated}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
