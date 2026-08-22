from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.answer_contract import (
    build_document_evidence_packets,
    derive_answer_obligations,
    ensure_answer_obligation_coverage,
)
from utils.claim_grounding import validate_claim_grounding
from answer_generator import AnswerGenerator


def _item(evidence_id: str, qualified_id: str, text: str, source_type: str) -> SimpleNamespace:
    return SimpleNamespace(
        evidence_id=evidence_id,
        chunk_id=f"chunk-{evidence_id}",
        qualified_id=qualified_id,
        source_type=source_type,
        page=None,
        metadata={"generation_evidence_text": text, "document_title": qualified_id},
        evidence_text=text,
    )


def _diagnostics() -> dict:
    return {
        "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
        "required_request_facets": [
            "preparation",
            "application",
            "quantitative_effect",
            "limitations",
            "evidence_roles",
        ],
        "required_fields": ["functionalization degree", "tensile strength"],
        "document_facet_coverage": {
            "patent::Patent-002": {
                "preparation": True,
                "application": False,
                "quantitative_effect": True,
                "limitations": False,
                "evidence_roles": True,
            },
            "thesis::Thesis-035": {
                "preparation": False,
                "application": True,
                "quantitative_effect": True,
                "limitations": True,
                "evidence_roles": True,
            },
        },
    }


def test_multidocument_obligations_match_supported_document_roles() -> None:
    obligations = derive_answer_obligations(
        "How does Patent-002 preparation complement Thesis-035 application evidence?",
        _diagnostics(),
    )
    keys = {(row["type"], row.get("entity", ""), row.get("dimension", "")) for row in obligations}
    assert ("document_facet", "patent::Patent-002", "preparation") in keys
    assert ("document_facet", "thesis::Thesis-035", "limitations") in keys
    assert ("document_facet", "patent::Patent-002", "application") not in keys
    assert any(row["type"] == "cross_document_relation" for row in obligations)


def test_packets_are_compact_one_per_document_with_member_provenance() -> None:
    items = [
        _item(
            "ev-p-route",
            "patent::Patent-002",
            "H2O2 and formic acid generate performic acid in situ to epoxidize SSBR.",
            "patent",
        ),
        _item(
            "ev-p-values",
            "patent::Patent-002",
            "Examples at 40-50 C for 2 h give 6.87%, 14.73%, and 32.68% epoxidation.",
            "patent",
        ),
        _item(
            "ev-t-application",
            "thesis::Thesis-035",
            "ESSBR is a VOC-free coupling agent; tensile strength reaches 22.8 MPa.",
            "thesis",
        ),
    ]
    packets = build_document_evidence_packets(
        items,
        query="How does Patent-002 preparation complement Thesis-035 application evidence?",
        diagnostics=_diagnostics(),
        locale="en",
    )
    assert [row["qualified_id"] for row in packets] == [
        "patent::Patent-002",
        "thesis::Thesis-035",
    ]
    assert packets[0]["member_evidence_ids"] == ["ev-p-route", "ev-p-values"]
    assert "[ev-p-route]" in packets[0]["evidence_text"]
    assert "[ev-p-values]" in packets[0]["evidence_text"]


def test_completeness_adds_missing_application_and_cross_document_relation() -> None:
    items = [
        _item(
            "ev-patent",
            "patent::Patent-002",
            "H2O2 and formic acid generate performic acid in situ to epoxidize SSBR; examples give 6.87%, 14.73%, and 32.68% epoxidation.",
            "patent",
        ),
        _item(
            "ev-thesis",
            "thesis::Thesis-035",
            "ESSBR is used in silica composites with tensile strength of 22.8 MPa; high epoxy degree raises Mooney viscosity and is only suitable as a coupling agent.",
            "thesis",
        ),
    ]
    context = SimpleNamespace(
        query="How does Patent-002 preparation complement Thesis-035 application evidence?",
        query_plan=SimpleNamespace(request_facets=[], required_fields=[]),
        context_selection_diagnostics=_diagnostics(),
    )
    answer, diagnostics = ensure_answer_obligation_coverage(
        "Patent-002 uses performic acid to epoxidize SSBR. [ev-patent]",
        context=context,
        evidence_items=items,
        locale="en",
    )
    assert "[ev-thesis]" in answer
    assert "Cross-document evidence relationship" in answer
    assert diagnostics["missing_after"] == []
    grounded = validate_claim_grounding(
        answer,
        [
            {"evidence_id": item.evidence_id, "evidence_text": item.evidence_text}
            for item in items
        ],
    )
    assert grounded["valid"] is True, grounded


