from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_chinese_ui_rerank_defaults_to_full_v54_path():
    app_text = (PROJECT_ROOT / "demo" / "app.py").read_text(encoding="utf-8")
    env_example = (PROJECT_ROOT / ".env.example").read_text(encoding="utf-8")

    assert "RAG_UI_ENABLE_RERANK=true" in env_example
    assert 'UI_ENABLE_RERANK = env_bool("RAG_UI_ENABLE_RERANK", True)' in app_text


def test_chinese_synthesis_ui_uses_frontend_target_not_historical_sla():
    app_text = (PROJECT_ROOT / "demo" / "app.py").read_text(encoding="utf-8")

    assert "UI_SYNTHESIS_TARGET_MS" in app_text
    assert "耗时较长" in app_text
