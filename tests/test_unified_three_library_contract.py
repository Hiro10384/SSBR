from demo import database_app
from scripts import build_canonical_indexes
from scripts import ingestion_jobs
from scripts import remediate_canonical_summaries
from scripts.kb_database import KnowledgeDocument


EXPECTED_LIBRARIES = ("journal", "thesis", "patent")


def test_all_runtime_library_contracts_expose_the_same_three_libraries():
    assert build_canonical_indexes.FORMAL_LIBRARIES == EXPECTED_LIBRARIES
    assert remediate_canonical_summaries.FORMAL_LIBRARIES == EXPECTED_LIBRARIES
    assert ingestion_jobs.TARGET_KBS == set(EXPECTED_LIBRARIES)
    assert tuple(value for _label, value in database_app.SOURCE_CHOICES) == (
        "all",
        *EXPECTED_LIBRARIES,
    )
    assert tuple(value for _label, value in database_app.TARGET_CHOICES) == (
        EXPECTED_LIBRARIES
    )


def test_patent_row_uses_patent_type_and_true_source_language(monkeypatch):
    monkeypatch.setenv("SSBR_LOCALE", "en")
    document = KnowledgeDocument(
        source_type="patent",
        source_label="Patent Database",
        doc_id="Patent-001",
        title="Functionalized solution-polymerized styrene-butadiene rubber",
        author="Example Inventor",
        year="2023",
        summary_path="/tmp/Patent-001/summary_en.md",
        text_quality="good",
        updated_at="2026-07-23",
        keywords=["SSBR"],
        document_type="patent",
        language="en",
    )

    row = document.to_row()

    assert row[0] == "Patent-001"
    assert row[2] == "Patent Database / Patent"
    assert row[3] == "English"


def test_language_column_is_not_derived_from_thesis_subtype(monkeypatch):
    monkeypatch.setenv("SSBR_LOCALE", "en")
    chinese = KnowledgeDocument(
        source_type="thesis",
        source_label="Thesis Database",
        doc_id="Thesis-001",
        title="Chinese thesis",
        author="",
        year="",
        summary_path="/tmp/Thesis-001/summary_en.md",
        text_quality="good",
        updated_at="",
        keywords=[],
        document_type="thesis",
        language="zh",
    )
    english = KnowledgeDocument(
        source_type="thesis",
        source_label="Thesis Database",
        doc_id="Thesis-054",
        title="English thesis",
        author="",
        year="",
        summary_path="/tmp/Thesis-054/summary_en.md",
        text_quality="good",
        updated_at="",
        keywords=[],
        document_type="thesis",
        language="en",
    )

    assert chinese.to_row()[3] == "Chinese"
    assert english.to_row()[3] == "English"