def test_empty_model_response_uses_complete_evidence_fallback() -> None:
    class FailingClient:
        def chat(self, **_kwargs):
            raise RuntimeError("OpenAI returned an empty response")

        def get_model_name(self) -> str:
            return "deepseek-v4-flash-0731"

    items = [
        _item("ev-patent", "patent::Patent-002", "H2O2 and formic acid generate performic acid in situ to epoxidize SSBR.", "patent"),
        _item("ev-thesis", "thesis::Thesis-035", "ESSBR is used in silica composites; high epoxy degree raises Mooney viscosity and is only suitable as a coupling agent.", "thesis"),
    ]
    items[0].metadata["document_title"] = "Patent preparation evidence"
    items[1].metadata["document_title"] = "Thesis application evidence"
    context = SimpleNamespace(
        query="How does Patent-002 preparation complement Thesis-035 application evidence?",
        query_plan=SimpleNamespace(
            task_type="synthesize",
            question_type="cross_kb_synthesis",
            request_facets=["preparation", "application", "limitations", "evidence_roles"],
            required_fields=[],
        ),
        sufficiency=SimpleNamespace(status="sufficient", to_dict=lambda: {"status": "sufficient"}),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary="",
        generation_evidence_ids=["ev-patent", "ev-thesis"],
        evidence_pool=SimpleNamespace(items=items),
        context_selection_diagnostics={
            **_diagnostics(),
            "required_fields": [],
            "required_request_facets": ["preparation", "application", "limitations", "evidence_roles"],
        },
    )
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator._llm_client = FailingClient()

    result = generator.generate_from_context(context)

    assert "Patent preparation evidence" in result.answer_text
    assert "Thesis application evidence" in result.answer_text
    assert "Cross-document evidence relationship" in result.answer_text
    assert result.post_generation_validation["generation_error"] == "RuntimeError"
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is True


def test_repair_empty_response_uses_packet_fallback_instead_of_failing_case() -> None:
    class RepairFailingClient:
        fallback_used = False
        fallback_reason = None

        def __init__(self) -> None:
            self.calls = 0

        def chat(self, **_kwargs):
            self.calls += 1
            if self.calls == 1:
                return "This route improves dynamic performance.", None
            raise RuntimeError("repair returned an empty response")

        def get_model_name(self) -> str:
            return "deepseek-v4-flash-0731"

    item = _item(
        "ev-journal",
        "journal::Journal-071",
        "Tan delta increases at 0 C and decreases at 60 C, improving wet grip and rolling resistance.",
        "journal",
    )
    context = SimpleNamespace(
        query="What dynamic performance does Journal-071 report?",
        query_plan=SimpleNamespace(
            task_type="answer",
            question_type="property_targeting",
            request_facets=["dynamic_performance"],
            required_fields=["tan delta at 0 C", "tan delta at 60 C"],
        ),
        sufficiency=SimpleNamespace(status="sufficient", to_dict=lambda: {"status": "sufficient"}),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary="Tan delta changes at 0 C and 60 C. [ev-journal]",
        generation_evidence_ids=["ev-journal"],
        evidence_pool=SimpleNamespace(items=[item]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071"],
            "required_request_facets": ["dynamic_performance"],
            "required_fields": ["tan delta at 0 C", "tan delta at 60 C"],
            "document_facet_coverage": {
                "journal::Journal-071": {"dynamic_performance": True}
            },
        },
    )
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "en"
    generator._llm_client = RepairFailingClient()

    result = generator.generate_from_context(context)

    assert "0 C" in result.answer_text and "60 C" in result.answer_text
    assert generator._llm_client.calls == 1
    assert result.post_generation_validation["generation_error"] is None
    assert result.post_generation_validation["grounding_repair_strategy"] == "deterministic_evidence_projection"
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is False


