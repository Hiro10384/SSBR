"""Upload, summarize, validate, and commit literature PDFs into SSBR KBs."""

from __future__ import annotations

import copy
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any, Callable

import yaml

from scripts.document_quality import audit_text, detect_primary_language
from scripts.patent_pipeline.extract import extract_patent
from scripts.patent_pipeline.summary import summarize_patent
from scripts.patent_pipeline.validate import validate_summary_markdown

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.embedding import get_embedding_service
from utils.env import load_project_env
from utils.field_index import get_field_index
from utils.lexical_index import get_lexical_index
from utils.vector_store import get_knowledge_sources, get_vector_cache
from validate_extended_summary import validate_content as validate_extended_content
from validate_journal_summary import validate_content as validate_journal_content


load_project_env()

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = PROJECT_ROOT / ".cache"
UPLOAD_ROOT = CACHE_DIR / "kb_uploads"
DRAFT_ROOT = CACHE_DIR / "kb_drafts"
THESIS_SCRIPT_DIR = PROJECT_ROOT / "skills" / "ssbr-chinese-thesis-synthesis" / "scripts"
_COMMIT_LOCK = threading.RLock()


class IngestionError(RuntimeError):
    """Raised when an upload cannot be converted to a valid draft."""


class DuplicateDocumentError(IngestionError):
    """Raised when a PDF hash already exists in the target knowledge base."""


@dataclass(frozen=True)
class ValidationReport:
    ok: bool
    output: str


@dataclass(frozen=True)
class IngestionDraft:
    draft_id: str
    target_kb: str
    doc_id: str
    draft_dir: str
    source_dir: str
    summary_markdown: str
    validation_status: str
    warnings: list[str]
    source_hash: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "draft_id": self.draft_id,
            "target_kb": self.target_kb,
            "doc_id": self.doc_id,
            "draft_dir": self.draft_dir,
            "source_dir": self.source_dir,
            "summary_markdown": self.summary_markdown,
            "validation_status": self.validation_status,
            "warnings": self.warnings,
            "source_hash": self.source_hash,
        }


@dataclass(frozen=True)
class CommitResult:
    status: str
    target_kb: str
    doc_id: str
    summary_path: str
    index_updated: int
    message: str
    index_scope: str = ""


def _load_module(module_name: str, path: Path):
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _skill_script(name: str) -> Path:
    return THESIS_SCRIPT_DIR / name


def _run_json_command(args: list[str], cwd: Path | None = None) -> dict[str, Any]:
    command = [sys.executable, "-X", "utf8", *args]
    result = subprocess.run(
        command,
        cwd=str(cwd or PROJECT_ROOT),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )
    output = (result.stdout or "").strip()
    if result.returncode != 0:
        detail = (result.stderr or output or "unknown error").strip()
        raise IngestionError(detail[:2000])
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        start = output.find("{")
        end = output.rfind("}")
        if start >= 0 and end > start:
            return json.loads(output[start : end + 1])
        raise IngestionError(f"Command did not return JSON: {' '.join(command)}")


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _safe_pdf_path(pdf_path: str | Path) -> Path:
    path = Path(pdf_path).expanduser().resolve()
    if not path.is_file() or path.suffix.lower() != ".pdf":
        raise IngestionError(f"PDF not found: {path}")
    max_mb = int(os.environ.get("SSBR_UPLOAD_MAX_MB", "200"))
    if path.stat().st_size > max_mb * 1024 * 1024:
        raise IngestionError(f"PDF exceeds upload limit: {max_mb} MB")
    return path


def _progress_callback(options: dict[str, Any]) -> Callable[[str, str], None] | None:
    callback = options.get("progress_callback")
    return callback if callable(callback) else None


def _notify_progress(options: dict[str, Any], stage: str, message: str = "") -> None:
    callback = _progress_callback(options)
    if callback:
        callback(stage, message)


def _new_draft_dirs() -> tuple[str, Path, Path]:
    draft_id = datetime.now().strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:8]
    draft_dir = DRAFT_ROOT / draft_id
    upload_dir = UPLOAD_ROOT / draft_id
    draft_dir.mkdir(parents=True, exist_ok=False)
    upload_dir.mkdir(parents=True, exist_ok=False)
    return draft_id, draft_dir, upload_dir


def _copy_upload(pdf_path: Path, upload_dir: Path) -> Path:
    target = upload_dir / "source.pdf"
    shutil.copy2(pdf_path, target)
    return target


def _extract_front_matter(content: str) -> dict[str, Any]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", content, flags=re.DOTALL)
    if not match:
        return {}
    data = yaml.safe_load(match.group(1)) or {}
    return data if isinstance(data, dict) else {}


def _doc_id_from_summary(target_kb: str, summary_path: Path, fallback: str) -> str:
    metadata = _extract_front_matter(summary_path.read_text(encoding="utf-8"))
    keys = {
        "journal": ("sample_id",),
        "thesis": ("visible_id", "thesis_id", "document_id"),
        "patent": ("visible_id", "publication_number", "document_id"),
    }[target_kb]
    for key in keys:
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    return fallback


def _find_duplicate(target_kb: str, source_hash: str) -> Path | None:
    source = get_knowledge_sources().get(target_kb)
    if not source or not source.root_dir.exists():
        return None
    for record_path in source.root_dir.glob("*/record.json"):
        try:
            data = _read_json(record_path)
        except Exception:
            continue
        if data.get("source_sha256") == source_hash:
            return record_path.parent
    for source_json in source.root_dir.glob("*/source.json"):
        try:
            data = _read_json(source_json)
        except Exception:
            continue
        if data.get("sha256") == source_hash or data.get("source_sha256") == source_hash:
            return source_json.parent
    for summary_path in source.root_dir.glob("*/summary.md"):
        try:
            metadata = _extract_front_matter(summary_path.read_text(encoding="utf-8"))
        except OSError:
            continue
        if metadata.get("source_sha256") == source_hash:
            return summary_path.parent
    return None


def _validate_thesis_file(summary_path: Path) -> ValidationReport:
    command = [
        str(_skill_script("validate_summary.py")),
        str(summary_path),
    ]
    result = subprocess.run(
        [sys.executable, "-X", "utf8", *command],
        cwd=str(PROJECT_ROOT),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )
    output = "\n".join(part for part in [result.stdout.strip(), result.stderr.strip()] if part)
    return ValidationReport(ok=result.returncode == 0, output=output)


def validate_markdown(target_kb: str, markdown: str, source_dir: str | Path | None = None) -> ValidationReport:
    if target_kb == "journal":
        report = validate_journal_content(markdown)
        return ValidationReport(ok=report.ok, output=report.to_markdown())
    if target_kb == "thesis":
        if source_dir is None:
            raise IngestionError("source_dir is required for thesis validation")
        source_path = Path(source_dir)
        summary_path = source_path / "summary.md"
        summary_path.write_text(markdown, encoding="utf-8")
        source = _read_json(source_path / "source.json") if (source_path / "source.json").is_file() else {}
        source_language = str(source.get("source_language") or "").lower()
        if source_language == "zh":
            return _validate_thesis_file(summary_path)
        report = audit_text(markdown, minimum_chars=200)
        output = json.dumps(
            {
                "acceptable": report.acceptable,
                "failures": list(report.failures),
                "warnings": list(report.warnings),
            },
            ensure_ascii=False,
            indent=2,
        )
        return ValidationReport(ok=report.acceptable, output=output)
    if target_kb == "patent":
        if source_dir is None:
            raise IngestionError("source_dir is required for patent validation")
        source_path = Path(source_dir)
        extraction_path = source_path / "extraction.json"
        if not extraction_path.is_file():
            raise IngestionError("patent extraction.json is required for validation")
        extraction = _read_json(extraction_path)
        metadata = _extract_front_matter(markdown)
        visible_id = str(metadata.get("visible_id") or "").strip()
        result = validate_summary_markdown(
            markdown,
            locale="zh",
            page_count=int(extraction.get("page_count") or 0),
            visible_id=visible_id,
        )
        output = json.dumps(
            {
                "acceptable": result.ok,
                "errors": list(result.errors),
                "warnings": list(result.warnings),
            },
            ensure_ascii=False,
            indent=2,
        )
        return ValidationReport(ok=result.ok, output=output)
    raise ValueError(f"Unknown knowledge base: {target_kb}")


