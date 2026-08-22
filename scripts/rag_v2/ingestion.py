"""Strict RAG v2 corpus preparation for the Chinese SSBR project."""

from __future__ import annotations

import hashlib
import json
import re
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from utils.env import PROJECT_ROOT

from .models import PreparedChunk


SCHEMA_VERSION = "ssbr-rag-v2"
EXTRACTOR_VERSION = "ssbr-rag-v2-ingestion-1"
DEFAULT_MANIFEST_PATH = PROJECT_ROOT / ".cache" / "strict_rag_ingestion_manifest_v2.json"


@dataclass
class SkippedChunk:
    source_file: str
    section_path: List[str]
    reason: str
    content_hash: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "source_file": self.source_file,
            "section_path": self.section_path,
            "reason": self.reason,
            "content_hash": self.content_hash,
        }


@dataclass
class IngestionBuildResult:
    chunks: List[PreparedChunk]
    skipped: List[SkippedChunk]
    manifest: Dict[str, Any]


def normalize_content(text: str) -> str:
    text = (text or "").replace("\ufeff", "")
    text = re.sub(r"[\u2010-\u2015]", "-", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def content_hash(text: str) -> str:
    return hashlib.sha256(normalize_content(text).encode("utf-8")).hexdigest()


def _stable_id(*parts: str, length: int = 24) -> str:
    digest = hashlib.sha256("||".join(parts).encode("utf-8")).hexdigest()
    return digest[:length]


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def _strip_front_matter(text: str) -> Tuple[Dict[str, Any], str]:
    text = text.lstrip("\ufeff")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.DOTALL)
    if not match:
        return {}, text.strip()
    metadata: Dict[str, Any] = {}
    try:
        import yaml

        data = yaml.safe_load(match.group(1))
        if isinstance(data, dict):
            metadata = data
    except Exception:
        metadata = {}
    body = text[match.end():].strip()
    return metadata, body


def _jsonable(value: Any) -> Any:
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_jsonable(item) for item in value]
    return str(value)


def _section_chunks(body: str, document_title: str) -> Iterable[Tuple[List[str], str]]:
    current_path = [document_title]
    current_lines: List[str] = []
    for line in body.splitlines():
        heading = re.match(r"^(#{1,4})\s+(.+?)\s*$", line)
        if heading:
            if current_lines:
                section_text = "\n".join(current_lines).strip()
                if section_text:
                    yield current_path, section_text
            level = len(heading.group(1))
            title = heading.group(2).strip()
            parent = current_path[: max(1, min(level, len(current_path)))]
            current_path = parent[:-1] + [title] if level == 1 else parent + [title]
            current_lines = [line]
        else:
            current_lines.append(line)
    if current_lines:
        section_text = "\n".join(current_lines).strip()
        if section_text:
            yield current_path, section_text


def _document_title(metadata: Dict[str, Any], body: str, fallback: str) -> str:
    for key in ("document_title", "paper_title", "title"):
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    match = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return match.group(1).strip() if match else fallback


