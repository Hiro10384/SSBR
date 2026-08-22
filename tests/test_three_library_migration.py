from scripts.library_contract import Library, QualityStatus
from scripts.library_migration import (
    MigrationCandidate,
    assign_visible_ids,
    deduplicate_candidates,
    sanitize_extracted_page_text,
)


def _candidate(**overrides):
    values = {
        "old_id": "EXT-A",
        "title": "Economic Mixing of Silica-Rubber Compounds",
        "author": "Wilma Dierkes",
        "year": 2005,
        "source_sha256": "a" * 64,
        "doi": "",
        "library": Library.THESIS,
        "quality_status": QualityStatus.ACCEPTED,
        "source_path": "source-a.pdf",
    }
    values.update(overrides)
    return MigrationCandidate(**values)


def test_sha_duplicates_merge_and_preserve_all_old_id_aliases():
    primary = _candidate(old_id="THESIS-A", source_path="high-quality.pdf", quality_score=0.98)
    duplicate = _candidate(old_id="EXT-A", source_path="lower-quality.pdf", quality_score=0.70)

    records = deduplicate_candidates([duplicate, primary])

    assert len(records) == 1
    assert records[0].source_path == "high-quality.pdf"
    assert records[0].old_ids == ["EXT-A", "THESIS-A"]


def test_doi_duplicates_merge_even_when_file_hash_is_missing():
    first = _candidate(old_id="SSBR-001", source_sha256="", doi="https://doi.org/10.1039/C9RA02783A")
    second = _candidate(old_id="SSBR-201", source_sha256="", doi="10.1039/c9ra02783a")

    records = deduplicate_candidates([first, second])

    assert len(records) == 1
    assert records[0].old_ids == ["SSBR-001", "SSBR-201"]


def test_doi_duplicates_merge_even_when_source_exports_have_different_hashes():
    first = _candidate(
        old_id="SSBR-001",
        source_sha256="1" * 64,
        doi="10.1039/c9ra02783a",
    )
    second = _candidate(
        old_id="SSBR-201",
        source_sha256="2" * 64,
        doi="10.1039/c9ra02783a",
    )

    records = deduplicate_candidates([first, second])

    assert len(records) == 1
    assert records[0].old_ids == ["SSBR-001", "SSBR-201"]


def test_numbering_is_deterministic_per_library_after_deduplication():
    records = [
        _candidate(old_id="E2", title="Zeta", year=2005, source_sha256="2" * 64),
        _candidate(old_id="E1", title="Alpha", year=2005, source_sha256="1" * 64),
        _candidate(
            old_id="J1",
            title="Journal paper",
            year=2010,
            source_sha256="3" * 64,
            library=Library.JOURNAL,
        ),
    ]

    assigned = assign_visible_ids(deduplicate_candidates(records))
    ids = {record.old_ids[0]: record.visible_id for record in assigned}

    assert ids == {"E1": "Thesis-001", "E2": "Thesis-002", "J1": "Journal-001"}


def test_quarantined_document_never_receives_formal_visible_id():
    quarantined = _candidate(quality_status=QualityStatus.QUARANTINED)

    assigned = assign_visible_ids([quarantined])

    assert assigned[0].visible_id == ""


def test_unrecoverable_pdf_glyphs_are_replaced_with_page_trace_not_invented_text():
    source = "Storage modulus G\ufffd and tan \ufffd\ufffd are reported.\ue5e5"

    remediated, report = sanitize_extracted_page_text(source, page_number=28)

    assert "\ufffd" not in remediated
    assert "\ue5e5" not in remediated
    assert "见原 PDF 第 28 页页图" in remediated
    assert report == {"page_number": 28, "replacement_count": 3, "private_use_count": 1}
