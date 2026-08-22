"""Rollback-safe incremental writes for the active canonical literature batch.

The migration batch is the shared source of truth for both UI locales.  A new
upload is prepared off to the side, indexed into candidate SQLite/Chroma
stores, cold-verified, and only then published with a registry transaction and
an atomic active-pointer update.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sqlite3
import tempfile
import threading
import time
import uuid
from collections import Counter
from contextlib import contextmanager
from dataclasses import asdict, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import chromadb
import yaml
from chromadb.config import Settings
from sqlalchemy import select
from sqlalchemy.orm import Session

from scripts.build_canonical_indexes import (
    COLLECTIONS,
    FORMAL_LIBRARIES,
    CanonicalChunk,
    _chroma_metadata,
    _evidence_rows,
    _field_chunks,
    _verify_cold_vector_store,
    chroma_semantic_sha256,
    load_canonical_chunks,
    refresh_batch_manifest,
    vector_file_hash_policy,
)
from scripts.canonical_library import (
    ACTIVE_BATCH_POINTER,
    INDEX_GENERATIONS_DIRNAME,
    clear_identifier_cache,
    load_active_batch_pointer,
    resolve_active_batch_root,
    resolve_active_index_paths,
    write_active_batch_pointer,
)
from scripts.ingestion_db import create_db_engine
from scripts.library_contract import (
    canonical_internal_id,
    document_type_for_library,
    format_visible_id,
    library_for_visible_id,
    visible_id_sequence,
)
from scripts.library_migration import _extract_pdf_package
from scripts.library_registry import DEFAULT_REGISTRY_URL, register_document_revision
from scripts.utils.embedding import get_embedding_service
from scripts.utils.field_index import FieldIndex


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CACHE_ROOT = PROJECT_ROOT / ".cache" / "canonical_ingestion"
RUNTIME_BACKUP_ROOT = Path.home() / ".ssbr" / "canonical-index-backups"
_LOCK = threading.RLock()
_FRONT_MATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n?", re.DOTALL)


class CanonicalIngestionError(RuntimeError):
    """Raised when an active-batch upload cannot be published atomically."""


class CanonicalCommitBusyError(CanonicalIngestionError):
    """Raised when another process owns the canonical writer lease."""


@contextmanager
def _interprocess_write_lock(timeout: float | None = None):
    """Serialize filesystem publishers across UI locales and maintenance tools."""

    CACHE_ROOT.mkdir(parents=True, exist_ok=True)
    lock_path = CACHE_ROOT / "canonical_commit.lock"
    wait_seconds = (
        max(0.0, float(timeout))
        if timeout is not None
        else max(0.0, float(os.environ.get("SSBR_CANONICAL_COMMIT_LOCK_TIMEOUT", "300")))
    )
    deadline = time.monotonic() + wait_seconds
    handle = lock_path.open("a+b")
    acquired = False
    try:
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"0")
            handle.flush()
        while True:
            handle.seek(0)
            try:
                if os.name == "nt":
                    import msvcrt

                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                else:  # pragma: no cover - production deployment is Windows
                    import fcntl

                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True
                break
            except (OSError, BlockingIOError):
                if time.monotonic() >= deadline:
                    raise CanonicalCommitBusyError(
                        "Another canonical document is being committed; retry after it finishes."
                    )
                time.sleep(0.1)
        yield lock_path
    finally:
        if acquired:
            handle.seek(0)
            try:
                if os.name == "nt":
                    import msvcrt

                    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:  # pragma: no cover
                    import fcntl

                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass
        handle.close()


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _atomic_bytes(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        last_error: OSError | None = None
        for attempt in range(6):
            try:
                os.replace(temporary_name, path)
                last_error = None
                break
            except OSError as exc:
                last_error = exc
                if attempt >= 5:
                    break
                time.sleep(0.05 * (2**attempt))
        if last_error is not None:
            raise last_error
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def _read_front_matter(markdown: str) -> dict[str, Any]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", markdown, flags=re.DOTALL)
    if not match:
        return {}
    value = yaml.safe_load(match.group(1)) or {}
    return value if isinstance(value, dict) else {}


def _text_language(value: str) -> str:
    cjk = len(re.findall(r"[\u3400-\u9fff]", value))
    latin = len(re.findall(r"[A-Za-z]", value))
    return "zh" if cjk > latin * 0.2 else "en"


def _metadata_value(metadata: dict[str, Any], *keys: str) -> str:
    for key in keys:
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    return ""


def _metadata_list_text(metadata: dict[str, Any], *keys: str) -> str:
    for key in keys:
        value = metadata.get(key)
        if isinstance(value, list):
            items = [str(item).strip() for item in value if str(item).strip()]
            if items:
                return "、".join(items)
        text = str(value or "").strip()
        if text:
            return text
    return ""


def _year(metadata: dict[str, Any]) -> int | None:
    value = _metadata_value(metadata, "year", "publication_year", "graduation_year")
    match = re.search(r"(?:19|20)\d{2}", value)
    return int(match.group(0)) if match else None


def _source_pdf(source_dir: Path) -> Path:
    preferred = [source_dir / "source.pdf", source_dir / "original.pdf"]
    for path in preferred:
        if path.is_file():
            return path
    values = sorted(source_dir.rglob("*.pdf"))
    if not values:
        raise CanonicalIngestionError(f"Draft contains no source PDF: {source_dir}")
    return values[0]


def _next_visible_id(root: Path, library: str) -> str:
    sequences: list[int] = []
    for record_path in (root / library).glob("*/record.json"):
        try:
            value = json.loads(record_path.read_text(encoding="utf-8"))
            sequences.append(visible_id_sequence(str(value.get("visible_id") or "")))
        except (OSError, ValueError, json.JSONDecodeError):
            continue
    return format_visible_id(library, max(sequences, default=0) + 1)


def _assert_not_duplicate(root: Path, source_sha256: str, internal_id: str) -> None:
    for library in FORMAL_LIBRARIES:
        for record_path in (root / library).glob("*/record.json"):
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if record.get("source_sha256") == source_sha256:
                raise CanonicalIngestionError(
                    f"The PDF already exists as {record.get('visible_id')}: {record_path.parent}"
                )
            if record.get("internal_id") == internal_id:
                raise CanonicalIngestionError(
                    f"The canonical identity already exists as {record.get('visible_id')}"
                )


def _import_patent_extraction(
    source_dir: Path,
    source_pdf: Path,
    package_dir: Path,
) -> dict[str, Any]:
    extraction_path = source_dir / "extraction.json"
    full_text_path = source_dir / "full_text.md"
    if not extraction_path.is_file() or not full_text_path.is_file():
        raise CanonicalIngestionError(
            "Patent draft requires extraction.json and full_text.md"
        )
    extraction = json.loads(extraction_path.read_text(encoding="utf-8"))
    if extraction.get("quality_status") != "accepted":
        raise CanonicalIngestionError("Patent extraction did not pass its quality gate")
    source_hash = _sha256(source_pdf)
    if extraction.get("source_sha256") != source_hash:
        raise CanonicalIngestionError("Patent extraction/source PDF hash mismatch")

    copied_pdf = package_dir / "source.pdf"
    shutil.copy2(source_pdf, copied_pdf)
    copied_full_text = package_dir / "full_text.md"
    shutil.copy2(full_text_path, copied_full_text)
    copied_extraction = package_dir / "extraction.json"
    shutil.copy2(extraction_path, copied_extraction)
    copied_facts: Path | None = None
    facts_path = source_dir / "facts.json"
    if facts_path.is_file():
        copied_facts = package_dir / "facts.json"
        shutil.copy2(facts_path, copied_facts)
    full_text = copied_full_text.read_text(encoding="utf-8", errors="replace")
    if len(re.findall(r"<!--\s*PDF_PAGE:\d+\s*-->", full_text)) != int(
        extraction.get("page_count") or 0
    ):
        raise CanonicalIngestionError("Patent full text/page count mismatch")
    assets = [
        {
            "asset_type": "pdf",
            "relative_path": "source.pdf",
            "source_sha256": source_hash,
            "page_number": None,
            "caption": "Canonical patent source PDF",
            "quality_status": "accepted",
            "metadata": {
                "size_bytes": copied_pdf.stat().st_size,
                "page_count": int(extraction.get("page_count") or 0),
            },
        },
        {
            "asset_type": "text",
            "relative_path": "full_text.md",
            "source_sha256": _sha256(copied_full_text),
            "page_number": None,
            "caption": "Page-addressable patent text with OCR fallback",
            "quality_status": "accepted",
            "metadata": {
                "char_count": len(full_text),
                "ocr_page_count": int(extraction.get("ocr_page_count") or 0),
            },
        },
        {
            "asset_type": "text",
            "relative_path": "extraction.json",
            "source_sha256": _sha256(copied_extraction),
            "page_number": None,
            "caption": "Patent extraction and OCR provenance",
            "quality_status": "accepted",
            "metadata": {},
        },
    ]
    if copied_facts is not None:
        assets.append(
            {
                "asset_type": "text",
                "relative_path": "facts.json",
                "source_sha256": _sha256(copied_facts),
                "page_number": None,
                "caption": "Bilingual patent fact bundle",
                "quality_status": "accepted",
                "metadata": {},
            }
        )
    return {
        "source_sha256": source_hash,
        "source_size_bytes": copied_pdf.stat().st_size,
        "page_count": int(extraction.get("page_count") or 0),
        "full_text_chars": len(full_text),
        "full_text_sha256": _sha256(copied_full_text),
        "text_quality": {"acceptable": True, "failures": [], "warnings": []},
        "pdf_metadata": {},
        "remediation": [
            {
                "page_number": int(page.get("page_number") or 0),
                "method": page.get("method"),
                "confidence": page.get("confidence"),
                "corrections": page.get("corrections") or [],
            }
            for page in extraction.get("pages") or []
            if page.get("method") == "ocr"
        ],
        "assets": assets,
    }


def _canonical_summary(
    markdown: str,
    *,
    record: dict[str, Any],
    legacy_id: str,
    locale: str,
) -> str:
    localized_metadata = _read_front_matter(markdown)
    body = _FRONT_MATTER_RE.sub("", markdown).strip()
    if legacy_id:
        body = body.replace(legacy_id, record["visible_id"])
    if not body:
        if locale == "en":
            body = (
                f"# {record['visible_id']} Canonical Record\n\n"
                "This document was added through the controlled SSBR upload workflow. "
                "The original PDF and page-addressable full text are retained in this package."
            )
        else:
            body = (
                f"# {record['visible_id']} 规范记录\n\n"
                "本文档通过 SSBR 受控上传流程入库；原始 PDF 与可逐页定位的全文均保存在本资料包中。"
            )
    history = ""
    if legacy_id:
        if locale == "en":
            history = f"\n\n## Identifier History\n\n- Upload draft identifier: `{legacy_id}`"
        else:
            history = f"\n\n## 编号沿革\n\n- 上传草稿编号：`{legacy_id}`"
    header = {
        "internal_id": record["internal_id"],
        "visible_id": record["visible_id"],
        "library": record["library"],
        "document_type": record["document_type"],
        "language": record["language"],
        "summary_locale": "en" if locale == "en" else "zh-CN",
        "title": (
            localized_metadata.get("title")
            or (
                record.get("title_en")
                if locale == "en"
                else record.get("title_zh")
            )
            or record.get("title")
            or record["visible_id"]
        ),
        "author": (
            localized_metadata.get("author")
            or localized_metadata.get("authors")
            or (
                record.get("author_en")
                if locale == "en"
                else record.get("author_zh")
            )
            or record.get("author")
            or ""
        ),
        "year": record["year"],
        "doi": record["doi"],
        "aliases": record["aliases"],
        "quality_status": "accepted",
        "migration_batch_id": record["migration_batch_id"],
    }
    if record.get("library") == "patent":
        patent = record.get("patent") or {}
        for key in (
            "publication_number",
            "jurisdiction",
            "kind_code",
            "application_number",
            "filing_date",
            "publication_date",
            "applicants",
            "inventors",
            "classifications",
        ):
            header[key] = (
                localized_metadata.get(key)
                if key in {"applicants", "inventors"}
                and localized_metadata.get(key)
                else patent.get(key)
            )
    return (
        "---\n"
        + yaml.safe_dump(header, allow_unicode=True, sort_keys=False).rstrip()
        + "\n---\n"
        + body
        + history
        + "\n"
    )


def prepare_canonical_package(
    *,
    source_dir: str | Path,
    target_kb: str,
    markdown_zh: str,
    markdown_en: str,
    legacy_id: str = "",
    batch_root: str | Path | None = None,
    workspace: str | Path | None = None,
    localization: dict[str, Any] | None = None,
    requested_visible_id: str | None = None,
) -> tuple[dict[str, Any], Path, list[CanonicalChunk]]:
    """Build and validate one canonical package without touching the active batch."""

    if target_kb not in FORMAL_LIBRARIES:
        raise ValueError(f"Unsupported canonical library: {target_kb}")
    root = (
        Path(batch_root).resolve()
        if batch_root is not None
        else resolve_active_batch_root(require_exists=True)
    )
    pointer = load_active_batch_pointer()
    batch_id = (
        root.name
        if batch_root is not None
        else str(pointer.get("batch_id") or root.name)
    )
    draft_root = Path(source_dir).resolve()
    pdf = _source_pdf(draft_root)
    source_hash = _sha256(pdf)
    metadata_zh = _read_front_matter(markdown_zh)
    metadata_en = _read_front_matter(markdown_en)
    if metadata_zh.get("language") != "zh-CN":
        raise CanonicalIngestionError("Chinese canonical summary must declare language: zh-CN")
    if metadata_en.get("language") != "en":
        raise CanonicalIngestionError("English canonical summary must declare language: en")
    english_body = _FRONT_MATTER_RE.sub("", markdown_en).strip()
    chinese_body = _FRONT_MATTER_RE.sub("", markdown_zh).strip()
    if re.search(r"[\u3400-\u9fff]", markdown_en):
        raise CanonicalIngestionError("English canonical summary contains Chinese display text")
    if len(re.findall(r"[\u3400-\u9fff]", chinese_body)) < 10:
        raise CanonicalIngestionError("Chinese canonical summary lacks Chinese narrative")

    title_zh = _metadata_value(metadata_zh, "title", "paper_title", "thesis_title")
    title_en = _metadata_value(metadata_en, "title", "paper_title", "thesis_title")
    if not title_zh or not title_en:
        raise CanonicalIngestionError("Both localized canonical titles are required")
    doi = _metadata_value(metadata_zh, "doi") or _metadata_value(metadata_en, "doi")
    internal_id = canonical_internal_id(
        source_sha256=source_hash,
        doi=doi,
        title=title_en or title_zh,
        stable_old_id=legacy_id,
    )
    _assert_not_duplicate(root, source_hash, internal_id)
    if requested_visible_id:
        visible_id = str(requested_visible_id).strip()
        if library_for_visible_id(visible_id).value != target_kb:
            raise CanonicalIngestionError(
                f"Requested ID {visible_id} does not belong to {target_kb}"
            )
    else:
        visible_id = _next_visible_id(root, target_kb)
    final_dir = root / target_kb / visible_id
    if final_dir.exists():
        raise CanonicalIngestionError(f"Allocated package already exists: {final_dir}")

    work_root = (
        Path(workspace).resolve()
        if workspace is not None
        else Path(tempfile.mkdtemp(prefix="package-", dir=CACHE_ROOT))
    )
    package_dir = work_root / target_kb / visible_id
    package_dir.mkdir(parents=True, exist_ok=False)
    extraction = (
        _import_patent_extraction(draft_root, pdf, package_dir)
        if target_kb == "patent"
        else _extract_pdf_package(pdf, package_dir)
    )
    if not extraction["text_quality"]["acceptable"]:
        raise CanonicalIngestionError(
            "Extracted full text did not pass the quality gate: "
            + ", ".join(extraction["text_quality"]["failures"])
        )

    full_text = (package_dir / "full_text.md").read_text(encoding="utf-8", errors="replace")
    language = _text_language(full_text)
    title = title_zh if language == "zh" else title_en
    author_zh = _metadata_value(metadata_zh, "author", "authors")
    author_en = _metadata_value(metadata_en, "author", "authors")
    author = author_zh if language == "zh" else author_en
    aliases = (
        [{"old_id": legacy_id, "old_source_type": target_kb}]
        if legacy_id and legacy_id != visible_id
        else []
    )
    patent_facts = (
        json.loads((draft_root / "facts.json").read_text(encoding="utf-8"))
        if target_kb == "patent" and (draft_root / "facts.json").is_file()
        else {}
    )
    record: dict[str, Any] = {
        "schema_version": 1,
        "migration_batch_id": batch_id,
        "internal_id": internal_id,
        "visible_id": visible_id,
        "library": target_kb,
        "document_type": document_type_for_library(target_kb).value,
        "language": language,
        "title": title,
        "title_zh": title_zh,
        "title_en": title_en,
        "author": author,
        "author_zh": author_zh,
        "author_en": author_en,
        "year": _year(metadata_zh) or _year(metadata_en),
        "institution": (
            _metadata_list_text(metadata_zh, "applicants")
            if target_kb == "patent"
            else _metadata_value(metadata_zh, "institution", "university")
        ),
        "journal_name": _metadata_value(metadata_zh, "journal", "journal_name"),
        "doi": doi,
        "source_sha256": source_hash,
        "source_path": str(pdf),
        "package_path": str(final_dir),
        "package_relative_path": f"{target_kb}/{visible_id}",
        "quality_status": "accepted",
        "quality_score": 1.0,
        "quality_failures_before_remediation": [],
        "aliases": aliases,
        "extraction": extraction,
        "localization": dict(localization or {}),
        "patent": {
            key: patent_facts.get(key)
            for key in (
                "publication_number",
                "jurisdiction",
                "kind_code",
                "application_number",
                "filing_date",
                "publication_date",
                "priority_claims",
                "applicants",
                "inventors",
                "classifications",
            )
        }
        if target_kb == "patent"
        else {},
    }
    summary_zh = _canonical_summary(
        markdown_zh, record=record, legacy_id=legacy_id, locale="zh"
    )
    summary_en = _canonical_summary(
        markdown_en, record=record, legacy_id=legacy_id, locale="en"
    )
    summaries = {
        "summary.md": summary_zh,
        "summary_zh.md": summary_zh,
        "summary_en.md": summary_en,
    }
    summary_assets: list[dict[str, Any]] = []
    for name, content in summaries.items():
        path = package_dir / name
        path.write_text(content, encoding="utf-8", newline="\n")
        summary_assets.append(
            {
                "asset_type": "text",
                "relative_path": name,
                "source_sha256": _sha256(path),
                "page_number": None,
                "caption": f"Canonical summary ({name})",
                "quality_status": "accepted",
                "metadata": {
                    "locale": "en" if name == "summary_en.md" else "zh",
                    "size_bytes": path.stat().st_size,
                },
            }
        )
    record["assets"] = [*extraction["assets"], *summary_assets]
    record["localization"].update(
        {
            "title_zh": title_zh,
            "title_en": title_en,
            "summary_zh_sha256": next(
                item["source_sha256"] for item in summary_assets if item["relative_path"] == "summary_zh.md"
            ),
            "summary_en_sha256": next(
                item["source_sha256"] for item in summary_assets if item["relative_path"] == "summary_en.md"
            ),
        }
    )
    (package_dir / "record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    chunks = [
        replace(chunk, package_path=str(final_dir))
        for chunk in load_canonical_chunks(work_root)
    ]
    if not chunks:
        raise CanonicalIngestionError("The accepted package produced no indexable chunks")
    return record, package_dir, chunks


def _generate_derived_for_staged_package(
    package_dir: Path,
    *,
    workspace: Path,
    record: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Generate, validate, and install all twelve derived assets pre-publish."""

    from scripts.derived_batch import (
        _record_with_derived_assets,
        validate_staged_output,
    )
    from scripts.derived_interpretations import generate_package_bundle

    if record is not None and not (package_dir / "record.json").is_file():
        _atomic_bytes(
            package_dir / "record.json",
            (
                json.dumps(record, ensure_ascii=False, indent=2) + "\n"
            ).encode("utf-8"),
        )
    output = workspace / "derived"
    result = generate_package_bundle(
        package_dir,
        output_dir=output,
        use_model=True,
    )
    validation = validate_staged_output(package_dir, output)
    record_bytes, files = _record_with_derived_assets(package_dir, output)
    for filename, content in files.items():
        _atomic_bytes(package_dir / filename, content)
    _atomic_bytes(package_dir / "record.json", record_bytes)
    record = json.loads(record_bytes.decode("utf-8"))
    return record, {
        "result": asdict(result),
        "validation": validation,
    }


