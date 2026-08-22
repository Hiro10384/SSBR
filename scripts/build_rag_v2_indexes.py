"""Build or verify the canonical three-library RAG indexes."""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

import chromadb
from chromadb.config import Settings


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_ROOT = PROJECT_ROOT / "scripts"
for value in (PROJECT_ROOT, SCRIPTS_ROOT):
    if str(value) not in sys.path:
        sys.path.insert(0, str(value))

from build_canonical_indexes import (  # noqa: E402
    COLLECTIONS,
    FORMAL_LIBRARIES,
    add_canonical_field_index,
    build_indexes,
)
from canonical_library import resolve_active_batch_root  # noqa: E402
from utils.vector_store import _chroma_client_path  # noqa: E402


def _sqlite_counts(path: Path) -> dict[str, Any]:
    connection = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        return {
            "chunks": connection.execute("SELECT count(*) FROM chunks").fetchone()[0],
            "fts_rows": connection.execute("SELECT count(*) FROM chunks_fts").fetchone()[0],
            "by_library": dict(
                connection.execute(
                    "SELECT library, count(*) FROM chunks GROUP BY library ORDER BY library"
                ).fetchall()
            ),
        }
    finally:
        connection.close()


def _field_counts(path: Path) -> dict[str, int]:
    connection = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        return dict(
            connection.execute(
                "SELECT source_type, count(*) FROM field_records "
                "GROUP BY source_type ORDER BY source_type"
            ).fetchall()
        )
    finally:
        connection.close()


def verify_canonical_indexes(
    batch_root: str | Path, *, chroma_path: str | Path | None = None
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    index_root = root / "indexes"
    manifest_path = index_root / "index_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Canonical index manifest is missing: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    lexical = _sqlite_counts(index_root / "canonical_fts.sqlite3")
    fields = _field_counts(index_root / "canonical_field.sqlite3")
    evidence_count = sum(
        1
        for line in (index_root / "evidence_records.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    )
    configured_chroma = chroma_path or manifest.get("vector_runtime_path")
    resolved_chroma_path = (
        Path(configured_chroma).resolve()
        if configured_chroma
        else index_root / "chroma"
    )
    client = chromadb.PersistentClient(
        path=_chroma_client_path(resolved_chroma_path),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        vectors = {
            library: client.get_collection(COLLECTIONS[library]).count()
            for library in FORMAL_LIBRARIES
        }
    finally:
        client.close()

    failures: list[str] = []
    expected_total = int(manifest.get("chunk_count") or 0)
    expected_by_library = {
        key: int(value) for key, value in (manifest.get("chunk_counts") or {}).items()
    }
    if lexical["chunks"] != expected_total or lexical["fts_rows"] != expected_total:
        failures.append("lexical_count_mismatch")
    if evidence_count != expected_total:
        failures.append("evidence_count_mismatch")
    if vectors != expected_by_library:
        failures.append("vector_count_mismatch")
    if lexical["by_library"] != expected_by_library:
        failures.append("lexical_library_count_mismatch")
    if set(fields) != set(FORMAL_LIBRARIES):
        failures.append("field_library_coverage_mismatch")
    if int(manifest.get("admin_or_quarantine_chunks") or 0) != 0:
        failures.append("administrative_or_quarantined_content_indexed")
    return {
        "valid": not failures,
        "batch_root": str(root),
        "chroma_runtime_path": str(resolved_chroma_path),
        "chunk_count": expected_total,
        "lexical": lexical,
        "vectors": vectors,
        "field_records": fields,
        "evidence_count": evidence_count,
        "failures": failures,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-root")
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--field-only", action="store_true")
    parser.add_argument("--skip-vector", action="store_true")
    parser.add_argument("--chroma-path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = (
        Path(args.batch_root).resolve()
        if args.batch_root
        else resolve_active_batch_root(require_exists=True)
    )
    if args.field_only:
        result = add_canonical_field_index(root)
    elif args.build:
        result = build_indexes(root, skip_vectors=args.skip_vector)
    else:
        result = verify_canonical_indexes(root, chroma_path=args.chroma_path)
        if not result["valid"]:
            raise RuntimeError(f"Canonical index verification failed: {result['failures']}")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = ["verify_canonical_indexes"]
