"""Local Markdown knowledge-base browsing helpers for the SSBR UI."""

from __future__ import annotations

import os
import re
import sqlite3
import sys
from dataclasses import dataclass
from pathlib import Path
from threading import RLock
from typing import Any

import yaml

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.vector_store import get_knowledge_sources


_CJK_RE = re.compile(r"[\u3400-\u9fff]")


def _english_locale() -> bool:
    return os.environ.get("SSBR_LOCALE", "zh").lower().startswith("en")


def _english_safe(value: str, fallback: str) -> str:
    text = str(value or "").strip()
    if not text or _CJK_RE.search(text):
        return fallback
    return text


@dataclass(frozen=True)
class KnowledgeDocument:
    source_type: str
    source_label: str
    doc_id: str
    title: str
    author: str
    year: str
    summary_path: str
    text_quality: str
    updated_at: str
    keywords: list[str]
    document_type: str = ""
    language: str = ""

    @property
    def display_label(self) -> str:
        year = f" ({self.year})" if self.year else ""
        if _english_locale():
            source_label = _english_safe(self.source_label, "Knowledge base")
            title = _english_safe(self.title, "Title unavailable")
        else:
            source_label = self.source_label
            title = self.title or "题名暂缺"
        return f"[{source_label}] {title}{year}"

    def to_row(self) -> list[str]:
        english = _english_locale()
        type_labels = {
            "journal_article": ("期刊论文", "Journal article"),
            "thesis": ("学位论文", "Thesis"),
            "patent": ("专利", "Patent"),
        }
        language_labels = {
            "zh": ("中文", "Chinese"),
            "zh-cn": ("中文", "Chinese"),
            "en": ("英文", "English"),
            "en-us": ("英文", "English"),
        }
        document_type = type_labels.get(
            self.document_type, (self.document_type or self.source_type,) * 2
        )[1 if english else 0]
        source_language = self.language.lower()
        language = language_labels.get(
            source_language, (self.language, self.language)
        )[1 if english else 0]
        return [
            self.doc_id,
            _english_safe(self.title, "Title unavailable") if english else self.title,
            f"{_english_safe(self.source_label, 'Knowledge base') if english else self.source_label} / {document_type}",
            language,
            self.year,
            "View details" if english else "查看详情",
        ]


@dataclass(frozen=True)
class _IndexedDocument:
    document: KnowledgeDocument
    haystack: str


@dataclass(frozen=True)
class _SourceDocumentIndex:
    signature: tuple[tuple[str, int, int], ...]
    entries: tuple[_IndexedDocument, ...]


_DOCUMENT_INDEX_CACHE: dict[str, _SourceDocumentIndex] = {}
_DOCUMENT_INDEX_LOCK = RLock()


def _summary_filename() -> str:
    locale = os.environ.get("SSBR_LOCALE", "zh").strip().lower()
    return "summary_en.md" if locale.startswith("en") else "summary.md"