def test_document_facet_coverage_is_not_borrowed_from_another_document() -> None:
    items = [
        _item("ev-patent", "patent::Patent-002", "Performic acid reacts with SSBR double bonds during epoxidation.", "patent"),
        _item("ev-thesis", "thesis::Thesis-035", "ESSBR epoxy groups react with silica silanols by ring opening.", "thesis"),
    ]
    diagnostics = {
        "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
        "required_request_facets": ["mechanism"],
        "required_fields": [],
        "document_facet_coverage": {
            "patent::Patent-002": {"mechanism": True},
            "thesis::Thesis-035": {"mechanism": True},
        },
    }
    context = SimpleNamespace(
        query="Synthesize the interface mechanisms in Patent-002 and Thesis-035.",
        query_plan=SimpleNamespace(request_facets=["mechanism"], required_fields=[]),
        context_selection_diagnostics=diagnostics,
    )
    draft = (
        "Patent-002 uses performic acid to react with SSBR double bonds. [ev-patent]\n"
        "Thesis-035 provides application evidence. [ev-thesis]"
    )

    answer, result = ensure_answer_obligation_coverage(
        draft,
        context=context,
        evidence_items=items,
        locale="en",
    )

    assert "document_facet:thesis::Thesis-035:mechanism" in result["missing_before"]
    assert "react with silica silanols by ring opening" in answer
    assert result["missing_after"] == []


def test_packet_fields_do_not_crowd_out_exact_dynamic_and_boundary_evidence() -> None:
    text = "\n".join(
        [
            "Example 1 polymerizes at 50 C for 3 h, end-caps at 65 C for 1 h, and adds 5 wt% silica.",
            "Example 2 polymerizes at 50 C for 3 h, end-caps at 68 C for 1.5 h, and adds 10 wt% silica.",
            "Example 3 polymerizes at 50 C for 3 h, end-caps at 70 C for 1 h, and adds 7.5 wt% silica.",
            "The claim limits end-capping to 65-75 C for 0.5-2 h, silica to 3-10 wt%, and reflux to 70-100 C for 2-5 h.",
            "Example 1 has tan delta at 0 C of 0.417 versus 0.269 for control, improving wet grip.",
            "Example 1 has tan delta at 60 C of 0.069 versus 0.076 for control, reducing rolling resistance.",
            "The Payne effect is below the non-functionalized control, indicating better filler dispersion.",
        ]
    )
    item = _item("ev-patent", "patent::Patent-001", text, "patent")
    diagnostics = {
        "explicit_entities": ["patent::Patent-001"],
        "required_request_facets": ["process_conditions", "dynamic_performance"],
        "required_fields": [
            "temperature", "time", "solvent", "initiator", "mixing/cure condition",
            "tan delta at 0 C", "tan delta at 60 C", "Payne effect", "filler",
        ],
        "document_facet_coverage": {
            "patent::Patent-001": {
                "process_conditions": True,
                "dynamic_performance": True,
            }
        },
    }

    packet = build_document_evidence_packets(
        [item],
        query="What process boundaries and dynamic performance does Patent-001 report?",
        diagnostics=diagnostics,
        locale="en",
        max_units_per_document=5,
    )[0]["evidence_text"]

    assert "3-10 wt%" in packet
    assert "0.417" in packet and "0.269" in packet
    assert "0.069" in packet and "0.076" in packet
    assert "Payne effect" in packet
    assert packet.count("Example 2") + packet.count("Example 3") <= 1


def test_packet_preserves_w1_outcomes_over_comparator_only_rows() -> None:
    text = "\n".join(
        [
            "The claim limits the functional polymer to 3-10 wt% and defines the protected formulation window.",
            "Comparator C1 has G* of 1.22 MPa and serves only as the untreated baseline.",
            "W1 has G* of 0.87 MPa, showing the claimed functional route changes the compound response.",
            "For W1, wet-braking and rolling-resistance indices are both 100.",
            "For C1, wet-braking and rolling-resistance indices are 92 and 111.",
        ]
    )
    packet = build_document_evidence_packets(
        [_item("ev-p026", "patent::Patent-026", text, "patent")],
        query="What are Patent-026's claim boundary and the W1 wet-braking and rolling-resistance results?",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["formulation_boundaries", "dynamic_performance"],
            "required_fields": ["filler", "wet braking", "rolling resistance"],
            "document_facet_coverage": {"patent::Patent-026": {"formulation_boundaries": True, "dynamic_performance": True}},
        },
        locale="en", max_units_per_document=4,
    )[0]["evidence_text"]

    assert "3-10 wt%" in packet
    assert "W1 has G* of 0.87 MPa" in packet
    assert "For W1, wet-braking and rolling-resistance indices are both 100" in packet


