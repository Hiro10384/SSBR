"""Register and validate immutable three-library migration batches."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.ingestion_db import (
    DocumentAlias,
    DocumentAsset,
    DocumentEvidence,
    DocumentRecord,
    MigrationBatch,
    create_db_engine,
)
from scripts.library_contract import (
    coerce_library,
    document_type_for_library,
    library_for_visible_id,
)


DEFAULT_REGISTRY_URL = (
    "postgresql+psycopg://ssbr@127.0.0.1:55433/ssbr_utf8"
    "?client_encoding=utf8&connect_timeout=5"
)
MIGRATION_LOCK_NAME = "ssbr-unified-three-library-migration"


def _asset_id(internal_id: str, relative_path: str) -> str:
    value = f"{internal_id}\0{relative_path}".encode("utf-8")
    return hashlib.sha256(value).hexdigest()


def _lock_batch_transaction(session: Session) -> None:
    bind = session.get_bind()
    if bind.dialect.name == "postgresql":
        session.execute(
            text("select pg_advisory_xact_lock(hashtext(:lock_name))"),
            {"lock_name": MIGRATION_LOCK_NAME},
        )


def _validate_record_contract(row: dict[str, Any]) -> None:
    library = coerce_library(row.get("library") or "")
    expected_type = document_type_for_library(library).value
    if row.get("document_type") != expected_type:
        raise ValueError(
            f"Document type {row.get('document_type')!r} does not match "
            f"library {library.value!r}"
        )
    visible_id = row.get("visible_id")
    if row.get("quality_status") == "accepted":
        if not visible_id:
            raise ValueError("Accepted records require a visible_id")
        if library_for_visible_id(str(visible_id)) != library:
            raise ValueError(
                f"Visible ID {visible_id!r} does not match library {library.value!r}"
            )


def register_batch_records(
    session: Session,
    *,
    batch_id: str,
    snapshot_path: str,
    records: Iterable[dict[str, Any]],
    evidence_records: Iterable[dict[str, Any]] = (),
) -> dict[str, int]:
    """Register already-built files in one short, locked database transaction."""

    values = list(records)
    evidence_values = list(evidence_records)
    if not values:
        raise ValueError("Cannot register an empty migration batch")
    for row in values:
        _validate_record_contract(row)
    _lock_batch_transaction(session)
    if session.get(MigrationBatch, batch_id) is not None:
        raise ValueError(f"Migration batch already exists and is immutable: {batch_id}")

    accepted_count = sum(row.get("quality_status") == "accepted" for row in values)
    alias_count = sum(len(row.get("aliases") or []) for row in values)
    asset_count = sum(len(row.get("assets") or []) for row in values)
    batch = MigrationBatch(
        batch_id=batch_id,
        status="staging",
        snapshot_path=snapshot_path,
        statistics_json={
            "documents": len(values),
            "accepted": accepted_count,
            "aliases": alias_count,
            "assets": asset_count,
            "evidence": len(evidence_values),
        },
        is_active=False,
    )
    session.add(batch)
    session.flush()

    for row in values:
        session.add(
            DocumentRecord(
                internal_id=row["internal_id"],
                visible_id=row.get("visible_id"),
                library=row["library"],
                document_type=row["document_type"],
                language=row.get("language") or "unknown",
                title=row.get("title") or row["internal_id"],
                title_en=row.get("title_en") or "",
                author=row.get("author") or "",
                year=row.get("year"),
                institution=row.get("institution") or "",
                journal_name=row.get("journal_name") or "",
                doi=row.get("doi") or None,
                source_sha256=row.get("source_sha256") or None,
                source_path=row.get("source_path") or "",
                package_path=row["package_path"],
                quality_status=row["quality_status"],
                quality_score=float(row.get("quality_score") or 0.0),
                metadata_json={
                    "schema_version": row.get("schema_version", 1),
                    "package_relative_path": row.get("package_relative_path", ""),
                    "quality_failures_before_remediation": row.get(
                        "quality_failures_before_remediation", []
                    ),
                    "extraction": row.get("extraction", {}),
                    "patent": row.get("patent", {}),
                },
                migration_batch_id=batch_id,
            )
        )
    session.flush()

    for row in values:
        internal_id = row["internal_id"]
        for alias in row.get("aliases") or []:
            session.add(
                DocumentAlias(
                    old_id=alias["old_id"],
                    old_source_type=alias.get("old_source_type") or "unknown",
                    internal_id=internal_id,
                )
            )
        for asset in row.get("assets") or []:
            relative_path = asset["relative_path"]
            session.add(
                DocumentAsset(
                    asset_id=_asset_id(internal_id, relative_path),
                    internal_id=internal_id,
                    asset_type=asset["asset_type"],
                    relative_path=relative_path,
                    source_sha256=asset["source_sha256"],
                    page_number=asset.get("page_number"),
                    caption=asset.get("caption") or "",
                    quality_status=asset.get("quality_status") or "pending_review",
                    metadata_json=asset.get("metadata") or {},
                )
            )
    for evidence in evidence_values:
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
    statistics = {
        "documents": len(values),
        "accepted": accepted_count,
        "aliases": alias_count,
        "assets": asset_count,
    }
    if evidence_values:
        statistics["evidence"] = len(evidence_values)
    return statistics


def validate_registry_batch(
    session: Session,
    batch_id: str,
    *,
    check_files: bool = False,
) -> dict[str, Any]:
    documents = list(
        session.scalars(
            select(DocumentRecord).where(DocumentRecord.migration_batch_id == batch_id)
        )
    )
    accepted = [row for row in documents if row.quality_status == "accepted"]
    aliases = session.scalar(
        select(func.count())
        .select_from(DocumentAlias)
        .join(DocumentRecord, DocumentAlias.internal_id == DocumentRecord.internal_id)
        .where(DocumentRecord.migration_batch_id == batch_id)
    ) or 0
    assets = list(
        session.scalars(
            select(DocumentAsset)
            .join(DocumentRecord, DocumentAsset.internal_id == DocumentRecord.internal_id)
            .where(DocumentRecord.migration_batch_id == batch_id)
        )
    )
    evidence = list(
        session.scalars(
            select(DocumentEvidence)
            .join(DocumentRecord, DocumentEvidence.internal_id == DocumentRecord.internal_id)
            .where(DocumentRecord.migration_batch_id == batch_id)
        )
    )
    failures: list[str] = []
    visible_ids = [row.visible_id for row in accepted]
    if any(not value for value in visible_ids):
        failures.append("accepted_document_without_visible_id")
    if len(visible_ids) != len(set(visible_ids)):
        failures.append("duplicate_visible_id")
    if any(row.visible_id for row in documents if row.quality_status != "accepted"):
        failures.append("nonaccepted_document_with_visible_id")
    evidence_document_ids = {row.internal_id for row in evidence}
    missing_evidence = [
        row.visible_id for row in accepted if row.internal_id not in evidence_document_ids
    ]
    if evidence and missing_evidence:
        failures.extend(f"accepted_document_without_evidence:{value}" for value in missing_evidence)
    if check_files:
        accepted_roots = [Path(row.package_path) for row in accepted]
        batch_root = accepted_roots[0].parents[1] if accepted_roots else None
        for document in documents:
            package_dir = Path(document.package_path)
            if not package_dir.is_dir():
                failures.append(f"missing_package:{document.internal_id}")
                continue
            for asset in (item for item in assets if item.internal_id == document.internal_id):
                path = package_dir / asset.relative_path
                if not path.is_file():
                    failures.append(f"missing_asset:{asset.asset_id}")
                    continue
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if digest != asset.source_sha256:
                    failures.append(f"asset_hash_mismatch:{asset.asset_id}")
        if batch_root is not None:
            for item in evidence:
                relative_path = item.source_locator.split("#", 1)[0]
                if not (batch_root / relative_path).is_file():
                    failures.append(f"missing_evidence_source:{item.evidence_id}")
    return {
        "valid": not failures and bool(documents),
        "batch_id": batch_id,
        "document_count": len(documents),
        "accepted_count": len(accepted),
        "quarantined_count": sum(row.quality_status == "quarantined" for row in documents),
        "alias_count": int(aliases),
        "asset_count": len(assets),
        "evidence_count": len(evidence),
        "accepted_library_counts": dict(
            sorted(Counter(row.library for row in accepted).items())
        ),
        "failures": failures,
    }


def register_document_revision(
    session: Session,
    *,
    batch_id: str,
    record: dict[str, Any],
    evidence_records: Iterable[dict[str, Any]] = (),
) -> dict[str, int]:
    """Register one post-cutover document after its package/indexes are durable."""

    _lock_batch_transaction(session)
    _validate_record_contract(record)
    batch = session.get(MigrationBatch, batch_id)
    if batch is None or batch.status not in {"validated", "active"}:
        raise ValueError(f"Batch is not open for a validated revision: {batch_id}")
    evidence_values = list(evidence_records)
    existing = session.get(DocumentRecord, record["internal_id"])
    created = 0
    if existing is None:
        session.add(
            DocumentRecord(
                internal_id=record["internal_id"],
                visible_id=record["visible_id"],
                library=record["library"],
                document_type=record["document_type"],
                language=record.get("language") or "unknown",
                title=record.get("title") or record["internal_id"],
                title_en=record.get("title_en") or "",
                author=record.get("author") or "",
                year=record.get("year"),
                institution=record.get("institution") or "",
                journal_name=record.get("journal_name") or "",
                doi=record.get("doi") or None,
                source_sha256=record.get("source_sha256") or None,
                source_path=record.get("source_path") or "",
                package_path=record["package_path"],
                quality_status=record["quality_status"],
                quality_score=float(record.get("quality_score") or 0.0),
                metadata_json={
                    "schema_version": record.get("schema_version", 1),
                    "package_relative_path": record.get("package_relative_path", ""),
                    "extraction": record.get("extraction", {}),
                    "patent": record.get("patent", {}),
                    "revision_type": "post_cutover_ingestion",
                },
                migration_batch_id=batch_id,
            )
        )
        session.flush()
        for alias in record.get("aliases") or []:
            session.add(
                DocumentAlias(
                    old_id=alias["old_id"],
                    old_source_type=alias.get("old_source_type") or "unknown",
                    internal_id=record["internal_id"],
                )
            )
        for asset in record.get("assets") or []:
            session.add(
                DocumentAsset(
                    asset_id=_asset_id(record["internal_id"], asset["relative_path"]),
                    internal_id=record["internal_id"],
                    asset_type=asset["asset_type"],
                    relative_path=asset["relative_path"],
                    source_sha256=asset["source_sha256"],
                    page_number=asset.get("page_number"),
                    caption=asset.get("caption") or "",
                    quality_status=asset.get("quality_status") or "accepted",
                    metadata_json=asset.get("metadata") or {},
                )
            )
        created = 1
    evidence_created = 0
    for evidence in evidence_values:
        if session.get(DocumentEvidence, evidence["evidence_id"]) is not None:
            continue
        session.add(
            DocumentEvidence(
                evidence_id=evidence["evidence_id"],
                internal_id=record["internal_id"],
                chunk_id=evidence["chunk_id"],
                page_number=evidence.get("page_number"),
                section=evidence.get("section") or "",
                chunk_sequence=int(evidence.get("chunk_sequence") or 0),
                source_locator=evidence["source_locator"],
                content_sha256=evidence["content_sha256"],
                metadata_json=evidence.get("metadata") or {},
            )
        )
        evidence_created += 1
    statistics = dict(batch.statistics_json or {})
    if created:
        statistics["documents"] = int(statistics.get("documents") or 0) + 1
        statistics["accepted"] = int(statistics.get("accepted") or 0) + 1
        statistics["aliases"] = int(statistics.get("aliases") or 0) + len(
            record.get("aliases") or []
        )
        statistics["assets"] = int(statistics.get("assets") or 0) + len(
            record.get("assets") or []
        )
    statistics["evidence"] = int(statistics.get("evidence") or 0) + evidence_created
    batch.statistics_json = statistics
    session.flush()
    return {
        "documents_created": created,
        "evidence_created": evidence_created,
    }


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"JSONL line {line_number} is not an object")
        rows.append(value)
    return rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Register a canonical three-library batch")
    parser.add_argument("--batch-id", required=True)
    parser.add_argument("--records", required=True)
    parser.add_argument("--snapshot-path", required=True)
    parser.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
    parser.add_argument("--check-files", action="store_true")
    parser.add_argument("--evidence")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    engine = create_db_engine(args.database_url)
    records = _load_jsonl(Path(args.records))
    evidence_records = _load_jsonl(Path(args.evidence)) if args.evidence else []
    with Session(engine) as session, session.begin():
        statistics = register_batch_records(
            session,
            batch_id=args.batch_id,
            snapshot_path=args.snapshot_path,
            records=records,
            evidence_records=evidence_records,
        )
        validation = validate_registry_batch(
            session, args.batch_id, check_files=args.check_files
        )
        if not validation["valid"]:
            raise RuntimeError(f"Registry validation failed: {validation['failures']}")
    print(json.dumps({"statistics": statistics, "validation": validation}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = [
    "register_batch_records",
    "register_document_revision",
    "validate_registry_batch",
]
