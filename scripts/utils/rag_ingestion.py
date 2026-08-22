"""Strict ingestion contract for SSBR RAG v2 chunks."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

from .rag_v2_models import (
    IngestionManifestSource,
    PreparedChunk,
    RAG_V2_SCHEMA_VERSION,
)


EXTRACTOR_VERSION = "ssbr-rag-ingestion-v2.0"
PAGE_RE = re.compile(r"(?:PDF\s*p\.\d+|p\.\d+|\bpage\s+\d+)", re.IGNORECASE)
NUMBER_RE = re.compile(r"(?<![A-Za-z0-9])-?\d+(?:\.\d+)?\s*(?:MPa|%|phr|wt%|mol%|K|degC|°C|℃)?")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
ADMIN_HEADING_RE = re.compile(
    r"(workflow|todo|change\s*log|prompt|internal\s*note|draft\s*note|admin)",
    re.IGNORECASE,
)


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def content_hash(text: str) -> str:
    return hashlib.sha256(normalize_text(text).encode("utf-8")).hexdigest()


def _extract_title(body: str, sample_id: str, metadata: Dict[str, Any]) -> str:
    for key in ("title", "document_title"):
        if metadata.get(key):
            return str(metadata[key])
    match = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return match.group(1).strip() if match else sample_id


def _split_sections(body: str, title: str) -> List[Tuple[List[str], str]]:
    sections: List[Tuple[List[str], str]] = []
    path = [title]
    lines: List[str] = []
    skip_depth: int | None = None

    def flush() -> None:
        nonlocal lines
        section_text = "\n".join(lines).strip()
        if section_text:
            sections.append((path.copy(), section_text))
        lines = []

    for line in body.splitlines():
        match = HEADING_RE.match(line)
        if match:
            depth = len(match.group(1))
            heading = match.group(2).strip()
            if skip_depth is not None and depth > skip_depth:
                continue
            if skip_depth is not None and depth <= skip_depth:
                skip_depth = None
            if ADMIN_HEADING_RE.search(heading):
                flush()
                skip_depth = depth
                continue
            flush()
            path = path[: max(1, depth - 1)] + [heading]
            lines = [line]
            continue
        if skip_depth is None:
            lines.append(line)

    flush()
    return sections or [([title], body)]


def _paragraph_blocks(text: str) -> List[str]:
    blocks: List[str] = []
    current: List[str] = []
    in_table = False
    for line in text.splitlines():
        stripped = line.strip()
        is_table = stripped.startswith("|") and stripped.endswith("|")
        if is_table:
            in_table = True
            current.append(line)
            continue
        if in_table and stripped:
            current.append(line)
            continue
        if in_table:
            blocks.append("\n".join(current).strip())
            current = []
            in_table = False
        if stripped:
            current.append(line)
        elif current:
            blocks.append("\n".join(current).strip())
            current = []
    if current:
        blocks.append("\n".join(current).strip())
    return [block for block in blocks if block]


def _split_long_section(section_text: str, chunk_size: int, overlap: int) -> List[str]:
    section_text = normalize_text(section_text)
    if len(section_text) <= chunk_size:
        return [section_text] if section_text else []

    blocks = _paragraph_blocks(section_text)
    chunks: List[str] = []
    current = ""
    for block in blocks:
        candidate = f"{current}\n\n{block}".strip() if current else block
        if len(candidate) <= chunk_size or not current:
            current = candidate
            continue
        chunks.append(current)
        tail = current[-overlap:] if overlap > 0 else ""
        current = f"{tail}\n\n{block}".strip() if tail else block
    if current:
        chunks.append(current)
    return chunks


def _stable_chunk_id(
    source_type: str,
    sample_id: str,
    source_file: str,
    section_path: Iterable[str],
    text_hash: str,
) -> str:
    path_part = " > ".join(section_path)
    stable = hashlib.sha1(f"{source_file}|{path_part}|{text_hash}".encode("utf-8")).hexdigest()[:16]
    return f"{source_type}::{sample_id}::chunk-{stable}"


def _metadata_flags(content: str, source_type: str) -> Dict[str, Any]:
    pages = sorted(set(PAGE_RE.findall(content)))
    has_number = bool(NUMBER_RE.search(content))
    table_count = sum(1 for line in content.splitlines() if line.strip().startswith("|"))
    list_count = sum(1 for line in content.splitlines() if re.match(r"^\s*[-*+]\s+", line))
    numeric_ok = True
    if source_type == "thesis" and has_number and not pages:
        numeric_ok = False
    return {
        "evidence_pages": "; ".join(pages),
        "evidence_page_count": len(pages),
        "contains_numeric_claim": has_number,
        "table_line_count": table_count,
        "list_item_count": list_count,
        "numeric_evidence_eligible": numeric_ok,
    }


def prepare_rag_document(
    summary: Dict[str, Any],
    *,
    source_type: str,
    source_label: str,
    knowledge_base: str,
    chunk_mode: str,
    chunk_size: int,
    chunk_overlap: int,
) -> Tuple[List[Dict[str, Any]], Counter]:
    """Prepare one source summary into strict RAG v2 index records."""

    skipped: Counter = Counter()
    body = normalize_text(summary.get("content", ""))
    sample_id = str(summary.get("sample_id") or "")
    source_file = str(summary.get("path") or "")
    source_metadata = dict(summary.get("source_metadata", {}) or {})
    title = _extract_title(body, sample_id, source_metadata)
    if not sample_id or not source_file:
        skipped["missing_identity"] += 1
        return [], skipped
    if len(body) < 50:
        skipped["body_too_short"] += 1
        return [], skipped

    if chunk_mode in {"none", "document", "full"}:
        section_chunks = [([title], body)]
    else:
        section_chunks = []
        for section_path, section_text in _split_sections(body, title):
            for piece in _split_long_section(section_text, chunk_size, chunk_overlap):
                section_chunks.append((section_path, piece))

    seen_hashes: set[str] = set()
    records: List[Dict[str, Any]] = []
    for section_path, text in section_chunks:
        normalized = normalize_text(text)
        if len(normalized) < 20:
            skipped["chunk_too_short"] += 1
            continue
        text_hash = content_hash(normalized)
        if text_hash in seen_hashes:
            skipped["duplicate_chunk"] += 1
            continue
        seen_hashes.add(text_hash)

        chunk_id = _stable_chunk_id(source_type, sample_id, source_file, section_path, text_hash)
        flags = _metadata_flags(normalized, source_type)
        metadata: Dict[str, Any] = {
            "source_file": source_file,
            "source_label": source_label,
            "knowledge_base": knowledge_base,
            "title": str(source_metadata.get("title") or title),
            "document_title": str(source_metadata.get("title") or title),
            "author": str(source_metadata.get("author") or ""),
            "institution": str(source_metadata.get("institution") or ""),
            "degree": str(source_metadata.get("degree") or ""),
            "year": str(source_metadata.get("year") or ""),
            "text_quality": str(source_metadata.get("text_quality") or ""),
            "research_system_count": int(source_metadata.get("research_system_count") or 0),
            "section_heading": section_path[-1] if section_path else title,
            "section_path": " > ".join(section_path),
            "source_hash": summary.get("file_hash", ""),
            "mtime": summary.get("mtime", 0),
            "chunk_mode": chunk_mode,
            "chunk_size": chunk_size,
            "chunk_overlap": chunk_overlap,
            "ingestion_extractor_version": EXTRACTOR_VERSION,
            **flags,
        }
        chunk = PreparedChunk(
            chunk_id=chunk_id,
            source_type=source_type,
            source_file=source_file,
            qualified_id=f"{source_type}::{sample_id}",
            sample_id=sample_id,
            document_title=str(source_metadata.get("title") or title),
            section_path=section_path,
            content=normalized,
            content_hash=text_hash,
            metadata=metadata,
        )
        records.append(chunk.to_index_record())
    return records, skipped


def source_signature(chunks: Iterable[Dict[str, Any]]) -> str:
    parts = [f"{chunk.get('id')}:{chunk.get('hash')}" for chunk in chunks]
    return hashlib.sha256("|".join(sorted(parts)).encode("utf-8")).hexdigest()


def write_source_manifest(
    manifest_path: Path,
    *,
    source_type: str,
    root_dir: Path,
    document_count: int,
    chunks: List[Dict[str, Any]],
    skipped: Counter,
) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    current: Dict[str, Any] = {}
    if manifest_path.exists():
        try:
            current = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            current = {}
    sources = current.get("sources", {})
    record = IngestionManifestSource(
        source_type=source_type,
        root_dir=str(root_dir),
        source_signature=source_signature(chunks),
        document_count=document_count,
        chunk_count=len(chunks),
        skipped_count=sum(skipped.values()),
        extractor_version=EXTRACTOR_VERSION,
        skipped_reasons=dict(skipped),
    )
    sources[source_type] = record.to_dict()
    payload = {
        "schema_version": RAG_V2_SCHEMA_VERSION,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "sources": sources,
    }
    manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
