from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.answer_contract import (
    derive_answer_obligations,
    render_minimal_sufficient_answer,
    validate_numeric_conclusion_consistency,
)
from rag_v2.models import EvidenceItem
from evaluation.ragas_evaluator import RAGASEvaluator
from utils.claim_grounding import validate_claim_grounding
from utils.evidence_packer import validate_answer_against_packets


def _item(evidence_id: str, qualified_id: str, source_type: str, text: str) -> EvidenceItem:
    return EvidenceItem(
        evidence_id=evidence_id,
        chunk_id=f"chunk-{evidence_id}",
        qualified_id=qualified_id,
        source_type=source_type,
        claim_type="evidence",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key=qualified_id,
        evidence_text=text,
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )


def test_english_minimal_answer_is_natural_compact_and_multidocument() -> None:
    items = [
        _item(
            "ev-journal",
            "journal::Journal-071",
            "journal",
            "Amino groups hydrogen-bond with silica silanols and reduce aggregate size from about 200 nm to 90-125 nm.",
        ),
        _item(
            "ev-patent",
            "patent::Patent-026",
            "patent",
            "The tread contains 80-150 phr inorganic filler; W1 has G* at 60 C of 0.87 MPa and a rolling resistance index of 100, lower than C1 at 107.7.",
        ),
    ]
    context = SimpleNamespace(
        query="How do Journal-071 and Patent-026 complement each other?",
        query_plan=SimpleNamespace(
            task_type="synthesize",
            request_facets=["mechanism", "formulation_boundaries", "evidence_roles"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "formulation_boundaries", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True, "evidence_roles": True},
                "patent::Patent-026": {"formulation_boundaries": True, "evidence_roles": True},
            },
        },
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context,
        evidence_items=items,
        locale="en",
    )

    assert "Common ground" in answer
    assert "Differences and evidence roles" in answer
    assert "Journal-071" in answer and "Patent-026" in answer
    assert "100, higher than" not in answer.casefold()
    assert "SYS-" not in answer and "reported" not in answer and "|" not in answer
    assert diagnostics["structure_used"] == "multi_document"
    assert diagnostics["numeric_consistency"]["valid"] is True


def test_english_numeric_direction_and_fractional_scoring_contract() -> None:
    repaired, diagnostics = validate_numeric_conclusion_consistency(
        "The rolling resistance index is 100, higher than C1 at 107.7. [ev-patent]",
        locale="en",
    )
    assert "100, lower than C1 at 107.7" in repaired
    assert diagnostics["repair_count"] == 1

    evaluator = object.__new__(RAGASEvaluator)
    assert evaluator._evaluate_citation_accuracy(
        {
            "post_generation_validation": {
                "claim_grounding": {
                    "claim_count": 4,
                    "cited_claim_count": 3,
                    "invalid_citations": [],
                    "numeric_validation": {"unsupported_numbers": ["999"]},
                }
            }
        }
    ) == 0.5
    assert evaluator._evaluate_recommendation(
        {"question": "How does amine functionalization improve dispersion?", "answer": "By hydrogen bonding."}
    ) is None
    assert evaluator._evaluate_sample_recall({"expected_samples": []}) is None
    assert evaluator._evaluate_source_coverage({"expected_sources": []}) is None


def test_english_claim_grounding_ignores_question_scope_anchor() -> None:
    grounded = validate_claim_grounding(
        'For the question \u201cHow does BEP improve dynamic performance?\u201d, '
        'the evidence-based answer is:\n- BEP emits no ethanol [ev-journal].',
        [
            {
                "evidence_id": "ev-journal",
                "evidence_text": "BEP emits no ethanol.",
            }
        ],
    )

    assert grounded["valid"] is True
    assert grounded["claim_count"] == 1
    assert grounded["cited_claim_count"] == 1


def test_qa_engine_passes_english_locale_to_answer_generator(monkeypatch) -> None:
    import qa_engine as qa_engine_module

    captured = {}
    sentinel = object()
    monkeypatch.setattr(
        qa_engine_module,
        "get_answer_generator",
        lambda **kwargs: captured.update(kwargs) or sentinel,
    )
    engine = object.__new__(qa_engine_module.QAEngine)
    engine.config = SimpleNamespace(generation_timeout=30, locale="en")
    engine._answer_generator = None

    assert engine.answer_generator is sentinel
    assert captured == {"timeout": 30, "locale": "en"}


def test_numeric_validation_does_not_treat_public_document_id_as_hours() -> None:
    validation = validate_answer_against_packets(
        "What advantages does Journal-029 have over the control?",
        [{"evidence_text": "Journal-029 reports the BEP mechanism."}],
    )

    assert validation["valid"] is True
    assert validation["unsupported_numbers"] == []


