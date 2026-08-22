"""Resolve and atomically switch the shared canonical literature batch."""

from __future__ import annotations

import json
import os
import re
import tempfile
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_ROOT = PROJECT_ROOT / "knowledge_base"
ACTIVE_BATCH_POINTER = KNOWLEDGE_BASE_ROOT / "active_batch.json"
FORMAL_LIBRARIES = ("journal", "thesis", "patent")
INDEX_GENERATIONS_DIRNAME = "generations"
_FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---(?:\s*\n|\Z)", re.DOTALL)
_VISIBLE_ID_RE = re.compile(
    r"(?i)(Journal-\d+|Thesis-\d+|Patent-\d+|CN_Thesis-\d+|EN_Thesis-\d+)"
)


def load_active_batch_pointer(path: str | Path = ACTIVE_BATCH_POINTER) -> dict[str, Any]:
    pointer_path = Path(path)
    if not pointer_path.is_file():
        return {}
    value = json.loads(pointer_path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Active batch pointer is not a JSON object: {pointer_path}")
    return value


def resolve_active_batch_root(*, require_exists: bool = False) -> Path:
    override = os.environ.get("SSBR_CANONICAL_BATCH_ROOT", "").strip()
    if override:
        root = Path(override).expanduser().resolve()
    else:
        pointer = load_active_batch_pointer()
        value = str(pointer.get("root") or "").strip()
        if value:
            root = Path(value).expanduser().resolve()
        elif pointer.get("batch_id"):
            root = (KNOWLEDGE_BASE_ROOT / ".staging" / str(pointer["batch_id"])).resolve()
        else:
            root = (KNOWLEDGE_BASE_ROOT / ".inactive").resolve()
    if require_exists:
        if not root.is_dir():
            raise FileNotFoundError(f"Canonical active batch root does not exist: {root}")
        missing = [name for name in FORMAL_LIBRARIES if not (root / name).is_dir()]
        if missing:
            raise FileNotFoundError(
                f"Canonical active batch is missing libraries {missing}: {root}"
            )
    return root


def resolve_active_index_paths(
    *,
    pointer: dict[str, Any] | None = None,
    batch_root: str | Path | None = None,
    require_exists: bool = False,
) -> dict[str, Path | str]:
    """Resolve one immutable canonical index snapshot.

    Schema-v1 pointers do not declare a generation and continue to resolve the
    original fixed files.  Schema-v2 pointers resolve all read-side artifacts
    from the declared generation, so open handles to an older SQLite snapshot
    never have to be replaced on Windows.
    """

    value = dict(pointer) if pointer is not None else load_active_batch_pointer()
    root = (
        Path(batch_root).expanduser().resolve()
        if batch_root is not None
        else resolve_active_batch_root(require_exists=require_exists)
    )
    generation_id = str(value.get("index_generation_id") or "").strip()
    generation_value = str(value.get("index_generation_path") or "").strip()
    if generation_value:
        generation_root = Path(generation_value).expanduser().resolve()
    elif generation_id:
        generation_root = (
            root / "indexes" / INDEX_GENERATIONS_DIRNAME / generation_id
        ).resolve()
    else:
        generation_root = (root / "indexes").resolve()

    vector_value = str(value.get("chroma_runtime_path") or "").strip()
    vector_path = (
        Path(vector_value).expanduser().resolve()
        if vector_value
        else generation_root / "chroma"
    )
    paths: dict[str, Path | str] = {
        "generation_id": generation_id or "legacy-fixed",
        "generation_root": generation_root,
        "lexical": generation_root / "canonical_fts.sqlite3",
        "field": generation_root / "canonical_field.sqlite3",
        "evidence": generation_root / "evidence_records.jsonl",
        "index_manifest": generation_root / "index_manifest.json",
        "runtime_manifest": generation_root / "vector_runtime_manifest.json",
        "vector": vector_path,
    }
    if require_exists:
        missing = [
            name
            for name in ("lexical", "field", "evidence", "index_manifest", "runtime_manifest")
            if not Path(paths[name]).is_file()
        ]
        if missing:
            raise FileNotFoundError(
                f"Canonical index generation {paths['generation_id']} is missing: {missing}"
            )
        if not vector_path.is_dir():
            raise FileNotFoundError(
                f"Canonical vector generation does not exist: {vector_path}"
            )
    return paths


def extract_summary_title(content: str) -> str:
    """Return the declared title from a canonical summary without changing it."""

    text = str(content or "")
    match = _FRONT_MATTER_RE.match(text)
    if match:
        try:
            metadata = yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError:
            metadata = {}
        if isinstance(metadata, dict):
            for key in ("title", "document_title", "paper_title"):
                value = str(metadata.get(key) or "").strip()
                if value:
                    return value
    body = _FRONT_MATTER_RE.sub("", text, count=1)
    heading = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return heading.group(1).strip() if heading else ""


def _normalized_visible_id(identifier: str) -> str:
    value = str(identifier or "").strip()
    match = _VISIBLE_ID_RE.search(value)
    if not match:
        return value
    raw = match.group(1)
    prefix, number = raw.rsplit("-", 1)
    canonical_prefix = {
        "journal": "Journal",
        "thesis": "Thesis",
        "patent": "Patent",
        "cn_thesis": "CN_Thesis",
        "en_thesis": "EN_Thesis",
    }.get(prefix.casefold(), prefix)
    return f"{canonical_prefix}-{number}"


def localized_summary_path(
    source_type: str,
    identifier: str,
    *,
    locale: str,
    batch_root: str | Path | None = None,
    summary_path: str | Path | None = None,
) -> Path | None:
    """Resolve a document to the accepted summary for the requested UI locale."""

    language = "en" if str(locale).lower().startswith("en") else "zh"
    filenames = (
        ("summary_en.md", "summary.md", "summary_zh.md")
        if language == "en"
        else ("summary_zh.md", "summary.md", "summary_en.md")
    )

    if summary_path:
        supplied = Path(summary_path)
        parent = supplied.parent
        for filename in filenames:
            candidate = parent / filename
            if candidate.is_file():
                return candidate

    try:
        root = (
            Path(batch_root).resolve()
            if batch_root is not None
            else resolve_active_batch_root(require_exists=True)
        )
    except (FileNotFoundError, OSError):
        return None

    library = str(source_type or "").strip().lower()
    visible_id = _normalized_visible_id(identifier)
    document_dir: Path | None = None
    if library in FORMAL_LIBRARIES and visible_id:
        direct_dir = root / library / visible_id
        if direct_dir.is_dir():
            document_dir = direct_dir

    if document_dir is None:
        try:
            resolved = resolve_document_identifier(str(identifier or ""), batch_root=root)
        except (FileNotFoundError, OSError):
            resolved = None
        if not resolved and visible_id != str(identifier or "").strip():
            resolved = resolve_document_identifier(visible_id, batch_root=root)
        if not resolved:
            return None
        library, visible_id = resolved
        document_dir = root / library / visible_id

    for filename in filenames:
        candidate = document_dir / filename
        if candidate.is_file():
            return candidate
    return None


@lru_cache(maxsize=1024)
def _summary_title_from_path(path: str, _mtime_ns: int) -> str:
    return extract_summary_title(Path(path).read_text(encoding="utf-8"))


def resolve_localized_document_title(
    fallback_title: str = "",
    *,
    locale: str,
    source_type: str = "",
    identifier: str = "",
    summary_content: str = "",
    summary_path: str | Path | None = None,
    batch_root: str | Path | None = None,
) -> str:
    """Resolve only the user-visible title; retrieval metadata remains untouched."""

    declared = extract_summary_title(summary_content)
    if declared:
        return declared
    path = localized_summary_path(
        source_type,
        identifier,
        locale=locale,
        batch_root=batch_root,
        summary_path=summary_path,
    )
    if path is not None:
        try:
            declared = _summary_title_from_path(str(path), path.stat().st_mtime_ns)
        except OSError:
            declared = ""
        if declared:
            return declared
    return str(fallback_title or "").strip()


def write_active_batch_pointer(
    *,
    batch_id: str,
    batch_root: str | Path,
    registry_database: str = "ssbr_utf8",
    chroma_runtime_path: str | Path | None = None,
    index_generation_id: str = "",
    index_generation_path: str | Path | None = None,
    path: str | Path = ACTIVE_BATCH_POINTER,
) -> Path:
    root = Path(batch_root).resolve()
    missing = [name for name in FORMAL_LIBRARIES if not (root / name).is_dir()]
    generation_id = str(index_generation_id or "").strip()
    generation_root = (
        Path(index_generation_path).expanduser().resolve()
        if index_generation_path is not None
        else (
            root / "indexes" / INDEX_GENERATIONS_DIRNAME / generation_id
            if generation_id
            else root / "indexes"
        ).resolve()
    )
    if missing or not (generation_root / "index_manifest.json").is_file():
        raise ValueError(f"Batch is not cutover-ready; missing libraries/index manifest: {missing}")
    runtime_chroma = (
        Path(chroma_runtime_path).expanduser().resolve()
        if chroma_runtime_path is not None
        else root / "indexes" / "chroma"
    )
    if not runtime_chroma.is_dir():
        raise ValueError(f"Canonical Chroma runtime path does not exist: {runtime_chroma}")
    pointer_path = Path(path)
    pointer_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": 2 if generation_id else 1,
        "batch_id": batch_id,
        "root": str(root),
        "registry_database": registry_database,
        "chroma_runtime_path": str(runtime_chroma),
    }
    if generation_id:
        payload["index_generation_id"] = generation_id
        payload["index_generation_path"] = str(generation_root)
    handle, temporary_name = tempfile.mkstemp(
        prefix=pointer_path.name + ".", suffix=".tmp", dir=pointer_path.parent
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        last_error: OSError | None = None
        for attempt in range(6):
            try:
                os.replace(temporary_name, pointer_path)
                last_error = None
                break
            except OSError as exc:
                last_error = exc
                if attempt >= 5:
                    break
                # The pointer is tiny and readers close it immediately.  A
                # bounded retry absorbs antivirus/editor scans without ever
                # mutating an open SQLite file.
                import time

                time.sleep(0.05 * (2**attempt))
        if last_error is not None:
            raise last_error
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise
    return pointer_path


@lru_cache(maxsize=4096)
def _resolve_document_identifier_cached(
    root_value: str, identifier_casefold: str
) -> tuple[str, str] | None:
    root = Path(root_value)
    for library in FORMAL_LIBRARIES:
        for record_path in sorted((root / library).glob("*/record.json")):
            try:
                record = json.loads(record_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            visible_id = str(record.get("visible_id") or "")
            identifiers = [visible_id]
            identifiers.extend(
                str(item.get("old_id") or "") for item in record.get("aliases", [])
            )
            if library == "patent":
                patent = record.get("patent") or {}
                identifiers.extend(
                    str(patent.get(key) or "")
                    for key in ("publication_number", "application_number")
                )
            if any(value.casefold() == identifier_casefold for value in identifiers if value):
                return library, visible_id
    return None


def resolve_document_identifier(
    identifier: str, *, batch_root: str | Path | None = None
) -> tuple[str, str] | None:
    """Resolve a current visible ID or legacy alias to its canonical library/ID."""

    value = str(identifier or "").strip()
    if not value:
        return None
    root = (
        Path(batch_root).resolve()
        if batch_root is not None
        else resolve_active_batch_root(require_exists=True)
    )
    return _resolve_document_identifier_cached(str(root), value.casefold())


def clear_identifier_cache() -> None:
    _resolve_document_identifier_cached.cache_clear()


__all__ = [
    "ACTIVE_BATCH_POINTER",
    "FORMAL_LIBRARIES",
    "INDEX_GENERATIONS_DIRNAME",
    "extract_summary_title",
    "load_active_batch_pointer",
    "localized_summary_path",
    "resolve_localized_document_title",
    "resolve_document_identifier",
    "clear_identifier_cache",
    "resolve_active_batch_root",
    "resolve_active_index_paths",
    "write_active_batch_pointer",
]
