"""Prepare the PostgreSQL registry for an immutable unified batch.

Existing documents retain their internal UUIDs and are updated in place because
``document_records.internal_id`` is the global primary key.  A JSON backup of
all affected rows and the active pointer is written before the transaction
commits so ``rollback_unified_three_libraries.py`` can restore the prior state.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from sqlalchemy import delete, select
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
from scripts.library_registry import (
    DEFAULT_REGISTRY_URL,
    _lock_batch_transaction,
    _validate_record_contract,
    validate_registry_batch,
)


def _asset_id(internal_id: str, relative_path: str) -> str:
    return hashlib.sha256(
        f"{internal_id}\0{relative_path}".encode("utf-8")
    ).hexdigest()


def _json_value(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


def _row_dict(row: Any) -> dict[str, Any]:
    return {
        column.name: _json_value(getattr(row, column.name))
        for column in row.__table__.columns
    }


def load_batch_records(batch_root: str | Path) -> list[dict[str, Any]]:
    root = Path(batch_root).resolve()
    records: list[dict[str, Any]] = []
    for library in ("journal", "thesis", "patent"):
        for path in sorted((root / library).glob("*/record.json")):
            value = json.loads(path.read_text(encoding="utf-8"))
            if value.get("quality_status") == "accepted":
                records.append(value)
    return records


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(
        Path(path).read_text(encoding="utf-8").splitlines(), 1
    ):
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"JSONL line {line_number} is not an object")
        rows.append(value)
    return rows


def _record_values(row: dict[str, Any], batch_id: str) -> dict[str, Any]:
    return {
        "visible_id": row["visible_id"],
        "library": row["library"],
        "document_type": row["document_type"],
        "language": row.get("language") or "unknown",
        "title": row.get("title") or row["internal_id"],
        "title_en": row.get("title_en") or "",
        "author": row.get("author") or "",
        "year": row.get("year"),
        "institution": row.get("institution") or "",
        "journal_name": row.get("journal_name") or "",
        "doi": row.get("doi") or None,
        "source_sha256": row.get("source_sha256") or None,
        "source_path": row.get("source_path") or "",
        "package_path": row["package_path"],
        "quality_status": row["quality_status"],
        "quality_score": float(row.get("quality_score") or 0.0),
        "metadata_json": {
            "schema_version": row.get("schema_version", 1),
            "package_relative_path": row.get("package_relative_path", ""),
            "quality_failures_before_remediation": row.get(
                "quality_failures_before_remediation", []
            ),
            "extraction": row.get("extraction", {}),
            "localization": row.get("localization", {}),
            "patent": row.get("patent", {}),
        },
        "migration_batch_id": batch_id,
    }


def _write_backup(
    path: Path,
    *,
    session: Session,
    batch_id: str,
    affected_ids: list[str],
    new_internal_ids: list[str],
    pointer_path: Path,
) -> dict[str, Any]:
    documents = list(
        session.scalars(
            select(DocumentRecord).where(
                DocumentRecord.internal_id.in_(affected_ids)
            )
        )
    )
    aliases = list(
        session.scalars(
            select(DocumentAlias).where(DocumentAlias.internal_id.in_(affected_ids))
        )
    )
    assets = list(
        session.scalars(
            select(DocumentAsset).where(DocumentAsset.internal_id.in_(affected_ids))
        )
    )
    evidence = list(
        session.scalars(
            select(DocumentEvidence).where(
                DocumentEvidence.internal_id.in_(affected_ids)
            )
        )
    )
    batches = list(session.scalars(select(MigrationBatch)))
    pointer_bytes = pointer_path.read_bytes() if pointer_path.is_file() else None
    backup = {
        "schema_version": 1,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "target_batch_id": batch_id,
        "affected_internal_ids": affected_ids,
        "new_internal_ids": new_internal_ids,
        "active_pointer_base64": (
            base64.b64encode(pointer_bytes).decode("ascii")
            if pointer_bytes is not None
            else None
        ),
        "document_records": [_row_dict(row) for row in documents],
        "document_aliases": [_row_dict(row) for row in aliases],
        "document_assets": [_row_dict(row) for row in assets],
        "document_evidence": [_row_dict(row) for row in evidence],
        "migration_batches": [_row_dict(row) for row in batches],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(backup, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return backup


def prepare_registry(
    session: Session,
    *,
    batch_id: str,
    batch_root: str | Path,
    records: Iterable[dict[str, Any]],
    evidence_records: Iterable[dict[str, Any]],
    backup_path: str | Path,
    pointer_path: str | Path = ACTIVE_BATCH_POINTER,
) -> dict[str, Any]:
    values = list(records)
    evidence_values = list(evidence_records)
    if not values:
        raise ValueError("Cannot prepare an empty registry batch")
    for row in values:
        _validate_record_contract(row)
    internal_ids = [str(row["internal_id"]) for row in values]
    visible_ids = [str(row["visible_id"]) for row in values]
    if len(internal_ids) != len(set(internal_ids)):
        raise ValueError("Duplicate internal IDs in batch records")
    if len(visible_ids) != len(set(visible_ids)):
        raise ValueError("Duplicate visible IDs in batch records")

    _lock_batch_transaction(session)
    if session.get(MigrationBatch, batch_id) is not None:
        raise ValueError(f"Migration batch already exists: {batch_id}")
    existing_ids = set(
        session.scalars(
            select(DocumentRecord.internal_id).where(
                DocumentRecord.internal_id.in_(internal_ids)
            )
        )
    )
    new_internal_ids = [
        internal_id for internal_id in internal_ids if internal_id not in existing_ids
    ]
    _write_backup(
        Path(backup_path).resolve(),
        session=session,
        batch_id=batch_id,
        affected_ids=internal_ids,
        new_internal_ids=new_internal_ids,
        pointer_path=Path(pointer_path).resolve(),
    )

    batch = MigrationBatch(
        batch_id=batch_id,
        status="staging",
        snapshot_path=str(Path(batch_root).resolve()),
        statistics_json={},
        is_active=False,
    )
    session.add(batch)
    session.flush()

    for row in values:
        document = session.get(DocumentRecord, row["internal_id"])
        record_values = _record_values(row, batch_id)
        if document is None:
            document = DocumentRecord(
                internal_id=row["internal_id"], **record_values
            )
            session.add(document)
        else:
            for key, value in record_values.items():
                setattr(document, key, value)
    session.flush()

    alias_created = 0
    asset_created = 0
    for row in values:
        internal_id = row["internal_id"]
        for alias in row.get("aliases") or []:
            key = {
                "old_id": alias["old_id"],
                "old_source_type": alias.get("old_source_type") or "unknown",
            }
            existing_alias = session.get(
                DocumentAlias, (key["old_id"], key["old_source_type"])
            )
            if existing_alias is None:
                session.add(DocumentAlias(internal_id=internal_id, **key))
                alias_created += 1
            elif existing_alias.internal_id != internal_id:
                raise ValueError(
                    f"Alias already belongs to another document: {key}"
                )
        for asset in row.get("assets") or []:
            asset_id = _asset_id(internal_id, asset["relative_path"])
            existing_asset = session.scalar(
                select(DocumentAsset).where(
                    DocumentAsset.internal_id == internal_id,
                    DocumentAsset.relative_path == asset["relative_path"],
                )
            )
            values_for_asset = {
                "internal_id": internal_id,
                "asset_type": asset["asset_type"],
                "relative_path": asset["relative_path"],
                "source_sha256": asset["source_sha256"],
                "page_number": asset.get("page_number"),
                "caption": asset.get("caption") or "",
                "quality_status": asset.get("quality_status") or "accepted",
                "metadata_json": asset.get("metadata") or {},
            }
            if existing_asset is None:
                session.add(
                    DocumentAsset(asset_id=asset_id, **values_for_asset)
                )
                asset_created += 1
            else:
                for key, value in values_for_asset.items():
                    setattr(existing_asset, key, value)
    session.flush()

    session.execute(
        delete(DocumentEvidence).where(
            DocumentEvidence.internal_id.in_(internal_ids)
        )
    )
    session.flush()
    for evidence in evidence_values:
        if evidence["internal_id"] not in set(internal_ids):
            raise ValueError(
                f"Evidence belongs to an unknown document: {evidence['evidence_id']}"
            )
        session.add(
            DocumentEvidence(
                evidence_id=evidence["evidence_id"],
                internal_id=evidence["internal_id"],
                chunk_id=evidence["chunk_id"],
                page_number=evidence.get("page_number"),
                section=evidence.get("section") or "",
                chunk_sequence=int(evidence.get("chunk_sequence") or 0),
                source_locator=evidence["source_locator"],
                content_sha256=evidence["content_sha256"],
                metadata_json=evidence.get("metadata") or {},
            )
        )
    session.flush()

    batch.statistics_json = {
        "documents": len(values),
        "accepted": len(values),
        "aliases": sum(len(row.get("aliases") or []) for row in values),
        "assets": sum(len(row.get("assets") or []) for row in values),
        "evidence": len(evidence_values),
        "reused_internal_ids": len(existing_ids),
        "new_internal_ids": len(new_internal_ids),
    }
    validation = validate_registry_batch(session, batch_id, check_files=True)
    if not validation["valid"]:
        raise RuntimeError(
            f"Prepared registry validation failed: {validation['failures']}"
        )
    batch.status = "validated"
    batch.validated_at = datetime.now(timezone.utc)
    session.flush()
    return {
        "batch_id": batch_id,
        "status": "validated",
        "records": len(values),
        "evidence": len(evidence_values),
        "reused_internal_ids": len(existing_ids),
        "new_internal_ids": len(new_internal_ids),
        "aliases_created": alias_created,
        "assets_created": asset_created,
        "backup_path": str(Path(backup_path).resolve()),
        "validation": validation,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-id", required=True)
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--backup", required=True)
    parser.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
    parser.add_argument("--pointer", default=str(ACTIVE_BATCH_POINTER))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    records = load_batch_records(args.batch_root)
    evidence = load_jsonl(
        Path(args.batch_root) / "indexes" / "evidence_records.jsonl"
    )
    engine = create_db_engine(args.database_url)
    try:
        with Session(engine) as session, session.begin():
            result = prepare_registry(
                session,
                batch_id=args.batch_id,
                batch_root=args.batch_root,
                records=records,
                evidence_records=evidence,
                backup_path=args.backup,
                pointer_path=args.pointer,
            )
    finally:
        engine.dispose()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
