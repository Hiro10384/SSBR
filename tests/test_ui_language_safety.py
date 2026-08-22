import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_english_primary_navigation_contains_four_sibling_tabs():
    tree = ast.parse((ROOT / "demo" / "app.py").read_text(encoding="utf-8"))
    tab_groups: list[list[str]] = []

    for node in ast.walk(tree):
        if not isinstance(node, ast.With):
            continue
        is_tabs = any(
            isinstance(item.context_expr, ast.Call)
            and isinstance(item.context_expr.func, ast.Attribute)
            and item.context_expr.func.attr == "Tabs"
            for item in node.items
        )
        if not is_tabs:
            continue

        labels: list[str] = []
        for child in node.body:
            if not isinstance(child, ast.With):
                continue
            for item in child.items:
                expression = item.context_expr
                if not (
                    isinstance(expression, ast.Call)
                    and isinstance(expression.func, ast.Attribute)
                    and expression.func.attr == "TabItem"
                    and expression.args
                    and isinstance(expression.args[0], ast.Constant)
                    and isinstance(expression.args[0].value, str)
                ):
                    continue
                labels.append(expression.args[0].value)
        tab_groups.append(labels)

    assert [
        "Search and QA",
        "Synthesis Analysis",
        "Comparison Analysis",
        "Formula Design",
    ] in tab_groups


def test_english_ui_hides_internal_ranking_and_document_identifiers():
    text = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")

    assert 'UI_SHOW_QUERY_REWRITE = _env_bool("RAG_UI_SHOW_QUERY_REWRITE", False)' in text
    assert 'choices.append(f"{item[\'index\']}. {item[\'sample_id\']}")' not in text
    assert '## {item[\'sample_id\']}' not in text
    assert 'source=item["sample_id"]' not in text
    assert "**Match**: {item['similarity']:.3f}" not in text
    assert "**Data quality**" not in text
    assert "**Rerank score**" not in text
    assert "**Model**" not in text
    assert "str(exc)[:300]" not in text


def test_english_legacy_display_methods_do_not_emit_chinese_statuses():
    text = (ROOT / "scripts" / "models.py").read_text(encoding="utf-8")

    assert 'values.append(v if v else "数据不足")' not in text
    assert 'f"（{self.confidence.value}置信度' not in text


def test_english_database_ui_hides_ids_hashes_paths_and_raw_errors():
    text = (ROOT / "demo" / "database_app.py").read_text(encoding="utf-8")

    assert '"Document ID"' not in text
    assert "Draft ID: `" not in text
    assert "Source SHA-256" not in text
    assert "Path: `" not in text
    assert 'return f"*Failed to read document: {exc}*"' not in text
    assert 'label="Document ID"' not in text


def test_legacy_english_formatter_is_english_and_hides_internal_ids():
    from demo.data_formatter import format_detail_as_markdown, format_result_for_display

    summary = """---
sample_id: SSBR-901
paper_title: Evidence-backed English paper
authors: A. Researcher
year: 2026
functionalization:
  functional_group: epoxy
  reagent: ENR-51
  degree: not reported
---
# SSBR-901 Comprehensive Profile

## One-Sentence Summary
Epoxy-functionalized SSBR improved silica interaction in the reported system.
"""
    result = format_result_for_display("SSBR-901", 0.82, summary, 1)
    text = format_detail_as_markdown(result)

    assert "Document relevance" not in text  # detail separates content from ranking metadata
    assert "Epoxy" in text
    assert "SSBR-901" not in text
    assert not any("\u4e00" <= char <= "\u9fff" for char in text)


def test_english_trend_extrapolation_and_validation_messages_are_english():
    from scripts.models import DataRange
    from scripts.synthesis.extrapolator import Extrapolator
    from scripts.synthesis.hallucination_validator import ZeroHallucinationValidator
    from scripts.synthesis.trend_analyzer import TrendAnalyzer

    trend = TrendAnalyzer()._analyze_relationship(
        [
            {"sample_id": "hidden-1", "x_value": 1.0, "y_value": 10.0},
            {"sample_id": "hidden-2", "x_value": 2.0, "y_value": 12.0},
            {"sample_id": "hidden-3", "x_value": 3.0, "y_value": 14.0},
        ],
        "Functionalization degree",
        "Tensile strength",
        "functionalization_degree",
        "tensile_strength",
    )
    _, boundary_warning = Extrapolator().validate_boundary(
        4.0,
        DataRange(
            field_name="functionalization_degree",
            min_value=1.0,
            max_value=3.0,
            unit="wt%",
            data_points=3,
        ),
    )
    validation = ZeroHallucinationValidator().validate(
        "The literature provides a qualitative mechanism only.",
        [],
    )
    visible = "\n".join(
        [trend.trend_description, boundary_warning or "", *validation.warnings]
    )

    assert "increasing trend" in visible
    assert "outside the observed data range" in visible
    assert "No numeric data points" in visible
    assert not any("\u4e00" <= char <= "\u9fff" for char in visible)


def test_english_backend_preserves_specialized_modes_and_keeps_evidence_synthesis_task_aware():
    text = (ROOT / "scripts" / "qa_engine.py").read_text(encoding="utf-8")
    renderer = text.split("def _build_v2_synthesis_response", 1)[1].split(
        "def _run_v2_synthesis", 1
    )[0]

    assert "generated.answer_text = comparison_evidence_report" in renderer
    assert "select_formula_answer(" in renderer
    assert "+ qualitative_formula_guidance" not in renderer
    synthesis_branch = renderer.split("elif mode == SynthesisMode.SYNTHESIS:", 1)[1].split(
        "evidence_packets =", 1
    )[0]
    assert "if not generated.answer_text.strip()" in synthesis_branch
    assert "generated.answer_text = evidence_bounded_fallback" in synthesis_branch
    assert "recommendation_evidence_report" not in synthesis_branch


def test_english_formula_ui_uses_formula_decision_status_and_dedicated_renderer():
    text = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")
    summary = text.split("def _formula_evidence_summary", 1)[1].split(
        "def _answer_type_label", 1
    )[0]
    formula = text.split("def design_formula", 1)[1].split("def system_status", 1)[0]

    assert "formula_decision_coverage" in summary
    assert "Target coverage" in summary
    assert "Direct SSBR sources" in summary
    assert 'report.get("coverage"' not in summary
    assert "_friendly_formula_text(response)" in formula
    assert "_friendly_synthesis_text(" not in formula


def test_formula_mobile_width_rules_are_scoped_to_the_active_formula_tab():
    text = (ROOT / "demo" / "app.py").read_text(encoding="utf-8")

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
