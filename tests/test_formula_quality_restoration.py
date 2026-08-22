from __future__ import annotations

from pathlib import Path

from scripts.qa_engine import (
    _formula_validation,
    _repair_formula_claims,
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
from scripts.utils.prompt_templates import FORMULA_DESIGN_SYSTEM_PROMPT


ROOT = Path(__file__).resolve().parents[1]


def test_validated_english_formula_analysis_is_preserved() -> None:
    generated = """## Recommendation Summary

Prioritize an evidence-supported functionalization and silica-coupling candidate.

## Target-by-Target Analysis

- Wet grip: screen under the reported material system.
- Rolling resistance: measure on the same formulation under matched conditions.

## Experimental Validation Plan

1. Reproduce the literature-supported route.
2. Screen unsupported parameters with a bounded matrix.
"""

    selected = select_formula_answer(
        generated,
        {"status": "sufficient"},
        {"items": []},
        locale="en",
    )

    assert selected == generated.strip()
    assert "Recommendation Summary" in selected
    assert "Target-by-Target Analysis" in selected
    assert "Recommendation Direction and Evidence Boundary" not in selected


def test_empty_english_formula_analysis_uses_actionable_fallback() -> None:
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
                "evidence_text": "TESPT was used in the reported SSBR/silica system.",
                "metadata": {
                    "document_title": "SSBR silica coupling study",
                    "source_type": "journal",
                },
            }
        ]
    }

    selected = select_formula_answer("", report, pool, locale="en")

    assert "## Recommended Formulation and Evidence" in selected
    assert "TESPT (Si69) coupling system" in selected
    assert "## Experimental Validation Plan" in selected
    assert "SSBR silica coupling study" in selected


def test_english_formula_backend_uses_selector_instead_of_fixed_report_override() -> None:
    source = (ROOT / "scripts" / "qa_engine.py").read_text(encoding="utf-8")
    renderer = source.split("def _build_v2_synthesis_response", 1)[1].split(
        "def _run_v2_synthesis", 1
    )[0]

    assert "select_formula_answer(" in renderer
    assert "complete_formula_answer(" in renderer
    assert "_repair_formula_claims(" in renderer
    assert "mode == SynthesisMode.FORMULA" in renderer
    assert "+ qualitative_formula_guidance" not in renderer


def test_english_formula_validation_keeps_proxy_conditions_but_rejects_new_loading() -> None:
    packets = [
        {
            "evidence_id": "ev-ab12",
            "source_id": "ev-ab12",
            "numeric_evidence_eligible": False,
            "key_numeric_values": [],
        }
    ]
    validation = _formula_validation(
        "tan delta at 0°C and 60°C are proxy test conditions; use 17 phr filler [ev-ab12].",
        packets,
    )

    assert all("0" not in value and "60" not in value for value in validation["unsupported_numbers"])
    assert any("17" in value for value in validation["unsupported_numbers"])


def test_english_formula_repair_changes_only_unsupported_table_cell() -> None:
    answer = """## Recommendation Summary
Keep this supported conclusion.

## Recommended Formulation and Evidence
| Design item | Recommendation | Boundary |
|---|---|---|
| Filler | 17 phr silica | unsupported value |

## Target-by-Target Analysis
- Wet grip: supported direction.
- Rolling resistance: test on the same formulation.
"""
    repaired, removed = _repair_formula_claims(
        answer,
        unsupported_numbers=["17 phr"],
        invalid_citations=[],
    )

    assert removed == 1
    assert "Keep this supported conclusion." in repaired
    assert "Wet grip: supported direction." in repaired
    assert "17 phr" not in repaired
    assert "To be determined experimentally" in repaired


def test_english_formula_numeric_validation_can_use_fused_evidence() -> None:
    packets = build_formula_validation_packets(
        [{"hit_chunk": "No structured values."}],
        {
            "items": [
                {
                    "evidence_text": "The source reports 300% strain and testing at 60°C.",
                    "metric_name": "modulus",
                }
            ]
        },
    )

    assert len(packets) == 2
    assert "300% strain" in str(packets[1])
    assert "60°C" in str(packets[1])


def test_english_formula_fallback_lists_each_source_once() -> None:
    report = {
        "output_mode": "qualitative_formula",
        "coverage": {"covered_count": 2, "required_count": 4, "missing": []},
    }
    metadata = {"document_title": "Shared epoxy-silica study", "source_type": "journal"}
    pool = {
        "items": [
            {
                "entity_ids": ["functionalization:epoxy"],
                "evidence_categories": ["structure_modification"],
                "evidence_text": "Epoxidized SSBR was evaluated with silica.",
                "metadata": metadata,
            },
            {
                "entity_ids": ["coupling:tespt"],
                "evidence_categories": ["filler_coupling"],
                "evidence_text": "TESPT was used as the coupling agent.",
                "metadata": metadata,
            },
        ]
    }

    text = qualitative_formula_guidance(report, pool, locale="en")

    assert text.count("Shared epoxy-silica study") == 1
    assert "## Key Literature Evidence" in text


def test_english_formula_prompt_uses_english_only_section_contract() -> None:
    assert "## Recommendation Summary" in FORMULA_DESIGN_SYSTEM_PROMPT
    assert "## Target-by-Target Analysis" in FORMULA_DESIGN_SYSTEM_PROMPT
    assert "## Experimental Validation Plan" in FORMULA_DESIGN_SYSTEM_PROMPT


def test_english_formula_structure_validator_rejects_incomplete_markdown() -> None:
    broken = """## Recommendation Summary
Candidate.
## Recommended Formulation and Evidence
|
## Target-by-Target Analysis
Wet grip and rolling resistance.
## Key Literature Evidence
- Evidence.
## Experimental Validation Plan
1.
2. One step.
3.
"""

    issues = formula_output_issues(
        broken,
        {"wet_grip": "high", "rolling_resistance": "low"},
        locale="en",
    )

    assert issues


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
        "Use 65 phr filler, 4 phr coupling agent, a 0.4-0.6 molar ratio, and 130-200°C.",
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
        "This is the best formulation route.",
        analysis,
        locale="en",
    )
    bounded = formula_grounding_issues(
        "This candidate is not a validated industrial optimum.",
        analysis,
        locale="en",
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
        f"Observed literature range: {derived['minimum']:g}–{derived['maximum']:g} %.",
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
        "The source anchor is 8 %.",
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
