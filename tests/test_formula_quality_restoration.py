from __future__ import annotations

from pathlib import Path

from scripts.qa_engine import (
    build_formula_validation_packets,
    formula_output_issues,
    select_formula_answer,
)
from scripts.rag_v2.graded_output import qualitative_formula_guidance
from scripts.rag_v2.formula_analysis import (
    analyze_formula_evidence,
    complete_formula_answer,
    formula_grounding_issues,
    formula_validation_packets,
    render_formula_candidate,
    validate_formula_numeric_claims,
)
from scripts.utils.evidence_packer import validate_answer_against_packets
from scripts.utils.prompt_templates import (
    FORMULA_DESIGN_SYSTEM_PROMPT,
    FORMULA_DESIGN_SYSTEM_PROMPT_EN,
    build_formula_prompt,
)


ROOT = Path(__file__).resolve().parents[1]


def test_validated_formula_analysis_is_preserved_as_the_primary_result() -> None:
    generated = """## 结论摘要

优先验证环氧官能化 SSBR 与白炭黑偶联路线；当前证据支持候选方向，但不足以给出完整工业配方。

## 建议配方与证据

| 设计项 | 建议 | 证据依据 | 适用边界 |
|---|---|---|---|
| 结构改性 | 环氧官能化 | 文献报告填料—聚合物作用增强 | 需在同一 SSBR 体系复现 |

## 目标逐项分析

- 湿抓：作为优先筛选目标。
- 滚阻：与湿抓在同配方、同条件下联合验证。

## 实验验证方案

1. 复现文献路线。
2. 设置小范围梯度。
"""

    selected = select_formula_answer(
        generated,
        {"status": "sufficient"},
        {"items": []},
        locale="zh",
    )

    assert selected == generated.strip()
    assert "结论摘要" in selected
    assert "目标逐项分析" in selected
    assert "推荐方向与证据边界" not in selected


def test_empty_formula_analysis_uses_actionable_evidence_bounded_fallback() -> None:
    report = {
        "output_mode": "qualitative_formula",
        "coverage": {
            "covered_count": 1,
            "required_count": 4,
            "missing": ["structure_modification", "performance_metrics", "mechanism"],
        },
    }
    pool = {
        "items": [
            {
                "entity_ids": ["coupling:tespt"],
                "evidence_categories": ["filler_coupling"],
                "evidence_text": "文献在 SSBR/白炭黑体系中采用 TESPT。",
                "metadata": {
                    "document_title": "SSBR 白炭黑偶联研究",
                    "source_type": "journal",
                },
            }
        ]
    }

    selected = select_formula_answer("  ", report, pool, locale="zh")

    assert "## 建议配方与证据" in selected
    assert "TESPT（Si69）偶联体系" in selected
    assert "## 实验验证方案" in selected
    assert "SSBR 白炭黑偶联研究" in selected
    assert "推荐方向与证据边界" not in selected


def test_formula_engine_does_not_overwrite_a_validated_answer_with_fixed_reports() -> None:
    source = (ROOT / "scripts" / "qa_engine.py").read_text(encoding="utf-8")
    formula = source.split("def _design_formula_v2", 1)[1].split(
        "def _compare_v2", 1
    )[0]

    assert "select_formula_answer(" in formula
    assert "answer_text = (\n            recommendation_evidence_report(" not in formula
    assert "build_formula_fact_validation_packets(" in formula
    assert "formula_grounding_issues(" in formula
    assert "check_zero_hallucination" not in formula


def test_formula_numeric_validation_includes_fused_evidence() -> None:
    legacy_packets = [{"hit_chunk": "No structured number was extracted."}]
    fused_pool = {
        "items": [
            {
                "evidence_text": "The source reports modulus at 300% strain and testing at 60°C.",
                "metric_name": "modulus",
            }
        ]
    }

    packets = build_formula_validation_packets(legacy_packets, fused_pool)
    validation = validate_answer_against_packets(
        "The candidate was evaluated at 300% strain and 60°C.",
        packets,
    )

    assert validation["valid"] is True
    assert len(packets) == 2