def _replace_summary_asset(
    record: dict[str, Any],
    *,
    package_dir: Path,
    name: str,
    locale: str,
) -> None:
    path = package_dir / name
    assets = record.setdefault("assets", [])
    asset = next(
        (
            item
            for item in assets
            if isinstance(item, dict) and item.get("relative_path") == name
        ),
        None,
    )
    if asset is None:
        asset = {
            "asset_type": "text",
            "relative_path": name,
            "page_number": None,
            "caption": f"Canonical summary ({name})",
            "quality_status": "accepted",
            "metadata": {},
        }
        assets.append(asset)
    asset.update(
        {
            "asset_type": "text",
            "source_sha256": _sha256(path),
            "caption": f"Canonical summary ({name})",
            "quality_status": "accepted",
        }
    )
    asset["metadata"] = {
        **dict(asset.get("metadata") or {}),
        "locale": locale,
        "size_bytes": path.stat().st_size,
    }


_REPAIRABLE_METADATA_FIELDS = frozenset(
    {
        "doi",
        "year",
        "journal_name",
        "institution",
    }
)


def _apply_repair_metadata_overrides(
    record: dict[str, Any],
    overrides: dict[str, Any] | None,
) -> None:
    if not overrides:
        return
    unsupported = set(overrides) - _REPAIRABLE_METADATA_FIELDS
    if unsupported:
        raise CanonicalIngestionError(
            "Unsupported canonical metadata repair fields: "
            + ", ".join(sorted(unsupported))
        )
    if "doi" in overrides:
        record["doi"] = str(overrides["doi"] or "").strip().lower()
    if "year" in overrides:
        value = overrides["year"]
        record["year"] = int(value) if value not in (None, "") else None
    for field in ("journal_name", "institution"):
        if field in overrides:
            record[field] = str(overrides[field] or "").strip()