def _save_draft_metadata(
    draft_dir: Path,
    data: dict[str, Any],
) -> None:
    _write_json(draft_dir / "draft.json", data)


def _load_draft_metadata(draft_id: str) -> dict[str, Any]:
    path = DRAFT_ROOT / draft_id / "draft.json"
    if not path.is_file():
        raise FileNotFoundError(f"Draft not found: {draft_id}")
    return _read_json(path)


def _finalize_draft(
    draft_id: str,
    draft_dir: Path,
    target_kb: str,
    source_dir: Path,
    source_hash: str,
    warnings: list[str] | None = None,
    model: str | None = None,
    review_locale: str = "zh",
) -> IngestionDraft:
    summary_path = source_dir / "summary.md"
    if not summary_path.is_file():
        raise IngestionError(f"summary.md was not generated: {summary_path}")
    markdown = summary_path.read_text(encoding="utf-8")
    doc_id = _doc_id_from_summary(target_kb, summary_path, source_dir.name)
    validation = validate_markdown(target_kb, markdown, source_dir=source_dir)
    normalized_review_locale = "en" if str(review_locale).lower().startswith("en") else "zh"
    projection = None
    # A valid draft always needs both publication assets. An English review
    # also needs its projection before validation succeeds so English users can
    # inspect and correct a rejected draft without being shown Chinese prose.
    patent_projection_ready = (
        target_kb == "patent"
        and (source_dir / "summary_zh.md").is_file()
        and (source_dir / "summary_en.md").is_file()
    )
    if (validation.ok or normalized_review_locale == "en") and not patent_projection_ready:
        from scripts.bilingual_summary import ensure_bilingual_draft

        projection = ensure_bilingual_draft(
            markdown,
            source_dir=source_dir,
            model=model,
        )
    metadata = {
        "draft_id": draft_id,
        "target_kb": target_kb,
        "doc_id": doc_id,
        "draft_dir": str(draft_dir),
        "source_dir": str(source_dir),
        "source_hash": source_hash,
        "validation_output": validation.output,
        "validation_status": "pass" if validation.ok else "fail",
        "warnings": warnings or [],
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "localization_model": projection.model if projection else "",
        "bilingual_projection": projection.manifest() if projection else {},
        "review_locale": normalized_review_locale,
    }
    _save_draft_metadata(draft_dir, metadata)
    return IngestionDraft(
        draft_id=draft_id,
        target_kb=target_kb,
        doc_id=doc_id,
        draft_dir=str(draft_dir),
        source_dir=str(source_dir),
        summary_markdown=markdown,
        validation_status=metadata["validation_status"],
        warnings=metadata["warnings"],
        source_hash=source_hash,
    )


def _create_thesis_draft(
    uploaded_pdf: Path,
    draft_id: str,
    draft_dir: Path,
    options: dict[str, Any],
    target_kb: str = "thesis",
) -> IngestionDraft:
    work_root = draft_dir / "work"
    work_root.mkdir(parents=True, exist_ok=True)
    _notify_progress(options, "extracting", "正在抽取中文学位论文 PDF 文本")
    extracted = _run_json_command(
        [
            str(_skill_script("extract_thesis.py")),
            "--pdf",
            str(uploaded_pdf),
            "--output-root",
            str(work_root),
            *(["--overwrite"] if options.get("overwrite_draft") else []),
        ]
    )
    if extracted.get("duplicate_of") and not options.get("allow_duplicate"):
        raise DuplicateDocumentError(f"duplicate PDF in draft root: {extracted['duplicate_of']}")
    if extracted.get("quality_status") == "needs_ocr":
        raise IngestionError("PDF text quality is needs_ocr; OCR is required before summarization.")
    source_dir = Path(extracted["output_dir"])
    _notify_progress(options, "extracting", "正在准备带页码 evidence")
    _run_json_command([str(_skill_script("prepare_evidence.py")), str(source_dir)])
    _notify_progress(options, "summarizing", "正在调用学位论文归纳模型")
    _run_json_command(
        [
            str(_skill_script("summarize_thesis.py")),
            str(source_dir),
            *(["--model", str(options["model"])] if options.get("model") else []),
            *(["--overwrite"] if options.get("overwrite_draft") else []),
        ]
    )
    source = _read_json(source_dir / "source.json")
    source["source_language"] = str(options.get("source_language") or "zh")
    _write_json(source_dir / "source.json", source)
    _notify_progress(options, "validating", "正在校验学位论文 summary.md")
    return _finalize_draft(
        draft_id,
        draft_dir,
        target_kb,
        source_dir,
        source_hash=str(source["sha256"]),
        model=options.get("model"),
        review_locale=options.get("review_locale", "zh"),
    )


def _load_extended_module():
    return _load_module("ssbr_extended_ingest", PROJECT_ROOT / "scripts" / "ingest_extended_pdfs.py")


def _create_extended_draft(
    uploaded_pdf: Path,
    draft_id: str,
    draft_dir: Path,
    options: dict[str, Any],
    target_kb: str = "thesis",
) -> IngestionDraft:
    extended = _load_extended_module()
    source_hash = extended.EXTRACT_HELPER.sha256_file(uploaded_pdf)
    _notify_progress(options, "extracting", "正在抽取扩展文献 PDF 文本")
    record = {
        "category": options.get("source_category") or "thesis",
        "number": None,
        "title": options.get("title") or extended.title_from_filename(uploaded_pdf),
        "author": options.get("author") or extended.author_from_filename(uploaded_pdf),
        "year": options.get("year") or extended.year_from_text(uploaded_pdf.name),
        "pdf_path": uploaded_pdf,
        "manifest_item": {},
        "valid_pdf": extended.valid_pdf(uploaded_pdf),
    }
    _notify_progress(options, "summarizing", "正在生成扩展文献 evidence-first 摘要")
    result = extended.process_record(
        record,
        output_root=draft_dir / "work",
        max_pages=int(options.get("max_pages") or 28),
        max_chars_per_page=int(options.get("max_chars_per_page") or 2600),
        overwrite=True,
    )
    if result["status"] == "needs_ocr_skipped":
        raise IngestionError("PDF text quality is needs_ocr; OCR is required before summarization.")
    if result["status"] not in {"indexed_source_prepared", "exists"}:
        raise IngestionError(f"Extended draft failed: {result}")
    source_dir = Path(result["summary"]).parent
    source_path = source_dir / "source.json"
    if source_path.is_file():
        source_data = _read_json(source_path)
        source_data["source_language"] = str(options.get("source_language") or "en")
        _write_json(source_path, source_data)
    _notify_progress(options, "validating", "正在校验扩展文献 summary.md")
    return _finalize_draft(
        draft_id,
        draft_dir,
        target_kb,
        source_dir,
        source_hash=source_hash,
        model=options.get("model"),
        review_locale=options.get("review_locale", "zh"),
    )


