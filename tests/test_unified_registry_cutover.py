from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from scripts.ingestion_db import (
    Base,
    DocumentAlias,
    DocumentAsset,
    DocumentEvidence,
    DocumentRecord,
    MigrationBatch,
)
from scripts.prepare_unified_registry import prepare_registry
from scripts.rollback_unified_three_libraries import restore_backup


OLD_INTERNAL = "11111111-1111-1111-1111-111111111111"
NEW_INTERNAL = "22222222-2222-2222-2222-222222222222"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _package(
    root: Path,
    *,
    library: str,
    visible_id: str,
    internal_id: str,
    language: str,
) -> tuple[dict, dict]:
    package = root / library / visible_id
    package.mkdir(parents=True)
    (package / "source.pdf").write_bytes(f"pdf:{visible_id}".encode())
    (package / "full_text.md").write_text(
        f"<!-- PDF_PAGE:1 -->\n\nEvidence for {visible_id}.",
        encoding="utf-8",
    )
    assets = [
        {
            "asset_type": "pdf",
            "relative_path": "source.pdf",
            "source_sha256": _sha(package / "source.pdf"),
            "quality_status": "accepted",
            "metadata": {},
        },
        {
            "asset_type": "text",
            "relative_path": "full_text.md",
            "source_sha256": _sha(package / "full_text.md"),
            "quality_status": "accepted",
            "metadata": {},
        },
    ]
    record = {
        "schema_version": 1,
        "internal_id": internal_id,
        "visible_id": visible_id,
        "library": library,
        "document_type": "patent" if library == "patent" else "thesis",
        "language": language,
        "title": visible_id,
        "title_en": visible_id,
        "author": "Author",
        "year": 2026,
        "institution": "",
        "journal_name": "",
        "doi": "",
        "source_sha256": assets[0]["source_sha256"],
        "source_path": str(package / "source.pdf"),
        "package_path": str(package),
        "package_relative_path": f"{library}/{visible_id}",
        "quality_status": "accepted",
        "quality_score": 1.0,
        "aliases": [
            {
                "old_id": "CN_Thesis-001" if library == "thesis" else "US-LEGACY",
                "old_source_type": "cn_thesis" if library == "thesis" else "patent",
            }
        ],
        "extraction": {},
        "localization": {},
        "patent": (
            {"publication_number": "US20260000001A1"}
            if library == "patent"
            else {}
        ),
        "assets": assets,
    }
    evidence = {
        "evidence_id": f"ev-{visible_id}",
        "internal_id": internal_id,
        "chunk_id": f"{library}::{visible_id}::p0001::c0000",
        "page_number": 1,
        "section": "PDF p.1",
        "chunk_sequence": 0,
        "source_locator": f"{library}/{visible_id}/full_text.md#pdf-page-1",
        "content_sha256": _sha(package / "full_text.md"),
        "metadata": {},
    }
    return record, evidence


