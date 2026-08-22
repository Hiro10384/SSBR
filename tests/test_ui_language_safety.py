from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_chinese_ui_does_not_render_backend_status_or_confidence_enums():
    text = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")

    assert 'UI_SHOW_QUERY_REWRITE = env_bool("RAG_UI_SHOW_QUERY_REWRITE", False)' in text
    assert 'f"- 输出模式：{mode}"' not in text
    assert 'response.evidence_sufficiency.get("status", "unknown")' not in text
    assert "**置信度**: {f.confidence.value}" not in text
    assert "str(e)[:100]" not in text


def test_chinese_legacy_comparison_fallback_is_more_specific_than_data_insufficient():
    text = (ROOT / "scripts" / "models.py").read_text(encoding="utf-8")

    assert 'values.append(v if v else "数据不足")' not in text


def test_chinese_database_ui_hides_ids_hashes_paths_and_raw_errors():
    text = (ROOT / "demo" / "database_app.py").read_text(encoding="utf-8")

    assert '"文档 ID"' not in text
    assert "任务 ID：`" not in text
    assert "PDF SHA-256" not in text
    assert "入库路径：`" not in text
    assert "错误代码：`" not in text
    assert 'return f"读取失败：{exc}"' not in text
    assert 'label="期刊样本 ID"' not in text


def test_all_analysis_surfaces_use_backend_validated_answers():
    text = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")
    synthesis = text.split("def synthesize_answer", 1)[1].split("def _evidence_status_markdown", 1)[0]
    comparison = text.split("def compare_schemes", 1)[1].split("def design_formula", 1)[0]
    formula = text.split("def design_formula", 1)[1].split("EXAMPLE_QUERIES", 1)[0]

    assert "answer.answer_text" in synthesis
    assert "_evidence_status_markdown" not in synthesis
    assert "_confidence_profile_markdown" not in synthesis
    assert "answer.answer_text" in comparison
    assert "answer.answer_text" in formula
    assert "comparison_evidence_report" not in comparison
    assert "recommendation_evidence_report" not in synthesis
    assert "recommendation_evidence_report" not in formula
    assert "_formula_evidence_summary" in formula
    assert "目标覆盖" in text
    assert "直接 SSBR 来源" in text
    assert 'report.get("coverage"' not in text.split("def _formula_evidence_summary", 1)[1].split("def compare_schemes", 1)[0]
    assert "_evidence_status_markdown" not in formula
    assert "_confidence_profile_markdown" not in formula
    assert "| 优势方 |" not in comparison

    english = (ROOT.parent / "SSBR（英文版）" / "demo" / "app.py").read_text(
        encoding="utf-8"
    )
    english_synthesis = english.split("def synthesize_answer", 1)[1].split(
        "def compare_schemes", 1
    )[0]
    english_comparison = english.split("def compare_schemes", 1)[1].split(
        "def design_formula", 1
    )[0]
    english_formula = english.split("def design_formula", 1)[1].split("def system_status", 1)[0]
    assert "_friendly_synthesis_text(" in english_synthesis
    assert '"synthesis answer"' in english_synthesis
    assert "include_evidence_annotations=False" in english_synthesis
    assert "answer.answer_text" in english_comparison
    assert "comparison_evidence_report" not in english_comparison
    assert "_friendly_formula_text(response)" in english_formula
    assert "_friendly_synthesis_text(" not in english_formula


def test_formula_mobile_width_rules_are_scoped_to_the_active_formula_tab():
    for app_path in (
        ROOT / "demo" / "app.py",
        ROOT.parent / "SSBR（英文版）" / "demo" / "app.py",
    ):
        text = app_path.read_text(encoding="utf-8")
        assert 'elem_classes="formula-design-tab"' in text
        assert "body.formula-design-active" in text
        assert "(() => {" in text
        assert 'button.getAttribute("aria-selected") === "true"' in text
        assert "new MutationObserver" not in text.split("FORMULA_TAB_JS", 1)[1].split('"""', 1)[0]
        assert "setTimeout(syncFormulaWidth, 0)" in text
        assert "js=FORMULA_TAB_JS" in text
        assert "head=FORMULA_TAB_HEAD" in text
        assert ".formula-design-tab .prose" in text
        assert text.count('elem_classes="formula-design-tab"') == 1
