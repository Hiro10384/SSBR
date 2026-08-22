from uuid import UUID

import pytest

from scripts.library_contract import (
    ACTIVE_LIBRARIES,
    DocumentType,
    Library,
    QualityStatus,
    canonical_internal_id,
    format_visible_id,
    library_for_visible_id,
    library_label,
    normalize_doi,
    normalize_title,
    validate_library_document_type,
)


def test_only_three_formal_libraries_are_active():
    assert ACTIVE_LIBRARIES == (
        Library.JOURNAL,
        Library.THESIS,
        Library.PATENT,
    )
    assert {item.value for item in ACTIVE_LIBRARIES} == {
        "journal",
        "thesis",
        "patent",
    }
    assert not {"extended", "cn_thesis", "en_thesis"} & {
        item.value for item in ACTIVE_LIBRARIES
    }


@pytest.mark.parametrize(
    ("library", "sequence", "expected"),
    [
        (Library.JOURNAL, 1, "Journal-001"),
        (Library.THESIS, 9, "Thesis-009"),
        (Library.PATENT, 1001, "Patent-1001"),
    ],
)
def test_visible_ids_use_library_prefix_and_expand_without_truncation(library, sequence, expected):
    visible_id = format_visible_id(library, sequence)

    assert visible_id == expected
    assert library_for_visible_id(visible_id) == library


def test_internal_id_is_stable_and_not_the_visible_id():
    first = canonical_internal_id(
        source_sha256="a" * 64,
        doi="https://doi.org/10.1000/ABC.1",
        title="  A  Study—of Silica  ",
        stable_old_id="EXT-ABC",
    )
    second = canonical_internal_id(
        source_sha256="A" * 64,
        doi="10.1000/abc.1",
        title="A Study-of Silica",
        stable_old_id="OTHER-ID",
    )

    assert UUID(first)
    assert first == second
    assert not first.startswith(("Journal-", "Thesis-", "Patent-"))


def test_normalization_is_deterministic_for_doi_and_titles():
    assert normalize_doi(" https://doi.org/10.1000/ABC.1. ") == "10.1000/abc.1"
    assert normalize_title("  Silica–Rubber:  A Study！ ") == "silica rubber a study"


def test_library_and_document_type_must_match():
    assert validate_library_document_type(Library.JOURNAL, DocumentType.JOURNAL_ARTICLE)
    assert validate_library_document_type(Library.THESIS, DocumentType.THESIS)
    assert validate_library_document_type(Library.PATENT, DocumentType.PATENT)
    assert not validate_library_document_type(Library.THESIS, DocumentType.PATENT)


@pytest.mark.parametrize("legacy_id", ["CN_Thesis-001", "EN_Thesis-024"])
def test_legacy_thesis_visible_ids_are_not_new_allocatable_ids(legacy_id):
    with pytest.raises(ValueError):
        library_for_visible_id(legacy_id)


def test_labels_are_locale_only_and_quality_status_has_quarantine_gate():
    assert library_label(Library.JOURNAL, "zh") == "期刊文献库"
    assert library_label(Library.JOURNAL, "en") == "Journal Literature Database"
    assert library_label(Library.THESIS, "zh") == "学位论文库"
    assert library_label(Library.PATENT, "en") == "Patent Database"
    assert QualityStatus.ACCEPTED.value == "accepted"
    assert QualityStatus.QUARANTINED.value == "quarantined"