def test_formula_fallback_deduplicates_sources_and_localizes_support_summary() -> None:
    report = {
        "output_mode": "qualitative_formula",
        "coverage": {"covered_count": 2, "required_count": 4, "missing": []},
    }
    shared_metadata = {"document_title": "同一篇环氧白炭黑研究", "source_type": "journal"}
    pool = {
        "items": [
            {
                "entity_ids": ["functionalization:epoxy"],
                "evidence_categories": ["structure_modification"],
                "evidence_text": "Epoxidized SSBR was evaluated with silica.",
                "metadata": shared_metadata,
            },
            {
                "entity_ids": ["coupling:tespt"],
                "evidence_categories": ["filler_coupling"],
                "evidence_text": "TESPT was used as the silica coupling agent.",
                "metadata": shared_metadata,
            },
        ]
    }

    text = qualitative_formula_guidance(report, pool, locale="zh")

    assert text.count("同一篇环氧白炭黑研究") == 1
    assert "Epoxidized SSBR was evaluated" not in text
    assert "TESPT was used" not in text
    assert "## 关键文献证据" in text


def test_formula_prompt_requires_readable_target_by_target_evidence_analysis() -> None:
    for requirement in (
        "结论摘要",
        "建议配方与证据",
        "目标逐项分析",
        "关键文献证据",
        "实验验证方案",
        "不得重复粘贴同一证据",
        "输出语言",
    ):
        assert requirement in FORMULA_DESIGN_SYSTEM_PROMPT

    assert "结论摘要 /" not in FORMULA_DESIGN_SYSTEM_PROMPT
    assert "Recommendation Summary" in FORMULA_DESIGN_SYSTEM_PROMPT_EN
    assert "Target-by-Target Analysis" in FORMULA_DESIGN_SYSTEM_PROMPT_EN

    english_prompt = build_formula_prompt(
        target_description="High wet grip and low rolling resistance",
        target_properties={"wet_grip": "high", "rolling_resistance": "low"},
        samples=[],
        locale="en",
    )
    assert "## User Requirement" in english_prompt
    assert "## 用户需求" not in english_prompt
    assert "## Mandatory Target-by-Target Headings" in english_prompt
    assert "**Wet grip**" in english_prompt
    assert "**Rolling resistance**" in english_prompt


def test_formula_engine_selects_locale_prompt_and_allows_complete_output() -> None:
    source = (ROOT / "scripts" / "qa_engine.py").read_text(encoding="utf-8")
    formula = source.split("def _design_formula_v2", 1)[1].split(
        "def _compare_v2", 1
    )[0]

    assert "FORMULA_DESIGN_SYSTEM_PROMPT_EN" in formula
    assert "locale=self.config.locale" in formula
    assert "llm_config.max_tokens = 1600" in formula
    assert "complete_formula_answer(" in formula
    assert "removed_claim_count" in formula
    assert "for attempt in range(2)" not in formula


def test_formula_structure_validator_rejects_empty_rows_and_missing_steps() -> None:
    broken = """## Recommendation Summary
Candidate route.
## Recommended Formulation and Evidence
| Design item | Recommendation | Evidence basis and applicability boundary |
|---|---|---|
|
| Filler and coupling | Silica | Supported |
## Target-by-Target Analysis
Wet grip and rolling resistance are discussed together.
## Key Literature Evidence
- Evidence.
## Experimental Validation Plan
1.
2. Run one test.
3.
"""

    issues = formula_output_issues(
        broken,
        {"wet_grip": "high", "rolling_resistance": "low"},
        locale="en",
    )

    assert any("empty Markdown" in issue for issue in issues)
    assert any("experimental steps" in issue for issue in issues)
    assert any("Wet grip" in issue for issue in issues)


def test_formula_structure_validator_accepts_complete_target_specific_output() -> None:
    complete = """## Recommendation Summary
Candidate route.
## Recommended Formulation and Evidence
| Design item | Recommendation | Evidence basis and applicability boundary |
|---|---|---|
| Structure modification | Epoxy SSBR | Supported |
| Filler and coupling | Silica/TESPT | Supported |
| Functionalization degree/loading | Experimental | Bounded |
## Target-by-Target Analysis
- **Wet grip:** Use the proxy under matched conditions.
- **Rolling resistance:** Measure on the same formulation.
## Key Literature Evidence
- Evidence source.
## Experimental Validation Plan
1. Reproduce the baseline.
2. Run the bounded matrix.
3. Apply the decision criterion.
"""

    assert formula_output_issues(
        complete,
        {"wet_grip": "high", "rolling_resistance": "low"},
        locale="en",
    ) == []