def _update_registry_metadata(
    record: dict[str, Any],
    *,
    database_url: str | None,
) -> bool:
    from scripts.ingestion_db import DocumentAsset, DocumentRecord

    db_url = database_url or os.environ.get("SSBR_REGISTRY_DATABASE_URL") or DEFAULT_REGISTRY_URL
    engine = create_db_engine(db_url)
    updated = False
    try:
        with Session(engine) as session, session.begin():
            document = session.get(DocumentRecord, record["internal_id"])
            if document is None:
                return False
            document.language = record["language"]
            document.title = record["title"]
            document.title_en = record["title_en"]
            document.author = record["author"]
            document.year = record.get("year")
            document.institution = record.get("institution") or ""
            document.journal_name = record.get("journal_name") or ""
            document.doi = record.get("doi") or None
            metadata_json = dict(document.metadata_json or {})
            metadata_json["localization"] = record.get("localization") or {}
            metadata_json["metadata_repaired_at"] = datetime.now(
                timezone.utc
            ).isoformat(timespec="seconds")
            document.metadata_json = metadata_json
            summary_assets = {
                item["relative_path"]: item
                for item in record.get("assets") or []
                if item.get("relative_path") in {"summary.md", "summary_zh.md", "summary_en.md"}
            }
            for name, asset in summary_assets.items():
                asset_id = hashlib.sha256(
                    f"{record['internal_id']}\0{name}".encode("utf-8")
                ).hexdigest()
                row = session.get(DocumentAsset, asset_id)
                if row is None:
                    continue
                row.source_sha256 = asset["source_sha256"]
                row.metadata_json = dict(asset.get("metadata") or {})
            updated = True
    finally:
        engine.dispose()
    return updated


