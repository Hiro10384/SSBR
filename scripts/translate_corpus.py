"""Translate the SSBR Chinese source snapshot into the English parallel corpus.

Source:
    dataset_zh_source/interpretations/SSBR-*/{summary,mechanical,dsc,nmr,tem}.md

Target:
    dataset/interpretations/SSBR-*/{summary,mechanical,dsc,nmr,tem}.md

The script is resumable and records every translation attempt in
dataset/translation_manifest.jsonl.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import time
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import yaml
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = PROJECT_ROOT / "dataset_zh_source" / "interpretations"
TARGET_ROOT = PROJECT_ROOT / "dataset" / "interpretations"
MANIFEST_PATH = PROJECT_ROOT / "dataset" / "translation_manifest.jsonl"
GLOSSARY_PATH = PROJECT_ROOT / "dataset" / "translation_glossary.yml"
TARGET_FILES = ("summary.md", "mechanical.md", "dsc.md", "nmr.md", "tem.md")
MANIFEST_LOCK = threading.Lock()


SYSTEM_PROMPT = """You are a professional scientific translator for polymer materials and SSBR tire-rubber research.

Translate Chinese Markdown into precise technical English.

Mandatory rules:
1. Return only the translated Markdown file content. Do not add explanations.
2. Preserve YAML front matter delimiters and keys exactly. Translate only human-readable string values.
3. Preserve sample IDs, DOI, formulas, SMILES, reagent abbreviations, units, temperatures, numeric values, tables, links, and code blocks exactly unless a glossary rule explicitly changes the wording.
4. Do not invent data, normalize values, fill missing values, summarize, or omit uncertain content.
5. Keep Markdown structure, heading levels, tables, lists, and block quotes intact.
6. If source text contains an already-English quote or literature excerpt, preserve its wording unless it is mixed with Chinese explanation.
7. Use consistent SSBR domain terminology from the glossary."""


LOCAL_MODEL_NAME = "Helsinki-NLP/opus-mt-zh-en"
LOCAL_REPLACEMENTS = {
    "white carbon black": "silica",
    "White carbon black": "Silica",
    "wetland grip": "wet grip",
    "wet grip force": "wet grip",
    "rolling drag": "rolling resistance",
    "Payne effect": "Payne effect",
    "solution polymerized styrene butadiene rubber": "solution-polymerized styrene-butadiene rubber",
    "solution polymerized styrene-butadiene rubber": "solution-polymerized styrene-butadiene rubber",
}


@dataclass(frozen=True)
class TranslationTask:
    sample_id: str
    source_path: Path
    target_path: Path
    rel_source: str
    rel_target: str


class LocalMarkdownTranslator:
    """Local Chinese-to-English Markdown translator using a HuggingFace model."""

    def __init__(self, model_name: str = LOCAL_MODEL_NAME, batch_size: int = 16):
        from transformers import MarianMTModel, MarianTokenizer
        import torch

        self.model_name = model_name
        self.batch_size = batch_size
        self.tokenizer = MarianTokenizer.from_pretrained(model_name)
        self.model = MarianMTModel.from_pretrained(model_name)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model.to(self.device)

    def translate_document(self, text: str) -> str:
        lines = text.splitlines()
        segments: List[str] = []
        placeholders: List[Tuple[int, str]] = []

        in_front_matter = False
        front_delimiters = 0
        in_code = False

        for index, line in enumerate(lines):
            stripped = line.strip()
            if stripped == "---" and front_delimiters < 2:
                front_delimiters += 1
                in_front_matter = front_delimiters == 1
                placeholders.append((index, line))
                if front_delimiters == 2:
                    in_front_matter = False
                continue

            if stripped.startswith("```"):
                in_code = not in_code
                placeholders.append((index, line))
                continue

            if not _has_cjk(line):
                placeholders.append((index, line))
                continue

            if in_front_matter:
                translated = self._translate_yaml_line(line)
                placeholders.append((index, translated))
                continue

            if in_code:
                placeholders.append((index, line))
                continue

            if _is_table_separator(line):
                placeholders.append((index, line))
                continue

            if "|" in line:
                placeholders.append((index, self._translate_table_line(line)))
                continue

            marker, payload = _split_markdown_marker(line)
            if payload and _has_cjk(payload):
                segments.append(payload)
                placeholders.append((index, marker + f"@@SEG{len(segments)-1}@@"))
            else:
                placeholders.append((index, line))

        translated_segments = self.translate_many(segments)
        output_lines: List[str] = []
        for _, line in sorted(placeholders, key=lambda item: item[0]):
            def replace_match(match: re.Match[str]) -> str:
                return translated_segments[int(match.group(1))]

            output_lines.append(re.sub(r"@@SEG(\d+)@@", replace_match, line))

        return "\n".join(output_lines).strip()

    def _translate_yaml_line(self, line: str) -> str:
        match = re.match(r"^(\s*[^:#]+:\s*)(.+?)\s*$", line)
        if not match:
            return self.translate_many([line])[0] if _has_cjk(line) else line
        prefix, value = match.groups()
        if not _has_cjk(value):
            return line
        quote = ""
        stripped = value.strip()
        if (stripped.startswith("'") and stripped.endswith("'")) or (stripped.startswith('"') and stripped.endswith('"')):
            quote = stripped[0]
            stripped = stripped[1:-1]
        translated = self.translate_many([stripped])[0]
        return f"{prefix}{quote}{translated}{quote}"

    def _translate_table_line(self, line: str) -> str:
        parts = line.split("|")
        translated_cells: List[str] = []
        to_translate: List[str] = []
        indexes: List[int] = []
        for index, part in enumerate(parts):
            if _has_cjk(part):
                indexes.append(index)
                to_translate.append(part.strip())
            translated_cells.append(part)
        translated = self.translate_many(to_translate)
        for index, value in zip(indexes, translated):
            padding_left = " " if translated_cells[index].startswith(" ") else ""
            padding_right = " " if translated_cells[index].endswith(" ") else ""
            translated_cells[index] = f"{padding_left}{value}{padding_right}"
        return "|".join(translated_cells)

    def translate_many(self, texts: Sequence[str]) -> List[str]:
        if not texts:
            return []
        expanded: List[List[str]] = [_split_for_local_model(text) for text in texts]
        flat = [part for parts in expanded for part in parts]
        translated_flat: List[str] = []
        for start in range(0, len(flat), self.batch_size):
            batch = flat[start : start + self.batch_size]
            inputs = self.tokenizer(batch, return_tensors="pt", padding=True, truncation=True, max_length=512).to(self.device)
            generated = self.model.generate(**inputs, max_length=512, num_beams=4)
            translated_flat.extend(self.tokenizer.batch_decode(generated, skip_special_tokens=True))

        output: List[str] = []
        cursor = 0
        for parts in expanded:
            joined = " ".join(translated_flat[cursor : cursor + len(parts)])
            cursor += len(parts)
            output.append(_apply_local_replacements(joined))
        return output


def load_dotenv(path: Path) -> None:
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


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def rel(path: Path) -> str:
    return str(path.relative_to(PROJECT_ROOT)).replace("\\", "/")


def load_glossary(path: Path) -> str:
    if not path.exists():
        return "(No glossary file found.)"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    terms = data.get("terms", {})
    expansions = data.get("preferred_expansions", {})
    lines = ["Glossary:"]
    for source, target in terms.items():
        lines.append(f"- {source} -> {target}")
    if expansions:
        lines.append("Preferred expansions:")
        for term, expansion in expansions.items():
            lines.append(f"- {term}: {expansion}")
    return "\n".join(lines)


def iter_tasks(files: Iterable[str]) -> List[TranslationTask]:
    tasks: List[TranslationTask] = []
    for sample_dir in sorted(SOURCE_ROOT.glob("SSBR-*")):
        if not sample_dir.is_dir():
            continue
        for file_name in files:
            source_path = sample_dir / file_name
            if not source_path.exists():
                continue
            target_path = TARGET_ROOT / sample_dir.name / file_name
            tasks.append(
                TranslationTask(
                    sample_id=sample_dir.name,
                    source_path=source_path,
                    target_path=target_path,
                    rel_source=rel(source_path),
                    rel_target=rel(target_path),
                )
            )
    return tasks


def latest_manifest_entries(path: Path) -> Dict[Tuple[str, str], Dict[str, Any]]:
    latest: Dict[Tuple[str, str], Dict[str, Any]] = {}
    if not path.exists():
        return latest
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        key = (record.get("sample_id", ""), record.get("target_file", ""))
        latest[key] = record
    return latest


def _yaml_key_shape(value: Any) -> Any:
    if isinstance(value, dict):
        return [
            (str(key), _yaml_key_shape(child_value))
            for key, child_value in value.items()
        ]
    if isinstance(value, list):
        return [_yaml_key_shape(item) for item in value]
    return "scalar"


def _front_matter_key_shape_fallback(text: str) -> List[Tuple[int, str]]:
    match = re.match(r"^---\s*\n(.*?)\n---", text, flags=re.DOTALL)
    if not match:
        return []
    shape: List[Tuple[int, str]] = []
    in_single_quote = False
    in_double_quote = False
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        stripped = line.strip()
        if in_single_quote or in_double_quote:
            if in_single_quote and stripped.endswith("'"):
                in_single_quote = False
            if in_double_quote and stripped.endswith('"'):
                in_double_quote = False
            continue
        key_match = re.match(r"^(\s*)([A-Za-z0-9_.\-\u4e00-\u9fff]+)\s*:", line)
        if key_match:
            shape.append((len(key_match.group(1)), key_match.group(2)))
            value = line.split(":", 1)[1].strip()
            if value.startswith("'") and not value.endswith("'"):
                in_single_quote = True
            if value.startswith('"') and not value.endswith('"'):
                in_double_quote = True
    return shape


def front_matter_key_shape(text: str) -> Any:
    match = re.match(r"^---\s*\n(.*?)\n---", text, flags=re.DOTALL)
    if not match:
        return []
    front_matter = match.group(1)
    try:
        parsed = yaml.safe_load(front_matter) or {}
    except yaml.YAMLError:
        return _front_matter_key_shape_fallback(text)
    return _yaml_key_shape(parsed)


def _has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _is_table_separator(line: str) -> bool:
    stripped = line.strip()
    return bool(stripped) and set(stripped) <= {"|", "-", ":", " "}


def _split_markdown_marker(line: str) -> Tuple[str, str]:
    match = re.match(r"^(\s*(?:[-*+]\s+|\d+\.\s+|#{1,6}\s+|>\s*)?)(.*)$", line)
    if not match:
        return "", line
    return match.group(1), match.group(2)


def _split_for_local_model(text: str, max_chars: int = 220) -> List[str]:
    text = text.strip()
    if len(text) <= max_chars:
        return [text]
    parts = re.split(r"(?<=[。！？；;.!?])\s*", text)
    chunks: List[str] = []
    current = ""
    for part in parts:
        if not part:
            continue
        if len(current) + len(part) <= max_chars:
            current += part
        else:
            if current:
                chunks.append(current)
            current = part
    if current:
        chunks.append(current)
    if not chunks:
        chunks = [text[i : i + max_chars] for i in range(0, len(text), max_chars)]
    return chunks


def _apply_local_replacements(text: str) -> str:
    for source, target in LOCAL_REPLACEMENTS.items():
        text = text.replace(source, target)
    return text


def cjk_ratio(text: str) -> float:
    body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.DOTALL)
    non_space = [ch for ch in body if not ch.isspace()]
    if not non_space:
        return 0.0
    cjk = [ch for ch in non_space if "\u4e00" <= ch <= "\u9fff"]
    return len(cjk) / len(non_space)


def strip_markdown_fence(text: str) -> str:
    stripped = text.strip()
    fence = re.match(r"^```(?:markdown|md)?\s*\n(.*)\n```\s*$", stripped, flags=re.DOTALL | re.IGNORECASE)
    if fence:
        return fence.group(1).strip()
    return stripped


def restore_front_matter_keys(source_text: str, translated_text: str) -> str:
    source_match = re.match(r"^(---\s*\n)(.*?)(\n---(?:\s*\n|$))", source_text, flags=re.DOTALL)
    target_match = re.match(r"^(---\s*\n)(.*?)(\n---(?:\s*\n|$))", translated_text, flags=re.DOTALL)
    if not source_match or not target_match:
        return translated_text

    source_keys: List[Tuple[str, str]] = []
    in_single_quote = False
    in_double_quote = False
    for line in source_match.group(2).splitlines():
        stripped = line.strip()
        if in_single_quote or in_double_quote:
            if in_single_quote and stripped.endswith("'"):
                in_single_quote = False
            if in_double_quote and stripped.endswith('"'):
                in_double_quote = False
            continue
        key_match = re.match(r"^(\s*)([A-Za-z0-9_.\-\u4e00-\u9fff]+)(\s*:\s*)", line)
        if key_match:
            source_keys.append((key_match.group(1), key_match.group(2)))
            value = line.split(":", 1)[1].strip()
            if value.startswith("'") and not value.endswith("'"):
                in_single_quote = True
            if value.startswith('"') and not value.endswith('"'):
                in_double_quote = True

    if not source_keys:
        return translated_text

    target_lines = target_match.group(2).splitlines()
    restored_lines: List[str] = []
    key_index = 0
    in_single_quote = False
    in_double_quote = False
    for line in target_lines:
        stripped = line.strip()
        if in_single_quote or in_double_quote:
            restored_lines.append(line)
            if in_single_quote and stripped.endswith("'"):
                in_single_quote = False
            if in_double_quote and stripped.endswith('"'):
                in_double_quote = False
            continue
        target_key = re.match(r"^(\s*)([A-Za-z0-9_.\-\u4e00-\u9fff]+)(\s*:\s*)(.*)$", line)
        if target_key and key_index < len(source_keys):
            source_indent, source_key = source_keys[key_index]
            restored_lines.append(f"{source_indent}{source_key}{target_key.group(3)}{target_key.group(4)}")
            key_index += 1
            value = target_key.group(4).strip()
            if value.startswith("'") and not value.endswith("'"):
                in_single_quote = True
            if value.startswith('"') and not value.endswith('"'):
                in_double_quote = True
        else:
            restored_lines.append(line)

    restored_front_matter = "\n".join(restored_lines)
    return (
        translated_text[: target_match.start(2)]
        + restored_front_matter
        + translated_text[target_match.end(2) :]
    )


def build_user_prompt(source_text: str, glossary_text: str, task: TranslationTask) -> str:
    return f"""{glossary_text}