def _detect_pdf_language(pdf_path: Path) -> str:
    import fitz

    document = fitz.open(pdf_path)
    try:
        text = "\n".join(
            document[index].get_text("text", sort=True)
            for index in range(min(12, document.page_count))
        )
    finally:
        document.close()
    language = detect_primary_language(text)
    if language not in {"zh", "en"}:
        raise IngestionError(
            "Unable to determine thesis source language from the PDF text layer."
        )
    return language


def _create_patent_draft(
    uploaded_pdf: Path,
    draft_id: str,
    draft_dir: Path,
    options: dict[str, Any],
) -> IngestionDraft:
    source_hash = _load_extended_module().EXTRACT_HELPER.sha256_file(uploaded_pdf)
    draft_visible_id = f"PATENT-UP-{source_hash[:12].upper()}"
    source_dir = draft_dir / "work" / draft_visible_id
    source_dir.mkdir(parents=True, exist_ok=True)
    _notify_progress(options, "extracting", "正在逐页抽取专利并对缺失文本页执行 OCR")
    extraction = extract_patent(
        uploaded_pdf,
        language_hint=str(options.get("source_language") or ""),
        cache_dir=source_dir / ".ocr_cache",
    )
    _write_json(source_dir / "extraction.json", extraction.to_dict())
    (source_dir / "full_text.md").write_text(
        extraction.full_text, encoding="utf-8", newline="\n"
    )
    shutil.copy2(uploaded_pdf, source_dir / "source.pdf")
    _write_json(
        source_dir / "source.json",
        {
            "visible_id": draft_visible_id,
            "publication_number": extraction.publication_number,
            "source_pdf": str(uploaded_pdf),
            "source_filename": uploaded_pdf.name,
            "sha256": extraction.source_sha256,
            "source_sha256": extraction.source_sha256,
            "source_language": extraction.source_language,
            "pdf_pages": extraction.page_count,
            "quality_status": extraction.quality_status,
            "ocr_page_count": extraction.ocr_page_count,
            "unreadable_pages": list(extraction.unreadable_pages),
        },
    )
    if extraction.quality_status != "accepted":
        raise IngestionError(
            "Patent extraction requires manual review; unreadable pages: "
            f"{list(extraction.unreadable_pages)}"
        )
    _notify_progress(options, "summarizing", "正在分段归纳专利权利要求、实施例与结果")
    bundle = summarize_patent(
        extraction,
        visible_id=draft_visible_id,
        model=options.get("model"),
        cache_dir=source_dir / ".summary_cache",
    )
    _write_json(source_dir / "facts.json", bundle.facts)
    (source_dir / "summary.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (source_dir / "summary_zh.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (source_dir / "summary_en.md").write_text(
        bundle.summary_en, encoding="utf-8", newline="\n"
    )
    _notify_progress(options, "validating", "正在校验专利双语摘要与页码证据")
    return _finalize_draft(
        draft_id,
        draft_dir,
        "patent",
        source_dir,
        source_hash=source_hash,
        model=options.get("model"),
        review_locale=options.get("review_locale", "zh"),
    )


def _journal_model_candidates(model: str | None = None) -> list[str]:
    primary = str(model or os.environ.get("JOURNAL_LLM_MODEL") or "").strip()
    if not primary:
        raise IngestionError("JOURNAL_LLM_MODEL is required for journal summarization")

    fallback_text = os.environ.get("JOURNAL_LLM_FALLBACK_MODELS") or os.environ.get(
        "JOURNAL_LLM_FALLBACK_MODEL", ""
    )
    candidates: list[str] = []
    for value in [primary, *fallback_text.split(",")]:
        name = value.strip()
        if name and name not in candidates:
            candidates.append(name)
    return candidates


def _parse_chat_json(data: dict[str, Any]) -> dict[str, Any]:
    try:
        message = data["choices"][0]["message"]
    except (KeyError, IndexError, TypeError) as exc:
        raise IngestionError("journal LLM response did not contain a chat message") from exc

    raw = message.get("content") or ""
    if isinstance(raw, list):
        raw = "".join(
            str(item.get("text") or "") if isinstance(item, dict) else str(item)
            for item in raw
        )
    raw = str(raw).strip()
    if not raw:
        finish_reason = str(data.get("choices", [{}])[0].get("finish_reason") or "unknown")
        raise IngestionError(f"journal LLM returned an empty final response ({finish_reason})")

    start = raw.find("{")
    end = raw.rfind("}")
    if start >= 0 and end > start:
        raw = raw[start : end + 1]

    candidates = [raw]
    # Deterministic syntax repair only. These transformations do not add or
    # infer facts; they repair common JSON-mode provider formatting defects.
    repaired = re.sub(r",\s*([}\]])", r"\1", raw)
    repaired = re.sub(r'\\(?!["\\/bfnrtu])', r"\\\\", repaired)
    if repaired != raw:
        candidates.append(repaired)

    facts = None
    last_error: json.JSONDecodeError | None = None
    for candidate in candidates:
        try:
            facts = json.loads(candidate, strict=False)
            break
        except json.JSONDecodeError as exc:
            last_error = exc
    if facts is None:
        finish_reason = str(data.get("choices", [{}])[0].get("finish_reason") or "unknown")
        position = f" at char {last_error.pos}" if last_error is not None else ""
        raise IngestionError(
            f"journal LLM response was not valid JSON{position} (finish_reason={finish_reason})"
        ) from last_error
    if not isinstance(facts, dict):
        raise IngestionError("journal LLM response must be a JSON object")
    return facts


def _chat_json(system_prompt: str, user_prompt: str, model: str | None = None) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    base_url = os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1"
    if not api_key:
        raise IngestionError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required for journal summarization")

    attempts = max(1, int(os.environ.get("JOURNAL_LLM_MAX_ATTEMPTS", "3")))
    backoff = max(0.0, float(os.environ.get("JOURNAL_LLM_RETRY_BACKOFF_SECONDS", "2")))
    timeout = int(os.environ.get("LLM_TIMEOUT", "180"))
    failures: list[str] = []

    for model_name in _journal_model_candidates(model):
        for attempt in range(1, attempts + 1):
            attempt_prompt = user_prompt
            if attempt > 1:
                attempt_prompt += (
                    "\n\n上一次响应不是可解析的完整JSON。请重新输出一个紧凑、完整的JSON对象，"
                    "不要使用Markdown代码块，不要在字符串中使用未转义反斜杠。"
                    "highlights、key_findings、mechanism各最多5项，performance_rows最多12项；"
                    "每个description不超过160个汉字。不得改变证据事实或补造缺失值。"
                )
            base_max_tokens = int(os.environ.get("JOURNAL_SUMMARY_MAX_TOKENS", "7000"))
            payload = {
                "model": model_name,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": attempt_prompt},
                ],
                "temperature": 0.1,
                "max_tokens": min(10000, base_max_tokens + (attempt - 1) * 1000),
                "response_format": {"type": "json_object"},
            }
            if model_name.lower() == "deepseek-v4-flash-0731":
                payload["enable_thinking"] = True
            request = urllib.request.Request(
                base_url.rstrip("/") + "/chat/completions",
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    data = json.loads(response.read().decode("utf-8"))
                return _parse_chat_json(data)
            except urllib.error.HTTPError as exc:
                detail = exc.read().decode("utf-8", errors="replace")
                failure = f"{model_name} HTTP {exc.code}: {detail[:500]}"
            except Exception as exc:
                failure = f"{model_name}: {exc}"

            failures.append(failure)
            if attempt < attempts and backoff:
                time.sleep(backoff * (2 ** (attempt - 1)))

    detail = failures[-1] if failures else "unknown provider error"
    raise IngestionError(f"journal summarization failed after retries: {detail}")


JOURNAL_SYSTEM_PROMPT = """你是SSBR中文版期刊文献知识库归纳专家。只根据提供的PDF页码证据生成结构化JSON，不得编造。
缺失信息用null或“未可靠提取”。优先提取SSBR、白炭黑、官能化、填料分散、DMA、Payne、力学性能和轮胎胎面相关内容。
所有面向用户阅读的自然语言字段必须使用简体中文，即使PDF原文是英文也要归纳成中文；英文标题、作者、DOI、SMILES、化学式、单位和专有英文缩写可以保留原文。
英文术语首次出现时可使用“中文（English）”形式，但不得整段输出英文。
返回JSON字段：
title, authors, year(integer/null), doi, one_sentence_summary, highlights:[string],
polymer_type, functionalization:{type,reagent,grafting_group,grafting_group_smiles,core_functional_group_name,core_functional_group_smiles,degree,method},
filler_system, application, key_findings:[{title,rating,description}], mechanism:[string],
performance_rows:[{category,metric,value,unit,rating}], completeness:{mechanical,dsc,nmr,tem},
source_note, keywords:[string]。
输出必须紧凑且是完整JSON对象：highlights、key_findings、mechanism各最多5项，performance_rows最多12项，
每个description不超过160个汉字；不得输出Markdown代码块或JSON之外的解释。"""


JOURNAL_CHINESE_REPAIR_PROMPT = """你是SSBR中文版知识库的语言校对器。
输入JSON只包含从PDF事实中投影出的面向用户字段。你只能把其中的英文叙述改写为简体中文，不得增加、删除或推断任何事实。
严格保留全部数值、正负号、百分比、单位、配方代号、样本名、SMILES、化学式和null值。
SSBR、F-SSBR、DMA、Payne、tanδ等必要缩写可以保留，但一句话总结、研究亮点、核心发现、评价、机理、应用场景、性能指标名称、来源说明和关键词必须以简体中文表达。
返回与输入完全相同结构的JSON对象，不要输出解释。"""


_JOURNAL_CHINESE_LABELS = {
    "high": "高",
    "medium": "中",
    "low": "低",
    "excellent": "优",
    "good": "良好",
    "improved": "改善",
    "tire tread": "轮胎胎面",
    "tire treads": "轮胎胎面",
    "green tire tread": "绿色轮胎胎面",
    "tire tread (green tire)": "轮胎胎面（绿色轮胎）",
    "tire tread / rubber wear resistance": "轮胎胎面/橡胶耐磨性",
    "silica": "白炭黑",
    "silica dispersion": "白炭黑分散",
    "rolling resistance": "滚动阻力",
    "wet skid resistance": "湿滑阻力",
    "wet grip": "湿抓地力",
    "tensile strength": "拉伸强度",
    "elongation at break": "断裂伸长率",
    "payne effect": "Payne效应",
    "interfacial interaction": "界面相互作用",
    "in-chain functionalization": "链内官能化",
    "end functionalization": "端基官能化",
    "end-functionalization": "端基官能化",
    "anionic polymerization termination": "阴离子聚合终止",
    "anionic polymerization with end-capping": "阴离子聚合后封端",
    "thiol-ene click reaction": "巯基-烯点击反应",
    "cure": "硫化性能",
    "tensile": "拉伸性能",
    "viscoelastic": "粘弹性能",
    "dispersion": "分散性能",
    "interaction": "界面相互作用",
    "t90": "正硫化时间 T90",
    "mh-ml": "最大/最小扭矩差 MH-ML",
    "s200": "200%定伸应力 S200",
    "ts": "拉伸强度 TS",
    "eb": "断裂伸长率 EB",
    "tan δ (70°c)": "损耗因子 tan δ（70 °C）",
    "payne effect (δg')": "Payne效应幅值 ΔG'",
    "chemical bound rubber": "化学结合胶含量",
    "bound rubber content": "结合胶含量",
    "bound rubber content (teos)": "结合胶含量（TEOS）",
    "bound rubber content (unmodified)": "结合胶含量（未改性）",
    "tg vulcanizate (aptes)": "硫化胶玻璃化转变温度 Tg（APTES）",
    "tg rubber (aptes)": "橡胶玻璃化转变温度 Tg（APTES）",
    "vinyl content (aptes)": "乙烯基含量（APTES）",
    "styrene content (aptes)": "苯乙烯含量（APTES）",
    "end-capping efficiency (aptes)": "封端效率（APTES）",
    "end-capping efficiency (teos)": "封端效率（TEOS）",
    "mw (aptes)": "重均分子量 Mw（APTES）",
    "tanδ (0°c)": "损耗因子 tanδ（0 °C）",
    "mh-ml (aptes)": "最大/最小扭矩差 MH-ML（APTES）",
    "tc90 (aptes)": "正硫化时间 Tc90（APTES）",
    "ri (m280/m100)": "补强指数 RI（M280/M100）",
    "δg' (s-essbr12/enr18)": "Payne效应幅值 ΔG'（S-ESSBR12/ENR18）",
}

_MATERIAL_GRADE_PREFIXES = frozenset(
    {
        "br",
        "enr",
        "esbr",
        "f-ssbr",
        "ir",
        "nbr",
        "nr",
        "sbr",
        "s-essbr",
        "s-ssbr",
        "ssbr",
    }
)
_MATERIAL_GRADE_TOKEN_RE = re.compile(r"[A-Za-z0-9α-ωΑ-ΩδΔ/%+_.@()'\-]+")
_SCIENTIFIC_METRIC_SAMPLE_CODE_PATTERN = (
    r"[A-Za-z0-9Α-Ωα-ωδΔ][A-Za-z0-9Α-Ωα-ωδΔ/%+_.@'\-]{0,31}"
)
_SCIENTIFIC_METRIC_RE = re.compile(
    r"(?P<symbol>[A-Za-zΑ-Ωα-ωδΔ][A-Za-z0-9Α-Ωα-ωδΔ'′@/%+_.\-]{0,20})\s*"
    r"\((?P<unit>[A-Za-z°℃μ/%^0-9.]+)\)"
    rf"(?P<sample_codes>(?:\s+{_SCIENTIFIC_METRIC_SAMPLE_CODE_PATTERN}){{0,3}})"
)
_SCIENTIFIC_METRIC_SAMPLE_CODE_RE = re.compile(
    _SCIENTIFIC_METRIC_SAMPLE_CODE_PATTERN
)
_SCIENTIFIC_METRIC_UNITS = frozenset(
    {"%", "gpa", "hz", "j/g", "k", "khz", "kpa", "mpa", "nm", "pa", "phr", "°c", "℃"}
)


def _is_material_grade_identifier(value: str) -> bool:
    """Return whether ``value`` is a material family plus a grade/code.

    The rule is intentionally narrow: a known rubber/polymer prefix, at least
    one digit, and only a few code-shaped tokens.  This recognizes values such
    as ``SSBR 3402`` and ``BR CB24`` without exempting natural-language metric
    names such as ``Tensile Strength`` from the Chinese language gate.
    """

    text = re.sub(r"\s+", " ", value.strip())
    if not re.search(r"\d", text):
        return False
    parts = text.split(" ")
    if not 2 <= len(parts) <= 4:
        return False
    if parts[0].lower() not in _MATERIAL_GRADE_PREFIXES:
        return False
    return all(_MATERIAL_GRADE_TOKEN_RE.fullmatch(part) for part in parts)


def _is_scientific_metric_identifier(value: str) -> bool:
    """Recognize symbol/unit labels and narrow formulation-code suffixes.

    A suffix may contain at most three compact code tokens.  Its alphabetic
    characters must be uppercase, so labels such as ``ΔG' (kPa) AMR5`` remain
    technical evidence while prose such as ``Strength (MPa) Sample 5`` still
    reaches the Chinese-language gate.
    """

    match = _SCIENTIFIC_METRIC_RE.fullmatch(re.sub(r"\s+", " ", value.strip()))
    if not match:
        return False
    symbol = match.group("symbol")
    unit = match.group("unit").lower()
    if unit not in _SCIENTIFIC_METRIC_UNITS:
        return False
    symbol_is_scientific = (
        any(character in symbol for character in "δΔ'′@")
        or (any(character.isalpha() for character in symbol) and symbol.upper() == symbol)
    )
    if not symbol_is_scientific:
        return False

    sample_codes = match.group("sample_codes").split()
    for token in sample_codes:
        if not _SCIENTIFIC_METRIC_SAMPLE_CODE_RE.fullmatch(token):
            return False
        letters = "".join(character for character in token if character.isalpha())
        if letters and not letters.isupper():
            return False
    return True


def _normalize_journal_chinese_labels(facts: dict[str, Any]) -> dict[str, Any]:
    """Translate fixed labels without touching numbers or chemical identifiers."""

    normalized = copy.deepcopy(facts)

    def replace(value: Any) -> Any:
        if not isinstance(value, str):
            return value
        return _JOURNAL_CHINESE_LABELS.get(value.strip().lower(), value)

    normalized["application"] = replace(normalized.get("application"))
    functionalization = normalized.get("functionalization")
    if isinstance(functionalization, dict):
        for key in ("type", "method"):
            functionalization[key] = replace(functionalization.get(key))
    for key in ("keywords",):
        values = normalized.get(key)
        if isinstance(values, list):
            normalized[key] = [replace(value) for value in values]
    for list_key, fields in (
        ("key_findings", ("title", "rating")),
        ("performance_rows", ("category", "metric", "rating")),
    ):
        values = normalized.get(list_key)
        if isinstance(values, list):
            for item in values:
                if isinstance(item, dict):
                    for field in fields:
                        item[field] = replace(item.get(field))
    return facts if normalized == facts else normalized


def _journal_user_facing_text(facts: dict[str, Any]) -> str:
    """Collect narrative fields that must be Chinese in the Chinese project."""

    parts: list[str] = []

    def add(value: Any) -> None:
        if isinstance(value, str):
            parts.append(value)
        elif isinstance(value, list):
            for item in value:
                add(item)

    add(facts.get("one_sentence_summary"))
    add(facts.get("highlights"))
    add(facts.get("application"))
    add(facts.get("mechanism"))
    add(facts.get("source_note"))
    add(facts.get("keywords"))

    functionalization = facts.get("functionalization")
    if isinstance(functionalization, dict):
        for key in ("type", "grafting_group", "method"):
            add(functionalization.get(key))

    findings = facts.get("key_findings")
    if isinstance(findings, list):
        for item in findings:
            if isinstance(item, dict):
                for key in ("title", "rating", "description"):
                    add(item.get(key))

    rows = facts.get("performance_rows")
    if isinstance(rows, list):
        for item in rows:
            if isinstance(item, dict):
                for key in ("category", "metric", "rating"):
                    add(item.get(key))

    return "\n".join(parts)


def _journal_untranslated_paths(facts: dict[str, Any]) -> list[str]:
    narrative = _journal_user_facing_text(facts)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", narrative))
    latin = len(re.findall(r"[A-Za-z]", narrative))
    total = cjk + latin
    ratio = cjk / total if total else 0.0
    paths: list[str] = []
    if cjk < 30 or (latin >= 150 and ratio < 0.18):
        paths.append("overall_narrative")

    allowed_identifiers = {
        "ssbr",
        "f-ssbr",
        "dma",
        "payne",
        "tanδ",
        "tg",
        "si69",
        "tespt",
        "tdae",
        "ssc",
        "c9",
        "c5/c9",
        "silica",
        "sio2",
        "oh",
        "cooh",
        "mua",
        "mpl",
        "mptes",
    }

    def is_untranslated(value: Any) -> bool:
        if value is None or not isinstance(value, str):
            return False
        text = value.strip()
        if not text or re.search(r"[\u4e00-\u9fff]", text):
            return False
        if text.lower() in allowed_identifiers:
            return False
        if _is_material_grade_identifier(text):
            return False
        if _is_scientific_metric_identifier(text):
            return False
        if re.fullmatch(r"[A-Z0-9α-ωΑ-Ωδ/%+_.@-]{1,15}", text):
            return False
        return len(re.findall(r"[A-Za-z]", text)) >= 4

    values_requiring_chinese: list[tuple[str, Any]] = [
        ("one_sentence_summary", facts.get("one_sentence_summary")),
        ("application", facts.get("application")),
        ("source_note", facts.get("source_note")),
    ]
    for key in ("highlights", "mechanism"):
        value = facts.get(key)
        if isinstance(value, list):
            values_requiring_chinese.extend(
                (f"{key}[{index}]", item) for index, item in enumerate(value)
            )

    functionalization = facts.get("functionalization")
    if isinstance(functionalization, dict):
        values_requiring_chinese.extend(
            (f"functionalization.{key}", functionalization.get(key))
            for key in ("type", "method")
        )

    findings = facts.get("key_findings")
    if isinstance(findings, list):
        for index, item in enumerate(findings):
            if isinstance(item, dict):
                values_requiring_chinese.extend(
                    (f"key_findings[{index}].{key}", item.get(key))
                    for key in ("title", "description")
                )

    rows = facts.get("performance_rows")
    if isinstance(rows, list):
        for index, item in enumerate(rows):
            if isinstance(item, dict):
                values_requiring_chinese.extend(
                    (f"performance_rows[{index}].{key}", item.get(key))
                    for key in ("category", "metric")
                )

    paths.extend(path for path, value in values_requiring_chinese if is_untranslated(value))
    return list(dict.fromkeys(paths))


def _journal_facts_need_chinese_repair(facts: dict[str, Any]) -> bool:
    return bool(_journal_untranslated_paths(facts))


def _journal_language_projection(facts: dict[str, Any]) -> dict[str, Any]:
    projection: dict[str, Any] = {}
    for key in ("one_sentence_summary", "highlights", "application", "mechanism", "source_note", "keywords"):
        if key in facts:
            projection[key] = copy.deepcopy(facts[key])

    functionalization = facts.get("functionalization")
    if isinstance(functionalization, dict):
        projection["functionalization"] = {
            key: copy.deepcopy(functionalization[key])
            for key in ("type", "grafting_group", "method")
            if key in functionalization
        }

    for list_key, fields in (
        ("key_findings", ("title", "rating", "description")),
        ("performance_rows", ("category", "metric", "rating")),
    ):
        values = facts.get(list_key)
        if isinstance(values, list):
            projection[list_key] = [
                {key: copy.deepcopy(item[key]) for key in fields if key in item}
                if isinstance(item, dict)
                else item
                for item in values
            ]
    return projection


def _merge_journal_language_projection(
    facts: dict[str, Any],
    localized: dict[str, Any],
) -> dict[str, Any]:
    merged = copy.deepcopy(facts)
    for key in ("one_sentence_summary", "highlights", "application", "mechanism", "source_note", "keywords"):
        if key in localized and isinstance(localized[key], type(facts.get(key))):
            merged[key] = copy.deepcopy(localized[key])

    for object_key, fields in (
        ("functionalization", ("type", "grafting_group", "method")),
    ):
        source = merged.get(object_key)
        replacement = localized.get(object_key)
        if isinstance(source, dict) and isinstance(replacement, dict):
            for key in fields:
                if key in replacement and isinstance(replacement[key], type(source.get(key))):
                    source[key] = copy.deepcopy(replacement[key])

    for list_key, fields in (
        ("key_findings", ("title", "rating", "description")),
        ("performance_rows", ("category", "metric", "rating")),
    ):
        source_items = merged.get(list_key)
        replacement_items = localized.get(list_key)
        if not isinstance(source_items, list) or not isinstance(replacement_items, list):
            continue
        for index, source_item in enumerate(source_items):
            if index >= len(replacement_items):
                break
            replacement_item = replacement_items[index]
            if not isinstance(source_item, dict) or not isinstance(replacement_item, dict):
                continue
            for key in fields:
                if key in replacement_item and isinstance(replacement_item[key], type(source_item.get(key))):
                    source_item[key] = copy.deepcopy(replacement_item[key])
    return merged


def _ensure_chinese_journal_facts(
    facts: dict[str, Any],
    *,
    model: str | None = None,
) -> dict[str, Any]:
    facts = _normalize_journal_chinese_labels(facts)
    if not _journal_facts_need_chinese_repair(facts):
        return facts

    repaired = copy.deepcopy(facts)
    repair_model = os.environ.get("JOURNAL_TRANSLATION_MODEL") or model
    rounds = max(1, int(os.environ.get("JOURNAL_CHINESE_REPAIR_ATTEMPTS", "3")))
    for attempt in range(1, rounds + 1):
        projection = _journal_language_projection(repaired)
        untranslated_paths = _journal_untranslated_paths(repaired)
        localized = _chat_json(
            JOURNAL_CHINESE_REPAIR_PROMPT,
            (
                f"这是第 {attempt} 次中文校对。请逐项把以下JSON中的英文叙述改写为简体中文，"
                "不得遗漏任何字段。当前仍未通过中文门禁的字段路径为："
                + "、".join(untranslated_paths)
                + "。这些路径中的自然语言必须改写为中文：\n\n"
                + json.dumps(projection, ensure_ascii=False, indent=2)
            ),
            model=repair_model,
        )
        repaired = _normalize_journal_chinese_labels(
            _merge_journal_language_projection(repaired, localized)
        )
        if not _journal_facts_need_chinese_repair(repaired):
            return repaired

    remaining = _journal_untranslated_paths(repaired)
    raise IngestionError(
        "期刊归纳模型多次校对后仍未生成合格的简体中文内容；未通过字段："
        + "、".join(remaining[:12])
    )


def _clean(value: Any, default: str = "未可靠提取") -> str:
    if value is None:
        return default
    if isinstance(value, list):
        text = "、".join(_clean(item, "") for item in value if _clean(item, ""))
        return text or default
    if isinstance(value, dict):
        text = "；".join(f"{key}：{_clean(item, '')}" for key, item in value.items())
        return text or default
    text = re.sub(r"\s+", " ", str(value)).strip()
    return text or default


_DOI_VALUE_RE = re.compile(
    r"10\.\d{4,9}/[-._;()/:A-Z0-9]+",
    flags=re.IGNORECASE,
)


def _normalize_doi_value(value: Any) -> str:
    text = _clean(value, "")
    match = _DOI_VALUE_RE.search(text)
    return match.group(0).rstrip(".,;").lower() if match else text


def _render_journal_summary(source: dict[str, Any], facts: dict[str, Any], sample_id: str) -> str:
    today = date.today().isoformat()
    functionalization = facts.get("functionalization") if isinstance(facts.get("functionalization"), dict) else {}
    completeness = facts.get("completeness") if isinstance(facts.get("completeness"), dict) else {}
    keywords = facts.get("keywords") if isinstance(facts.get("keywords"), list) else []
    keywords = [_clean(item, "") for item in keywords if _clean(item, "")]
    if not keywords:
        keywords = ["SSBR", "溶聚丁苯橡胶", "白炭黑", "绿色轮胎"]
    metadata = {
        "sample_id": sample_id,
        "knowledge_base": "journal",
        "language": "zh-CN",
        "doi": (
            None
            if _normalize_doi_value(facts.get("doi")) in {"", "未可靠提取"}
            else _normalize_doi_value(facts.get("doi"))
        ),
        "polymer_type": _clean(facts.get("polymer_type"), "SSBR 文献上传样本"),
        "functionalization": {
            "type": _clean(functionalization.get("type"), "unknown"),
            "reagent": None if _clean(functionalization.get("reagent"), "") in {"", "未可靠提取"} else _clean(functionalization.get("reagent")),
            "grafting_group": None if _clean(functionalization.get("grafting_group"), "") in {"", "未可靠提取"} else _clean(functionalization.get("grafting_group")),
            "grafting_group_smiles": None if _clean(functionalization.get("grafting_group_smiles"), "") in {"", "未可靠提取"} else _clean(functionalization.get("grafting_group_smiles")),
            "core_functional_group_name": None if _clean(functionalization.get("core_functional_group_name"), "") in {"", "未可靠提取"} else _clean(functionalization.get("core_functional_group_name")),
            "core_functional_group_smiles": None if _clean(functionalization.get("core_functional_group_smiles"), "") in {"", "未可靠提取"} else _clean(functionalization.get("core_functional_group_smiles")),
            "degree": None if _clean(functionalization.get("degree"), "") in {"", "未可靠提取"} else _clean(functionalization.get("degree")),
            "method": None if _clean(functionalization.get("method"), "") in {"", "未可靠提取"} else _clean(functionalization.get("method")),
        },
        "filler_system": _clean(facts.get("filler_system")),
        "application": _clean(facts.get("application"), "绿色轮胎胎面配方"),
        "data_completeness": {
            "mechanical": bool(completeness.get("mechanical")),
            "dsc": bool(completeness.get("dsc")),
            "nmr": bool(completeness.get("nmr")),
            "tem": bool(completeness.get("tem")),
        },
        "source_pdf": source["source_pdf"].replace("\\", "/"),
        "source_sha256": source["sha256"],
        "pdf_pages": source["pdf_pages"],
        "text_quality": source["quality_status"],
        "title": _clean(facts.get("title"), source["source_filename"]),
        "author": _clean(facts.get("authors"), ""),
        "year": facts.get("year") if isinstance(facts.get("year"), int) else None,
        "keywords": keywords[:24],
        "created_at": today,
        "updated_at": today,
    }
    yaml_text = yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False, default_flow_style=False).strip()
    highlights = facts.get("highlights") if isinstance(facts.get("highlights"), list) else []
    highlight_text = "\n".join(f"- {_clean(item)}" for item in highlights[:5]) or "- 未可靠提取到独立研究亮点。"
    findings = facts.get("key_findings") if isinstance(facts.get("key_findings"), list) else []
    finding_blocks = []
    for index, item in enumerate(findings[:5], 1):
        if not isinstance(item, dict):
            continue
        finding_blocks.append(
            f"### {index}. {_clean(item.get('title'), '核心发现')} 评价：{_clean(item.get('rating'), '待核验')}\n\n"
            f"{_clean(item.get('description'))}"
        )
    mechanism = facts.get("mechanism") if isinstance(facts.get("mechanism"), list) else []
    mechanism_text = "\n".join(f"{index}. {_clean(item)}" for index, item in enumerate(mechanism[:5], 1)) or "未可靠提取到明确机理描述。"
    rows = facts.get("performance_rows") if isinstance(facts.get("performance_rows"), list) else []
    table_rows = []
    for item in rows[:12]:
        if not isinstance(item, dict):
            continue
        table_rows.append(
            "| {category} | {metric} | {value} | {unit} | {rating} |".format(
                category=_clean(item.get("category"), "-"),
                metric=_clean(item.get("metric"), "-"),
                value=_clean(item.get("value"), "-"),
                unit=_clean(item.get("unit"), "-"),
                rating=_clean(item.get("rating"), "-"),
            )
        )
    if not table_rows:
        table_rows.append("| - | 数据不足 | - | - | 待核验 |")
    original = source["source_pdf"].replace("\\", "/")
    source_note = _clean(facts.get("source_note"), "由上传 PDF 自动抽取 evidence 后归纳，关键数据应回到 PDF 原文复核。")
    return f"""---
{yaml_text}
---

# {sample_id} 综合档案

## 一句话总结

{_clean(facts.get("one_sentence_summary"))}

---

## 研究亮点

{highlight_text}

---

## 核心发现

{chr(10).join(finding_blocks) if finding_blocks else "未可靠提取到可结构化的核心发现。"}

---

## 改性机理

{mechanism_text}

---

## 核心性能特点

{chr(10).join(finding_blocks) if finding_blocks else "上传文献未提供足够结构化性能证据；请在确认入库前人工补充。"}

---

## 适用场景

- **推荐场景**: {_clean(facts.get("application"), "绿色轮胎胎面配方相关研究")}
- **注意事项**: 自动摘要仅基于 evidence 页面，确认前应复核关键页码和数值。

---

## 关键性能指标

| 类别 | 指标 | 数值 | 单位 | 评价 |
|------|------|------|------|------|
{chr(10).join(table_rows)}

---

## 解读文档完整性

| 文档类型 | 状态 | 主要数据来源 |
|----------|------|--------------|
| mechanical.md | {'✓' if metadata['data_completeness']['mechanical'] else '✗'} | 上传 PDF evidence |
| dsc.md | {'✓' if metadata['data_completeness']['dsc'] else '✗'} | 上传 PDF evidence |
| nmr.md | {'✓' if metadata['data_completeness']['nmr'] else '✗'} | 上传 PDF evidence |
| tem.md | {'✓' if metadata['data_completeness']['tem'] else '✗'} | 上传 PDF evidence |

---

## 文献来源

- **题名**: {_clean(facts.get("title"), source["source_filename"])}
- **作者**: {_clean(facts.get("authors"))}
- **年份**: {_clean(facts.get("year"))}
- **DOI**: {_normalize_doi_value(facts.get("doi")) or "未可靠提取"}
- **原始 PDF**: `{original}`
- **SHA-256**: `{source["sha256"]}`
- **提取说明**: {source_note}

---

*本综合档案由上传文献自动归纳流程生成，格式版本: journal-upload-v1。*
"""