def _formula_item(
    *,
    evidence_id: str,
    source_id: str,
    text: str,
    metric: str = "",
    value: str = "",
    unit: str = "",
    material: str = "SSBR/silica",
    entities: list[str] | None = None,
    categories: list[str] | None = None,
) -> dict:
    return {
        "evidence_id": evidence_id,
        "qualified_id": source_id,
        "source_type": "journal",
        "metric_name": metric,
        "value": value,
        "unit": unit,
        "condition": "",
        "page": "7",
        "evidence_text": text,
        "numeric_evidence_eligible": True,
        "entity_ids": entities or [],
        "evidence_categories": categories or [],
        "material_system": material,
        "formulation_id": source_id,
        "metadata": {"document_title": f"Source {source_id}"},
    }


def test_formula_fact_layer_rejects_condition_and_categorical_false_numbers() -> None:
    pool = {
        "items": [
            _formula_item(
                evidence_id="ev-pressure",
                source_id="S1",
                text="The compound was vulcanized at 150 C and 15 MPa.",
                metric="tensile_strength",
                value="15 MPa",
                unit="MPa",
                categories=["performance_metrics", "mechanism"],
            ),
            _formula_item(
                evidence_id="ev-temp",
                source_id="S2",
                text="The specimen was tested at 60°C.",
                metric="tan_delta_60c",
                value="60",
                unit="C",
                categories=["performance_metrics"],
            ),
            _formula_item(
                evidence_id="ev-category",
                source_id="S3",
                text="A coupling agent was reported for the SSBR/silica compound.",
                metric="coupling_agent",
                value="coupling agent",
                categories=["filler_coupling"],
            ),
        ]
    }

    analysis = analyze_formula_evidence(pool)

    assert analysis["parameter_ranges"] == []
    assert all(not fact["numeric_valid"] for fact in analysis["facts"])
    packets = formula_validation_packets(analysis)
    assert all(not packet["key_numeric_values"] for packet in packets)
    validation = validate_formula_numeric_claims(
        "使用 65 phr 填料、4 phr 偶联剂、0.4-0.6 摩尔比并在 130-200℃ 处理。",
        packets,
    )
    assert not validation["valid"]
    assert len(validation["unsupported_numbers"]) == 4


def test_formula_grounding_flags_uncited_superiority_but_not_bounded_language() -> None:
    analysis = analyze_formula_evidence(
        {
            "items": [
                _formula_item(
                    evidence_id="ev-ab12",
                    source_id="S1",
                    text="SSBR wet grip improved in the reported system.",
                    entities=["functionalization:epoxy"],
                    categories=["structure_modification", "performance_metrics"],
                )
            ]
        }
    )

    unsupported = formula_grounding_issues(
        "该路线是最佳方案。",
        analysis,
        locale="zh",
    )
    bounded = formula_grounding_issues(
        "该候选不代表已经获得最优配方。",
        analysis,
        locale="zh",
    )

    assert unsupported["unsupported_superiority_claims"]
    assert not bounded["unsupported_superiority_claims"]


def test_structured_process_conditions_are_displayable_but_not_range_values() -> None:
    item = _formula_item(
        evidence_id="ev-cond",
        source_id="SSBR-COND",
        text="The reported SSBR compound used a controlled mixing condition.",
        categories=["mechanism"],
    )
    item["condition"] = "mixed at 150°C for 5 min"
    analysis = analyze_formula_evidence({"items": [item]})

    assert analysis["parameter_ranges"] == []
    assert validate_formula_numeric_claims(
        "Process boundary: 150°C for 5 min.",
        formula_validation_packets(analysis),
    )["valid"]


