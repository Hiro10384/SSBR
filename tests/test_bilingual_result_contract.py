from __future__ import annotations

from copy import deepcopy

from scripts.rag_v2.bilingual import (
    PARITY_SCHEMA_VERSION,
    build_language_independent_result,
)


def _payload() -> dict:
    return {
        "samples": [
            {
                "sample_id": "SSBR-003",
                "source_type": "journal",
                "ranking_score": 0.91234,
                "relevance": "high",
                "document_title": "Localized title must not affect identity",
            },
            {
                "sample_id": "THESIS-ABC",
                "source_type": "thesis",
                "ranking_score": 0.81234,
                "relevance": "medium",
            },
        ],
        "evidence_pool": {
            "items": [
                {
                    "evidence_id": "ev-2",
                    "document_id": "THESIS-ABC",
                    "metric_name": "Payne effect",
                    "value": 14.2,
                    "unit": "MPa",
                    "grade": "B",
                    "excerpt": "Localized prose is excluded from parity.",
                },
                {
                    "evidence_id": "ev-1",
                    "document_id": "SSBR-003",
                    "metric_name": "tanδ@60℃",
                    "value": 0.103,
                    "unit": "",
                    "grade": "B",
                },
            ]
        },
        "recommendations": [
            {
                "entity_id": "functionalization:dual_end",
                "reagent_id": "coupling:tespt",
                "degree": None,
                "status": "candidate",
            }
        ],
        "comparison_rows": [],
        "formulation": {"candidate_ids": ["functionalization:dual_end", "coupling:tespt"]},
        "formula_analysis": {
            "candidates": [
                {
                    "candidate_id": "functionalization:dual_end",
                    "best_grade": "A",
                    "transfer_risk": "low",
                    "source_ids": ["SSBR-003"],
                    "evidence_ids": ["ev-1"],
                    "target_support": ["wet_grip", "rolling_resistance"],
                },
                {
                    "candidate_id": "coupling:tespt",
                    "best_grade": "B",
                    "transfer_risk": "medium",
                    "source_ids": ["THESIS-ABC"],
                    "evidence_ids": ["ev-2"],
                    "target_support": ["rolling_resistance"],
                },
            ],
            "parameter_ranges": [
                {
                    "parameter_id": "coupling_agent_loading",
                    "kind": "range",
                    "minimum": 4.0,
                    "maximum": 8.0,
                    "unit": "phr",
                    "material_family": "ssbr",
                    "source_count": 2,
                    "value_count": 3,
                    "source_ids": ["SSBR-003", "THESIS-ABC"],
                    "transfer_risk": "medium",
                }
            ],
            "decision_coverage": {
                "wet_grip": True,
                "rolling_resistance": True,
                "parameter_values": True,
            },
        },
        "formula_validation": {
            "formula_output_state": "partially_repaired",
            "removed_claim_count": 1,
            "range_derivation_status": "range",
        },
        "confidence": {"answer": "medium", "coverage": "high"},
        "limitations": ["experimental_validation_required"],
        "citations": [{"document_id": "SSBR-003", "page": 7}],
    }


def test_contract_ignores_locale_only_titles_and_prose() -> None:
    chinese = _payload()
    english = deepcopy(chinese)
    english["samples"][0]["document_title"] = "另一种本地化标题"
    english["evidence_pool"]["items"][0]["excerpt"] = "Different localized wording."

    left = build_language_independent_result(
        "改善白炭黑分散性",
        chinese,
        mode="answer",
    )
    right = build_language_independent_result(
        "Improve the dispersibility of white carbon black",
        english,
        mode="answer",
    )

    assert left["schema_version"] == PARITY_SCHEMA_VERSION
    assert left == right
    assert left["parity_fingerprint"] == right["parity_fingerprint"]


def test_contract_preserves_document_and_evidence_order() -> None:
    result = build_language_independent_result(
        "改善白炭黑分散性",
        _payload(),
        mode="search_only",
    )

    assert [item["document_id"] for item in result["retrieved_documents"]] == [
        "journal::SSBR-003",
        "thesis::THESIS-ABC",
    ]
    assert [item["evidence_id"] for item in result["evidence_items"]] == ["ev-2", "ev-1"]
    assert result["table_schema"] == [
        "rank",
        "literature_or_scheme",
        "source_type",
        "document_relevance",
        "evidence_preview",
    ]


def test_contract_is_deterministic() -> None:
    first = build_language_independent_result(
        "设计一个高湿地抓地力、低滚动阻力的配方",
        _payload(),
        mode="design_formula",
    )
    for _ in range(4):
        assert build_language_independent_result(
            "Design a formulation with high wetland traction and low rolling resistance.",
            deepcopy(_payload()),
            mode="design_formula",
        ) == first


def test_formula_fingerprint_includes_candidates_ranges_and_output_state() -> None:
    baseline = build_language_independent_result(
        "设计一个高湿地抓地力、低滚动阻力的配方",
        _payload(),
        mode="design_formula",
    )
    formulation = baseline["formulation"]

    assert formulation["primary_candidate_id"] == "functionalization:dual_end"
    assert formulation["alternative_candidate_ids"] == ["coupling:tespt"]
    assert formulation["parameter_ranges"][0]["minimum"] == 4.0
    assert formulation["output_state"] == "partially_repaired"
    assert formulation["removed_claim_count"] == 1

    changed = _payload()
    changed["formula_validation"]["formula_output_state"] = "complete"
    changed_result = build_language_independent_result(
        "Design a formulation with high wet grip and low rolling resistance",
        changed,
        mode="design_formula",
    )
    assert changed_result["parity_fingerprint"] != baseline["parity_fingerprint"]
