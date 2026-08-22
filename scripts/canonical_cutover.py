"""Validate, activate, and roll back a canonical three-library batch."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy import select
from sqlalchemy.orm import Session

from scripts.build_canonical_indexes import (
    COLLECTIONS,
    _verify_cold_vector_store,
    chroma_semantic_sha256,
)
from scripts.canonical_library import (
    ACTIVE_BATCH_POINTER,
    FORMAL_LIBRARIES,
    load_active_batch_pointer,
    write_active_batch_pointer,
)
from scripts.ingestion_db import MigrationBatch, create_db_engine
from scripts.library_registry import (
    DEFAULT_REGISTRY_URL,
    _lock_batch_transaction,
    validate_registry_batch,
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _restore_pointer(previous: bytes | None) -> None:
    if previous is None:
        ACTIVE_BATCH_POINTER.unlink(missing_ok=True)
        return
    ACTIVE_BATCH_POINTER.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=ACTIVE_BATCH_POINTER.name + ".",
        suffix=".tmp",
        dir=ACTIVE_BATCH_POINTER.parent,
    )
    try:
        with os.fdopen(handle, "wb") as output:
            output.write(previous)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary_name, ACTIVE_BATCH_POINTER)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def verify_batch_artifacts(
    batch_root: str | Path,
    chroma_runtime_path: str | Path,
    *,
    verify_hashes: bool = False,
) -> dict[str, Any]:
    """Verify all three package trees and every derived index from cold state."""

    root = Path(batch_root).resolve()
    chroma = Path(chroma_runtime_path).expanduser().resolve()
    failures: list[str] = []
    for library in FORMAL_LIBRARIES:
        if not (root / library).is_dir():
            failures.append(f"missing_library:{library}")
    index_root = root / "indexes"
    index_manifest_path = index_root / "index_manifest.json"
    if not index_manifest_path.is_file():
        raise FileNotFoundError(f"Missing canonical index manifest: {index_manifest_path}")
    index_manifest = json.loads(index_manifest_path.read_text(encoding="utf-8"))

    lexical_counts: dict[str, int] = {}
    lexical_path = index_root / "canonical_fts.sqlite3"
    connection = sqlite3.connect(f"{lexical_path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        lexical_counts = {
            str(library): int(count)
            for library, count in connection.execute(
                "SELECT library, count(*) FROM chunks GROUP BY library"
            ).fetchall()
        }
        fts_count = int(connection.execute("SELECT count(*) FROM chunks_fts").fetchone()[0])
    finally:
        connection.close()
    expected_chunk_counts = {
        key: int(value) for key, value in index_manifest["chunk_counts"].items()
    }
    if lexical_counts != expected_chunk_counts:
        failures.append(f"lexical_counts:{lexical_counts}!={expected_chunk_counts}")
    if fts_count != int(index_manifest["chunk_count"]):
        failures.append(f"fts_count:{fts_count}!={index_manifest['chunk_count']}")

    evidence_path = index_root / "evidence_records.jsonl"
    evidence_count = sum(
        1
        for line in evidence_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    )
    if evidence_count != int(index_manifest["evidence_count"]):
        failures.append(
            f"evidence_count:{evidence_count}!={index_manifest['evidence_count']}"
        )

    field_path = index_root / "canonical_field.sqlite3"
    field_connection = sqlite3.connect(
        f"{field_path.resolve().as_uri()}?mode=ro", uri=True
    )
    try:
        field_counts = {
            str(source): int(count)
            for source, count in field_connection.execute(
                "SELECT source_type, count(*) FROM field_records GROUP BY source_type"
            ).fetchall()
        }
    finally:
        field_connection.close()
    expected_field_counts = {
        key: int(value) for key, value in index_manifest.get("field_counts", {}).items()
    }
    if field_counts != expected_field_counts:
        failures.append(f"field_counts:{field_counts}!={expected_field_counts}")

    vector_counts = _verify_cold_vector_store(chroma)
    if vector_counts != expected_chunk_counts:
        failures.append(f"vector_counts:{vector_counts}!={expected_chunk_counts}")
    if index_manifest.get("collection_names") != COLLECTIONS:
        failures.append("collection_name_contract_mismatch")

    runtime_manifest_path = index_root / "vector_runtime_manifest.json"
    runtime_manifest = json.loads(runtime_manifest_path.read_text(encoding="utf-8"))
    if Path(runtime_manifest["runtime_path"]).resolve() != chroma:
        failures.append("vector_runtime_path_mismatch")
    if runtime_manifest.get("vector_counts") != vector_counts:
        failures.append("vector_runtime_count_mismatch")
    if verify_hashes:
        for item in runtime_manifest.get("files", []):
            path = chroma / item["path"]
            if not path.is_file():
                failures.append(f"missing_vector_file:{item['path']}")
            elif item.get("hash_policy") == "semantic":
                continue
            elif path.stat().st_size != int(item["size_bytes"]):
                failures.append(f"vector_size:{item['path']}")
            elif _sha256(path) != item["sha256"]:
                failures.append(f"vector_hash:{item['path']}")
        actual_semantic_hash = chroma_semantic_sha256(chroma)
        if actual_semantic_hash != runtime_manifest.get("semantic_sha256"):
            failures.append("vector_semantic_hash")

        manifest_path = root / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for item in manifest:
            path = root / item["path"]
            if not path.is_file():
                failures.append(f"missing_batch_file:{item['path']}")
            elif path.stat().st_size != int(item["size_bytes"]):
                failures.append(f"batch_size:{item['path']}")
            elif _sha256(path) != item["sha256"]:
                failures.append(f"batch_hash:{item['path']}")

    return {
        "valid": not failures,
        "batch_root": str(root),
        "chroma_runtime_path": str(chroma),
        "document_counts": index_manifest["document_counts"],
        "chunk_counts": expected_chunk_counts,
        "field_counts": field_counts,
        "evidence_count": evidence_count,
        "vector_counts": vector_counts,
        "hashes_verified": verify_hashes,
        "failures": failures,
    }


def validate_batch_for_cutover(
    *,
    batch_id: str,
    batch_root: str | Path,
    chroma_runtime_path: str | Path,
    database_url: str = DEFAULT_REGISTRY_URL,
    verify_hashes: bool = False,
) -> dict[str, Any]:
    artifacts = verify_batch_artifacts(
        batch_root, chroma_runtime_path, verify_hashes=verify_hashes
    )
    if not artifacts["valid"]:
        raise RuntimeError(f"Artifact validation failed: {artifacts['failures']}")
    engine = create_db_engine(database_url)
    try:
        with Session(engine) as session, session.begin():
            _lock_batch_transaction(session)
            registry = validate_registry_batch(session, batch_id, check_files=True)
            if not registry["valid"]:
                raise RuntimeError(f"Registry validation failed: {registry['failures']}")
            if registry["accepted_library_counts"] != artifacts["document_counts"]:
                raise RuntimeError(
                    "Registry/package document counts differ: "
                    f"{registry['accepted_library_counts']} != {artifacts['document_counts']}"
                )
            if registry["evidence_count"] != artifacts["evidence_count"]:
                raise RuntimeError("Registry and evidence index counts differ")
            batch = session.get(MigrationBatch, batch_id)
            if batch is None:
                raise RuntimeError(f"Migration batch is not registered: {batch_id}")
            if batch.status not in {"staging", "validated", "rolled_back"}:
                raise RuntimeError(f"Batch cannot be validated from status {batch.status}")
            batch.status = "validated"
            batch.validated_at = datetime.now(timezone.utc)
        return {"artifacts": artifacts, "registry": registry, "status": "validated"}
    finally:
        engine.dispose()


def activate_validated_batch(
    *,
    batch_id: str,
    batch_root: str | Path,
    chroma_runtime_path: str | Path,
    database_url: str = DEFAULT_REGISTRY_URL,
    registry_database: str = "ssbr_utf8",
    index_generation_id: str = "",
    index_generation_path: str | Path | None = None,
) -> dict[str, Any]:
    """Activate DB state and the filesystem pointer with compensation on failure."""

    previous_pointer = (
        ACTIVE_BATCH_POINTER.read_bytes() if ACTIVE_BATCH_POINTER.is_file() else None
    )
    engine = create_db_engine(database_url)
    session = Session(engine)
    try:
        session.begin()
        _lock_batch_transaction(session)
        batch = session.get(MigrationBatch, batch_id)
        if batch is None or batch.status not in {"validated", "active"}:
            raise RuntimeError(f"Batch is not validated: {batch_id}")
        for active in session.scalars(
            select(MigrationBatch).where(
                MigrationBatch.is_active.is_(True), MigrationBatch.batch_id != batch_id
            )
        ):
            active.is_active = False
            active.status = "rolled_back"
        batch.status = "active"
        batch.is_active = True
        batch.activated_at = datetime.now(timezone.utc)
        session.flush()
        write_active_batch_pointer(
            batch_id=batch_id,
            batch_root=batch_root,
            registry_database=registry_database,
            chroma_runtime_path=chroma_runtime_path,
            index_generation_id=index_generation_id,
            index_generation_path=index_generation_path,
        )
        try:
            session.commit()
        except Exception:
            _restore_pointer(previous_pointer)
            raise
        return {
            "status": "active",
            "batch_id": batch_id,
            "pointer": load_active_batch_pointer(),
        }
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
        engine.dispose()


def rollback_active_batch(
    *, batch_id: str, database_url: str = DEFAULT_REGISTRY_URL
) -> dict[str, Any]:
    """Remove the active pointer and mark the batch rolled back without deleting data."""

    previous_pointer = (
        ACTIVE_BATCH_POINTER.read_bytes() if ACTIVE_BATCH_POINTER.is_file() else None
    )
    pointer = load_active_batch_pointer()
    if pointer and pointer.get("batch_id") != batch_id:
        raise RuntimeError(f"Active pointer belongs to another batch: {pointer.get('batch_id')}")
    engine = create_db_engine(database_url)
    session = Session(engine)
    try:
        session.begin()
        _lock_batch_transaction(session)
        batch = session.get(MigrationBatch, batch_id)
        if batch is None or not batch.is_active:
            raise RuntimeError(f"Batch is not active: {batch_id}")
        batch.is_active = False
        batch.status = "rolled_back"
        ACTIVE_BATCH_POINTER.unlink(missing_ok=True)
        try:
            session.commit()
        except Exception:
            _restore_pointer(previous_pointer)
            raise
        return {"status": "rolled_back", "batch_id": batch_id, "data_deleted": False}
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
        engine.dispose()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("validate", "activate"):
        child = subparsers.add_parser(command)
        child.add_argument("--batch-id", required=True)
        child.add_argument("--batch-root", required=True)
        child.add_argument("--chroma-runtime", required=True)
        child.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
        if command == "validate":
            child.add_argument("--verify-hashes", action="store_true")
        else:
            child.add_argument("--registry-database", default="ssbr_utf8")
            child.add_argument("--index-generation-id", default="")
            child.add_argument("--index-generation-path")
    rollback = subparsers.add_parser("rollback")
    rollback.add_argument("--batch-id", required=True)
    rollback.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "validate":
        result = validate_batch_for_cutover(
            batch_id=args.batch_id,
            batch_root=args.batch_root,
            chroma_runtime_path=args.chroma_runtime,
            database_url=args.database_url,
            verify_hashes=args.verify_hashes,
        )
    elif args.command == "activate":
        result = activate_validated_batch(
            batch_id=args.batch_id,
            batch_root=args.batch_root,
            chroma_runtime_path=args.chroma_runtime,
            database_url=args.database_url,
            registry_database=args.registry_database,
            index_generation_id=args.index_generation_id,
            index_generation_path=args.index_generation_path,
        )
    else:
        result = rollback_active_batch(
            batch_id=args.batch_id, database_url=args.database_url
        )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = [
    "activate_validated_batch",
    "rollback_active_batch",
    "validate_batch_for_cutover",
    "verify_batch_artifacts",
]
