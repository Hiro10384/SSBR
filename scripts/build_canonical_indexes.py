"""Build fresh lexical, vector, and evidence indexes for a canonical batch."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import chromadb
import numpy as np
from chromadb.config import Settings

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_ROOT = PROJECT_ROOT / "scripts"
for value in (PROJECT_ROOT, SCRIPTS_ROOT):
    if str(value) not in sys.path:
        sys.path.insert(0, str(value))

from utils.embedding import get_embedding_service
from utils.field_index import FieldIndex


FORMAL_LIBRARIES = ("journal", "thesis", "patent")
COLLECTIONS = {
    "journal": "ssbr_journal_canonical_v1",
    "thesis": "ssbr_thesis_canonical_v1",
    "patent": "ssbr_patent_canonical_v1",
}
PAGE_RE = re.compile(
    r"<!--\s*PDF_PAGE:(?P<page>\d+)\s*-->\s*"
    r"(?:##\s*PDF\s+p\.?(?P=page)\s*)?"
    r"(?P<content>.*?)(?=<!--\s*PDF_PAGE:\d+\s*-->|\Z)",
    re.DOTALL | re.IGNORECASE,
)


@dataclass(frozen=True)
class CanonicalChunk:
    chunk_id: str
    internal_id: str
    visible_id: str
    library: str
    document_type: str
    language: str
    title: str
    author: str
    year: int | None
    page_number: int
    section: str
    chunk_sequence: int
    content: str
    content_sha256: str
    source_locator: str
    package_path: str
    migration_batch_id: str


def _split_text(text: str, *, max_chars: int, overlap: int = 300) -> list[str]:
    value = text.strip()
    if not value:
        return []
    if len(value) <= max_chars:
        return [value]
    chunks: list[str] = []
    start = 0
    while start < len(value):
        end = min(start + max_chars, len(value))
        if end < len(value):
            boundary = max(value.rfind("\n", start, end), value.rfind("。", start, end))
            if boundary > start + max_chars // 2:
                end = boundary + 1
        piece = value[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(value):
            break
        start = max(start + 1, end - min(overlap, max_chars // 4))
    return chunks


def _load_record(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Canonical record is not a JSON object: {path}")
    return value


def load_canonical_chunks(
    batch_root: str | Path,
    *,
    max_chunk_chars: int = 6000,
) -> list[CanonicalChunk]:
    root = Path(batch_root).resolve()
    chunks: list[CanonicalChunk] = []
    for library in FORMAL_LIBRARIES:
        library_root = root / library
        if not library_root.exists():
            continue
        for record_path in sorted(library_root.glob("*/record.json")):
            record = _load_record(record_path)
            if record.get("quality_status") != "accepted":
                continue
            if record.get("library") != library:
                raise ValueError(f"Library/path mismatch: {record_path}")
            visible_id = str(record.get("visible_id") or "")
            if not visible_id:
                raise ValueError(f"Accepted record has no visible ID: {record_path}")
            full_text_path = record_path.parent / "full_text.md"
            if not full_text_path.is_file():
                raise FileNotFoundError(f"Accepted record has no full_text.md: {record_path.parent}")
            full_text = full_text_path.read_text(encoding="utf-8")
            page_matches = list(PAGE_RE.finditer(full_text))
            if not page_matches:
                raise ValueError(f"No page locators found in {full_text_path}")
            global_sequence = 0
            for match in page_matches:
                page_number = int(match.group("page"))
                pieces = _split_text(
                    match.group("content"), max_chars=max_chunk_chars
                )
                for page_sequence, content in enumerate(pieces):
                    chunk_id = f"{visible_id}::p{page_number:04d}::c{page_sequence:02d}"
                    relative = full_text_path.relative_to(root).as_posix()
                    chunks.append(
                        CanonicalChunk(
                            chunk_id=chunk_id,
                            internal_id=str(record["internal_id"]),
                            visible_id=visible_id,
                            library=library,
                            document_type=str(record["document_type"]),
                            language=str(record.get("language") or "unknown"),
                            title=str(record.get("title") or visible_id),
                            author=str(record.get("author") or ""),
                            year=record.get("year"),
                            page_number=page_number,
                            section=f"PDF p.{page_number}",
                            chunk_sequence=global_sequence,
                            content=content,
                            content_sha256=hashlib.sha256(content.encode("utf-8")).hexdigest(),
                            source_locator=f"{relative}#PDF_PAGE:{page_number}",
                            package_path=str(record_path.parent.resolve()),
                            migration_batch_id=str(record.get("migration_batch_id") or ""),
                        )
                    )
                    global_sequence += 1
    chunks.sort(key=lambda item: (item.library, item.visible_id, item.chunk_sequence))
    if len({chunk.chunk_id for chunk in chunks}) != len(chunks):
        raise RuntimeError("Canonical chunk IDs are not unique")
    return chunks


def build_lexical_index(chunks: Iterable[CanonicalChunk], path: Path) -> dict[str, int]:
    values = list(chunks)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"Lexical index already exists: {path}")
    connection = sqlite3.connect(path)
    try:
        connection.executescript(
            """
            PRAGMA journal_mode=WAL;
            PRAGMA synchronous=FULL;
            CREATE TABLE chunks (
                chunk_id TEXT PRIMARY KEY,
                internal_id TEXT NOT NULL,
                visible_id TEXT NOT NULL,
                library TEXT NOT NULL CHECK (library IN ('journal','thesis','patent')),
                document_type TEXT NOT NULL,
                language TEXT NOT NULL,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER,
                page_number INTEGER NOT NULL,
                section TEXT NOT NULL,
                chunk_sequence INTEGER NOT NULL,
                content TEXT NOT NULL,
                content_sha256 TEXT NOT NULL,
                source_locator TEXT NOT NULL,
                package_path TEXT NOT NULL,
                migration_batch_id TEXT NOT NULL
            );
            CREATE INDEX ix_chunks_library_visible ON chunks(library, visible_id);
            CREATE INDEX ix_chunks_document_page ON chunks(internal_id, page_number, chunk_sequence);
            CREATE VIRTUAL TABLE chunks_fts USING fts5(
                chunk_id UNINDEXED, visible_id, title, author, content,
                tokenize='unicode61 remove_diacritics 2'
            );
            """
        )
        chunk_rows = [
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
            for item in values
        ]
        connection.executemany(
            "INSERT INTO chunks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", chunk_rows
        )
        connection.executemany(
            "INSERT INTO chunks_fts(chunk_id, visible_id, title, author, content) "
            "VALUES (?,?,?,?,?)",
            [
                (item.chunk_id, item.visible_id, item.title, item.author, item.content)
                for item in values
            ],
        )
        connection.commit()
        count = connection.execute("SELECT count(*) FROM chunks").fetchone()[0]
        fts_count = connection.execute("SELECT count(*) FROM chunks_fts").fetchone()[0]
    finally:
        connection.close()
    if count != len(values) or fts_count != len(values):
        raise RuntimeError("Lexical index row-count validation failed")
    return {"chunks": count, "fts_rows": fts_count}


def _field_chunks(chunks: Iterable[CanonicalChunk]) -> dict[str, list[dict[str, Any]]]:
    output: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for item in chunks:
        qualified_id = f"{item.library}::{item.visible_id}"
        output[item.library].append(
            {
                "id": item.chunk_id,
                "sample_id": item.visible_id,
                "path": item.source_locator,
                "content": f"PDF p.{item.page_number}\n{item.content}",
                "hash": item.content_sha256,
                "metadata": {
                    "chunk_id": item.chunk_id,
                    "sample_id": item.visible_id,
                    "entity_id": item.visible_id,
                    "qualified_id": qualified_id,
                    "source_type": item.library,
                    "source_file": item.source_locator,
                    "source_locator": item.source_locator,
                    "document_title": item.title,
                    "title": item.title,
                    "section_heading": item.section,
                    "page_number": item.page_number,
                    "language": item.language,
                    "document_type": item.document_type,
                },
            }
        )
    return output


def build_field_index(
    chunks: Iterable[CanonicalChunk], path: Path
) -> dict[str, int]:
    if path.exists():
        raise FileExistsError(f"Field index already exists: {path}")
    grouped = _field_chunks(chunks)
    index = FieldIndex(path)
    try:
        counts = {
            library: index.rebuild_source(library, grouped.get(library, []))
            for library in FORMAL_LIBRARIES
        }
    finally:
        connection = getattr(index._local, "conn", None)
        if connection is not None:
            connection.close()
    return counts


def _chroma_metadata(chunk: CanonicalChunk, embedding_service: Any) -> dict[str, Any]:
    return {
        "internal_id": chunk.internal_id,
        "visible_id": chunk.visible_id,
        "library": chunk.library,
        "document_type": chunk.document_type,
        "language": chunk.language,
        "title": chunk.title,
        "author": chunk.author,
        "year": int(chunk.year or 0),
        "page_number": chunk.page_number,
        "section": chunk.section,
        "chunk_sequence": chunk.chunk_sequence,
        "source_locator": chunk.source_locator,
        "content_sha256": chunk.content_sha256,
        "migration_batch_id": chunk.migration_batch_id,
        "quality_status": "accepted",
        "embedding_backend": str(getattr(embedding_service, "backend", "")),
        "embedding_model": str(getattr(embedding_service, "model", "")),
        "embedding_signature": str(embedding_service.embedding_signature()),
    }


def build_vector_indexes(
    chunks: Iterable[CanonicalChunk],
    persist_dir: Path,
    *,
    upsert_batch_size: int = 32,
    embedding_attempts: int = 4,
) -> dict[str, int]:
    values = list(chunks)
    if persist_dir.exists():
        raise FileExistsError(f"Vector index already exists: {persist_dir}")
    persist_dir.mkdir(parents=True)
    service = get_embedding_service()
    if not service.is_available():
        raise RuntimeError("Configured embedding backend is unavailable")
    client = chromadb.PersistentClient(
        path=str(persist_dir), settings=Settings(anonymized_telemetry=False, allow_reset=False)
    )
    counts: dict[str, int] = {}
    try:
        for library in FORMAL_LIBRARIES:
            source_chunks = [item for item in values if item.library == library]
            collection = client.get_or_create_collection(
                COLLECTIONS[library], metadata={"hnsw:space": "cosine"}
            )
            for start in range(0, len(source_chunks), upsert_batch_size):
                batch = source_chunks[start : start + upsert_batch_size]
                last_error: Exception | None = None
                embeddings: list[list[float]] = []
                for attempt in range(1, max(1, embedding_attempts) + 1):
                    try:
                        embeddings = service.embed_batch([item.content for item in batch])
                        last_error = None
                        break
                    except Exception as exc:
                        last_error = exc
                        if attempt >= max(1, embedding_attempts):
                            break
                        delay = min(30, 2 ** attempt)
                        print(
                            f"embedding retry {attempt}/{embedding_attempts - 1} "
                            f"for {library} batch {start}: {type(exc).__name__}; "
                            f"waiting {delay}s",
                            flush=True,
                        )
                        time.sleep(delay)
                if last_error is not None:
                    raise RuntimeError(
                        f"Embedding failed for {library} batch starting at {start} "
                        f"after {embedding_attempts} attempts"
                    ) from last_error
                if len(embeddings) != len(batch):
                    raise RuntimeError(
                        f"Embedding count mismatch for {library}: {len(embeddings)} != {len(batch)}"
                    )
                collection.upsert(
                    ids=[item.chunk_id for item in batch],
                    documents=[item.content for item in batch],
                    embeddings=embeddings,
                    metadatas=[_chroma_metadata(item, service) for item in batch],
                )
                print(
                    f"vector {library}: {min(start + len(batch), len(source_chunks))}/"
                    f"{len(source_chunks)}",
                    flush=True,
                )
            counts[library] = collection.count()
            if counts[library] != len(source_chunks):
                raise RuntimeError(
                    f"Vector count mismatch for {library}: {counts[library]} != {len(source_chunks)}"
                )
    finally:
        client.close()
    return counts


def _evidence_rows(chunks: Iterable[CanonicalChunk]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for chunk in chunks:
        evidence_id = "ev-" + hashlib.sha256(
            f"{chunk.internal_id}\0{chunk.chunk_id}".encode("utf-8")
        ).hexdigest()[:48]
        rows.append(
            {
                "evidence_id": evidence_id,
                "internal_id": chunk.internal_id,
                "chunk_id": chunk.chunk_id,
                "page_number": chunk.page_number,
                "section": chunk.section,
                "chunk_sequence": chunk.chunk_sequence,
                "source_locator": chunk.source_locator,
                "content_sha256": chunk.content_sha256,
                "metadata": {
                    "visible_id": chunk.visible_id,
                    "library": chunk.library,
                    "language": chunk.language,
                    "title": chunk.title,
                },
            }
        )
    return rows


def refresh_batch_manifest(batch_root: str | Path) -> dict[str, int]:
    """Atomically refresh the batch manifest after derived indexes are published."""

    root = Path(batch_root).resolve()
    manifest_path = root / "manifest.json"
    rows: list[dict[str, Any]] = []
    total_bytes = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path == manifest_path:
            continue
        relative_path = path.relative_to(root).as_posix()
        if relative_path.startswith(".indexes.building/"):
            continue
        size_bytes = path.stat().st_size
        rows.append(
            {
                "path": relative_path,
                "size_bytes": size_bytes,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
        )
        total_bytes += size_bytes
    temporary_path = manifest_path.with_suffix(".json.tmp")
    temporary_path.write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    os.replace(temporary_path, manifest_path)
    return {"manifest_file_count": len(rows), "manifest_total_bytes": total_bytes}


def add_canonical_field_index(batch_root: str | Path) -> dict[str, Any]:
    """Add the deterministic field index to an unactivated staged batch."""

    root = Path(batch_root).resolve()
    pointer_path = PROJECT_ROOT / "knowledge_base" / "active_batch.json"
    if pointer_path.is_file():
        pointer = json.loads(pointer_path.read_text(encoding="utf-8"))
        active_root = Path(str(pointer.get("root") or "")).resolve()
        if active_root == root:
            raise RuntimeError("Refusing to mutate the active canonical batch")
    index_root = root / "indexes"
    manifest_path = index_root / "index_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Canonical index manifest is missing: {manifest_path}")
    target = index_root / "canonical_field.sqlite3"
    if target.exists():
        raise FileExistsError(f"Canonical field index already exists: {target}")
    temporary = index_root / ".canonical_field.sqlite3.building"
    temporary.unlink(missing_ok=True)
    chunks = load_canonical_chunks(root)
    try:
        counts = build_field_index(chunks, temporary)
        os.replace(temporary, target)
        report = json.loads(manifest_path.read_text(encoding="utf-8"))
        report["field_counts"] = counts
        report["field_index"] = target.name
        temp_manifest = manifest_path.with_suffix(".json.tmp")
        temp_manifest.write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        os.replace(temp_manifest, manifest_path)
        manifest_stats = refresh_batch_manifest(root)
        return {"field_counts": counts, **manifest_stats}
    except Exception:
        temporary.unlink(missing_ok=True)
        raise


def _verify_cold_vector_store(persist_dir: Path) -> dict[str, int]:
    verification_code = """