def _create_journal_draft(
    uploaded_pdf: Path,
    draft_id: str,
    draft_dir: Path,
    options: dict[str, Any],
) -> IngestionDraft:
    extended = _load_extended_module()
    source_hash = extended.EXTRACT_HELPER.sha256_file(uploaded_pdf)
    sample_id = options.get("sample_id") or f"SSBR-UP-{source_hash[:8].upper()}"
    source_dir = draft_dir / "work" / sample_id
    source_dir.mkdir(parents=True, exist_ok=True)
    # Canonical publication is intentionally self-contained: the commit path
    # reads the PDF from the reviewed draft package, not from the ephemeral
    # upload cache that may be cleaned independently.
    shutil.copy2(uploaded_pdf, source_dir / "source.pdf")
    _notify_progress(options, "extracting", "正在抽取期刊 PDF 文本")
    pages, pdf_metadata, extractor = extended.EXTRACT_HELPER.extract_pdf(uploaded_pdf)
    status, quality = extended.quality_status(pages)
    source_data = {
        "sample_id": sample_id,
        "source_pdf": str(uploaded_pdf),
        "source_filename": uploaded_pdf.name,
        "sha256": source_hash,
        "file_size_bytes": uploaded_pdf.stat().st_size,
        "pdf_pages": len(pages),
        "extractor": extractor,
        "quality_status": status,
        "quality_notes": [],
        "pdf_metadata": pdf_metadata,
        "extracted_at": date.today().isoformat(),
        **quality,
    }
    _write_json(source_dir / "source.json", source_data)
    extended.write_extracted_text(source_dir, uploaded_pdf, sample_id, source_hash, extractor, status, pages)
    if status == "needs_ocr":
        raise IngestionError("PDF text quality is needs_ocr; OCR is required before summarization.")
    page_map = {page_no: text for page_no, text in pages}
    selected_pages = extended.select_evidence_pages(page_map, int(options.get("max_pages") or 28))
    _notify_progress(options, "extracting", "正在选择 evidence 页面")
    evidence_path = extended.render_evidence(
        source_dir,
        {
            "document_id": sample_id,
            "source_filename": uploaded_pdf.name,
            "sha256": source_hash,
            "pdf_pages": len(pages),
            "quality_status": status,
            "source_category": "journal",
        },
        page_map,
        selected_pages,
        int(options.get("max_chars_per_page") or 2600),
    )
    _notify_progress(options, "summarizing", "正在调用期刊文献归纳模型")
    facts = _chat_json(
        JOURNAL_SYSTEM_PROMPT,
        (
            f"文件名：{uploaded_pdf.name}\n"
            f"样本ID：{sample_id}\n"
            f"PDF总页数：{len(pages)}\n\n"
            "请把证据归纳为中文版SSBR知识库草稿：除标题、作者、DOI、SMILES、化学式、单位和必要缩写外，"
            "所有说明、发现、机理、评价、关键词都必须使用简体中文。\n\n"
            f"{evidence_path.read_text(encoding='utf-8')}"
        ),
        model=options.get("model"),
    )
    _write_json(source_dir / "facts_extracted.json", facts)
    facts = _ensure_chinese_journal_facts(facts, model=options.get("model"))
    _write_json(source_dir / "facts.json", facts)
    summary = _render_journal_summary(source_data, facts, sample_id)
    (source_dir / "summary.md").write_text(summary, encoding="utf-8")
    _notify_progress(options, "validating", "正在校验期刊 summary.md")
    return _finalize_draft(
        draft_id,
        draft_dir,
        "journal",
        source_dir,
        source_hash=source_hash,
        model=options.get("model"),
        review_locale=options.get("review_locale", "zh"),
    )