def _parse_front_matter(content: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", content, flags=re.DOTALL)
    if not match:
        return {}, content
    data = yaml.safe_load(match.group(1)) or {}
    if not isinstance(data, dict):
        data = {}
    return data, content[match.end() :]


def _first_heading(body: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def _as_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        return "、".join(_as_text(item) for item in value if _as_text(item))
    return str(value).strip()


def _as_keywords(value: Any) -> list[str]:
    if isinstance(value, list):
        return [_as_text(item) for item in value if _as_text(item)]
    text = _as_text(value)
    if not text:
        return []
    return [item.strip() for item in re.split(r"[,，、;；]", text) if item.strip()]


def _document_id(source_type: str, metadata: dict[str, Any], fallback: str) -> str:
    keys = {
        "journal": ("visible_id", "sample_id", "document_id", "id"),
        "thesis": ("visible_id", "thesis_id", "sample_id", "document_id"),
        "patent": (
            "visible_id",
            "publication_number",
            "sample_id",
            "document_id",
        ),
    }.get(source_type, ("visible_id", "sample_id", "thesis_id", "document_id"))
    for key in keys:
        value = _as_text(metadata.get(key))
        if value:
            return value
    return fallback


def _document_title(metadata: dict[str, Any], body: str, fallback: str) -> str:
    for key in ("title", "paper_title", "document_title", "polymer_type"):
        value = _as_text(metadata.get(key))
        if value:
            return value
    return _first_heading(body) or fallback


def _file_signature(path: Path) -> tuple[str, int, int]:
    try:
        stat = path.stat()
    except OSError:
        return str(path), -1, -1
    return str(path), stat.st_mtime_ns, stat.st_size


def _active_visible_ids(source_type: str, source) -> set[str] | None:
    """Return the document IDs visible in the active immutable generation.

    Non-canonical/test sources return ``None`` and keep the legacy directory
    scan.  Canonical packages published before the pointer switch are thereby
    invisible instead of appearing as a partially indexed document.
    """

    try:
        from canonical_library import resolve_active_batch_root, resolve_active_index_paths

        batch_root = resolve_active_batch_root(require_exists=True)
        if source.root_dir.resolve().parent != batch_root.resolve():
            return None
        lexical_path = Path(resolve_active_index_paths()["lexical"])
        connection = sqlite3.connect(
            f"{lexical_path.resolve().as_uri()}?mode=ro", uri=True, timeout=10
        )
        try:
            return {
                str(row[0])
                for row in connection.execute(
                    "SELECT DISTINCT visible_id FROM chunks WHERE library = ?",
                    (source_type,),
                ).fetchall()
            }
        finally:
            connection.close()
    except (ImportError, OSError, sqlite3.Error, FileNotFoundError):
        return None


def _source_snapshot(source_type: str, source) -> tuple[tuple[Path, ...], tuple[tuple[str, int, int], ...]]:
    if not source.root_dir.exists():
        summary_paths: tuple[Path, ...] = ()
    else:
        visible_ids = _active_visible_ids(source_type, source)
        summary_paths = tuple(
            path
            for path in sorted(source.root_dir.glob(f"*/{_summary_filename()}"))
            if path.is_file() and (visible_ids is None or path.parent.name in visible_ids)
        )
    return summary_paths, tuple(_file_signature(path) for path in summary_paths)


def _build_source_index(
    source_type: str,
    source,
    summary_paths: tuple[Path, ...],
    signature: tuple[tuple[str, int, int], ...],
) -> _SourceDocumentIndex:
    entries: list[_IndexedDocument] = []
    for path in summary_paths:
        try:
            content = path.read_text(encoding="utf-8")
        except OSError:
            continue
        metadata, body = _parse_front_matter(content)
        doc_id = _document_id(source_type, metadata, path.parent.name)
        document = KnowledgeDocument(
            source_type=source_type,
            source_label=source.source_label,
            doc_id=doc_id,
            title=_document_title(metadata, body, doc_id),
            author=_as_text(
                metadata.get("author")
                or metadata.get("authors")
                or metadata.get("inventors")
            ),
            year=_as_text(metadata.get("year")),
            summary_path=str(path),
            text_quality=_as_text(metadata.get("text_quality")),
            updated_at=_as_text(metadata.get("updated_at") or metadata.get("created_at")),
            keywords=_as_keywords(metadata.get("keywords")),
            document_type=_as_text(metadata.get("document_type")),
            language=_as_text(metadata.get("language")),
        )
        haystack = "\n".join(
            [
                document.source_label,
                document.doc_id,
                document.title,
                document.author,
                document.year,
                document.document_type,
                document.language,
                " ".join(document.keywords),
                content[:8000],
            ]
        ).lower()
        entries.append(_IndexedDocument(document=document, haystack=haystack))
    return _SourceDocumentIndex(signature=signature, entries=tuple(entries))


def _get_source_index(source_type: str, source) -> _SourceDocumentIndex:
    summary_paths, signature = _source_snapshot(source_type, source)
    cache_key = f"{_summary_filename()}:{source_type}"
    with _DOCUMENT_INDEX_LOCK:
        cached = _DOCUMENT_INDEX_CACHE.get(cache_key)
        if cached is not None and cached.signature == signature:
            return cached
        built = _build_source_index(source_type, source, summary_paths, signature)
        _DOCUMENT_INDEX_CACHE[cache_key] = built
        return built


def clear_document_cache(source_type: str | None = None) -> None:
    """Invalidate cached document metadata for one source or every source."""

    with _DOCUMENT_INDEX_LOCK:
        if source_type is None:
            _DOCUMENT_INDEX_CACHE.clear()
        else:
            for key in list(_DOCUMENT_INDEX_CACHE):
                if key.endswith(f":{source_type}"):
                    _DOCUMENT_INDEX_CACHE.pop(key, None)


def list_documents(
    source_type: str | None = None,
    query: str | None = None,
) -> list[KnowledgeDocument]:
    """Return all local Markdown summaries, optionally filtered by source/query."""

    terms = [term.lower() for term in re.split(r"\s+", query or "") if term.strip()]
    documents: list[KnowledgeDocument] = []
    sources = get_knowledge_sources()
    selected = [source_type] if source_type else list(sources)
    for name in selected:
        source = sources.get(name)
        if source is None:
            continue
        index = _get_source_index(name, source)
        for entry in index.entries:
            if terms and not all(term in entry.haystack for term in terms):
                continue
            documents.append(entry.document)
    return documents


def document_choices(source_type: str | None = None, query: str | None = None) -> list[tuple[str, str]]:
    choices = []
    for document in list_documents(source_type=source_type, query=query):
        value = f"{document.source_type}::{document.doc_id}"
        choices.append((document.display_label, value))
    return choices


def read_document(source_type: str, doc_id: str) -> str:
    for document in list_documents(source_type=source_type):
        if document.doc_id == doc_id:
            return Path(document.summary_path).read_text(encoding="utf-8")
    raise FileNotFoundError(f"Document not found: {source_type}::{doc_id}")


def read_document_by_key(selection: str) -> str:
    if not selection or "::" not in selection:
        return ""
    source_type, doc_id = selection.split("::", 1)
    return read_document(source_type, doc_id)


def document_asset_by_key(selection: str, relative_path: str) -> str:
    """Resolve a package asset for an exact document selection.

    The selection is matched against the canonical document index first, so a
    caller cannot use a crafted document key to traverse the filesystem.
    """

    if not selection or "::" not in selection:
        return ""
    if Path(relative_path).name != relative_path or relative_path in {".", ".."}:
        return ""
    source_type, doc_id = selection.split("::", 1)
    for document in list_documents(source_type=source_type):
        if document.doc_id != doc_id:
            continue
        candidate = Path(document.summary_path).resolve().parent / relative_path
        return str(candidate) if candidate.is_file() else ""
    return ""