def test_numeric_validation_normalizes_english_hour_aliases() -> None:
    validation = validate_answer_against_packets(
        "Example 1 reacts for 2 h.",
        [{"evidence_text": "Example 1 reacts for 2 hours."}],
    )

    assert validation["valid"] is True
    assert validation["unsupported_numbers"] == []


def test_english_dynamic_fields_follow_named_metric() -> None:
    obligations = derive_answer_obligations(
        "What are the Patent-026 formulation boundaries, and does W1 improve the braking/rolling-resistance balance?",
        {
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "required_fields": ["tanδ@0℃", "tanδ@60℃", "G*", "rolling resistance"],
            "document_facet_coverage": {
                "patent::Patent-026": {
                    "dynamic_performance": True, "formulation_boundaries": True,
                },
            },
        },
    )
    fields = {row["dimension"] for row in obligations if row["type"] == "field"}
    assert "tanδ@0℃" not in fields and "tanδ@60℃" not in fields
    assert {"G*", "rolling resistance"}.issubset(fields)


def test_hyphenated_dynamic_query_recovers_metrics_when_planner_omits_facet() -> None:
    item = _item(
        "ev-bep", "journal::Journal-029", "journal", "\n".join([
            "BEP epoxy groups react with silica silanols by ring opening, and polysulfide bonds participate in vulcanization.",
            "Metric | Si-69 | BEP | Improvement | tan delta at 60 C | 0.12 | 0.08 | -33% | Metric | Si-69 | BEP | Improvement | tan delta at 0 C | 0.35 | 0.40 | +14%",
            "Journal-029 originates from a study that investigates commercial SSBR.",
            "BEP is a VOC-free alternative that does not release ethanol.",
        ]),
    )
    context = SimpleNamespace(
        query="What mechanism and dynamic-performance advantages does BEP have over Si-69?",
        query_plan=SimpleNamespace(request_facets=["mechanism", "benefits"], required_fields=["tensile strength"]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "benefits"],
            "required_fields": ["tensile strength"],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "benefits": True},
            },
        },
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="en",
    )

    assert all(value in answer for value in ("0.12", "0.08", "0.35", "0.40", "releases no ethanol")), answer
    assert "originates from" not in answer
    assert "field:tensile strength" not in diagnostics["required_obligation_ids"]


def test_rolling_index_direction_repair_accepts_of_construction() -> None:
    repaired, diagnostics = validate_numeric_conclusion_consistency(
        "W1 achieves a rolling resistance index of 100, which is higher than C1 at 107.7.",
        locale="en",
    )

    assert "lower than C1 at 107.7" in repaired
    assert diagnostics["valid"] is True


def test_english_bep_essbr_synthesis_is_minimal_and_complete() -> None:
    items = [
        _item(
            "ev-bep", "journal::Journal-029", "journal", "\n".join([
                "BEP epoxy groups react with silica silanols by ring opening, and polysulfide bonds participate in vulcanization.",
                "Metric | Si-69 | BEP | Improvement | tan delta at 60 C | 0.12 | 0.08 | -33% | Metric | Si-69 | BEP | Improvement | tan delta at 0 C | 0.35 | 0.40 | +14%",
                "BEP does not release ethanol or other VOC by-products.",
            ]),
        ),
        _item(
            "ev-essbr", "thesis::Thesis-035", "thesis", "\n".join([
                "ESSBR epoxy groups react with silica silanols without VOC release; ESSBR is used as a macromolecular coupling agent.",
                "The silica composite reaches a maximum tensile strength of 22.8 MPa.",
                "Mooney viscosity rises from 54.2 to 61.1; high-epoxy ESSBR cannot be used as matrix rubber and is only suitable as a coupling agent.",
            ]),
        ),
    ]
    context = SimpleNamespace(
        query="Synthesize the Journal-029 BEP route and Thesis-035 ESSBR route for VOC-free silica interface modification.",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": [
                "mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles",
            ],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "quantitative_effect": True, "benefits": True},
                "thesis::Thesis-035": {
                    "mechanism": True, "quantitative_effect": True,
                    "benefits": True, "limitations": True,
                },
            },
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="en",
    )

    assert all(section in answer for section in ("Common ground", "Differences and evidence roles", "Applicability boundary"))
    assert all(value in answer for value in ("0.08", "0.40", "22.8 MPa", "only suitable as a coupling agent"))
    assert all(noise not in answer for noise in ("|", "reported", "PDF p.", "SYS-"))
    assert len(answer) < 1500