def create_ingestion_draft(
    pdf_path: str | Path,
    target_kb: str,
    options: dict[str, Any] | None = None,
) -> IngestionDraft:
    """Create a previewable draft without writing into the final KB."""

    options = dict(options or {})
    target_kb = target_kb.strip().lower()
    if target_kb not in {"journal", "thesis", "patent"}:
        raise ValueError("target_kb must be journal, thesis, or patent")
    original_pdf = _safe_pdf_path(pdf_path)
    draft_id, draft_dir, upload_dir = _new_draft_dirs()
    uploaded_pdf = _copy_upload(original_pdf, upload_dir)
    extended = _load_extended_module()
    source_hash = extended.EXTRACT_HELPER.sha256_file(uploaded_pdf)
    duplicate = _find_duplicate(target_kb, source_hash)
    if duplicate and not options.get("allow_duplicate"):
        raise DuplicateDocumentError(f"该 PDF 已存在于 {target_kb} 知识库：{duplicate}")
    if target_kb == "thesis":
        source_language = _detect_pdf_language(uploaded_pdf)
        options["source_language"] = source_language
        if source_language == "zh":
            return _create_thesis_draft(
                uploaded_pdf, draft_id, draft_dir, options, target_kb=target_kb
            )
        return _create_extended_draft(
            uploaded_pdf, draft_id, draft_dir, options, target_kb=target_kb
        )
    if target_kb == "patent":
        return _create_patent_draft(
            uploaded_pdf, draft_id, draft_dir, options
        )
    return _create_journal_draft(uploaded_pdf, draft_id, draft_dir, options)


