from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ZH_ROOT = ROOT.parent / "SSBR"


def test_english_frontend_does_not_import_the_chinese_project_runtime() -> None:
    app_source = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")
    database_source = (ROOT / "demo" / "database_app.py").read_text(encoding="utf-8")

    for source in (app_source, database_source):
        assert "SSBR_CANONICAL_PROJECT_ROOT" not in source
        assert "DEFAULT_CANONICAL_ROOT" not in source
        assert "_load_canonical_database_workbench" not in source
        assert str(ZH_ROOT) not in source


def test_english_standalone_launcher_uses_the_project_local_runtime() -> None:
    source = (ROOT / "run_app.ps1").read_text(encoding="utf-8-sig")

    assert "canonicalRoot" not in source
    assert 'Join-Path $PSScriptRoot ".venv\\Scripts\\python.exe"' in source
    assert 'Join-Path $PSScriptRoot "demo\\app.py"' in source
    assert "shared canonical SSBR runtime" not in source


def test_english_database_path_contract_hides_local_paths() -> None:
    from scripts.kb_database import KnowledgeDocument

    document = KnowledgeDocument(
        source_type="thesis",
        source_label="Thesis",
        doc_id="THESIS-TEST",
        title="English title",
        author="A. Author",
        year="2026",
        summary_path=str(ROOT / "Thesis" / "THESIS-TEST" / "summary.md"),
        text_quality="good",
        updated_at="2026-08-15",
        keywords=["SSBR"],
    )

    assert document.to_row()[-1] == "View details"
