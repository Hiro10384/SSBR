"""Restore registry rows and the active pointer from a unified-cutover backup."""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any

from sqlalchemy import DateTime, delete
from sqlalchemy.orm import Session

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.canonical_library import ACTIVE_BATCH_POINTER
from scripts.ingestion_db import (
    DocumentAlias,
    DocumentAsset,
    DocumentEvidence,
    DocumentRecord,
    MigrationBatch,
    create_db_engine,
)
from scripts.library_registry import DEFAULT_REGISTRY_URL, _lock_batch_transaction


def _datetime_value(value: Any) -> Any:
    if value in (None, "") or isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value))


def _typed_row(model: Any, row: dict[str, Any]) -> dict[str, Any]:
    values = dict(row)
    for column in model.__table__.columns:
        if isinstance(column.type, DateTime) and column.name in values:
            values[column.name] = _datetime_value(values[column.name])
    return values


def _write_pointer(path: Path, content: bytes | None) -> None:
    if content is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def restore_backup(
    session: Session,
    *,
    backup: dict[str, Any],
    pointer_path: str | Path = ACTIVE_BATCH_POINTER,
) -> dict[str, Any]:
    target_batch_id = str(backup["target_batch_id"])
    affected = [str(value) for value in backup["affected_internal_ids"]]
    new_ids = [str(value) for value in backup["new_internal_ids"]]
    old_documents = {
        str(row["internal_id"]): row
        for row in backup.get("document_records") or []
    }
    _lock_batch_transaction(session)

    session.execute(
        delete(DocumentEvidence).where(DocumentEvidence.internal_id.in_(affected))
    )
    session.execute(
        delete(DocumentAsset).where(DocumentAsset.internal_id.in_(affected))
    )
    session.execute(
        delete(DocumentAlias).where(DocumentAlias.internal_id.in_(affected))
    )
    session.flush()
    if new_ids:
        session.execute(
            delete(DocumentRecord).where(DocumentRecord.internal_id.in_(new_ids))
        )
        session.flush()

    for internal_id, raw in old_documents.items():
        document = session.get(DocumentRecord, internal_id)
        if document is None:
            session.add(DocumentRecord(**_typed_row(DocumentRecord, raw)))
            continue
        values = _typed_row(DocumentRecord, raw)
        for column in DocumentRecord.__table__.columns:
            if column.name == "internal_id":
                continue
            setattr(document, column.name, values[column.name])
    session.flush()

    for model, key in (
        (DocumentAlias, "document_aliases"),
        (DocumentAsset, "document_assets"),
        (DocumentEvidence, "document_evidence"),
    ):
        rows = [
            _typed_row(model, row) for row in backup.get(key) or []
        ]
        if rows:
            session.execute(model.__table__.insert(), rows)
    session.flush()

    target_batch = session.get(MigrationBatch, target_batch_id)
    if target_batch is not None:
        session.delete(target_batch)
        session.flush()
    for raw in backup.get("migration_batches") or []:
        values = _typed_row(MigrationBatch, raw)
        batch = session.get(MigrationBatch, values["batch_id"])
        if batch is None:
            session.add(MigrationBatch(**values))
            continue
        for column in MigrationBatch.__table__.columns:
            if column.name == "batch_id":
                continue
            setattr(batch, column.name, values[column.name])
    session.flush()

    pointer = Path(pointer_path).resolve()
    current_pointer = pointer.read_bytes() if pointer.is_file() else None
    encoded = backup.get("active_pointer_base64")
    previous_pointer = (
        base64.b64decode(encoded) if encoded is not None else None
    )
    _write_pointer(pointer, previous_pointer)
    try:
        session.commit()
    except Exception:
        _write_pointer(pointer, current_pointer)
        session.rollback()
        raise
    return {
        "status": "rolled_back",
        "target_batch_id": target_batch_id,
        "restored_documents": len(old_documents),
        "removed_new_documents": len(new_ids),
        "pointer_restored": True,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backup", required=True)
    parser.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
    parser.add_argument("--pointer", default=str(ACTIVE_BATCH_POINTER))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    backup = json.loads(Path(args.backup).read_text(encoding="utf-8"))
    engine = create_db_engine(args.database_url)
    session = Session(engine)
    try:
        session.begin()
        result = restore_backup(
            session, backup=backup, pointer_path=args.pointer
        )
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
        engine.dispose()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