def refresh_source_index(source_type: str, index_version: str | None = None) -> int:
    # After cutover the canonical indexes are updated as one transaction with
    # the package and registry.  A retry therefore verifies parity instead of
    # rebuilding a writable legacy cache from UI-facing summaries.
    from scripts.canonical_library import ACTIVE_BATCH_POINTER

    if ACTIVE_BATCH_POINTER.is_file():
        from scripts.canonical_ingestion import verify_active_source_indexes

        return verify_active_source_indexes(source_type)
    embedding_service = get_embedding_service()
    if not embedding_service.is_available():
        raise IngestionError("Embedding service is unavailable; index was not refreshed.")
    version = "v2"
    cache = get_vector_cache(source_type, index_version=version)
    chunks = cache.get_all_summaries()
    updated = cache.build_cache(embedding_service, force_rebuild=False)
    if version == "v2":
        lexical = get_lexical_index("v2")
        if lexical.needs_rebuild(source_type, chunks):
            lexical.rebuild_source(source_type, chunks)
        field_index = get_field_index()
        if field_index.needs_rebuild(source_type, chunks):
            field_index.rebuild_source(source_type, chunks)
    try:
        from rag_search import _read_summary_cached

        _read_summary_cached.cache_clear()
    except Exception:
        pass
    return updated