def _qualified_id(path: Path, metadata: Dict[str, Any]) -> str:
    for key in ("sample_id", "thesis_id", "qualified_id", "id"):
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    match = re.search(r"(SSBR-\d{3,}|THESIS-[A-Z0-9]+)", str(path), flags=re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return path.stem


def _page_from_text(text: str, metadata: Dict[str, Any]) -> str:
    for key in ("page", "pages", "page_number", "page_evidence"):
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    match = re.search(r"\b(?:p\.|pp\.|page|pages)\s*[:.]?\s*(\d+(?:\s*[-,]\s*\d+)*)", text, flags=re.IGNORECASE)
    return match.group(0) if match else ""


def _is_directory_or_note_only(text: str) -> bool:
    compact = normalize_content(text).lower()
    if len(compact) < 40:
        return True
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return True
    heading_or_link = sum(1 for line in lines if line.startswith("#") or re.fullmatch(r"[-*]\s*\[[^\]]+\]\(.+\)", line))
    return heading_or_link >= max(3, len(lines) - 1)


def _structure_metadata(section_text: str, sequence: int) -> Dict[str, Any]:
    metadata: Dict[str, Any] = {}
    if any(line.strip().startswith("|") for line in section_text.splitlines()):
        metadata["table_id"] = f"table-{sequence}"
    if any(re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", line) for line in section_text.splitlines()):
        metadata["list_id"] = f"list-{sequence}"
    if metadata.get("table_id") or metadata.get("list_id"):
        context_lines = [
            line.strip()
            for line in section_text.splitlines()
            if line.strip() and (line.strip().startswith("|") or re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", line))
        ]
        metadata["row_context"] = context_lines[:12]
    return metadata


def _source_signature(files: Iterable[Path]) -> Dict[str, Any]:
    records = []
    for path in sorted(files, key=lambda item: str(item).lower()):
        stat = path.stat()
        records.append(
            {
                "path": str(path.relative_to(PROJECT_ROOT)) if path.is_relative_to(PROJECT_ROOT) else str(path),
                "size": stat.st_size,
                "mtime": int(stat.st_mtime),
            }
        )
    digest = hashlib.sha256(json.dumps(records, sort_keys=True).encode("utf-8")).hexdigest()
    return {"hash": digest, "files": records}


def discover_source_files(
    journal_dir: Optional[Path] = None,
    thesis_dir: Optional[Path] = None,
    extended_dir: Optional[Path] = None,
) -> List[Tuple[Path, str]]:
    journal_root = Path(journal_dir or PROJECT_ROOT / "dataset" / "interpretations")
    thesis_root = Path(thesis_dir or PROJECT_ROOT / "Thesis")
    include_default_extended = journal_dir is None and thesis_dir is None
    extended_root = Path(extended_dir or PROJECT_ROOT / "Extended")
    files: List[Tuple[Path, str]] = []
    if journal_root.exists():
        files.extend((path, "journal") for path in journal_root.rglob("*.md") if path.is_file())
    if thesis_root.exists():
        files.extend(
            (path, "thesis")
            for path in thesis_root.rglob("*.md")
            if path.is_file() and "chroma" not in {part.lower() for part in path.parts}
        )
    if (extended_dir is not None or include_default_extended) and extended_root.exists():
        files.extend(
            (path, "extended")
            for path in extended_root.rglob("*.md")
            if path.is_file() and "chroma" not in {part.lower() for part in path.parts}
        )
    return files


def prepare_chunks(
    journal_dir: Optional[Path] = None,
    thesis_dir: Optional[Path] = None,
    extended_dir: Optional[Path] = None,
) -> Tuple[List[PreparedChunk], List[SkippedChunk], Dict[str, Any]]:
    chunks: List[PreparedChunk] = []
    skipped: List[SkippedChunk] = []
    seen_hashes: Dict[str, str] = {}
    source_files = discover_source_files(
        journal_dir=journal_dir,
        thesis_dir=thesis_dir,
        extended_dir=extended_dir,
    )
    signature = _source_signature(path for path, _source_type in source_files)

    for path, source_type in source_files:
        raw = _read_text(path)
        metadata, body = _strip_front_matter(raw)
        qualified_id = _qualified_id(path, metadata)
        document_title = _document_title(metadata, body, qualified_id)
        for sequence, (section_path, section_text) in enumerate(_section_chunks(body, document_title), 1):
            normalized = normalize_content(section_text)
            digest = content_hash(section_text)
            if not normalized:
                skipped.append(SkippedChunk(str(path), section_path, "empty chunk", digest))
                continue
            if _is_directory_or_note_only(section_text):
                skipped.append(SkippedChunk(str(path), section_path, "directory or explanatory-only chunk", digest))
                continue
            if digest in seen_hashes:
                skipped.append(SkippedChunk(str(path), section_path, f"duplicate of {seen_hashes[digest]}", digest))
                continue

            section_key = "/".join(section_path)
            chunk_id = f"{source_type}-{_stable_id(source_type, str(path), section_key, digest)}"
            page = _page_from_text(section_text, metadata)
            chunk_metadata = _jsonable(dict(metadata))
            chunk_metadata.update(_structure_metadata(section_text, sequence))
            chunk_metadata.update(
                {
                    "chunk_id": chunk_id,
                    "qualified_id": qualified_id,
                    "source_type": source_type,
                    "source_file": str(path),
                    "document_title": document_title,
                    "section_path": section_path,
                    "section_heading": section_path[-1] if section_path else "",
                    "content_hash": digest,
                    "page": page,
                    "numeric_evidence_eligible": not (source_type == "thesis" and not page),
                    "ingestion_schema_version": SCHEMA_VERSION,
                }
            )
            chunks.append(
                PreparedChunk(
                    chunk_id=chunk_id,
                    source_type=source_type,  # type: ignore[arg-type]
                    source_file=str(path),
                    qualified_id=qualified_id,
                    document_title=document_title,
                    section_path=section_path,
                    content=section_text,
                    content_hash=digest,
                    metadata=chunk_metadata,
                )
            )
            seen_hashes[digest] = chunk_id

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "extractor_version": EXTRACTOR_VERSION,
        "build_time": int(time.time()),
        "source_signature": signature,
        "chunk_count": len(chunks),
        "skipped_count": len(skipped),
        "source_counts": {
            "journal": sum(1 for chunk in chunks if chunk.source_type == "journal"),
            "thesis": sum(1 for chunk in chunks if chunk.source_type == "thesis"),
            "extended": sum(1 for chunk in chunks if chunk.source_type == "extended"),
        },
        "skipped": [item.to_dict() for item in skipped],
    }
    return chunks, skipped, manifest


def build_ingestion_manifest(
    manifest_path: Path = DEFAULT_MANIFEST_PATH,
    *,
    journal_dir: Optional[Path] = None,
    thesis_dir: Optional[Path] = None,
    extended_dir: Optional[Path] = None,
) -> IngestionBuildResult:
    chunks, skipped, manifest = prepare_chunks(
        journal_dir=journal_dir,
        thesis_dir=thesis_dir,
        extended_dir=extended_dir,
    )
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_payload = {
        **manifest,
        "chunks": [chunk.to_dict() for chunk in chunks],
    }
    manifest_path.write_text(json.dumps(manifest_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return IngestionBuildResult(chunks=chunks, skipped=skipped, manifest=manifest)


def load_prepared_chunks(manifest_path: Path = DEFAULT_MANIFEST_PATH) -> List[PreparedChunk]:
    if not manifest_path.exists():
        raise FileNotFoundError(f"RAG v2 ingestion manifest not found: {manifest_path}")
    data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    chunks = []
    for raw in data.get("chunks", []):
        chunks.append(
            PreparedChunk(
                chunk_id=raw["chunk_id"],
                source_type=raw["source_type"],
                source_file=raw["source_file"],
                qualified_id=raw["qualified_id"],
                document_title=raw["document_title"],
                section_path=list(raw.get("section_path") or []),
                content=raw["content"],
                content_hash=raw["content_hash"],
                metadata=dict(raw.get("metadata") or {}),
                ingestion_schema_version=raw.get("ingestion_schema_version", SCHEMA_VERSION),
            )
        )
    return chunks
