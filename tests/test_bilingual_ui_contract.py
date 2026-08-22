from __future__ import annotations

from pathlib import Path

from demo.ui_contract import (
    FEATURE_CONTRACT,
    RESULT_TABLE_COLUMNS,
    UI_TOKENS,
    validate_feature_contract,
)


def test_feature_contract_has_identical_zh_en_component_ids() -> None:
    assert validate_feature_contract() == []
    assert set(FEATURE_CONTRACT) >= {
        "qa_answer",
        "qa_search_only",
        "synthesis",
        "comparison",
        "formula",
        "evidence_detail",
        "document_detail",
        "export",
        "language_switch",
        "error",
        "empty",
        "loading",
    }


def test_all_result_modes_use_declared_stable_columns() -> None:
    assert RESULT_TABLE_COLUMNS["qa"] == (
        "rank",
        "literature_or_scheme",
        "source_type",
        "document_relevance",
        "evidence_preview",
    )
    assert RESULT_TABLE_COLUMNS["comparison"] == (
        "metric",
        "scheme_a_literature_finding",
        "scheme_b_literature_finding",
        "comparison_and_comparability",
    )


def test_layout_tokens_are_locale_independent() -> None:
    assert UI_TOKENS["page_max_width"] == "1440px"
    assert UI_TOKENS["control_height"] == "42px"
    assert UI_TOKENS["card_padding"] == "20px"
    assert UI_TOKENS["mobile_breakpoint"] == "760px"


def test_both_localized_shells_consume_shared_ids_and_css() -> None:
    root = Path(__file__).resolve().parents[1]
    english_root = root.parent / "SSBR（英文版）"
    sources = [
        (root / "demo" / "app.py").read_text(encoding="utf-8"),
        (english_root / "demo" / "app.py").read_text(encoding="utf-8"),
    ]

    for source in sources:
        assert "from demo.ui_contract import SHARED_CSS" in source
        for component_id in ("qa-answer", "qa-search-only", "synthesis", "comparison", "formula"):
            assert f'elem_id="{component_id}"' in source


def test_english_database_route_uses_the_canonical_ingestion_workflow() -> None:
    root = Path(__file__).resolve().parents[1]
    english_app = (root.parent / "SSBR（英文版）" / "demo" / "app.py").read_text(
        encoding="utf-8"
    )
    database_app = (root / "demo" / "database_app.py").read_text(encoding="utf-8")

    assert "from demo.database_app import (" in english_app
    for shared_database_symbol in (
        "DATABASE_CSS",
        "DATABASE_I18N",
        "DATABASE_I18N_HEAD",
        "DATABASE_THEME",
        "create_database_demo",
    ):
        assert shared_database_symbol in english_app
    for operation in (
        "submit_ingestion_job",
        "save_ingestion_draft",
        "validate_ingestion_job",
        "commit_ingestion_job",
        "retry_ingestion_job_index",
    ):
        assert operation in database_app
    assert 'DATABASE_LOCALE = "en" if os.environ.get("SSBR_LOCALE"' in database_app
