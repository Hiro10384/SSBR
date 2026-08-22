from datetime import datetime, timezone

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from scripts.ingestion_db import (
    Base,
    DocumentAlias,
    DocumentRecord,
    MigrationBatch,
)
from scripts.library_registry import register_batch_records, validate_registry_batch


@pytest.fixture()
def registry_session():
    engine = create_engine("sqlite+pysqlite:///:memory:", future=True)

    @event.listens_for(engine, "connect")
    def _foreign_keys(dbapi_connection, _connection_record):
        dbapi_connection.execute("PRAGMA foreign_keys=ON")

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


def _batch():
    return MigrationBatch(
        batch_id="20260713-test",
        status="staging",
        snapshot_path="snapshot",
        statistics_json={},
        is_active=False,
    )


def _document(**overrides):
    values = {
        "internal_id": "11111111-1111-5111-8111-111111111111",
        "visible_id": "Journal-001",
        "library": "journal",
        "document_type": "journal_article",
        "language": "en",
        "title": "A journal article",
        "author": "Author",
        "year": 2020,
        "doi": "10.1000/example",
        "source_sha256": "a" * 64,
        "source_path": "source.pdf",
        "package_path": "journal/Journal-001",
        "quality_status": "accepted",
        "quality_score": 0.95,
        "metadata_json": {},
        "migration_batch_id": "20260713-test",
    }
    values.update(overrides)
    return DocumentRecord(**values)


def test_registry_accepts_valid_document_and_alias(registry_session):
    registry_session.add(_batch())
    registry_session.add(_document())
    registry_session.add(
        DocumentAlias(
            old_id="SSBR-001",
            old_source_type="journal",
            internal_id="11111111-1111-5111-8111-111111111111",
        )
    )
    registry_session.commit()

    record = registry_session.get(DocumentRecord, "11111111-1111-5111-8111-111111111111")
    assert record.visible_id == "Journal-001"
    assert record.aliases[0].old_id == "SSBR-001"


@pytest.mark.parametrize(
    "overrides",
    [
        {"library": "extended"},
        {"library": "thesis", "document_type": "patent", "visible_id": "Thesis-001"},
        {"library": "patent", "document_type": "patent", "visible_id": "Thesis-001"},
        {"library": "cn_thesis", "document_type": "cn_thesis", "visible_id": "CN_Thesis-001"},
        {"quality_status": "accepted", "visible_id": None},
        {"quality_status": "quarantined", "visible_id": "Journal-001"},
    ],
)
def test_registry_constraints_reject_invalid_formal_records(registry_session, overrides):
    registry_session.add(_batch())
    registry_session.add(_document(**overrides))

    with pytest.raises(IntegrityError):
        registry_session.commit()


def test_visible_id_and_alias_are_unique(registry_session):
    registry_session.add(_batch())
    registry_session.add(_document())
    registry_session.add(
        _document(
            internal_id="22222222-2222-5222-8222-222222222222",
            source_sha256="b" * 64,
            doi="10.1000/other",
            package_path="journal/Journal-001-other",
        )
    )

    with pytest.raises(IntegrityError):
        registry_session.commit()


def test_alias_cannot_reference_a_missing_document(registry_session):
    registry_session.add(_batch())
    registry_session.add(
        DocumentAlias(
            old_id="THESIS-MISSING",
            old_source_type="thesis",
            internal_id="99999999-9999-5999-8999-999999999999",
        )
    )

    with pytest.raises(IntegrityError):
        registry_session.commit()


def test_batch_registration_persists_records_aliases_and_assets(registry_session, tmp_path):
    package = tmp_path / "journal" / "Journal-001"
    package.mkdir(parents=True)
    source = package / "source.pdf"
    source.write_bytes(b"%PDF-test")
    import hashlib

    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    payload = {
        "internal_id": "11111111-1111-5111-8111-111111111111",
        "visible_id": "Journal-001",
        "library": "journal",
        "document_type": "journal_article",
        "language": "en",
        "title": "A journal article",
        "title_en": "A journal article",
        "author": "Author",
        "year": 2020,
        "institution": "",
        "journal_name": "Journal",
        "doi": "10.1000/example",
        "source_sha256": "a" * 64,
        "source_path": "original.pdf",
        "package_path": str(package),
        "quality_status": "accepted",
        "quality_score": 0.98,
        "aliases": [{"old_id": "SSBR-001", "old_source_type": "journal"}],
        "assets": [
            {
                "asset_type": "pdf",
                "relative_path": "source.pdf",
                "source_sha256": source_hash,
                "page_number": None,
                "caption": "source",
                "quality_status": "accepted",
                "metadata": {},
            }
        ],
    }

    stats = register_batch_records(
        registry_session,
        batch_id="20260713-register-test",
        snapshot_path="snapshot",
        records=[payload],
        evidence_records=[
            {
                "evidence_id": "ev-1",
                "internal_id": payload["internal_id"],
                "chunk_id": "Journal-001::p0001::c00",
                "page_number": 1,
                "section": "PDF p.1",
                "chunk_sequence": 0,
                "source_locator": "journal/Journal-001/full_text.md#PDF_PAGE:1",
                "content_sha256": "c" * 64,
                "metadata": {"visible_id": "Journal-001"},
            }
        ],
    )
    registry_session.commit()
    validation = validate_registry_batch(registry_session, "20260713-register-test")

    assert stats == {
        "documents": 1,
        "accepted": 1,
        "aliases": 1,
        "assets": 1,
        "evidence": 1,
    }
    assert validation["valid"]
    assert validation["accepted_library_counts"] == {"journal": 1}
    assert validation["evidence_count"] == 1