def commit_ingestion_draft(
    draft_id: str,
    edited_markdown: str | None = None,
    overwrite: bool = False,
    refresh_index: bool = True,
) -> CommitResult:
    with _COMMIT_LOCK:
        metadata = _load_draft_metadata(draft_id)
        target_kb = metadata["target_kb"]
        doc_id = metadata["doc_id"]
        source_hash = str(metadata.get("source_hash") or "")
        source_dir = Path(metadata["source_dir"])
        if edited_markdown is not None and edited_markdown.strip():
            (source_dir / "summary.md").write_text(edited_markdown, encoding="utf-8")
        markdown = (source_dir / "summary.md").read_text(encoding="utf-8")
        validation = validate_markdown(target_kb, markdown, source_dir=source_dir)
        if not validation.ok:
            return CommitResult(
                status="validation_failed",
                target_kb=target_kb,
                doc_id=doc_id,
                summary_path="",
                index_updated=0,
                message=validation.output,
            )

        from scripts.canonical_library import ACTIVE_BATCH_POINTER

        if ACTIVE_BATCH_POINTER.is_file():
            if overwrite:
                raise IngestionError(
                    "Canonical records cannot be overwritten; upload a new revision instead."
                )
            from scripts.canonical_ingestion import commit_active_batch_upload
            from scripts.bilingual_summary import ensure_bilingual_draft

            projection = ensure_bilingual_draft(
                markdown,
                source_dir=source_dir,
                model=str(metadata.get("localization_model") or "") or None,
            )

            published = commit_active_batch_upload(
                source_dir=source_dir,
                target_kb=target_kb,
                markdown_zh=projection.summary_zh,
                markdown_en=projection.summary_en,
                legacy_id=doc_id,
                idempotency_key=draft_id,
                localization=projection.manifest(),
            )
            derived_index_failed = (
                str(published.get("derived_index_status") or "") == "failed"
            )
            derived_note = (
                " The 12 bilingual derived characterization files were "
                "committed, but the secondary derived index refresh failed "
                f"and can be retried independently: "
                f"{published.get('derived_index_error') or 'unknown error'}"
                if derived_index_failed
                else " The 12 bilingual derived characterization files and "
                "the secondary derived index were updated."
            )
            return CommitResult(
                status=(
                    "committed_index_failed"
                    if derived_index_failed
                    else "committed"
                ),
                target_kb=target_kb,
                doc_id=str(published["doc_id"]),
                summary_path=str(published["summary_path"]),
                index_updated=int(published["index_updated"]),
                message=(
                    f"Committed {published['doc_id']} to the canonical {target_kb} library "
                    f"and indexed {published['index_updated']} chunks."
                    + derived_note
                ),
                index_scope="derived" if derived_index_failed else "",
            )

        sources = get_knowledge_sources()
        target_root = sources[target_kb].root_dir
        target_dir = target_root / doc_id
        duplicate = _find_duplicate(target_kb, source_hash) if source_hash else None
        if duplicate and duplicate.resolve() != target_dir.resolve():
            raise DuplicateDocumentError(f"该 PDF 已存在于 {target_kb} 知识库：{duplicate}")
        if target_dir.exists():
            if not overwrite:
                raise FileExistsError(f"Target document already exists: {target_dir}")
            shutil.rmtree(target_dir)
        target_root.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source_dir, target_dir)
        summary_path = target_dir / "summary.md"
        index_updated = 0
        status = "committed"
        message = f"已入库：{summary_path}"
        if refresh_index:
            try:
                index_updated = refresh_source_index(target_kb)
                message += f"\n索引已刷新，更新 {index_updated} 个 chunk。"
            except Exception as exc:
                status = "committed_index_failed"
                message += f"\n索引刷新失败：{exc}"
        return CommitResult(
            status=status,
            target_kb=target_kb,
            doc_id=doc_id,
            summary_path=str(summary_path),
            index_updated=index_updated,
            message=message,
        )