File context:
- sample_id: {task.sample_id}
- source_file: {task.rel_source}
- target_file: {task.rel_target}

Translate the following Markdown file from Chinese to English.

```markdown
{source_text}
```"""


def make_client(model: str) -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required for translation.")
    base_url = os.environ.get("OPENAI_BASE_URL") or None
    return OpenAI(api_key=api_key, base_url=base_url)


def call_translation(
    client: OpenAI,
    model: str,
    source_text: str,
    glossary_text: str,
    task: TranslationTask,
    temperature: float,
    max_tokens: int,
) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(source_text, glossary_text, task)},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        extra_body={"enable_thinking": model.lower() == "deepseek-v4-flash-0731"},
    )
    content = response.choices[0].message.content or ""
    return strip_markdown_fence(content)


def preflight_translation_api(model: str) -> None:
    client = make_client(model)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Reply with exactly: OK"}],
        temperature=0,
        max_tokens=8,
        extra_body={"enable_thinking": model.lower() == "deepseek-v4-flash-0731"},
    )
    content = (response.choices[0].message.content or "").strip()
    if not content:
        raise RuntimeError("translation API preflight returned an empty response")


def validate_translation(source_text: str, translated_text: str) -> None:
    if not translated_text.strip():
        raise ValueError("translation is empty")

    source_shape = front_matter_key_shape(source_text)
    target_shape = front_matter_key_shape(translated_text)
    if source_shape != target_shape:
        raise ValueError("YAML front matter keys changed")

    if cjk_ratio(translated_text) > 0.25:
        raise ValueError("translation still appears to be mostly Chinese")


def append_manifest(record: Dict[str, Any]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST_LOCK:
        with MANIFEST_PATH.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def record_for(
    task: TranslationTask,
    source_text: str,
    target_text: str,
    status: str,
    model: str,
    error: str = "",
) -> Dict[str, Any]:
    return {
        "sample_id": task.sample_id,
        "source_file": task.rel_source,
        "target_file": task.rel_target,
        "source_hash": sha256_text(source_text),
        "target_hash": sha256_text(target_text) if target_text else "",
        "translation_status": status,
        "timestamp": utc_now(),
        "translation_model": model,
        "error": error,
    }


def should_skip(
    task: TranslationTask,
    source_hash: str,
    latest: Dict[Tuple[str, str], Dict[str, Any]],
    required_model: str,
) -> bool:
    record = latest.get((task.sample_id, task.rel_target))
    if not record or record.get("translation_status") != "success":
        return False
    if record.get("translation_model") != required_model:
        return False
    if record.get("source_hash") != source_hash:
        return False
    if not task.target_path.exists():
        return False
    return sha256_text(task.target_path.read_text(encoding="utf-8")) == record.get("target_hash")


def translate_task(
    client: Optional[OpenAI],
    model: str,
    glossary_text: str,
    task: TranslationTask,
    force: bool,
    latest: Dict[Tuple[str, str], Dict[str, Any]],
    temperature: float,
    max_tokens: int,
    retries: int,
    retry_sleep: float,
    backend: str = "openai",
    local_translator: Optional[LocalMarkdownTranslator] = None,
) -> str:
    source_text = task.source_path.read_text(encoding="utf-8")
    source_hash = sha256_text(source_text)
    if not force and should_skip(task, source_hash, latest, model):
        return "skipped"

    last_error = ""
    for attempt in range(1, retries + 2):
        try:
            if backend == "local":
                if local_translator is None:
                    raise RuntimeError("local translator is not initialized")
                translated_text = local_translator.translate_document(source_text)
            else:
                if client is None:
                    raise RuntimeError("OpenAI client is not initialized")
                translated_text = call_translation(
                    client=client,
                    model=model,
                    source_text=source_text,
                    glossary_text=glossary_text,
                    task=task,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
            try:
                validate_translation(source_text, translated_text)
            except ValueError as exc:
                if str(exc) != "YAML front matter keys changed":
                    raise
                translated_text = restore_front_matter_keys(source_text, translated_text)
                validate_translation(source_text, translated_text)
            target_text = translated_text.rstrip() + "\n"
            task.target_path.parent.mkdir(parents=True, exist_ok=True)
            tmp_path = task.target_path.with_suffix(task.target_path.suffix + ".tmp")
            tmp_path.write_text(target_text, encoding="utf-8")
            tmp_path.replace(task.target_path)
            append_manifest(record_for(task, source_text, target_text, "success", model))
            return "success"
        except Exception as exc:
            last_error = str(exc)
            if attempt <= retries:
                time.sleep(retry_sleep)

    append_manifest(record_for(task, source_text, "", "failed", model, last_error[:500]))
    return "failed"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Translate SSBR Chinese interpretations into English.")
    parser.add_argument("--backend", choices=["openai", "local"], default="openai")
    parser.add_argument("--files", nargs="+", default=list(TARGET_FILES), choices=list(TARGET_FILES))
    parser.add_argument("--limit", type=int, default=0, help="Translate only the first N files.")
    parser.add_argument("--force", action="store_true", help="Retranslate even if manifest says the target is current.")
    parser.add_argument("--model", default=os.environ.get("TRANSLATION_MODEL") or os.environ.get("OPENAI_MODEL", "deepseek-v4-flash-0731"))
    parser.add_argument("--local-model", default=LOCAL_MODEL_NAME)
    parser.add_argument("--local-batch-size", type=int, default=16)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--max-tokens", type=int, default=12000)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--retry-sleep", type=float, default=2.0)
    parser.add_argument("--workers", type=int, default=3, help="Concurrent translation workers.")
    parser.add_argument("--dry-run", action="store_true", help="List tasks without calling the translation API.")
    return parser.parse_args()


def main() -> int:
    load_dotenv(PROJECT_ROOT / ".env")
    args = parse_args()

    if not SOURCE_ROOT.exists():
        print(f"[FAIL] Source snapshot not found: {SOURCE_ROOT}")
        return 1

    tasks = iter_tasks(args.files)
    if args.limit:
        tasks = tasks[: args.limit]

    print("=" * 60)
    print("SSBR English Corpus Translator")
    print("=" * 60)
    print(f"Project: {PROJECT_ROOT}")
    print(f"Source: {SOURCE_ROOT}")
    print(f"Target: {TARGET_ROOT}")
    print(f"Manifest: {MANIFEST_PATH}")
    active_model = args.model if args.backend == "openai" else f"local:{args.local_model}"
    print(f"Backend: {args.backend}")
    print(f"Model: {active_model}")
    print(f"Tasks: {len(tasks)}")

    if args.dry_run:
        for task in tasks[:20]:
            print(f"- {task.rel_source} -> {task.rel_target}")
        if len(tasks) > 20:
            print(f"... {len(tasks) - 20} more")
        return 0

    glossary_text = load_glossary(GLOSSARY_PATH)
    latest = latest_manifest_entries(MANIFEST_PATH)

    if args.backend == "openai":
        try:
            preflight_translation_api(args.model)
        except Exception as exc:
            print(f"[FAIL] Translation API preflight failed: {exc}")
            return 1

    counts = {"success": 0, "failed": 0, "skipped": 0}
    started = time.time()

    local_translator: Optional[LocalMarkdownTranslator] = None
    if args.backend == "local":
        if int(args.workers) != 1:
            print("Local backend uses one worker because the translation model is loaded once in-process.")
            args.workers = 1
        local_translator = LocalMarkdownTranslator(args.local_model, batch_size=args.local_batch_size)

    def run_one(task: TranslationTask) -> Tuple[TranslationTask, str]:
        client = make_client(args.model) if args.backend == "openai" else None
        status = translate_task(
            client=client,
            model=active_model,
            glossary_text=glossary_text,
            task=task,
            force=args.force,
            latest=latest,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            retries=args.retries,
            retry_sleep=args.retry_sleep,
            backend=args.backend,
            local_translator=local_translator,
        )
        return task, status

    workers = max(1, int(args.workers))
    if workers == 1:
        for index, task in enumerate(tasks, 1):
            task, status = run_one(task)
            counts[status] = counts.get(status, 0) + 1
            elapsed = time.time() - started
            print(f"[{index}/{len(tasks)}] {status.upper():7} {task.rel_target} ({elapsed:.1f}s)", flush=True)
    else:
        completed = 0
        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_task = {executor.submit(run_one, task): task for task in tasks}
            for future in as_completed(future_to_task):
                task, status = future.result()
                completed += 1
                counts[status] = counts.get(status, 0) + 1
                elapsed = time.time() - started
                print(f"[{completed}/{len(tasks)}] {status.upper():7} {task.rel_target} ({elapsed:.1f}s)", flush=True)

    print()
    print(f"Done. success={counts['success']}, skipped={counts['skipped']}, failed={counts['failed']}")
    return 0 if counts["failed"] == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