def test_prepare_and_rollback_registry_restores_rows_and_pointer(tmp_path):
    database = tmp_path / "registry.sqlite3"
    engine = create_engine(f"sqlite:///{database}")
    Base.metadata.create_all(engine)
    pointer = tmp_path / "active_batch.json"
    pointer.write_text('{"batch_id":"old-batch"}\n', encoding="utf-8")
    old_package = tmp_path / "old/thesis/Thesis-001"
    old_package.mkdir(parents=True)
    (old_package / "source.pdf").write_bytes(b"old-pdf")
    (old_package / "full_text.md").write_text("old evidence", encoding="utf-8")
    old_asset_hash = _sha(old_package / "source.pdf")
    old_evidence_hash = _sha(old_package / "full_text.md")
    with Session(engine) as session, session.begin():
        session.add(
            MigrationBatch(
                batch_id="old-batch",
                status="active",
                snapshot_path=str(tmp_path / "old"),
                statistics_json={"documents": 1},
                is_active=True,
            )
        )
        session.add(
            DocumentRecord(
                internal_id=OLD_INTERNAL,
                visible_id="Thesis-001",
                library="thesis",
                document_type="thesis",
                language="zh",
                title="Old thesis",
                title_en="Old thesis",
                author="Old Author",
                year=2020,
                institution="Old University",
                journal_name="",
                doi=None,
                source_sha256=old_asset_hash,
                source_path=str(old_package / "source.pdf"),
                package_path=str(old_package),
                quality_status="accepted",
                quality_score=1.0,
                metadata_json={"old": True},
                migration_batch_id="old-batch",
            )
        )
        session.flush()
        session.add(
            DocumentAlias(
                old_id="THESIS-OLD",
                old_source_type="thesis",
                internal_id=OLD_INTERNAL,
            )
        )
        session.add(
            DocumentAsset(
                asset_id="a" * 64,
                internal_id=OLD_INTERNAL,
                asset_type="pdf",
                relative_path="source.pdf",
                source_sha256=old_asset_hash,
                page_number=None,
                caption="old",
                quality_status="accepted",
                metadata_json={},
            )
        )
        session.add(
            DocumentEvidence(
                evidence_id="old-evidence",
                internal_id=OLD_INTERNAL,
                chunk_id="old-chunk",
                page_number=1,
                section="old",
                chunk_sequence=0,
                source_locator="thesis/Thesis-001/full_text.md#pdf-page-1",
                content_sha256=old_evidence_hash,
                metadata_json={},
            )
        )

    batch_root = tmp_path / "new"
    thesis, thesis_evidence = _package(
        batch_root,
        library="thesis",
        visible_id="Thesis-002",
        internal_id=OLD_INTERNAL,
        language="zh",
    )
    patent, patent_evidence = _package(
        batch_root,
        library="patent",
        visible_id="Patent-001",
        internal_id=NEW_INTERNAL,
        language="en",
    )
    (batch_root / "journal").mkdir()
    backup_path = tmp_path / "registry-backup.json"

    with Session(engine) as session, session.begin():
        prepared = prepare_registry(
            session,
            batch_id="new-batch",
            batch_root=batch_root,
            records=[thesis, patent],
            evidence_records=[thesis_evidence, patent_evidence],
            backup_path=backup_path,
            pointer_path=pointer,
        )

    assert prepared["status"] == "validated"
    assert prepared["reused_internal_ids"] == 1
    assert prepared["new_internal_ids"] == 1
    with Session(engine) as session:
        assert session.get(DocumentRecord, OLD_INTERNAL).visible_id == "Thesis-002"
        assert session.get(DocumentRecord, NEW_INTERNAL).visible_id == "Patent-001"
        assert session.get(MigrationBatch, "new-batch").status == "validated"
        assert session.scalar(
            select(DocumentEvidence).where(
                DocumentEvidence.internal_id == OLD_INTERNAL
            )
        ).chunk_id.startswith("thesis::Thesis-002")

    pointer.write_text('{"batch_id":"new-batch"}\n', encoding="utf-8")
    backup = json.loads(backup_path.read_text(encoding="utf-8"))
    session = Session(engine)
    session.begin()
    try:
        rolled_back = restore_backup(
            session, backup=backup, pointer_path=pointer
        )
    finally:
        session.close()

    assert rolled_back["status"] == "rolled_back"
    assert json.loads(pointer.read_text(encoding="utf-8"))["batch_id"] == "old-batch"
    with Session(engine) as session:
        restored = session.get(DocumentRecord, OLD_INTERNAL)
        assert restored.visible_id == "Thesis-001"
        assert restored.title == "Old thesis"
        assert session.get(DocumentRecord, NEW_INTERNAL) is None
        assert session.get(MigrationBatch, "new-batch") is None
        assert session.get(MigrationBatch, "old-batch").is_active is True
        assert session.get(
            DocumentAlias, ("THESIS-OLD", "thesis")
        ).internal_id == OLD_INTERNAL
        assert session.get(DocumentEvidence, "old-evidence").chunk_id == "old-chunk"
def test_registry_prepare_and_rollback_scripts_support_direct_cli_execution():
    root = Path(__file__).resolve().parents[1]
    for script in (
        root / "scripts" / "prepare_unified_registry.py",
        root / "scripts" / "rollback_unified_three_libraries.py",
    ):
        result = subprocess.run(
            [sys.executable, str(script), "--help"],
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert result.returncode == 0, result.stderr
        assert "usage:" in result.stdout