def test_formula_range_uses_same_class_sources_and_excludes_natural_rubber() -> None:
    pool = {
        "items": [
            _formula_item(
                evidence_id="ev-8",
                source_id="SSBR-A",
                text="Epoxidation degree of ESSBR was 8% in an SSBR/silica compound.",
                metric="functionalization_degree",
                value="8%",
                unit="%",
                entities=["functionalization:epoxy"],
                categories=["structure_modification"],
            ),
            _formula_item(
                evidence_id="ev-169",
                source_id="SSBR-B",
                text="Epoxidation degree of ESSBR was 16.9% in an SSBR/silica compound.",
                metric="functionalization_degree",
                value="16.9%",
                unit="%",
                entities=["functionalization:epoxy"],
                categories=["structure_modification"],
            ),
            _formula_item(
                evidence_id="ev-nr",
                source_id="NR-C",
                text="Epoxidation degree was 30% in natural rubber/silica.",
                metric="functionalization_degree",
                value="30%",
                unit="%",
                material="natural rubber/silica",
                entities=["functionalization:epoxy"],
                categories=["structure_modification"],
            ),
        ]
    }

    analysis = analyze_formula_evidence(pool)
    derived = analysis["parameter_ranges"][0]

    assert derived["kind"] == "range"
    assert derived["minimum"] == 8
    assert derived["maximum"] == 16.9
    assert derived["source_count"] == 2
    assert 30 not in derived["values"]
    assert derived["transfer_risk"] == "medium"
    packets = formula_validation_packets(analysis)
    assert validate_formula_numeric_claims(
        f"文献观察范围为 {derived['minimum']:g}–{derived['maximum']:g} %。",
        packets,
    )["valid"]


def test_formula_single_source_value_remains_an_anchor() -> None:
    item = _formula_item(
        evidence_id="ev-anchor",
        source_id="SSBR-A",
        text="Epoxidation degree of ESSBR was 8% in an SSBR/silica compound.",
        metric="functionalization_degree",
        value="8%",
        unit="%",
        entities=["functionalization:epoxy"],
        categories=["structure_modification"],
    )

    analysis = analyze_formula_evidence({"items": [item]})

    assert analysis["parameter_ranges"][0]["kind"] == "anchor"
    assert validate_formula_numeric_claims(
        "来源锚点为 8 %。",
        formula_validation_packets(analysis),
    )["valid"]


def test_formula_completion_repairs_structure_without_discarding_supported_summary() -> None:
    evidence = _formula_item(
        evidence_id="ev-route",
        source_id="SSBR-A",
        text="Epoxidized SSBR with silica improved wet-skid resistance and reduced rolling resistance.",
        entities=["functionalization:epoxy", "coupling:tespt"],
        categories=["structure_modification", "filler_coupling", "performance_metrics"],
    )
    analysis = analyze_formula_evidence({"items": [evidence]})
    broken = """## 方案摘要

保留这条已经通过证据检查的关键结论：环氧官能化 SSBR（ESSBR）作为主候选。

## 实验方案

1）复现来源路线。
"""

    completed, diagnostics = complete_formula_answer(broken, analysis, locale="zh")

    assert "保留这条已经通过证据检查的关键结论" in completed
    assert "## 建议配方与证据" in completed
    assert "## 目标逐项分析" in completed
    assert "## 关键文献证据" in completed
    assert len([line for line in completed.splitlines() if line.startswith(("1. ", "2. ", "3. "))]) == 3
    assert diagnostics["structure_normalized"] is True


def test_formula_candidate_renderer_limits_alternatives_and_keeps_five_sections() -> None:
    items = []
    for index, entity in enumerate(
        [
            "functionalization:epoxy",
            "functionalization:amino",
            "functionalization:hydroxyl",
            "functionalization:siloxane",
        ],
        1,
    ):
        items.append(
            _formula_item(
                evidence_id=f"ev-{index}",
                source_id=f"SSBR-{index}",
                text=f"SSBR/silica wet grip and rolling resistance study for {entity}.",
                entities=[entity],
                categories=["structure_modification", "performance_metrics"],
            )
        )
    analysis = analyze_formula_evidence({"items": items})
    rendered = render_formula_candidate(analysis, locale="en")

    assert len(analysis["candidates"]) == 3
    assert len(analysis["alternative_candidates"]) == 2
    for heading in (
        "Recommendation Summary",
        "Recommended Formulation and Evidence",
        "Target-by-Target Analysis",
        "Key Literature Evidence",
        "Experimental Validation Plan",
    ):
        assert f"## {heading}" in rendered