import chromadb, json, sys
from chromadb.config import Settings
collections = json.loads(sys.argv[2])
client = chromadb.PersistentClient(
    path=sys.argv[1],
    settings=Settings(anonymized_telemetry=False, allow_reset=False),
)
try:
    print(json.dumps({key: client.get_collection(name).count() for key, name in collections.items()}))
finally:
    client.close()
"""
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            verification_code,
            str(persist_dir.resolve()),
            json.dumps(COLLECTIONS),
        ],
        cwd=str(Path.home()),
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return {key: int(value) for key, value in json.loads(result.stdout.strip()).items()}


def chroma_semantic_sha256(persist_dir: str | Path) -> str:
    """Hash collection metadata and the actual embedding vectors.

    Opening a persistent Chroma store updates SQLite bookkeeping bytes even for
    a read-only count check.  Small HNSW indexes also rewrite ``data_level0``
    and ``length`` housekeeping bytes on every cold open.  Raw hashes therefore
    cannot be used for those files.  This digest covers stable collection and
    document metadata from SQLite plus every stored float32 embedding, ordered
    by collection and embedding ID.
    """

    persist_path = Path(persist_dir).resolve()
    path = persist_path / "chroma.sqlite3"
    connection = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
    digest = hashlib.sha256()
    try:
        queries = (
            """
            SELECT name, dimension, config_json_str, schema_str
            FROM collections ORDER BY name
            """,
            """
            SELECT c.name, m.key, m.str_value, m.int_value, m.float_value, m.bool_value
            FROM collection_metadata m
            JOIN collections c ON c.id = m.collection_id
            ORDER BY c.name, m.key
            """,
            """
            SELECT c.name, e.embedding_id, m.key, m.string_value,
                   m.int_value, m.float_value, m.bool_value
            FROM embeddings e
            JOIN segments s ON s.id = e.segment_id
            JOIN collections c ON c.id = s.collection
            LEFT JOIN embedding_metadata m ON m.id = e.id
            ORDER BY c.name, e.embedding_id, m.key
            """,
        )
        for query in queries:
            for row in connection.execute(query):
                digest.update(
                    (json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode(
                        "utf-8"
                    )
                )
    finally:
        connection.close()

    client = chromadb.PersistentClient(
        path=str(persist_path),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        for library, collection_name in sorted(COLLECTIONS.items()):
            collection = client.get_collection(collection_name)
            count = collection.count()
            digest.update(
                f"collection:{library}:{collection_name}:{count}\n".encode("utf-8")
            )
            vectors: list[tuple[str, Any]] = []
            for offset in range(0, count, 256):
                result = collection.get(
                    limit=min(256, count - offset),
                    offset=offset,
                    include=["embeddings"],
                )
                ids = [str(value) for value in result.get("ids") or []]
                embeddings = result.get("embeddings")
                if embeddings is None or len(ids) != len(embeddings):
                    raise RuntimeError(
                        f"Cannot read stable embeddings for {collection_name}"
                    )
                vectors.extend(zip(ids, embeddings))
            if len(vectors) != count:
                raise RuntimeError(
                    f"Embedding count mismatch for {collection_name}: "
                    f"{len(vectors)} != {count}"
                )
            for embedding_id, embedding in sorted(vectors, key=lambda item: item[0]):
                values = np.asarray(embedding, dtype="<f4")
                digest.update(
                    f"embedding:{collection_name}:{embedding_id}:{values.size}\n".encode(
                        "utf-8"
                    )
                )
                digest.update(values.tobytes(order="C"))
    finally:
        client.close()
    return digest.hexdigest()


def vector_file_hash_policy(relative_path: str | Path) -> str | None:
    """Return the validation policy for Chroma files mutated by cold reads."""

    path = Path(relative_path)
    if path.name in {"chroma.sqlite3", "data_level0.bin", "length.bin"}:
        return "semantic"
    return None


def refresh_external_vector_runtime_manifest(
    batch_root: str | Path,
    output_dir: str | Path,
    *,
    verified_counts: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Rebuild vector manifests after a cold semantic verification."""

    root = Path(batch_root).resolve()
    target = Path(output_dir).expanduser().resolve()
    if not target.is_dir():
        raise FileNotFoundError(f"External vector index does not exist: {target}")
    counts = verified_counts or _verify_cold_vector_store(target)
    index_manifest_path = root / "indexes" / "index_manifest.json"
    index_manifest = json.loads(index_manifest_path.read_text(encoding="utf-8"))
    expected = {
        key: int(value) for key, value in index_manifest["chunk_counts"].items()
    }
    if counts != expected:
        raise RuntimeError(
            f"External vector counts do not match the canonical chunks: {counts} != {expected}"
        )

    files: list[dict[str, Any]] = []
    for path in sorted(target.rglob("*")):
        if not path.is_file():
            continue
        relative_path = path.relative_to(target).as_posix()
        item = {
            "path": relative_path,
            "size_bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        policy = vector_file_hash_policy(relative_path)
        if policy:
            item["hash_policy"] = policy
        files.append(item)

    embedding_service = get_embedding_service()
    runtime_manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "runtime_path": str(target),
        "collection_names": COLLECTIONS,
        "vector_counts": counts,
        "embedding_backend": str(embedding_service.backend),
        "embedding_model": str(
            embedding_service.local_model_name
            if embedding_service.backend == "local"
            else embedding_service.model
        ),
        "embedding_signature": embedding_service.embedding_signature(),
        "semantic_sha256": chroma_semantic_sha256(target),
        "semantic_hash_scope": "collection_metadata+document_metadata+float32_embeddings",
        "file_count": len(files),
        "total_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }
    runtime_manifest_path = root / "indexes" / "vector_runtime_manifest.json"
    runtime_manifest_path.write_text(
        json.dumps(runtime_manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    index_manifest["vector_counts"] = counts
    index_manifest["cold_vector_counts"] = counts
    index_manifest["vector_runtime_path"] = str(target)
    index_manifest["vector_runtime_manifest"] = runtime_manifest_path.name
    index_manifest["embedding_backend"] = runtime_manifest["embedding_backend"]
    index_manifest["embedding_model"] = runtime_manifest["embedding_model"]
    index_manifest["embedding_signature"] = runtime_manifest["embedding_signature"]
    index_manifest_path.write_text(
        json.dumps(index_manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    manifest_stats = refresh_batch_manifest(root)
    return {**runtime_manifest, **manifest_stats}


def build_external_vector_indexes(
    batch_root: str | Path,
    output_dir: str | Path,
    *,
    vector_batch_size: int = 32,
) -> dict[str, Any]:
    """Build a cold-reopenable Chroma store at an ASCII-safe runtime path."""

    root = Path(batch_root).resolve()
    target = Path(output_dir).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise FileExistsError(f"External vector index already exists: {target}")
    building = target.with_name(target.name + ".building")
    if building.exists():
        raise FileExistsError(f"External vector build workspace already exists: {building}")
    failure_marker = root / "EXTERNAL_VECTOR_BUILD_FAILED.json"
    failure_marker.unlink(missing_ok=True)
    chunks = load_canonical_chunks(root)
    expected = Counter(item.library for item in chunks)
    try:
        counts = build_vector_indexes(
            chunks, building, upsert_batch_size=max(1, vector_batch_size)
        )
        cold_building_counts = _verify_cold_vector_store(building)
        if cold_building_counts != counts:
            raise RuntimeError(
                f"Cold vector count mismatch before publish: {cold_building_counts} != {counts}"
            )
        os.replace(building, target)
        cold_published_counts = _verify_cold_vector_store(target)
        if cold_published_counts != counts or counts != dict(expected):
            raise RuntimeError(
                f"Published vector count mismatch: {cold_published_counts} != {dict(expected)}"
            )
        return refresh_external_vector_runtime_manifest(
            root,
            target,
            verified_counts=cold_published_counts,
        )
    except Exception as exc:
        shutil.rmtree(building, ignore_errors=True)
        failure_marker.write_text(
            json.dumps(
                {
                    "failed_at": datetime.now(timezone.utc).isoformat(),
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                    "output_dir": str(target),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        raise


def build_indexes(
    batch_root: str | Path,
    *,
    max_chunk_chars: int = 6000,
    skip_vectors: bool = False,
    vector_batch_size: int = 32,
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    index_root = root / "indexes"
    if index_root.exists():
        raise FileExistsError(f"Index staging already exists and is immutable: {index_root}")
    building_root = root / ".indexes.building"
    if building_root.exists():
        raise FileExistsError(f"Incomplete index workspace already exists: {building_root}")
    failure_marker = root / "INDEX_BUILD_FAILED.json"
    failure_marker.unlink(missing_ok=True)
    building_root.mkdir()
    try:
        chunks = load_canonical_chunks(root, max_chunk_chars=max_chunk_chars)
        if not chunks:
            raise RuntimeError("No accepted canonical chunks were discovered")
        lexical = build_lexical_index(chunks, building_root / "canonical_fts.sqlite3")
        field_counts = build_field_index(
            chunks, building_root / "canonical_field.sqlite3"
        )
        evidence = _evidence_rows(chunks)
        evidence_path = building_root / "evidence_records.jsonl"
        evidence_path.write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in evidence),
            encoding="utf-8",
        )
        vector_counts = (
            {}
            if skip_vectors
            else build_vector_indexes(
                chunks,
                building_root / "chroma",
                upsert_batch_size=max(1, vector_batch_size),
            )
        )
        if not skip_vectors:
            cold_vector_counts = _verify_cold_vector_store(building_root / "chroma")
            if cold_vector_counts != vector_counts:
                raise RuntimeError(
                    f"Cold vector reopen mismatch: {cold_vector_counts} != {vector_counts}"
                )
        else:
            cold_vector_counts = {}
        chunk_counts = Counter(item.library for item in chunks)
        document_counts = {
            library: len({item.visible_id for item in chunks if item.library == library})
            for library in FORMAL_LIBRARIES
        }
        report = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "batch_root": str(root),
            "chunk_count": len(chunks),
            "chunk_counts": dict(sorted(chunk_counts.items())),
            "document_counts": document_counts,
            "lexical": lexical,
            "field_counts": field_counts,
            "field_index": "canonical_field.sqlite3",
            "vector_counts": vector_counts,
            "cold_vector_counts": cold_vector_counts,
            "collection_names": COLLECTIONS,
            "evidence_count": len(evidence),
            "admin_or_quarantine_chunks": sum(
                any(marker in item.content for marker in ("TEMPLATE", "INDEX.md"))
                or "quarantine" in item.source_locator
                for item in chunks
            ),
        }
        if report["admin_or_quarantine_chunks"]:
            raise RuntimeError(
                "Administrative or quarantined content reached the canonical index"
            )
        (building_root / "index_manifest.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        os.replace(building_root, index_root)
        manifest_stats = refresh_batch_manifest(root)
        return {**report, **manifest_stats}
    except Exception as exc:
        shutil.rmtree(building_root, ignore_errors=True)
        failure_marker.write_text(
            json.dumps(
                {
                    "failed_at": datetime.now(timezone.utc).isoformat(),
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        raise


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build canonical three-library indexes")
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--max-chunk-chars", type=int, default=6000)
    parser.add_argument("--vector-batch-size", type=int, default=32)
    parser.add_argument("--skip-vectors", action="store_true")
    parser.add_argument("--field-only", action="store_true")
    parser.add_argument("--vector-output")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.vector_output:
        report = build_external_vector_indexes(
            args.batch_root,
            args.vector_output,
            vector_batch_size=max(1, args.vector_batch_size),
        )
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    if args.field_only:
        report = add_canonical_field_index(args.batch_root)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    report = build_indexes(
        args.batch_root,
        max_chunk_chars=max(1000, args.max_chunk_chars),
        skip_vectors=args.skip_vectors,
        vector_batch_size=max(1, args.vector_batch_size),
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = [
    "CanonicalChunk",
    "build_indexes",
    "build_field_index",
    "build_external_vector_indexes",
    "build_lexical_index",
    "build_vector_indexes",
    "chroma_semantic_sha256",
    "load_canonical_chunks",
    "add_canonical_field_index",
    "refresh_batch_manifest",
    "refresh_external_vector_runtime_manifest",
    "vector_file_hash_policy",
]