def test_english_patent_preparation_keeps_three_tunable_examples() -> None:
    items = [
        _item(
            "ev-p002", "patent::Patent-002", "patent", "\n".join([
                "Hydrogen peroxide and formic acid generate performic acid in situ to epoxidize SSBR double bonds.",
                "Example 1 reacts at 50 C for 2 h and gives an epoxidation degree of 32.68%.",
                "Example 2 reacts at 40 C for 2 h and gives an epoxidation degree of 14.73%.",
                "Example 3 reacts at 40 C for 2 h and gives an epoxidation degree of 6.87%.",
            ]),
        ),
        _item(
            "ev-t035", "thesis::Thesis-035", "thesis", "\n".join([
                "ESSBR is used as a VOC-free macromolecular coupling agent in silica composites.",
                "The maximum tensile strength is 22.8 MPa.",
                "High epoxy degree raises Mooney viscosity; ESSBR is only suitable as a coupling agent, not matrix rubber.",
            ]),
        ),
    ]
    context = SimpleNamespace(
        query="How does Patent-002 ESSBR preparation evidence complement Thesis-035 composite-application evidence?",
        query_plan=SimpleNamespace(request_facets=["preparation", "application", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["preparation", "application", "evidence_roles"],
            "generation_request_facets": [
                "preparation", "application", "quantitative_effect", "limitations", "evidence_roles",
            ],
            "document_facet_coverage": {
                "patent::Patent-002": {"preparation": True, "quantitative_effect": True},
                "thesis::Thesis-035": {"application": True, "quantitative_effect": True, "limitations": True},
            },
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="en",
    )

    assert all(value in answer for value in ("32.68%", "14.73%", "6.87%", "22.8 MPa")), answer
    assert "only suitable as a coupling agent" in answer
    assert len(answer) < 1600


def test_english_mooney_table_keeps_scope_and_compacts_series() -> None:
    item = _item(
        "ev-t035", "thesis::Thesis-035", "thesis",
        "Mooney viscosity: SSBR2557 = 54.2, ESSBR 1% = 54.7, ESSBR 3% = 56.5, "
        "ESSBR 5% = 58.8, ESSBR 7% = 61.1; "
        "Applicability boundary: high-epoxy ESSBR cannot be used as matrix rubber "
        "and is only suitable as a coupling agent.",
    )
    context = SimpleNamespace(
        query="What limitation does Thesis-035 identify for ESSBR as a macromolecular coupling agent?",
        query_plan=SimpleNamespace(request_facets=["limitations"], required_fields=["Mooney viscosity"]),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["limitations"],
            "required_fields": ["Mooney viscosity"],
            "document_facet_coverage": {"thesis::Thesis-035": {"limitations": True}},
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="en",
    )

    assert "54.2" in answer and "61.1" in answer
    assert "cannot be used as matrix rubber" in answer
    assert "only suitable as a coupling agent" in answer
    assert all(value not in answer for value in ("54.7", "56.5", "58.8"))


def test_english_mixed_interface_routes_do_not_claim_all_are_amino_routes() -> None:
    items = [
        _item("ev-j071", "journal::Journal-071", "journal", "Amino groups hydrogen-bond to silica silanols; aggregates decrease from 200 nm to 90-125 nm."),
        _item("ev-t038", "thesis::Thesis-038", "thesis", "Siloxane additives react through methoxy groups. TMPB is best at 3.8%; VTPH1 tan delta is 0.877/0.079; VTFS3 abrasion is 0.431 cm3, down 47%."),
        _item("ev-p001", "patent::Patent-001", "patent", "Halosilane end-capped SSBR uses 3-10 wt% silica; tan delta is 0.417/0.069."),
    ]
    context = SimpleNamespace(
        query="Synthesize amino, siloxane-additive, and halosilane end-capping routes for the SSBR/silica interface from Journal-071, Thesis-038, and Patent-001.",
        query_plan=SimpleNamespace(request_facets=["mechanism", "quantitative_effect", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001"],
            "required_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "document_facet_coverage": {
                entity: {"mechanism": True, "quantitative_effect": True}
                for entity in ("journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001")
            },
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="en",
    )

    assert "All routes use amino" not in answer
    assert "complementary routes" in answer
    assert all(value in answer for value in ("3.8%", "0.877", "0.079", "0.431", "47%")), answer


def test_english_single_patent_keeps_primary_boundary_and_w1_balance() -> None:
    item = _item(
        "ev-p026", "patent::Patent-026", "patent", "\n".join([
            "Example W1 has G* at 60 C of 0.87 MPa, wet- and dry-braking indices of 100, and a rolling-resistance index of 100 versus C1 at 107.7.",
            "The claimed G* range at 60 C is 0.7-1.1 MPa.",
            "The claim requires greater than 80 phr in-chain amine-functional alkoxysilane-modified SBR, 0-20 phr extra diene elastomer, and 80-150 phr inorganic filler.",
        ]),
    )
    context = SimpleNamespace(
        query="What are the Patent-026 tread formulation boundaries, and does Example W1 improve the braking/rolling-resistance balance?",
        query_plan=SimpleNamespace(request_facets=["dynamic_performance", "formulation_boundaries"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "required_fields": [],
            "document_facet_coverage": {"patent::Patent-026": {"dynamic_performance": True, "formulation_boundaries": True}},
        },
    )

    answer, _ = render_minimal_sufficient_answer(context=context, evidence_items=[item], locale="en")

    assert "greater than 80 phr" in answer
    assert "in-chain amine-functional" in answer
    assert all(value in answer for value in ("0.87", "100", "107.7"))


def test_multidocument_minimal_answer_keeps_all_route_defining_quantitative_facts() -> None:
    items = [
        _item(
            "ev-j071", "journal::Journal-071", "journal",
            "Amino-containing DPE derivatives are introduced in-chain or at chain ends; amino groups hydrogen-bond to silica silanols.\n"
            "Silica aggregate size decreases from about 200 nm to 90-125 nm; a 25.6 nm bound-rubber layer was also measured.",
        ),
        _item(
            "ev-t038", "thesis::Thesis-038", "thesis",
            "TMPB, VTPH and VTFS are methoxy-bearing siloxane additives that react with silica silanols.\n"
            "TMPB gives the best overall performance at 3.8% grafting.\n"
            "VTPH1 gives tan delta at 0 C of 0.877.\n"
            "VTPH1 gives tan delta at 60 C of 0.079.\n"
            "VTFS3 gives an Akron abrasion volume of 0.431 cm3, 47% below the control.",
        ),
        _item(
            "ev-p001", "patent::Patent-001", "patent",
            "A halosilane coupling agent end-caps SSBR; the end-functionalized SSBR is combined with 3-10 wt% nanosilica so the chain ends bond to the filler.\n"
            "Example 1 gives tan delta at 0 C of 0.417 versus 0.269 for the control.\n"
            "Example 1 gives tan delta at 60 C of 0.069 versus 0.076 for the control.\n"
            "The nanosilica is refluxed at 70-100 C for 2-5 h and then reacted at 60-120 C for 0.5-6 h.\n"
            "Example 4 has a lower Payne effect.\nExample 2 tensile strength is 17.6 MPa.",
        ),
    ]
    entities = [item.qualified_id for item in items]
    context = SimpleNamespace(
        query=(
            "Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative "
            "effects of amino functionalization, siloxane additives, and halosilane end-capping for the SSBR/silica interface."
        ),
        query_plan=SimpleNamespace(request_facets=["mechanism", "quantitative_effect", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": entities,
            "required_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "document_facet_coverage": {
                entity: {"mechanism": True, "quantitative_effect": True} for entity in entities
            },
        },
    )

    answer, _ = render_minimal_sufficient_answer(context=context, evidence_items=items, locale="en")

    assert all(value in answer for value in (
        "200 nm", "90-125 nm", "3.8%", "0.877", "0.079", "0.431", "47%", "3-10 wt%", "0.417", "0.069",
    )), answer
    assert all(noise not in answer for noise in (
        "25.6 nm", "Payne effect", "17.6 MPa", "70-100 C", "60-120 C", "refluxed",
    )), answer
    assert all(answer.count(value) == 1 for value in ("0.877", "0.079", "0.431", "47%", "0.417", "0.069")), answer


def test_numeric_validator_accepts_compact_paired_tan_delta_temperatures() -> None:
    answer = "VTPH1 gives tan delta at 0°C/60°C of 0.877/0.079."
    packets = [{
        "evidence_text": (
            "VTPH1 gives tan delta at 0°C of 0.877.\n"
            "VTPH1 gives tan delta at 60°C of 0.079."
        )
    }]

    assert validate_answer_against_packets(answer, packets)["valid"] is True


def test_numeric_validator_uses_the_same_generation_evidence_text_as_the_answer() -> None:
    packet = {
        "hit_chunk": "The anchor chunk describes siloxane-functionalized SSBR.",
        "metadata": {
            "generation_evidence_text": (
                "VTPH1 gives tan delta at 0°C of 0.877.\n"
                "VTPH1 gives tan delta at 60°C of 0.079."
            )
        },
    }

    result = validate_answer_against_packets(
        "VTPH1 gives tan delta at 0°C/60°C of 0.877/0.079.",
        [packet],
    )

    assert result["valid"] is True