def test_multidocument_packet_keeps_essbr_outcome_and_limitation() -> None:
    thesis_text = "\n".join(
        [
            "The thesis varies epoxidation degree and studies ESSBR as a macromolecular coupling agent.",
            "ESSBR epoxy groups react with silica silanols by ring opening.",
            "The ESSBR silica composite reaches 22.8 MPa tensile strength.",
            "High epoxidation raises Mooney viscosity and is only suitable when ESSBR acts as a coupling agent.",
            "The route avoids volatile organic compound emissions.",
        ]
    )
    packets = build_document_evidence_packets(
        [
            _item("ev-bep", "journal::Journal-029", "BEP reacts with silica and avoids ethanol release.", "journal"),
            _item("ev-essbr", "thesis::Thesis-035", thesis_text, "thesis"),
        ],
        query="How do the BEP and ESSBR mechanisms, outcomes, limitations and evidence roles complement each other?",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "limitations", "evidence_roles"],
            "required_fields": ["tensile strength", "Mooney viscosity"],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "evidence_roles": True},
                "thesis::Thesis-035": {"mechanism": True, "limitations": True, "evidence_roles": True},
            },
        },
        locale="en", max_units_per_document=4,
    )
    thesis_packet = next(row["evidence_text"] for row in packets if row["qualified_id"] == "thesis::Thesis-035")

    assert "react with silica silanols by ring opening" in thesis_packet
    assert "22.8 MPa" in thesis_packet
    assert "Mooney viscosity" in thesis_packet


def test_packet_preserves_each_explicitly_named_route() -> None:
    text = "\n".join(
        [
            "The thesis compares three end-functionalization routes for SSBR.",
            "TMPB improves silica interaction through a boron-containing terminal group.",
            "VTPH improves wet grip but has a narrower processing window.",
            "VTFS reduces rolling resistance through a silicon-containing terminal group.",
            "A generic control has no terminal functional group.",
        ]
    )
    packet = build_document_evidence_packets(
        [_item("ev-routes", "thesis::Thesis-014", text, "thesis")],
        query="Compare the TMPB, VTPH and VTFS routes reported in Thesis-014.",
        diagnostics={
            "explicit_entities": ["thesis::Thesis-014"],
            "required_request_facets": ["mechanism", "dynamic_performance", "limitations"],
            "required_fields": [],
            "document_facet_coverage": {"thesis::Thesis-014": {"mechanism": True, "dynamic_performance": True, "limitations": True}},
        },
        locale="en", max_units_per_document=5,
    )[0]["evidence_text"]

    assert all(route in packet for route in ("TMPB", "VTPH", "VTFS"))


def test_multidocument_completion_adds_missing_document_key_outcome() -> None:
    context = SimpleNamespace(
        query="How do Journal-029 BEP and Thesis-035 ESSBR evidence complement each other?",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "evidence_roles": True},
                "thesis::Thesis-035": {"mechanism": True, "evidence_roles": True},
            },
        },
    )
    items = [
        _item("ev-bep", "journal::Journal-029", "BEP reacts with silica. BEP reduces aggregate size from 200 nm to 90-125 nm.", "journal"),
        _item("ev-essbr", "thesis::Thesis-035", "ESSBR epoxy groups react with silica silanols by ring opening. The composite reaches 22.8 MPa tensile strength.", "thesis"),
    ]
    draft = (
        "Journal-029 BEP reacts with silica. [ev-bep]\n"
        "Thesis-035 ESSBR reacts by ring opening. [ev-essbr]\n"
        "The two documents provide complementary evidence roles. [ev-bep] [ev-essbr]"
    )

    answer, diagnostics = ensure_answer_obligation_coverage(
        draft, context=context, evidence_items=items, locale="en",
    )

    assert "90-125 nm" in answer
    assert "22.8 MPa" in answer
    assert diagnostics["missing_outcomes_after"] == []


def test_answer_obligations_do_not_force_unasked_standard_dynamic_fields() -> None:
    diagnostics = {
        "explicit_entities": ["journal::Journal-071"],
        "required_request_facets": ["mechanism", "dispersion", "dynamic_performance"],
        "required_fields": [
            "tan delta at 0 C", "tan delta at 60 C", "Payne effect", "modulus",
        ],
        "document_facet_coverage": {
            "journal::Journal-071": {
                "mechanism": True,
                "dispersion": True,
                "dynamic_performance": True,
            }
        },
    }

    obligations = derive_answer_obligations(
        "How does amino functionalization change silica dispersion and tire dynamic performance in Journal-071?",
        diagnostics,
    )
    ids = {row["obligation_id"] for row in obligations}

    assert "field:tan delta at 0 C" in ids
    assert "field:tan delta at 60 C" in ids
    assert "field:Payne effect" not in ids
    assert "field:modulus" not in ids