def repair_canonical_bilingual_summary(
    visible_id: str,
    *,
    model: str | None = None,
    database_url: str | None = None,
    source_markdown: str | None = None,
    metadata_overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Transactionally repair one record's metadata and localized summaries.

    The source PDF and ``full_text.md`` are byte-for-byte preserved.  The package
    directory is built and audited off to the side, then swapped under the same
    cross-process writer lease used by uploads.  Search embeddings are unchanged
    because canonical chunks are sourced only from ``full_text.md``.  Callers may
    supply a freshly generated evidence-based summary and a deliberately narrow
    set of bibliographic overrides without changing the canonical visible ID.
    """

    from scripts.bilingual_summary import build_bilingual_projection
    from scripts.canonical_package_audit import audit_package

    with _LOCK, _interprocess_write_lock():
        root = resolve_active_batch_root(require_exists=True)
        matches = [
            root / library / visible_id
            for library in FORMAL_LIBRARIES
            if (root / library / visible_id / "record.json").is_file()
        ]
        if len(matches) != 1:
            raise CanonicalIngestionError(
                f"Expected one canonical package for {visible_id}, found {matches}"
            )
        package_dir = matches[0]
        record = json.loads((package_dir / "record.json").read_text(encoding="utf-8"))
        repair_markdown = source_markdown or (package_dir / "summary.md").read_text(
            encoding="utf-8"
        )
        projection = build_bilingual_projection(repair_markdown, model=model)
        metadata_zh = _read_front_matter(projection.summary_zh)
        metadata_en = _read_front_matter(projection.summary_en)
        full_text = (package_dir / "full_text.md").read_text(
            encoding="utf-8", errors="replace"
        )
        source_language = _text_language(full_text)
        record.update(
            {
                "language": source_language,
                "title_zh": _metadata_value(metadata_zh, "title"),
                "title_en": _metadata_value(metadata_en, "title"),
                "author_zh": _metadata_value(metadata_zh, "author", "authors"),
                "author_en": _metadata_value(metadata_en, "author", "authors"),
            }
        )
        projected_doi = _metadata_value(metadata_zh, "doi") or _metadata_value(
            metadata_en, "doi"
        )
        if projected_doi:
            record["doi"] = projected_doi.strip().lower()
        projected_year = _year(metadata_zh) or _year(metadata_en)
        if projected_year:
            record["year"] = projected_year
        projected_journal = _metadata_value(
            metadata_zh, "journal", "journal_name"
        ) or _metadata_value(metadata_en, "journal", "journal_name")
        if projected_journal:
            record["journal_name"] = projected_journal
        _apply_repair_metadata_overrides(record, metadata_overrides)
        record["title"] = (
            record["title_zh"] if source_language == "zh" else record["title_en"]
        )
        record["author"] = (
            record["author_zh"] if source_language == "zh" else record["author_en"]
        )
        repair_identifier = _metadata_value(
            metadata_zh,
            "sample_id",
            "document_id",
            "visible_id",
        )
        projection_zh = projection.summary_zh
        projection_en = projection.summary_en
        if repair_identifier and repair_identifier != visible_id:
            projection_zh = projection_zh.replace(repair_identifier, visible_id)
            projection_en = projection_en.replace(repair_identifier, visible_id)
        summary_zh = _canonical_summary(
            projection_zh,
            record=record,
            legacy_id="",
            locale="zh",
        )
        summary_en = _canonical_summary(
            projection_en,
            record=record,
            legacy_id="",
            locale="en",
        )
        if re.search(r"[\u3400-\u9fff]", _FRONT_MATTER_RE.sub("", summary_en)):
            raise CanonicalIngestionError(
                "Repaired English canonical summary contains Chinese display text"
            )

        transaction_id = datetime.now().strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:8]
        staging = package_dir.parent / f".{visible_id}.bilingual-{transaction_id}.building"
        backup = CACHE_ROOT / "bilingual-repair-backups" / transaction_id / visible_id
        if staging.exists() or backup.exists():
            raise FileExistsError(f"Bilingual repair workspace already exists: {transaction_id}")
        shutil.copytree(package_dir, staging)
        published = False
        manifest_backup = CACHE_ROOT / "bilingual-repair-backups" / transaction_id / "manifest.json"
        try:
            (staging / "summary.md").write_text(summary_zh, encoding="utf-8", newline="\n")
            (staging / "summary_zh.md").write_text(summary_zh, encoding="utf-8", newline="\n")
            (staging / "summary_en.md").write_text(summary_en, encoding="utf-8", newline="\n")
            for name, locale in (
                ("summary.md", "zh"),
                ("summary_zh.md", "zh"),
                ("summary_en.md", "en"),
            ):
                _replace_summary_asset(record, package_dir=staging, name=name, locale=locale)
            localization = projection.manifest()
            localization.update(
                {
                    "repair_transaction_id": transaction_id,
                    "repaired_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "summary_zh_sha256": _sha256(staging / "summary_zh.md"),
                    "summary_en_sha256": _sha256(staging / "summary_en.md"),
                }
            )
            record["localization"] = localization
            (staging / "record.json").write_text(
                json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            audit = audit_package(staging / "record.json")
            if audit["status"] != "pass":
                raise CanonicalIngestionError(
                    "Repaired package failed canonical audit: " + ", ".join(audit["issues"])
                )

            backup.parent.mkdir(parents=True, exist_ok=False)
            shutil.copy2(root / "manifest.json", manifest_backup)
            os.replace(package_dir, backup)
            try:
                os.replace(staging, package_dir)
                published = True
                refresh_batch_manifest(root)
                registry_updated = _update_registry_metadata(
                    record, database_url=database_url
                )
            except Exception:
                if package_dir.exists():
                    shutil.rmtree(package_dir, ignore_errors=True)
                os.replace(backup, package_dir)
                shutil.copy2(manifest_backup, root / "manifest.json")
                raise

            clear_identifier_cache()
            try:
                from scripts.kb_database import clear_document_cache

                clear_document_cache()
            except Exception:
                pass
            return {
                "status": "repaired",
                "visible_id": visible_id,
                "package_path": str(package_dir),
                "transaction_id": transaction_id,
                "title_zh": record["title_zh"],
                "title_en": record["title_en"],
                "language": record["language"],
                "summary_zh_sha256": localization["summary_zh_sha256"],
                "summary_en_sha256": localization["summary_en_sha256"],
                "registry_updated": registry_updated,
                "doi": record.get("doi") or "",
                "year": record.get("year"),
                "journal_name": record.get("journal_name") or "",
                "audit": audit,
            }
        finally:
            if staging.exists():
                shutil.rmtree(staging, ignore_errors=True)
            if published and backup.exists():
                shutil.rmtree(backup.parent, ignore_errors=True)


def repair_canonical_alias_mappings(
    mappings: dict[str, tuple[str, str]],
    *,
    drop_aliases: Iterable[str] = (),
    database_url: str | None = None,
) -> dict[str, Any]:
    """Atomically move legacy lookup aliases to their verified canonical papers.

    Alias reassignment changes identifier history only.  Source PDFs, extracted
    full text, and evidence chunks are preserved, so the search indexes do not
    need to be regenerated.
    """

    from scripts.canonical_package_audit import audit_package
    from scripts.ingestion_db import DocumentAlias, DocumentAsset, DocumentRecord

    normalized_mappings = {
        str(old_id).strip(): (str(target_id).strip(), str(source_type).strip())
        for old_id, (target_id, source_type) in mappings.items()
        if str(old_id).strip()
    }
    normalized_drops = {str(value).strip() for value in drop_aliases if str(value).strip()}
    if not normalized_mappings and not normalized_drops:
        return {"status": "unchanged", "moved": {}, "dropped": []}
    overlap = set(normalized_mappings) & normalized_drops
    if overlap:
        raise CanonicalIngestionError(
            "Aliases cannot be moved and dropped in the same repair: "
            + ", ".join(sorted(overlap))
        )

    with _LOCK, _interprocess_write_lock():
        root = resolve_active_batch_root(require_exists=True)
        package_dirs = {
            path.parent.name: path.parent
            for library in FORMAL_LIBRARIES
            for path in (root / library).glob("*/record.json")
        }
        missing_targets = sorted(
            {
                target_id
                for target_id, _source_type in normalized_mappings.values()
                if target_id not in package_dirs
            }
        )
        if missing_targets:
            raise CanonicalIngestionError(
                "Alias repair targets do not exist: " + ", ".join(missing_targets)
            )

        records = {
            visible_id: json.loads(
                (package_dir / "record.json").read_text(encoding="utf-8")
            )
            for visible_id, package_dir in package_dirs.items()
        }
        old_owners: dict[str, list[str]] = {}
        affected: set[str] = set()
        all_changed_aliases = set(normalized_mappings) | normalized_drops
        for visible_id, record in records.items():
            aliases = list(record.get("aliases") or [])
            owned = {
                str(item.get("old_id") or "").strip()
                for item in aliases
                if isinstance(item, dict)
            }
            for old_id in sorted(owned & all_changed_aliases):
                old_owners.setdefault(old_id, []).append(visible_id)
                affected.add(visible_id)
            record["aliases"] = [
                item
                for item in aliases
                if not (
                    isinstance(item, dict)
                    and str(item.get("old_id") or "").strip() in all_changed_aliases
                )
            ]

        for old_id, (target_id, source_type) in normalized_mappings.items():
            target_record = records[target_id]
            target_record.setdefault("aliases", []).append(
                {
                    "old_id": old_id,
                    "old_source_type": source_type or "unknown",
                }
            )
            affected.add(target_id)
        for visible_id in affected:
            records[visible_id]["aliases"] = sorted(
                records[visible_id].get("aliases") or [],
                key=lambda item: (
                    str(item.get("old_source_type") or ""),
                    str(item.get("old_id") or ""),
                ),
            )

        transaction_id = (
            datetime.now().strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:8]
        )
        backup_root = (
            CACHE_ROOT / "alias-repair-backups" / transaction_id
        )
        staging_root = CACHE_ROOT / "alias-repair-staging" / transaction_id
        manifest_backup = backup_root / "manifest.json"
        backup_root.mkdir(parents=True, exist_ok=False)
        staging_root.mkdir(parents=True, exist_ok=False)
        shutil.copy2(root / "manifest.json", manifest_backup)
        audits: dict[str, Any] = {}
        published: list[str] = []
        try:
            for visible_id in sorted(affected):
                source_dir = package_dirs[visible_id]
                staging = staging_root / visible_id
                shutil.copytree(source_dir, staging)
                record = records[visible_id]
                for name, locale in (
                    ("summary.md", "zh"),
                    ("summary_zh.md", "zh"),
                    ("summary_en.md", "en"),
                ):
                    path = staging / name
                    if not path.is_file():
                        continue
                    rewritten = _canonical_summary(
                        path.read_text(encoding="utf-8"),
                        record=record,
                        legacy_id="",
                        locale=locale,
                    )
                    path.write_text(rewritten, encoding="utf-8", newline="\n")
                    _replace_summary_asset(
                        record,
                        package_dir=staging,
                        name=name,
                        locale=locale,
                    )
                localization = dict(record.get("localization") or {})
                for locale, name in (("zh", "summary_zh.md"), ("en", "summary_en.md")):
                    path = staging / name
                    if not path.is_file():
                        continue
                    digest = _sha256(path)
                    localization[f"summary_{locale}_sha256"] = digest
                    output = (localization.get("outputs") or {}).get(locale)
                    if isinstance(output, dict):
                        output["sha256"] = digest
                        output["size_bytes"] = path.stat().st_size
                localization["alias_repair_transaction_id"] = transaction_id
                localization["alias_repaired_at"] = datetime.now(
                    timezone.utc
                ).isoformat(timespec="seconds")
                record["localization"] = localization
                (staging / "record.json").write_text(
                    json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                audit = audit_package(staging / "record.json")
                if audit["status"] != "pass":
                    raise CanonicalIngestionError(
                        f"Alias-repaired package {visible_id} failed audit: "
                        + ", ".join(audit["issues"])
                    )
                audits[visible_id] = audit

            for visible_id in sorted(affected):
                current = package_dirs[visible_id]
                backup = backup_root / visible_id
                os.replace(current, backup)
                try:
                    os.replace(staging_root / visible_id, current)
                except Exception:
                    os.replace(backup, current)
                    raise
                published.append(visible_id)

            refresh_batch_manifest(root)
            db_url = (
                database_url
                or os.environ.get("SSBR_REGISTRY_DATABASE_URL")
                or DEFAULT_REGISTRY_URL
            )
            engine = create_db_engine(db_url)
            try:
                with Session(engine) as session, session.begin():
                    for old_id in sorted(normalized_drops):
                        rows = list(
                            session.scalars(
                                select(DocumentAlias).where(
                                    DocumentAlias.old_id == old_id
                                )
                            )
                        )
                        for row in rows:
                            session.delete(row)
                    for old_id, (target_id, source_type) in sorted(
                        normalized_mappings.items()
                    ):
                        target_internal_id = records[target_id]["internal_id"]
                        rows = list(
                            session.scalars(
                                select(DocumentAlias).where(
                                    DocumentAlias.old_id == old_id
                                )
                            )
                        )
                        matching = None
                        for row in rows:
                            if row.old_source_type == (source_type or "unknown"):
                                matching = row
                            else:
                                session.delete(row)
                        if matching is None:
                            session.add(
                                DocumentAlias(
                                    old_id=old_id,
                                    old_source_type=source_type or "unknown",
                                    internal_id=target_internal_id,
                                )
                            )
                        else:
                            matching.internal_id = target_internal_id
                    for visible_id in sorted(affected):
                        record = records[visible_id]
                        document = session.get(
                            DocumentRecord,
                            record["internal_id"],
                        )
                        if document is None:
                            raise CanonicalIngestionError(
                                f"Alias repair registry record is missing: {visible_id}"
                            )
                        metadata_json = dict(document.metadata_json or {})
                        metadata_json["localization"] = (
                            record.get("localization") or {}
                        )
                        metadata_json["alias_repair_transaction_id"] = transaction_id
                        document.metadata_json = metadata_json
                        for asset in record.get("assets") or []:
                            name = str(asset.get("relative_path") or "")
                            if name not in {
                                "summary.md",
                                "summary_zh.md",
                                "summary_en.md",
                            }:
                                continue
                            asset_key = hashlib.sha256(
                                f"{record['internal_id']}\0{name}".encode("utf-8")
                            ).hexdigest()
                            row = session.get(DocumentAsset, asset_key)
                            if row is None:
                                raise CanonicalIngestionError(
                                    f"Alias repair registry asset is missing: "
                                    f"{visible_id}/{name}"
                                )
                            row.source_sha256 = asset["source_sha256"]
                            row.metadata_json = dict(asset.get("metadata") or {})
            finally:
                engine.dispose()
        except Exception:
            for visible_id in reversed(published):
                current = package_dirs[visible_id]
                if current.exists():
                    shutil.rmtree(current, ignore_errors=True)
                backup = backup_root / visible_id
                if backup.exists():
                    os.replace(backup, current)
            shutil.copy2(manifest_backup, root / "manifest.json")
            raise
        finally:
            shutil.rmtree(staging_root, ignore_errors=True)

        shutil.rmtree(backup_root, ignore_errors=True)
        clear_identifier_cache()
        try:
            from scripts.kb_database import clear_document_cache

            clear_document_cache()
        except Exception:
            pass
        return {
            "status": "repaired",
            "transaction_id": transaction_id,
            "moved": {
                old_id: {
                    "from": sorted(old_owners.get(old_id, [])),
                    "to": target_id,
                    "old_source_type": source_type,
                }
                for old_id, (target_id, source_type) in sorted(
                    normalized_mappings.items()
                )
            },
            "dropped": sorted(normalized_drops),
            "affected_visible_ids": sorted(affected),
            "audits": audits,
        }


def _embed_chunks(chunks: list[CanonicalChunk]) -> tuple[Any, list[list[float]]]:
    service = get_embedding_service()
    if not service.is_available():
        raise CanonicalIngestionError("Embedding service is unavailable")
    embeddings: list[list[float]] = []
    batch_size = max(1, int(os.environ.get("EMBEDDING_BATCH_SIZE", "16")))
    for start in range(0, len(chunks), batch_size):
        batch = chunks[start : start + batch_size]
        last_error: Exception | None = None
        for attempt in range(1, 5):
            try:
                values = service.embed_batch([item.content for item in batch])
                if len(values) != len(batch):
                    raise RuntimeError("Embedding count mismatch")
                embeddings.extend(values)
                last_error = None
                break
            except Exception as exc:  # pragma: no cover - network retry branch
                last_error = exc
                if attempt < 4:
                    time.sleep(min(8, 2**attempt))
        if last_error is not None:
            raise CanonicalIngestionError("Embedding failed after four attempts") from last_error
    return service, embeddings


def _prepare_lexical_candidate(
    original: Path, candidate: Path, chunks: list[CanonicalChunk]
) -> None:
    shutil.copy2(original, candidate)
    connection = sqlite3.connect(candidate)
    try:
        connection.execute("PRAGMA journal_mode=DELETE")
        connection.execute("BEGIN IMMEDIATE")
        connection.executemany(
            "INSERT INTO chunks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [
                (
                    item.chunk_id,
                    item.internal_id,
                    item.visible_id,
                    item.library,
                    item.document_type,
                    item.language,
                    item.title,
                    item.author,
                    item.year,
                    item.page_number,
                    item.section,
                    item.chunk_sequence,
                    item.content,
                    item.content_sha256,
                    item.source_locator,
                    item.package_path,
                    item.migration_batch_id,
                )
                for item in chunks
            ],
        )
        connection.executemany(
            "INSERT INTO chunks_fts(chunk_id, visible_id, title, author, content) VALUES (?,?,?,?,?)",
            [
                (item.chunk_id, item.visible_id, item.title, item.author, item.content)
                for item in chunks
            ],
        )
        connection.commit()
    finally:
        connection.close()


def _prepare_field_candidate(
    original: Path, candidate: Path, chunks: list[CanonicalChunk]
) -> int:
    shutil.copy2(original, candidate)
    index = FieldIndex(candidate)
    try:
        index.conn.execute("PRAGMA journal_mode=DELETE")
        values = _field_chunks(chunks)[chunks[0].library]
        return index.upsert_source_chunks(chunks[0].library, values)
    finally:
        index.close_current_thread()


def _prepare_evidence_candidate(
    original: Path, candidate: Path, chunks: list[CanonicalChunk]
) -> list[dict[str, Any]]:
    rows = _evidence_rows(chunks)
    with candidate.open("wb") as output:
        if original.is_file():
            content = original.read_bytes()
            output.write(content)
            if content and not content.endswith(b"\n"):
                output.write(b"\n")
        for row in rows:
            output.write(
                (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
            )
    return rows


def _prepare_vector_candidate(
    current: Path,
    candidate: Path,
    chunks: list[CanonicalChunk],
    service: Any,
    embeddings: list[list[float]],
) -> dict[str, int]:
    shutil.copytree(current, candidate)
    client = chromadb.PersistentClient(
        path=str(candidate),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        collection = client.get_collection(COLLECTIONS[chunks[0].library])
        collection.upsert(
            ids=[item.chunk_id for item in chunks],
            documents=[item.content for item in chunks],
            embeddings=embeddings,
            metadatas=[_chroma_metadata(item, service) for item in chunks],
        )
    finally:
        client.close()
    counts = _verify_cold_vector_store(candidate)
    return counts


def _vector_runtime_manifest(
    path: Path, counts: dict[str, int], service: Any
) -> dict[str, Any]:
    files = [
        {
            "path": item.relative_to(path).as_posix(),
            "size_bytes": item.stat().st_size,
            "sha256": _sha256(item),
        }
        for item in sorted(path.rglob("*"))
        if item.is_file()
    ]
    for item in files:
        policy = vector_file_hash_policy(item["path"])
        if policy:
            item["hash_policy"] = policy
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "runtime_path": str(path),
        "collection_names": COLLECTIONS,
        "vector_counts": counts,
        "embedding_backend": str(service.backend),
        "embedding_model": str(
            service.local_model_name if service.backend == "local" else service.model
        ),
        "embedding_signature": service.embedding_signature(),
        "semantic_sha256": chroma_semantic_sha256(path),
        "file_count": len(files),
        "total_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }


def _write_transaction(path: Path, payload: dict[str, Any]) -> None:
    payload["updated_at"] = datetime.now(timezone.utc).isoformat()
    _atomic_bytes(
        path,
        (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )


def _committed_transaction_result(batch_id: str, idempotency_key: str) -> dict[str, Any] | None:
    if not idempotency_key:
        return None
    root = RUNTIME_BACKUP_ROOT / batch_id
    if not root.is_dir():
        return None
    for transaction_path in sorted(root.glob("*/transaction.json"), reverse=True):
        try:
            value = json.loads(transaction_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if value.get("status") != "committed" or value.get("idempotency_key") != idempotency_key:
            continue
        summary_path = Path(str(value.get("summary_path") or ""))
        if not summary_path.is_file():
            continue
        return {
            "status": "committed",
            "batch_id": batch_id,
            "target_kb": str(value.get("target_kb") or ""),
            "doc_id": str(value.get("doc_id") or ""),
            "summary_path": str(summary_path),
            "index_updated": int(value.get("index_updated") or 0),
            "transaction_id": str(value.get("transaction_id") or ""),
            "vector_runtime_path": str(value.get("new_vector_runtime") or ""),
            "idempotent_replay": True,
            "derived_file_count": 12,
            "derived_index_status": str(
                value.get("derived_index_status") or "unknown"
            ),
            "derived_index_report": dict(
                value.get("derived_index_report") or {}
            ),
            "derived_index_error": str(
                value.get("derived_index_error") or ""
            ),
        }
    return None


def _active_generation_contains(pointer: dict[str, Any], visible_id: str) -> bool:
    try:
        lexical_path = Path(resolve_active_index_paths(pointer=pointer)["lexical"])
        connection = sqlite3.connect(
            f"{lexical_path.resolve().as_uri()}?mode=ro", uri=True, timeout=10
        )
        try:
            row = connection.execute(
                "SELECT 1 FROM chunks WHERE visible_id = ? LIMIT 1", (visible_id,)
            ).fetchone()
            return row is not None
        finally:
            connection.close()
    except (OSError, sqlite3.Error, FileNotFoundError):
        return False


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except (OSError, ValueError):
        return False


def _recover_incomplete_transactions(
    *, batch_id: str, root: Path, database_url: str | None
) -> None:
    """Finish or compensate a publisher interrupted after preparation."""

    transaction_root = RUNTIME_BACKUP_ROOT / batch_id
    if not transaction_root.is_dir():
        return
    pointer = load_active_batch_pointer()
    active_vector = Path(str(pointer.get("chroma_runtime_path") or "")).resolve()
    for transaction_path in sorted(transaction_root.glob("*/transaction.json")):
        try:
            transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if transaction.get("status") in {"committed", "rolled_back"}:
            continue
        record = transaction.get("record") or {}
        visible_id = str(record.get("visible_id") or transaction.get("doc_id") or "")
        package_value = str(record.get("package_path") or "").strip()
        generation_value = str(transaction.get("generation_path") or "").strip()
        vector_value = str(transaction.get("new_vector_runtime") or "").strip()
        package_path = Path(package_value) if package_value else None
        generation_path = Path(generation_value) if generation_value else None
        vector_path = Path(vector_value) if vector_value else None
        if (
            visible_id
            and package_path is not None
            and package_path.is_dir()
            and _active_generation_contains(pointer, visible_id)
        ):
            db_url = database_url or os.environ.get("SSBR_REGISTRY_DATABASE_URL") or DEFAULT_REGISTRY_URL
            engine = create_db_engine(db_url)
            try:
                with Session(engine) as session, session.begin():
                    register_document_revision(
                        session,
                        batch_id=batch_id,
                        record=record,
                        evidence_records=transaction.get("evidence_records") or (),
                    )
            finally:
                engine.dispose()
            transaction.update(
                {
                    "status": "committed",
                    "recovered": True,
                    "doc_id": visible_id,
                    "summary_path": str(package_path / "summary.md"),
                }
            )
            _write_transaction(transaction_path, transaction)
            continue

        if (
            package_path is not None
            and _is_within(package_path, root)
            and package_path.is_dir()
        ):
            shutil.rmtree(package_path, ignore_errors=True)
        generation_parent = root / "indexes" / INDEX_GENERATIONS_DIRNAME
        if (
            generation_path is not None
            and _is_within(generation_path, generation_parent)
            and generation_path.is_dir()
        ):
            shutil.rmtree(generation_path, ignore_errors=True)
        vector_parent = active_vector.parent
        if (
            vector_path is not None
            and _is_within(vector_path, vector_parent)
            and vector_path.is_dir()
            and vector_path != active_vector
        ):
            shutil.rmtree(vector_path, ignore_errors=True)
        try:
            refresh_batch_manifest(root)
        except Exception:
            pass
        transaction.update({"status": "rolled_back", "recovered": True})
        _write_transaction(transaction_path, transaction)


def recover_active_batch_uploads(database_url: str | None = None) -> None:
    """Recover interrupted canonical publishers before UI children start."""

    with _LOCK, _interprocess_write_lock():
        pointer = load_active_batch_pointer()
        if not pointer:
            return
        root = resolve_active_batch_root(require_exists=True)
        _recover_incomplete_transactions(
            batch_id=str(pointer["batch_id"]),
            root=root,
            database_url=database_url,
        )


def _copy_sqlite_snapshot(source: Path, destination: Path) -> None:
    """Copy a live read-only SQLite database through the backup API."""

    reader = sqlite3.connect(
        f"{source.resolve().as_uri()}?mode=ro", uri=True, timeout=30
    )
    writer = sqlite3.connect(destination)
    try:
        reader.backup(writer)
        result = writer.execute("PRAGMA integrity_check").fetchone()
        if not result or str(result[0]).lower() != "ok":
            raise CanonicalIngestionError(
                f"SQLite snapshot integrity check failed for {source}: {result}"
            )
    finally:
        writer.close()
        reader.close()


def bootstrap_active_index_generation() -> dict[str, Any]:
    """Migrate a schema-v1 fixed index to the first immutable generation."""

    with _LOCK, _interprocess_write_lock():
        pointer = load_active_batch_pointer()
        if not pointer:
            raise CanonicalIngestionError("No active canonical batch is configured")
        root = resolve_active_batch_root(require_exists=True)
        current = resolve_active_index_paths(
            pointer=pointer, batch_root=root, require_exists=True
        )
        if str(pointer.get("index_generation_id") or ""):
            return {
                "status": "already_versioned",
                "generation_id": str(pointer["index_generation_id"]),
                "generation_path": str(current["generation_root"]),
            }

        generation_id = "gen-bootstrap-" + datetime.now().strftime("%Y%m%d%H%M%S")
        parent = root / "indexes" / INDEX_GENERATIONS_DIRNAME
        parent.mkdir(parents=True, exist_ok=True)
        building = parent / f"{generation_id}.building"
        published = parent / generation_id
        building.mkdir(exist_ok=False)
        switched = False
        try:
            _copy_sqlite_snapshot(Path(current["lexical"]), building / "canonical_fts.sqlite3")
            _copy_sqlite_snapshot(Path(current["field"]), building / "canonical_field.sqlite3")
            for name, filename in (
                ("evidence", "evidence_records.jsonl"),
                ("index_manifest", "index_manifest.json"),
                ("runtime_manifest", "vector_runtime_manifest.json"),
            ):
                shutil.copy2(Path(current[name]), building / filename)
            artifacts = {
                path.name: {
                    "size_bytes": path.stat().st_size,
                    "sha256": _sha256(path),
                }
                for path in sorted(building.iterdir())
                if path.is_file()
            }
            (building / "generation_manifest.json").write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "generation_id": generation_id,
                        "batch_id": str(pointer["batch_id"]),
                        "created_at": datetime.now(timezone.utc).isoformat(),
                        "bootstrap": True,
                        "artifacts": artifacts,
                        "vector_runtime_path": str(current["vector"]),
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            os.replace(building, published)
            write_active_batch_pointer(
                batch_id=str(pointer["batch_id"]),
                batch_root=root,
                registry_database=str(pointer.get("registry_database") or "ssbr_utf8"),
                chroma_runtime_path=Path(current["vector"]),
                index_generation_id=generation_id,
                index_generation_path=published,
            )
            switched = True
            return {
                "status": "migrated",
                "generation_id": generation_id,
                "generation_path": str(published),
            }
        finally:
            shutil.rmtree(building, ignore_errors=True)
            if not switched and published.is_dir():
                shutil.rmtree(published, ignore_errors=True)


def commit_active_batch_upload(
    *,
    source_dir: str | Path,
    target_kb: str,
    markdown_zh: str,
    markdown_en: str,
    legacy_id: str = "",
    database_url: str | None = None,
    idempotency_key: str = "",
    localization: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Publish one validated draft as an immutable canonical generation."""

    with _LOCK, _interprocess_write_lock():
        pointer = load_active_batch_pointer()
        if not pointer:
            raise CanonicalIngestionError("No active canonical batch is configured")
        root = resolve_active_batch_root(require_exists=True)
        batch_id = str(pointer["batch_id"])
        _recover_incomplete_transactions(
            batch_id=batch_id, root=root, database_url=database_url
        )
        replay = _committed_transaction_result(batch_id, idempotency_key)
        if replay is not None:
            return replay

        pointer = load_active_batch_pointer()
        current_paths = resolve_active_index_paths(
            pointer=pointer, batch_root=root, require_exists=True
        )
        current_vector = Path(current_paths["vector"]).resolve()
        if not current_vector.is_dir():
            raise CanonicalIngestionError(
                f"Active vector runtime is missing: {current_vector}"
            )
        transaction_id = datetime.now().strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:8]
        CACHE_ROOT.mkdir(parents=True, exist_ok=True)
        work_root = Path(tempfile.mkdtemp(prefix=f"upload-{transaction_id}-", dir=CACHE_ROOT))
        backup_root = RUNTIME_BACKUP_ROOT / batch_id / transaction_id
        backup_root.mkdir(parents=True, exist_ok=False)
        transaction_path = backup_root / "transaction.json"
        package_published = False
        generation_published_flag = False
        registry_committed = False
        pointer_bytes = ACTIVE_BATCH_POINTER.read_bytes()
        index_root = root / "indexes"
        generation_id = f"gen-{transaction_id}"
        generation_parent = index_root / INDEX_GENERATIONS_DIRNAME
        generation_parent.mkdir(parents=True, exist_ok=True)
        generation_building = generation_parent / f"{generation_id}.building"
        generation_published = generation_parent / generation_id
        generation_building.mkdir(parents=False, exist_ok=False)
        root_manifest = root / "manifest.json"
        root_manifest_backup = backup_root / "manifest.json"
        vector_published: Path | None = None
        final_dir: Path | None = None
        transaction: dict[str, Any] = {
            "transaction_id": transaction_id,
            "idempotency_key": str(idempotency_key or ""),
            "status": "building",
            "batch_id": batch_id,
            "target_kb": target_kb,
            "generation_id": generation_id,
            "generation_path": str(generation_published),
            "previous_generation_id": str(current_paths["generation_id"]),
            "previous_vector_runtime": str(current_vector),
        }
        _write_transaction(transaction_path, transaction)
        try:
            record, staged_package, chunks = prepare_canonical_package(
                source_dir=source_dir,
                target_kb=target_kb,
                markdown_zh=markdown_zh,
                markdown_en=markdown_en,
                legacy_id=legacy_id,
                batch_root=root,
                workspace=work_root / "package",
                localization=localization,
            )
            record, derived_generation = _generate_derived_for_staged_package(
                staged_package,
                workspace=work_root,
                record=record,
            )
            final_dir = Path(record["package_path"])
            service, embeddings = _embed_chunks(chunks)

            candidates = {
                "lexical": generation_building / "canonical_fts.sqlite3",
                "field": generation_building / "canonical_field.sqlite3",
                "evidence": generation_building / "evidence_records.jsonl",
                "index_manifest": generation_building / "index_manifest.json",
                "runtime_manifest": generation_building / "vector_runtime_manifest.json",
            }
            _prepare_lexical_candidate(Path(current_paths["lexical"]), candidates["lexical"], chunks)
            field_added = _prepare_field_candidate(
                Path(current_paths["field"]), candidates["field"], chunks
            )
            evidence_rows = _prepare_evidence_candidate(
                Path(current_paths["evidence"]), candidates["evidence"], chunks
            )

            vector_name = f"chroma.rev-{transaction_id}"
            vector_building = current_vector.parent / (vector_name + ".building")
            vector_published = current_vector.parent / vector_name
            if vector_building.exists() or vector_published.exists():
                raise FileExistsError(f"Vector revision already exists: {vector_name}")
            vector_counts = _prepare_vector_candidate(
                current_vector, vector_building, chunks, service, embeddings
            )
            expected_counts = Counter()
            connection = sqlite3.connect(candidates["lexical"])
            try:
                expected_counts.update(
                    dict(
                        connection.execute(
                            "SELECT library, count(*) FROM chunks GROUP BY library"
                        ).fetchall()
                    )
                )
            finally:
                connection.close()
            if vector_counts != dict(expected_counts):
                raise CanonicalIngestionError(
                    f"Cold vector counts differ from lexical counts: {vector_counts} != {dict(expected_counts)}"
                )
            os.replace(vector_building, vector_published)
            cold_counts = _verify_cold_vector_store(vector_published)
            if cold_counts != vector_counts:
                raise CanonicalIngestionError("Published vector revision failed cold verification")

            runtime_manifest = _vector_runtime_manifest(
                vector_published, vector_counts, service
            )
            candidates["runtime_manifest"].write_text(
                json.dumps(runtime_manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            index_manifest = json.loads(
                Path(current_paths["index_manifest"]).read_text(encoding="utf-8")
            )
            library = record["library"]
            index_manifest["generated_at"] = datetime.now(timezone.utc).isoformat()
            index_manifest["chunk_count"] = int(index_manifest["chunk_count"]) + len(chunks)
            index_manifest["chunk_counts"][library] = (
                int(index_manifest["chunk_counts"].get(library, 0)) + len(chunks)
            )
            index_manifest["document_counts"][library] = (
                int(index_manifest["document_counts"].get(library, 0)) + 1
            )
            index_manifest["lexical"]["chunks"] = index_manifest["chunk_count"]
            index_manifest["lexical"]["fts_rows"] = index_manifest["chunk_count"]
            index_manifest["vector_counts"] = vector_counts
            index_manifest["cold_vector_counts"] = vector_counts
            index_manifest["evidence_count"] = int(index_manifest["evidence_count"]) + len(
                evidence_rows
            )
            index_manifest["field_counts"][library] = (
                int(index_manifest["field_counts"].get(library, 0)) + field_added
            )
            index_manifest["vector_runtime_path"] = str(vector_published)
            index_manifest["vector_runtime_manifest"] = "vector_runtime_manifest.json"
            index_manifest["embedding_backend"] = runtime_manifest["embedding_backend"]
            index_manifest["embedding_model"] = runtime_manifest["embedding_model"]
            index_manifest["embedding_signature"] = runtime_manifest[
                "embedding_signature"
            ]
            candidates["index_manifest"].write_text(
                json.dumps(index_manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            generation_manifest = {
                "schema_version": 1,
                "generation_id": generation_id,
                "batch_id": batch_id,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "previous_generation_id": str(current_paths["generation_id"]),
                "document_id": record["visible_id"],
                "document_internal_id": record["internal_id"],
                "artifacts": {
                    name: {
                        "path": path.name,
                        "size_bytes": path.stat().st_size,
                        "sha256": _sha256(path),
                    }
                    for name, path in candidates.items()
                },
                "vector_runtime_path": str(vector_published),
                "vector_semantic_sha256": runtime_manifest["semantic_sha256"],
            }
            (generation_building / "generation_manifest.json").write_text(
                json.dumps(generation_manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            transaction.update(
                {
                    "status": "prepared",
                    "record": record,
                    "evidence_records": evidence_rows,
                    "chunk_ids": [item.chunk_id for item in chunks],
                    "index_updated": len(chunks),
                    "doc_id": record["visible_id"],
                    "summary_path": str(final_dir / "summary.md"),
                    "new_vector_runtime": str(vector_published),
                    "derived_generation": derived_generation,
                }
            )
            _write_transaction(transaction_path, transaction)

            final_dir.parent.mkdir(parents=True, exist_ok=True)
            os.replace(staged_package, final_dir)
            package_published = True
            transaction["status"] = "package_published"
            _write_transaction(transaction_path, transaction)

            os.replace(generation_building, generation_published)
            generation_published_flag = True
            transaction["status"] = "generation_published"
            _write_transaction(transaction_path, transaction)

            shutil.copy2(root_manifest, root_manifest_backup)
            refresh_batch_manifest(root)

            db_url = database_url or os.environ.get("SSBR_REGISTRY_DATABASE_URL") or DEFAULT_REGISTRY_URL
            engine = create_db_engine(db_url)
            try:
                with Session(engine) as session, session.begin():
                    registry_result = register_document_revision(
                        session,
                        batch_id=batch_id,
                        record=record,
                        evidence_records=evidence_rows,
                    )
                    write_active_batch_pointer(
                        batch_id=batch_id,
                        batch_root=root,
                        registry_database=str(pointer.get("registry_database") or "ssbr_utf8"),
                        chroma_runtime_path=vector_published,
                        index_generation_id=generation_id,
                        index_generation_path=generation_published,
                    )
                registry_committed = True
            finally:
                engine.dispose()

            derived_index_status = "refreshed"
            derived_index_report: dict[str, Any] = {}
            derived_index_error = ""
            try:
                from scripts.build_derived_index import build_derived_index

                derived_index_report = build_derived_index(root)
            except Exception as derived_exc:
                # The canonical package, primary indexes, active pointer, and
                # registry are already durable.  The secondary index is
                # deliberately fail-open and can be rebuilt independently.
                derived_index_status = "failed"
                derived_index_error = (
                    f"{type(derived_exc).__name__}: {derived_exc}"
                )

            transaction.update(
                {
                    "status": "committed",
                    "registry": registry_result,
                    "derived_index_status": derived_index_status,
                    "derived_index_report": derived_index_report,
                    "derived_index_error": derived_index_error,
                }
            )
            try:
                _write_transaction(transaction_path, transaction)
            except OSError:
                # The active pointer and registry are already durable.  The
                # recovery scan can reconstruct this audit marker later.
                pass
            clear_identifier_cache()
            return {
                "status": "committed",
                "batch_id": batch_id,
                "target_kb": target_kb,
                "doc_id": record["visible_id"],
                "summary_path": str(final_dir / "summary.md"),
                "index_updated": len(chunks),
                "transaction_id": transaction_id,
                "vector_runtime_path": str(vector_published),
                "generation_id": generation_id,
                "idempotent_replay": False,
                "derived_file_count": 12,
                "derived_index_status": derived_index_status,
                "derived_index_report": derived_index_report,
                "derived_index_error": derived_index_error,
            }
        except Exception as exc:
            if registry_committed:
                clear_identifier_cache()
                return {
                    "status": "committed",
                    "batch_id": batch_id,
                    "target_kb": target_kb,
                    "doc_id": str(transaction.get("doc_id") or ""),
                    "summary_path": str(transaction.get("summary_path") or ""),
                    "index_updated": int(transaction.get("index_updated") or 0),
                    "transaction_id": transaction_id,
                    "vector_runtime_path": str(vector_published or ""),
                    "generation_id": generation_id,
                    "idempotent_replay": False,
                }
            rollback_errors: list[str] = []
            try:
                _atomic_bytes(ACTIVE_BATCH_POINTER, pointer_bytes)
            except Exception as rollback_exc:
                rollback_errors.append(f"pointer: {rollback_exc}")
            if root_manifest_backup.is_file():
                try:
                    shutil.copy2(root_manifest_backup, root_manifest)
                except Exception as rollback_exc:
                    rollback_errors.append(f"manifest: {rollback_exc}")
            if package_published and final_dir is not None:
                shutil.rmtree(final_dir, ignore_errors=True)
            if generation_published_flag and generation_published.exists():
                shutil.rmtree(generation_published, ignore_errors=True)
            if vector_published is not None and vector_published.exists():
                failed_vector = vector_published.with_name(vector_published.name + ".failed")
                if not failed_vector.exists():
                    try:
                        os.replace(vector_published, failed_vector)
                    except OSError as rollback_exc:
                        rollback_errors.append(f"vector: {rollback_exc}")
            transaction.update(
                {
                    "status": "recovery_pending" if rollback_errors else "rolled_back",
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                    "rollback_errors": rollback_errors,
                }
            )
            _write_transaction(transaction_path, transaction)
            raise
        finally:
            shutil.rmtree(work_root, ignore_errors=True)
            shutil.rmtree(generation_building, ignore_errors=True)


def verify_active_source_indexes(source_type: str) -> int:
    """Verify a source after a commit; returns zero because updates are atomic."""

    if source_type not in FORMAL_LIBRARIES:
        raise ValueError(f"Unsupported canonical library: {source_type}")
    root = resolve_active_batch_root(require_exists=True)
    pointer = load_active_batch_pointer()
    active_paths = resolve_active_index_paths(
        pointer=pointer, batch_root=root, require_exists=True
    )
    lexical_path = Path(active_paths["lexical"])
    connection = sqlite3.connect(lexical_path)
    try:
        lexical_count = int(
            connection.execute(
                "SELECT count(*) FROM chunks WHERE library = ?", (source_type,)
            ).fetchone()[0]
        )
    finally:
        connection.close()
    vector_counts = _verify_cold_vector_store(
        Path(active_paths["vector"])
    )
    if vector_counts.get(source_type) != lexical_count:
        raise CanonicalIngestionError(
            f"Index mismatch for {source_type}: vector={vector_counts.get(source_type)}, lexical={lexical_count}"
        )
    return 0


__all__ = [
    "CanonicalIngestionError",
    "commit_active_batch_upload",
    "prepare_canonical_package",
    "repair_canonical_alias_mappings",
    "repair_canonical_bilingual_summary",
    "verify_active_source_indexes",
]
