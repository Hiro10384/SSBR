"""Shared component and layout contract for Chinese and English SSBR shells."""

from __future__ import annotations

from typing import Dict, Tuple


UI_TOKENS = {
    "page_max_width": "1440px",
    "control_height": "42px",
    "button_height": "42px",
    "card_padding": "20px",
    "section_gap": "20px",
    "card_radius": "8px",
    "mobile_breakpoint": "760px",
}

RESULT_TABLE_COLUMNS: Dict[str, Tuple[str, ...]] = {
    "qa": (
        "rank",
        "literature_or_scheme",
        "source_type",
        "document_relevance",
        "evidence_preview",
    ),
    "synthesis": (
        "parameter",
        "recommendation",
        "evidence_status",
        "evidence_grade",
        "applicability_and_limitations",
    ),
    "comparison": (
        "metric",
        "scheme_a_literature_finding",
        "scheme_b_literature_finding",
        "comparison_and_comparability",
    ),
    "formula": (
        "parameter",
        "recommendation",
        "evidence_status",
        "evidence_grade",
        "applicability_and_limitations",
    ),
}


def _feature(component_id: str, zh: str, en: str) -> dict:
    return {
        "component_id": component_id,
        "zh": {"component_id": component_id, "label": zh},
        "en": {"component_id": component_id, "label": en},
    }


FEATURE_CONTRACT = {
    "qa_answer": _feature("qa-answer", "AI 检索并生成回答", "AI retrieval and answer"),
    "qa_search_only": _feature("qa-search-only", "仅检索推荐", "Search recommendations only"),
    "synthesis": _feature("synthesis", "综合分析", "Synthesis analysis"),
    "comparison": _feature("comparison", "对比分析", "Comparison analysis"),
    "formula": _feature("formula", "配方设计", "Formula design"),
    "evidence_detail": _feature("evidence-detail", "证据详情", "Evidence details"),
    "document_detail": _feature("document-detail", "文献详情", "Document details"),
    "export": _feature("export", "导出报告", "Export report"),
    "language_switch": _feature("language-switch", "语言切换", "Language switch"),
    "error": _feature("error-state", "错误提示", "Error state"),
    "empty": _feature("empty-state", "空状态", "Empty state"),
    "loading": _feature("loading-state", "加载状态", "Loading state"),
}


def validate_feature_contract() -> list[str]:
    errors = []
    seen = set()
    for feature_name, item in FEATURE_CONTRACT.items():
        component_id = item.get("component_id")
        if not component_id:
            errors.append(f"{feature_name}: missing component_id")
            continue
        if component_id in seen:
            errors.append(f"{feature_name}: duplicate component_id {component_id}")
        seen.add(component_id)
        for locale in ("zh", "en"):
            localized = item.get(locale) or {}
            if localized.get("component_id") != component_id:
                errors.append(f"{feature_name}: {locale} component id differs")
            if not localized.get("label"):
                errors.append(f"{feature_name}: {locale} label missing")
    return errors


SHARED_CSS = f"""
.gradio-container {{ max-width: {UI_TOKENS['page_max_width']} !important; margin: 0 auto; }}
.ssbr-card {{ padding: {UI_TOKENS['card_padding']}; border-radius: {UI_TOKENS['card_radius']}; }}
button, input, textarea, select {{ min-height: {UI_TOKENS['control_height']}; }}
table {{ width: 100%; table-layout: fixed; }}
th, td {{ overflow-wrap: anywhere; vertical-align: top; }}
#comparison-output {{ overflow-x: auto; }}
#comparison-output table {{ min-width: 1280px; table-layout: fixed; }}
#comparison-output th, #comparison-output td {{
  vertical-align: top;
  white-space: normal;
  overflow-wrap: anywhere;
  line-height: 1.55;
}}
#comparison-output th:nth-child(1), #comparison-output td:nth-child(1) {{
  width: 12%;
  min-width: 150px;
  position: sticky;
  left: 0;
  z-index: 1;
  background: var(--background-fill-primary, #fff);
}}
#comparison-output th:nth-child(2), #comparison-output td:nth-child(2),
#comparison-output th:nth-child(3), #comparison-output td:nth-child(3) {{ width: 29%; }}
#comparison-output th:nth-child(4), #comparison-output td:nth-child(4) {{ width: 30%; }}
@media (max-width: {UI_TOKENS['mobile_breakpoint']}) {{
  .gradio-container {{ width: 100% !important; padding: 12px !important; }}
  table {{ table-layout: auto; }}
  #comparison-output table {{ table-layout: fixed; }}
}}
"""