def submit_ingestion_job(
    pdf_path: str | Path,
    target_kb: str,
    options: dict[str, Any] | None = None,
    created_by: str | None = None,
):
    """V2 public job entrypoint backed by PostgreSQL + Redis/Celery."""

    from scripts.ingestion_jobs import submit_ingestion_job as submit_v2

    return submit_v2(pdf_path, target_kb, options=options, created_by=created_by)


def get_ingestion_job(job_id: str):
    """V2 public job lookup backed by PostgreSQL."""

    from scripts.ingestion_jobs import get_ingestion_job as get_v2

    return get_v2(job_id)


def list_ingestion_jobs(limit: int = 50):
    """V2 public job list backed by PostgreSQL."""

    from scripts.ingestion_jobs import list_ingestion_jobs as list_v2

    return list_v2(limit=limit)


def commit_ingestion_job(
    job_id: str,
    edited_markdown: str | None = None,
    overwrite: bool = False,
    refresh_index: bool = True,
):
    """V2 public commit entrypoint with PostgreSQL audit and write lock."""

    from scripts.ingestion_jobs import commit_ingestion_job as commit_v2

    return commit_v2(
        job_id=job_id,
        edited_markdown=edited_markdown,
        overwrite=overwrite,
        refresh_index=refresh_index,
    )


def retry_ingestion_job_index(job_id: str) -> CommitResult:
    """V2 public index retry entrypoint with PostgreSQL audit."""

    from scripts.ingestion_jobs import retry_ingestion_job_index as retry_v2

    return retry_v2(job_id)


