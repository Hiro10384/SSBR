from __future__ import annotations

import sys
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.evidence_context import (
    explicit_query_facets,
    generation_evidence_excerpt,
    select_evidence_context,
    selected_evidence_packets,
)
from rag_v2.answer_contract import (
    _tan_temperature_matches,
    build_document_evidence_packets,
    derive_answer_obligations,
    render_document_evidence_summary,
)
from rag_v2.models import EvidenceItem
from qa_engine import query_relevant_summary_excerpt


def _item(
    evidence_id: str,
    qualified_id: str,
    text: str,
    *,
    source_type: str,
    score: float,
    metric: str | None = None,
) -> EvidenceItem:
    return EvidenceItem(
        evidence_id=evidence_id,
        chunk_id=f"chunk-{evidence_id}",
        qualified_id=qualified_id,
        source_type=source_type,
        claim_type="claim",
        metric_name=metric,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key=qualified_id,
        evidence_text=text,
        numeric_evidence_eligible=False,
        score_breakdown={"final_score": score},
        metadata={"document_title": qualified_id},
    )


def test_packet_projection_keeps_combined_dpe_and_ps_efficiencies() -> None:
    item = _item(
        "ev-poss-combined",
        "thesis::Thesis-014",
        (
            "Recommended conditions are THF/Li > 5, POSS/Li = 1.1, 60°C for 50 min.\n"
            "For SSBR, DPE at DPE/Li=1.2 gives 75.3% end-capping efficiency, "
            "while PS gives 63.8%; both suppress side reactions."
        ),
        source_type="thesis",
        score=0.9,
    )

    packet = build_document_evidence_packets(
        [item],
        query="What POSS-SSBR end-capping conditions and efficiencies are recommended?",
        diagnostics={
            "explicit_entities": ["thesis::Thesis-014"],
            "required_request_facets": ["process_conditions", "efficiency"],
            "generation_request_facets": ["process_conditions", "efficiency"],
            "required_fields": ["end-capping efficiency"],
        },
        locale="en",
    )[0]["evidence_text"]

    assert all(value in packet for value in ("75.3%", "63.8%", "DPE", "PS"))
    assert "chain-end structure" in packet
    assert "suppress side reactions" in packet


def test_bep_projection_keeps_explicit_dynamic_performance_meaning() -> None:
    item = _item(
        "ev-bep-dynamic",
        "journal::Journal-029",
        (
            "Compared with Si-69, tan delta changes from 0.12 to 0.08 at 60°C "
            "and from 0.35 to 0.40 at 0°C. BEP epoxy groups ring-open with silica "
            "silanols and its polysulfide bonds participate in vulcanization."
        ),
        source_type="journal",
        score=0.9,
    )

    packet = build_document_evidence_packets(
        [item],
        query="How does BEP affect silica and wet grip or rolling resistance?",
        diagnostics={
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "dynamic_performance"],
            "generation_request_facets": ["mechanism", "dynamic_performance"],
        },
        locale="en",
    )[0]["evidence_text"]

    assert "0.12" in packet and "0.08" in packet
    assert "0.35" in packet and "0.40" in packet
    assert "rolling resistance" in packet and "wet grip" in packet


def test_essbr_projection_keeps_chinese_partial_replacement_and_limitation() -> None:
    item = _item(
        "ev-essbr-complete",
        "thesis::Thesis-035",
        (
            "用 ESSBR 部分取代 SSBR，利用环氧基团与硅羟基反应且不产生 VOC。\n"
            "ESSBR 复合材料拉伸强度最高达到 22.8 MPa，并兼具抗湿滑和低滚阻性能。\n"
            "ESSBR 可以替代传统 TESPD 偶联剂。\n"
            "门尼黏度由 54.2 升至 61.1，高环氧度 ESSBR 仅适合作为偶联剂，不能作为基体胶。"
        ),
        source_type="thesis",
        score=0.9,
    )

    packet = build_document_evidence_packets(
        [item],
        query="Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
        diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["benefits", "limitations"],
            "generation_request_facets": ["benefits", "limitations"],
        },
        locale="zh",
    )[0]["evidence_text"]

    assert "部分替代 SSBR" in packet or "部分取代 SSBR" in packet
    assert "环氧基" in packet and "硅羟基" in packet
    assert "VOC" in packet
    assert "22.8 MPa" in packet
    assert "54.2" in packet and "61.1" in packet
    assert "不能作为基体胶" in packet


def test_bep_projection_removes_unsupported_network_inference() -> None:
    item = _item(
        "ev-bep-mechanism",
        "journal::Journal-029",
        (
            "界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - "
            "多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络。\n"
            "BEP 不释放乙醇等挥发性副产物。"
        ),
        source_type="journal",
        score=0.9,
    )

    packet = build_document_evidence_packets(
        [item],
        query="Journal-029 的 BEP 有哪些界面机理和无 VOC 优势？",
        diagnostics={
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "benefits"],
            "generation_request_facets": ["mechanism", "benefits"],
        },
        locale="zh",
    )[0]["evidence_text"]

    assert "环氧基开环" in packet and "白炭黑硅羟基反应" in packet
    assert "多硫键参与硫化" in packet
    assert "共价网络" not in packet


def test_canonical_bep_packet_recovers_both_mechanism_subslots() -> None:
    journal = _item(
        "ev-bep-canonical",
        "journal::Journal-029",
        (
            "BEP epoxy groups ring-open with silica silanols, and its polysulfide bonds participate in vulcanization.\n"
            "At 60°C tan delta is 0.08 and at 0°C tan delta is 0.40.\n"
            "BEP releases no ethanol or other volatile by-products."
        ),
        source_type="journal",
        score=0.9,
    )
    journal.metadata.update(
        {
            "generation_context": "accepted_localized_canonical_summary",
            "generation_evidence_text": (
                "At 60°C tan delta is 0.08 and at 0°C tan delta is 0.40.\n"
                "BEP releases no ethanol or other volatile by-products."
            ),
        }
    )
    thesis = _item(
        "ev-essbr-role",
        "thesis::Thesis-035",
        "ESSBR epoxy groups react with silica silanols without VOC emission.",
        source_type="thesis",
        score=0.8,
    )

    packets = build_document_evidence_packets(
        [journal, thesis],
        query="Synthesize Journal-029 BEP and Thesis-035 ESSBR mechanisms and evidence roles.",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "evidence_roles"],
        },
        locale="en",
    )
    journal_packet = next(
        row["evidence_text"] for row in packets
        if row["qualified_id"] == "journal::Journal-029"
    )

    assert "epoxy groups react with silica silanols by ring opening" in journal_packet
    assert "polysulfide bonds participate in vulcanization" in journal_packet


def test_journal_071_combined_dynamic_row_keeps_both_temperatures() -> None:
    journal = _item(
        "ev-j071-combined-dynamic",
        "journal::Journal-071",
        (
            "An amino-containing DPE derivative is introduced in-chain or at chain ends and hydrogen-bonds to silica silanols.\n"
            "Amino functionalization reduces aggregate size from about 200 nm to 90-125 nm.\n"
            "It gives higher tan delta at 0°C for wet grip and lower tan delta at 60°C for rolling resistance."
        ),
        source_type="journal",
        score=0.9,
    )
    patent = _item(
        "ev-p026-role",
        "patent::Patent-026",
        "Patent-026 defines an amino-functional alkoxysilane SBR claim boundary.",
        source_type="patent",
        score=0.8,
    )

    packets = build_document_evidence_packets(
        [journal, patent],
        query=(
            "Synthesize Journal-071 and Patent-026 amino-functional routes: "
            "how do they act on silica and what evidence does each provide?"
        ),
        diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "evidence_roles"],
        },
        locale="en",
    )
    journal_packet = next(
        row["evidence_text"] for row in packets
        if row["qualified_id"] == "journal::Journal-071"
    )

    assert "0°C" in journal_packet and "higher" in journal_packet
    assert "60°C" in journal_packet and "lower" in journal_packet


def test_role_query_reserves_late_bilingual_dynamic_trend_block() -> None:
    distractors = "\n\n".join(
        f"## Evidence block {index}\nJournal-071 and Patent-026 amino silica mechanism evidence."
        for index in range(28)
    )
    summary = (
        "# Journal-071\n\n"
        "Amino-containing DPE derivatives functionalize SSBR in-chain or at chain ends.\n\n"
        f"{distractors}\n\n"
        "## Dynamic performance\n"
        "F-SSBR has lower tan delta at 60°C, indicating lower rolling resistance; "
        "alpha-SSBR has higher tan delta at 0°C, indicating better wet grip."
    )
    query = (
        "Synthesize Journal-071 and Patent-026: how do the amino-functional routes "
        "act in silica, and what evidence does each provide?"
    )

    relevant = query_relevant_summary_excerpt(summary, query, max_chars=12000)
    excerpt = generation_evidence_excerpt(
        _item("ev-role", "journal::Journal-071", relevant, source_type="journal", score=0.9),
        query=query,
        request_facets=("mechanism", "evidence_roles"),
        max_chars=1800,
        max_units=10,
    )

    assert "60°C" in excerpt and "0°C" in excerpt
    assert "rolling resistance" in excerpt and "wet grip" in excerpt


def test_benefit_limitation_query_reserves_partial_matrix_replacement_route() -> None:
    distractors = "\n\n".join(
        f"## Benefit block {index}\nESSBR VOC-free TESPD replacement benefit and limitation evidence."
        for index in range(28)
    )
    summary = (
        "# Thesis-035\n\n"
        f"{distractors}\n\n"
        "### Silica/ESSBR/SSBR/BR nanocomposite\n"
        "ESSBR partially replaces SSBR and its epoxy groups react with silanols.\n\n"
        "Mooney viscosity rises from 54.2 to 61.1, so high-epoxy ESSBR is only a coupling agent."
    )
    query = "Assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent."

    relevant = query_relevant_summary_excerpt(summary, query, max_chars=12000)
    excerpt = generation_evidence_excerpt(
        _item("ev-essbr", "thesis::Thesis-035", relevant, source_type="thesis", score=0.9),
        query=query,
        request_facets=("benefits", "limitations"),
        max_chars=1800,
        max_units=10,
    )

    assert "partially replaces SSBR" in excerpt

    chinese_summary = (
        "# Thesis-035\n\n"
        f"{distractors}\n\n"
        "### 二氧化硅/ESSBR/SSBR/BR 纳米复合材料\n"
        "用 ESSBR 部分取代 SSBR，利用环氧基团与硅羟基反应。\n\n"
        "门尼黏度由 54.2 升至 61.1，因此高环氧度 ESSBR 仅适合作为偶联剂。"
    )
    chinese_query = "评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限。"
    chinese_relevant = query_relevant_summary_excerpt(
        chinese_summary,
        chinese_query,
        max_chars=12000,
    )
    chinese_excerpt = generation_evidence_excerpt(
        _item("ev-essbr-zh", "thesis::Thesis-035", chinese_relevant, source_type="thesis", score=0.9),
        query=chinese_query,
        request_facets=("benefits", "limitations"),
        max_chars=1800,
        max_units=10,
    )

    assert "部分取代 SSBR" in chinese_excerpt


def test_rendered_generation_summary_exposes_supported_cross_document_roles() -> None:
    items = [
        _item(
            "ev-bep", "journal::Journal-029",
            "BEP reacts with silica and releases no VOC; tan delta at 60°C is 0.08.",
            source_type="journal", score=0.9,
        ),
        _item(
            "ev-essbr", "thesis::Thesis-035",
            "ESSBR reacts with silica without VOC; tensile strength is 22.8 MPa and high epoxy degree raises Mooney viscosity.",
            source_type="thesis", score=0.9,
        ),
    ]
    diagnostics = {
        "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
        "required_request_facets": ["mechanism", "benefits", "limitations", "evidence_roles"],
        "generation_request_facets": ["mechanism", "benefits", "limitations", "evidence_roles"],
        "document_facet_coverage": {
            "journal::Journal-029": {"mechanism": True, "dynamic_performance": True},
            "thesis::Thesis-035": {"application": True, "limitations": True},
        },
    }
    packets = build_document_evidence_packets(
        items,
        query="Synthesize the two VOC-free silica interface routes.",
        diagnostics=diagnostics,
        locale="en",
    )

    rendered = render_document_evidence_summary(
        packets,
        locale="en",
        query="Synthesize the two VOC-free silica interface routes.",
        diagnostics=diagnostics,
    )

    assert "Both routes modify the silica interface without VOC release" in rendered
    assert "Cross-document evidence relationship" in rendered
    assert "Journal-029" in rendered and "Thesis-035" in rendered


def test_multidocument_answer_obligations_include_supported_roles_and_relation() -> None:
    diagnostics = {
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

    obligations = derive_answer_obligations(
        "Patent-002 的 ESSBR 制备证据与 Thesis-035 的应用证据如何互补？",
        diagnostics,
    )
    keys = {(row["type"], row.get("entity", ""), row.get("dimension", "")) for row in obligations}

    assert ("document_presence", "patent::Patent-002", "") in keys
    assert ("document_presence", "thesis::Thesis-035", "") in keys
    assert ("document_facet", "patent::Patent-002", "preparation") in keys
    assert ("document_facet", "thesis::Thesis-035", "limitations") in keys
    assert ("document_facet", "patent::Patent-002", "application") not in keys
    assert any(row["type"] == "cross_document_relation" for row in obligations)


def test_document_packets_are_one_per_document_and_keep_member_provenance() -> None:
    items = [
        _item(
            "ev-p-route",
            "patent::Patent-002",
            "H2O2 and formic acid generate performic acid in situ to epoxidize SSBR.",
            source_type="patent",
            score=0.9,
        ),
        _item(
            "ev-p-values",
            "patent::Patent-002",
            "Examples at 40-50 C for 2 h give 6.87%, 14.73%, and 32.68% epoxidation.",
            source_type="patent",
            score=0.8,
        ),
        _item(
            "ev-t-application",
            "thesis::Thesis-035",
            "ESSBR acts as a VOC-free coupling agent; tensile strength reaches 22.8 MPa.",
            source_type="thesis",
            score=0.85,
        ),
    ]
    for item in items:
        item.metadata["generation_evidence_text"] = item.evidence_text

    packets = build_document_evidence_packets(
        items,
        query="How does Patent-002 preparation complement Thesis-035 application evidence?",
        diagnostics={"required_request_facets": ["preparation", "application", "quantitative_effect"]},
        locale="en",
    )

    assert [packet["qualified_id"] for packet in packets] == [
        "patent::Patent-002",
        "thesis::Thesis-035",
    ]
    assert packets[0]["member_evidence_ids"] == ["ev-p-route", "ev-p-values"]
    assert "[ev-p-route]" in packets[0]["evidence_text"]
    assert "[ev-p-values]" in packets[0]["evidence_text"]
    assert "32.68%" in packets[0]["evidence_text"]
    assert packets[0]["metadata"]["document_question_packet"] is True


def test_selector_keeps_every_explicit_document_and_covers_request_facets() -> None:
    items = [
        _item(
            "ev-j-mechanism",
            "journal::Journal-071",
            "Amino groups form hydrogen bonds with silica hydroxyls and improve dispersion.",
            source_type="journal",
            score=0.91,
        ),
        _item(
            "ev-t-performance",
            "thesis::Thesis-038",
            "VTPH1 gives tan delta at 0 C of 0.877 and tan delta at 60 C of 0.079.",
            source_type="thesis",
            score=0.72,
            metric="tan delta at 60",
        ),
        _item(
            "ev-p-process",
            "patent::Patent-001",
            "The claimed process uses 3-10 wt% nanosilica and halosilane end-capping.",
            source_type="patent",
            score=0.61,
        ),
        _item(
            "ev-distractor",
            "journal::Journal-002",
            "General background on synthetic rubber history.",
            source_type="journal",
            score=0.99,
        ),
    ]

    selection = select_evidence_context(
        items,
        query="Synthesize mechanisms and quantitative effects from the three documents.",
        explicit_entities=(
            "journal::Journal-071",
            "thesis::Thesis-038",
            "patent::Patent-001",
        ),
        required_sources=("journal", "thesis", "patent"),
        request_facets=("mechanism", "quantitative_effect", "process_conditions"),
        max_items=3,
        max_chars=6000,
    )

    assert {item.qualified_id for item in selection.items} == {
        "journal::Journal-071",
        "thesis::Thesis-038",
        "patent::Patent-001",
    }
    assert selection.diagnostics["fulfilled_explicit_entities"] == [
        "journal::Journal-071",
        "thesis::Thesis-038",
        "patent::Patent-001",
    ]
    assert selection.diagnostics["uncovered_facets"] == []


def test_selector_suppresses_near_duplicates_but_never_fabricates_missing_evidence() -> None:
    repeated = "THF Li ratio greater than 5; POSS Li ratio 1.1; end-capping at 60 C for 50 min."
    items = [
        _item(
            "ev-1",
            "thesis::Thesis-014",
            repeated,
            source_type="thesis",
            score=0.9,
        ),
        _item(
            "ev-2",
            "thesis::Thesis-014",
            repeated + " The result is reported in the thesis.",
            source_type="thesis",
            score=0.8,
        ),
    ]

    first = select_evidence_context(
        items,
        query="What are the end-capping conditions and efficiency?",
        explicit_entities=("thesis::Thesis-014", "patent::Patent-999"),
        required_sources=("thesis", "patent"),
        request_facets=("process_conditions", "efficiency"),
        max_items=5,
        max_chars=6000,
    )
    second = select_evidence_context(
        items,
        query="What are the end-capping conditions and efficiency?",
        explicit_entities=("thesis::Thesis-014", "patent::Patent-999"),
        required_sources=("thesis", "patent"),
        request_facets=("process_conditions", "efficiency"),
        max_items=5,
        max_chars=6000,
    )

    assert [item.evidence_id for item in first.items] == [item.evidence_id for item in second.items]
    assert len(first.items) == 1
    assert first.diagnostics["missing_explicit_entities"] == ["patent::Patent-999"]
    assert first.diagnostics["missing_required_sources"] == ["patent"]
    assert all(item.qualified_id != "patent::Patent-999" for item in first.items)


def test_generation_excerpt_keeps_relevant_conditions_and_efficiency_not_background() -> None:
    item = _item(
        "ev-condition",
        "thesis::Thesis-014",
        (
            "Synthetic rubber has a long industrial history unrelated to this question.\n\n"
            "The experiment used DPE/Li = 1.2 at 50 ℃ for polymerization. "
            "End-capping was then conducted at 60 ℃ with POSS/Li = 1.1 and THF/Li = 20.\n\n"
            "The measured end-capping efficiency was 75.3%.\n\n"
            "A general discussion of tire manufacturing follows."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What are the end-capping conditions and efficiency?",
        request_facets=("process_conditions", "efficiency"),
        max_units=3,
    )

    assert "60 °C" in excerpt
    assert "75.3%" in excerpt
    assert "long industrial history" not in excerpt
    assert excerpt == generation_evidence_excerpt(
        item,
        query="What are the end-capping conditions and efficiency?",
        request_facets=("process_conditions", "efficiency"),
        max_units=3,
    )


def test_explicit_query_facets_recognize_plural_efficiencies() -> None:
    assert "efficiency" in explicit_query_facets(
        "What end-capping conditions and efficiencies are recommended?"
    )


def test_selected_packets_are_the_exact_generation_excerpts() -> None:
    from types import SimpleNamespace

    item = _item(
        "ev-exact",
        "journal::Journal-001",
        "Irrelevant background. The amino group improves silica dispersion through hydrogen bonding.",
        source_type="journal",
        score=0.8,
    )
    selection = select_evidence_context(
        [item],
        query="How does the amino group improve silica dispersion?",
        request_facets=("mechanism",),
    )
    context = SimpleNamespace(
        generation_evidence_ids=["ev-exact"],
        evidence_pool=SimpleNamespace(items=selection.items),
    )

    packets = selected_evidence_packets(context)

    assert item.metadata["generation_evidence_text"] in packets[0]["evidence_text"]
    assert packets[0]["member_evidence_ids"] == ["ev-exact"]
    assert packets[0]["metadata"]["document_question_packet"] is True
    assert packets[0]["metadata"]["generation_excerpt_applied"] is True


def test_generation_excerpt_prefers_numeric_metric_row_over_alphanumeric_sample_name() -> None:
    item = _item(
        "ev-summary",
        "thesis::Thesis-035",
        (
            "# Composite application\n"
            "| Mechanical performance | D400 sample | tensile strength improves | PDF p.5,L2,reported |\n"
            "| Tensile strength | sample g | maximum 22.8 MPa | PDF p.98,L1,reported |\n"
            "| Mooney viscosity | epoxy series | 54.2 to 61.1 | PDF p.70,L1,reported |\n"
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What application evidence and performance boundary are reported?",
        request_facets=("application",),
        required_fields=("tensile strength", "Mooney viscosity"),
        max_units=3,
    )

    assert "22.8 MPa" in excerpt
    assert "54.2 to 61.1" in excerpt


def test_required_coverage_slots_precede_optional_synthesis_facets() -> None:
    mechanism = _item(
        "ev-mechanism",
        "journal::Journal-071",
        "Amino groups form hydrogen bonds with silica and reduce aggregate size.",
        source_type="journal",
        score=0.7,
    )
    optional_limitation = _item(
        "ev-limitation",
        "journal::Journal-071",
        "A general processing limitation is discussed without answering the mechanism.",
        source_type="journal",
        score=0.99,
    )

    selection = select_evidence_context(
        [optional_limitation, mechanism],
        query="How does Journal-071 amino functionalization act on silica?",
        explicit_entities=("journal::Journal-071",),
        request_facets=("mechanism",),
        optional_facets=("limitations",),
        max_items=1,
    )

    assert [item.evidence_id for item in selection.items] == ["ev-mechanism"]
    assert "document:journal::Journal-071" in selection.diagnostics["required_slot_ids"]
    assert (
        "facet:journal::Journal-071:mechanism"
        in selection.diagnostics["covered_required_slot_ids"]
    )
    assert "optional:limitations" in selection.diagnostics["optional_slot_ids"]


def test_global_field_slot_is_not_multiplied_across_documents() -> None:
    journal = _item(
        "ev-j",
        "journal::Journal-001",
        "The paper explains the silica interaction mechanism.",
        source_type="journal",
        score=0.8,
    )
    thesis = _item(
        "ev-t",
        "thesis::Thesis-035",
        "The composite reaches a tensile strength of 22.8 MPa.",
        source_type="thesis",
        score=0.7,
        metric="tensile strength",
    )

    selection = select_evidence_context(
        [journal, thesis],
        query="Synthesize the mechanism and tensile strength evidence.",
        explicit_entities=("journal::Journal-001", "thesis::Thesis-035"),
        request_facets=("mechanism",),
        required_fields=("tensile strength",),
        max_items=2,
    )

    assert "field:tensile strength" in selection.diagnostics["required_slot_ids"]
    assert not any(
        slot.startswith("field:journal::") or slot.startswith("field:thesis::")
        for slot in selection.diagnostics["required_slot_ids"]
    )
    assert selection.diagnostics["missing_required_slot_ids"] == []


def test_quantitative_slot_rejects_page_and_sample_number_noise() -> None:
    noise = _item(
        "ev-noise",
        "thesis::Thesis-035",
        "PDF p.107 line 3 reports the D400 sample identifier.",
        source_type="thesis",
        score=0.99,
    )
    measurement = _item(
        "ev-measurement",
        "thesis::Thesis-035",
        "The silica composite reaches a tensile strength of 22.8 MPa.",
        source_type="thesis",
        score=0.6,
    )

    selection = select_evidence_context(
        [noise, measurement],
        query="What quantitative tensile-strength effect is reported?",
        explicit_entities=("thesis::Thesis-035",),
        request_facets=("quantitative_effect",),
        max_items=1,
    )

    assert [item.evidence_id for item in selection.items] == ["ev-measurement"]
    assert (
        "facet:thesis::Thesis-035:quantitative_effect"
        in selection.diagnostics["covered_required_slot_ids"]
    )


def test_query_inferred_mechanism_slot_selects_substantive_evidence() -> None:
    overview = _item(
        "ev-overview",
        "journal::Journal-071",
        "A general amino-functionalized SSBR study overview is provided.",
        source_type="journal",
        score=0.99,
    )
    mechanism = _item(
        "ev-mechanism-tail",
        "journal::Journal-071",
        "Amino groups form hydrogen bonds with silica hydroxyls and improve dispersion.",
        source_type="journal",
        score=0.65,
    )

    selection = select_evidence_context(
        [overview, mechanism],
        query="How does amino functionalization change silica dispersion?",
        explicit_entities=("journal::Journal-071",),
        max_items=1,
    )

    assert selection.diagnostics["inferred_facets"] == ["mechanism", "dispersion"]
    assert [item.evidence_id for item in selection.items] == ["ev-mechanism-tail"]


def test_isolated_mpa_does_not_create_tensile_strength_field_slot() -> None:
    pressure = _item(
        "ev-pressure",
        "journal::Journal-071",
        "The mixing pressure was maintained at 12 MPa during compaction.",
        source_type="journal",
        score=0.9,
    )

    selection = select_evidence_context(
        [pressure],
        query="What tensile strength is reported?",
        explicit_entities=("journal::Journal-071",),
        required_fields=("tensile strength",),
    )

    assert "tensile strength" not in selection.diagnostics["available_fields"]
    assert "field:tensile strength" not in selection.diagnostics["required_slot_ids"]


def test_generation_excerpt_uses_the_same_expanded_payload_as_field_coverage() -> None:
    item = _item(
        "ev-field-anchor",
        "journal::Journal-071",
        "F-SSBR and silica composite at small strain (0.2%).",
        source_type="journal",
        score=0.9,
        metric="filler",
    )
    item.metadata["hit_chunk"] = (
        "The expanded page window reports tan delta at 0 C of 0.40 and "
        "tan delta at 60 C of 0.08 for the functionalized composite."
    )

    selection = select_evidence_context(
        [item],
        query="Report dynamic performance at 0 C and 60 C.",
        explicit_entities=("journal::Journal-071",),
        required_fields=("tan delta 0 c", "tan delta 60 c"),
    )

    excerpt = selection.items[0].metadata["generation_evidence_text"]
    assert "0.40" in excerpt
    assert "0.08" in excerpt


def test_generation_excerpt_keeps_complementary_values_for_one_field() -> None:
    item = _item(
        "ev-efficiencies",
        "thesis::Thesis-014",
        (
            "### POSS dual-end PB system\n\n"
            "| Metric | Sample/Condition | Value or Trend |\n"
            "|---|---|---|\n"
            "| End-capping efficiency | DPE pretreatment | 74.8% |\n"
            "| End-capping efficiency | PS pretreatment | 78.6% |\n\n"
            "### POSS dual-end SSBR system\n\n"
            "| Metric | Sample/Condition | Value or Trend |\n"
            "|---|---|---|\n"
            "| End-capping efficiency | DPE/Li=1.2 | 75.3% |\n"
            "| End-capping efficiency | PS pretreatment | 63.8% |"
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What SSBR end-capping conditions and efficiencies are recommended?",
        required_fields=("end-capping efficiency",),
        max_units=3,
    )

    assert "75.3%" in excerpt
    assert "63.8%" in excerpt
    assert "74.8%" not in excerpt
    assert "78.6%" not in excerpt
    assert any("75.3%" in line and "63.8%" in line for line in excerpt.splitlines())


def test_generation_excerpt_budget_preserves_late_required_facet() -> None:
    item = _item(
        "ev-budgeted-facets",
        "journal::Journal-071",
        (
            "Quantitative effect: tan delta at 60 C decreased from 0.12 to 0.08 "
            + "under the reported formulation " * 16
            + "\n\nBenefit: wet grip improved while rolling resistance was reduced "
            + "under the reported formulation " * 16
            + "\n\nLimitation: viscosity rises and processability becomes poor at high loading "
            + "under the reported formulation " * 16
            + "\n\nMechanism: epoxy groups react with silanol groups by ring opening to form bonding."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Explain the quantitative effect, benefits, limitations, and mechanism.",
        request_facets=("quantitative_effect", "benefits", "limitations", "mechanism"),
        max_chars=320,
        max_units=4,
    )

    assert len(excerpt) <= 320
    assert "Quantitative effect" in excerpt
    assert "Limitation" in excerpt
    assert "Mechanism" in excerpt


def test_mechanism_facet_prefers_causal_evidence_over_dispersion_outcome() -> None:
    item = _item(
        "ev-mechanism-vs-outcome",
        "thesis::Thesis-035",
        (
            "## Mechanism\n\n"
            "The generic interfacial interaction improved; reaction time was 2 h.\n\n"
            "Mechanism: epoxy groups react with silanol groups through ring opening."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Explain the interface mechanism.",
        request_facets=("mechanism",),
        max_units=1,
    )

    assert "ring opening" in excerpt


def test_generation_excerpt_covers_each_explicit_chemical_route_identifier() -> None:
    item = _item(
        "ev-three-routes",
        "thesis::Thesis-038",
        (
            "TMPB has its best comprehensive performance at 3.8% grafting.\n\n"
            "VTPH1 gives tan delta values of 0.877 and 0.079.\n\n"
            "VTFS3 gives abrasion volume of 0.431 cm3, 47% below control.\n\n"
            "An unrelated sample gives tensile strength of 19.0 MPa."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Compare the quantitative effects of TMPB, VTPH, and VTFS.",
        request_facets=("quantitative_effect",),
        required_fields=("tensile strength",),
        max_units=3,
    )

    assert "3.8%" in excerpt
    assert "0.877" in excerpt
    assert "0.431 cm3" in excerpt


def test_relevant_summary_excerpt_reattaches_table_ancestor_headings() -> None:
    summary = (
        "# Thesis profile\n\n"
        "### System PB\n\n"
        "#### Key results\n\n"
        "| Metric | Sample/Condition | Value or Trend |\n"
        "|---|---|---|\n"
        "| Efficiency | PB | 74.8% |\n\n"
        "### System SSBR\n\n"
        "#### Key results\n\n"
        "| Metric | Sample/Condition | Value or Trend |\n"
        "|---|---|---|\n"
        "| Efficiency | SSBR | 75.3% |"
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "What is the SSBR efficiency?",
        max_chars=12000,
    )

    assert excerpt.index("### System SSBR") < excerpt.index("75.3%")


def test_generation_excerpt_covers_distinct_table_subsystems() -> None:
    item = _item(
        "ev-subsystem-coverage",
        "thesis::Thesis-038",
        (
            "### SYS-01 TMPB\n\n| Metric | Value |\n|---|---|\n"
            "| Comprehensive performance | best at 3.8% grafting |\n\n"
            "### SYS-02 VTPH\n\n| Metric | Value |\n|---|---|\n"
            "| tan delta | 0.877 at 0 C |\n\n"
            "### SYS-03 VTFS\n\n| Metric | Value |\n|---|---|\n"
            "| Abrasion | 0.431 cm3, 47% below control |"
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Report quantitative effects of the siloxane additives.",
        request_facets=("quantitative_effect",),
        max_units=3,
    )

    assert "3.8%" in excerpt
    assert "0.877" in excerpt
    assert "0.431 cm3" in excerpt


def test_generation_excerpt_excludes_unrequested_auxiliary_go_system() -> None:
    item = _item(
        "ev-essbr-with-go-side-track",
        "thesis::Thesis-035",
        (
            "### SYS-01 ESSBR silica\n\n"
            "ESSBR reacts with silica silanols and tensile strength reaches 22.8 MPa.\n\n"
            "### SYS-03 ESSBR/GO/D400\n\n"
            "D400-modified GO improves gas barrier performance by 18%."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize the ESSBR route for VOC-free silica modification.",
        request_facets=("mechanism", "quantitative_effect"),
    )

    assert "22.8 MPa" in excerpt
    assert "D400" not in excerpt


def test_generation_excerpt_keeps_the_explicit_limitation_after_numeric_rows() -> None:
    item = _item(
        "ev-complementary-limit",
        "thesis::Thesis-035",
        (
            "Limitation: Mooney viscosity rises from 54.2 to 61.1.\n\n"
            "Quantitative effect: tensile strength reaches 22.8 MPa.\n\n"
            "Quantitative effect: tan delta at 60 C is 0.08.\n\n"
            "Limitation: high-epoxy ESSBR is only suitable as a coupling agent."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Report the quantitative effects and limitations.",
        request_facets=("quantitative_effect", "limitations"),
        max_units=3,
    )

    assert "only suitable as a coupling agent" in excerpt


def test_generation_excerpt_bundles_representative_table_outcome_with_limitation() -> None:
    item = _item(
        "ev-table-tradeoff",
        "thesis::Thesis-035",
        (
            "### SYS-01 ESSBR preparation\n\n"
            "| Metric | Condition | Value |\n|---|---|---|\n"
            "| Mooney viscosity | increasing epoxy degree | 54.2 to 61.1 |\n\n"
            "### SYS-02 ESSBR/silica composite\n\n"
            "| Metric | Condition | Value |\n|---|---|---|\n"
            "| Tensile strength | sample g | maximum 22.8 MPa |\n\n"
            "Limitation: high-epoxy ESSBR has poor processability and is only "
            "suitable as a coupling agent."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize the ESSBR route for VOC-free silica modification.",
        request_facets=("quantitative_effect", "limitations"),
        max_units=5,
    )

    assert any(
        "22.8 MPa" in line and "only suitable as a coupling agent" in line
        for line in excerpt.splitlines()
    )
    assert "54.2 to 61.1" not in excerpt


def test_temperature_condition_does_not_displace_measured_particle_size() -> None:
    item = _item(
        "ev-condition-vs-effect",
        "journal::Journal-071",
        (
            "Tan delta at 60 C decreased, indicating lower rolling resistance.\n\n"
            "Silica aggregate size decreased from about 200 nm to 90-125 nm."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Report the quantitative interface effect.",
        request_facets=("quantitative_effect",),
        max_units=1,
    )

    assert "200 nm" in excerpt
    assert "90-125 nm" in excerpt


def test_paired_zero_and_sixty_c_tan_delta_values_share_coverage() -> None:
    item = _item(
        "ev-paired-dynamic",
        "patent::Patent-001",
        (
            "Example 1 tan delta at 60 C was 0.069.\n\n"
            "Example 1 tan delta at 0 C was 0.417."
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Report the quantitative dynamic effects.",
        request_facets=("quantitative_effect", "dynamic_performance"),
        max_units=2,
    )

    assert "0.069" in excerpt
    assert "0.417" in excerpt


def test_dynamic_trend_pair_is_kept_when_source_reports_no_absolute_values() -> None:
    item = _item(
        "ev-paired-dynamic-trends",
        "journal::Journal-071",
        (
            "F-SSBR tan delta at 60 C decreased, indicating lower rolling resistance.\n\n"
            "End-functional alpha-SSBR tan delta at 0 C increased, indicating better wet grip."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How does amino functionalization change tire dynamic performance?",
        request_facets=("dynamic_performance",),
        max_units=2,
    )

    assert "60 C decreased" in excerpt
    assert "0 C increased" in excerpt


def test_dispersion_facet_prefers_measured_aggregate_change() -> None:
    item = _item(
        "ev-specific-dispersion",
        "journal::Journal-071",
        (
            "Amino groups improve silica dispersion.\n\n"
            "Silica aggregate size decreased from about 200 nm to 90-125 nm, "
            "as confirmed by 3D TXM and SEM."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How does amino functionalization change silica dispersion?",
        request_facets=("dispersion",),
        max_units=1,
    )

    assert "200 nm" in excerpt
    assert "90-125 nm" in excerpt


def test_short_named_experiment_uses_heading_to_keep_complete_tradeoff_evidence() -> None:
    item = _item(
        "ev-w1-tradeoff",
        "patent::Patent-026",
        (
            "### Comparative example C1\n\n"
            "Wet braking was 88.1 and rolling resistance was 107.7.\n\n"
            "### Example W1\n\n"
            "The measured shear modulus G* at 60 C was 0.87 MPa.\n\n"
            "Wet and dry braking indices were 100, while rolling resistance was 100 "
            "versus 107.7 for C1."
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Did example W1 improve the braking and rolling-resistance balance?",
        request_facets=("dynamic_performance",),
        max_units=2,
    )

    assert "Example W1" in excerpt
    assert "0.87 MPa" in excerpt
    assert "rolling resistance was 100" in excerpt


def test_dynamic_temperature_prefers_interpreted_source_statement_over_bare_trend_row() -> None:
    item = _item(
        "ev-interpreted-dynamic",
        "journal::Journal-071",
        (
            "| Dynamic mechanics | tan delta at 0 C | decreased | average |\n\n"
            "End-functional alpha-SSBR had higher tan delta at 0 C and better wet grip.\n\n"
            "F-SSBR had lower tan delta at 60 C and lower rolling resistance."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How did tire dynamic performance change?",
        request_facets=("dynamic_performance",),
        max_units=2,
    )

    assert "higher tan delta at 0 C" in excerpt
    assert "lower tan delta at 60 C" in excerpt
    assert "| decreased |" not in excerpt


def test_patent_evidence_role_keeps_claim_boundary_and_measured_tradeoff() -> None:
    item = _item(
        "ev-patent-roles",
        "patent::Patent-026",
        (
            "### Claim 1\n\n"
            "The tread contains more than 80 phr modified SBR and 80-150 phr silica.\n\n"
            "### Example W1\n\n"
            "Wet and dry braking indices were 100 and rolling resistance was 100.\n\n"
            "Example W1 had G* at 60 C of 0.87 MPa.\n\n"
            "### Comparative example C1\n\n"
            "Wet braking was 88.1 and rolling resistance was 107.7."
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What evidence does the patent route provide?",
        request_facets=("evidence_roles",),
        max_units=3,
    )

    assert "more than 80 phr" in excerpt
    assert "Example W1" in excerpt
    assert "rolling resistance was 100" in excerpt
    first_line = excerpt.splitlines()[0]
    assert "0.87 MPa" in first_line
    assert "80-150 phr" in first_line
    assert any(
        "more than 80 phr" in line and "rolling resistance was 100" in line
        for line in excerpt.splitlines()
    )


def test_dynamic_comparison_keeps_paired_zero_and_sixty_degree_contrast_row() -> None:
    item = _item(
        "ev-bep-paired-contrast",
        "journal::Journal-029",
        (
            "BEP improves dynamic performance and reduces rolling resistance.\n\n"
            "tan delta at 0 C: Si-69 0.35, BEP 0.40, +14%; "
            "tan delta at 60 C: Si-69 0.12, BEP 0.08, -33%.\n\n"
            "Epoxy groups react with silanols by ring opening."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What dynamic-performance advantages does BEP have over Si-69?",
        request_facets=("mechanism", "dynamic_performance", "benefits"),
        max_units=3,
    )

    assert "Si-69 0.35" in excerpt
    assert "BEP 0.08" in excerpt
    assert "+14%" in excerpt
    assert "-33%" in excerpt


def test_thesis_evidence_role_keeps_outcome_and_application_limit() -> None:
    item = _item(
        "ev-thesis-role",
        "thesis::Thesis-035",
        (
            "ESSBR epoxy groups react with silica silanols by ring opening.\n\n"
            "The ESSBR silica composite reaches 22.8 MPa tensile strength.\n\n"
            "Higher epoxidation raises Mooney viscosity and is only suitable when ESSBR is used as a coupling agent."
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How do the BEP and ESSBR evidence routes complement each other?",
        request_facets=("mechanism", "evidence_roles"),
        max_units=4,
    )

    assert "22.8 MPa" in excerpt
    assert "only suitable" in excerpt


def test_generation_excerpt_deduplicates_repeated_source_units() -> None:
    item = _item(
        "ev-repeated-source",
        "journal::Journal-071",
        (
            "Silica aggregate size decreased from 200 nm to 90-125 nm.\n\n"
            "Silica aggregate size decreased from 200 nm to 90-125 nm."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How did silica dispersion change?",
        request_facets=("dispersion", "quantitative_effect"),
        max_units=2,
    )

    assert excerpt.count("Silica aggregate size decreased") == 1


def test_dynamic_comparison_keeps_split_temperature_contrast_rows() -> None:
    item = _item(
        "ev-bep-split-contrast",
        "journal::Journal-029",
        (
            "### Dynamic results\n\n"
            "| tan delta at 60 C | 0.12 | 0.08 | -33% |\n\n"
            "| tan delta at 0 C | 0.35 | 0.40 | +14% |\n\n"
            "BEP tan delta is 0.08 at 60 C for lower rolling resistance and "
            "0.40 at 0 C for better wet grip."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What dynamic advantages does BEP have over Si-69?",
        request_facets=("dynamic_performance", "benefits"),
        max_units=4,
    )

    assert "0.12" in excerpt
    assert "0.08" in excerpt
    assert "0.35" in excerpt
    assert "0.40" in excerpt


def test_document_packet_keeps_comparison_headers_with_paired_tan_delta_values() -> None:
    item = _item(
        "ev-bep-table-with-header",
        "journal::Journal-029",
        (
            "| Metric | Si-69 | BEP | Change |\n"
            "| tan delta at 60 C | 0.12 | 0.08 | -33% |\n"
            "| tan delta at 0 C | 0.35 | 0.40 | +14% |\n"
            "BEP epoxy groups react with silica silanols by ring opening."
        ),
        source_type="journal",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packet = build_document_evidence_packets(
        [item],
        query="What dynamic advantages does BEP have over Si-69?",
        diagnostics={
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "dynamic_performance"],
            "generation_request_facets": ["mechanism", "dynamic_performance", "benefits"],
            "required_fields": ["tan delta 0 C", "tan delta 60 C"],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "dynamic_performance": True},
            },
        },
        locale="en",
    )[0]["evidence_text"]

    assert all(value in packet for value in ("Si-69", "BEP", "0.12", "0.08", "0.35", "0.40", "-33%", "+14%"))


def test_explicit_question_facets_do_not_promote_unasked_process_dimensions() -> None:
    facets = explicit_query_facets(
        "Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，"
        "实施例 W1 是否改善了制动与滚阻平衡？"
    )

    assert "formulation_boundaries" in facets
    assert "dynamic_performance" in facets
    assert "process_conditions" not in facets


def test_journal_evidence_role_bundles_mechanism_and_measured_outcomes() -> None:
    item = _item(
        "ev-journal-roles",
        "journal::Journal-071",
        (
            "Amino groups form hydrogen bonds with silica hydroxyls.\n\n"
            "Silica aggregate size decreased from 200 nm to 90-125 nm.\n\n"
            "Tan delta decreased at 60 C for lower rolling resistance and "
            "increased at 0 C for better wet grip."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What evidence does the journal route provide?",
        request_facets=("evidence_roles", "mechanism", "quantitative_effect"),
        max_units=3,
    )

    assert any(
        "hydrogen bonds" in line and "200 nm" in line and "60 C" in line
        for line in excerpt.splitlines()
    )


def test_journal_role_bundle_keeps_split_dynamic_pair_under_noisy_summary() -> None:
    item = _item(
        "ev-journal-split-role",
        "journal::Journal-071",
        (
            "Amino DPE derivatives are introduced in-chain or at chain ends.\n\n"
            "Amino groups form hydrogen bonds with silica hydroxyls.\n\n"
            "Silica aggregate size decreased from about 200 nm to 90-125 nm.\n\n"
            "End-functional alpha-SSBR had higher tan delta at 0 C and better wet grip.\n\n"
            "F-SSBR had lower tan delta at 60 C and lower rolling resistance.\n\n"
            + ("Generic study background and characterization metadata.\n\n" * 8)
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="How does Journal-071 act on silica and what evidence does it provide?",
        request_facets=("mechanism", "benefits", "evidence_roles"),
        max_units=5,
    )

    assert "200 nm" in excerpt and "90-125 nm" in excerpt
    assert "tan delta at 0 C" in excerpt
    assert "tan delta at 60 C" in excerpt
    assert "Generic study background" not in excerpt


def test_bep_role_bundle_keeps_dual_mechanism_voc_and_dynamic_values() -> None:
    item = _item(
        "ev-bep-dual-role",
        "journal::Journal-029",
        (
            "BEP epoxy groups react with silica silanols by ring opening.\n\n"
            "BEP polysulfide bonds participate in vulcanization crosslinking.\n\n"
            "BEP does not release ethanol or other VOC by-products.\n\n"
            "BEP tan delta is 0.40 at 0 C and 0.08 at 60 C."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize Journal-029 BEP and Thesis-035 ESSBR as VOC-free silica routes.",
        request_facets=("mechanism", "quantitative_effect", "benefits", "evidence_roles"),
        max_units=5,
    )

    assert "ring opening" in excerpt
    assert "polysulfide bonds participate" in excerpt
    assert "does not release ethanol" in excerpt
    assert "0.40 at 0 C" in excerpt and "0.08 at 60 C" in excerpt


def test_relevant_summary_reserves_bep_polysulfide_vulcanization_subslot() -> None:
    summary = "\n\n".join([
        "# Journal-029 archive",
        (
            "### Interfacial mechanism\n"
            "- BEP epoxy groups react with silica silanols by ring opening.\n"
            "- BEP polysulfide bonds participate in vulcanization crosslinking.\n"
            "- A generic filler observation is also reported."
        ),
        "BEP does not release ethanol or other VOC by-products.",
        "BEP tan delta is 0.40 at 0 C and 0.08 at 60 C.",
        *(f"Generic performance background block {index}." for index in range(30)),
    ])

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Synthesize Journal-029 BEP and Thesis-035 ESSBR as VOC-free silica routes. "
        "mechanism quantitative_effect benefits evidence_roles",
        max_chars=1200,
    )

    assert "ring opening" in excerpt
    assert "polysulfide bonds participate" in excerpt
    assert "0.40 at 0 C" in excerpt and "0.08 at 60 C" in excerpt


def test_journal_evidence_role_prefers_specific_dispersion_over_earlier_numbers() -> None:
    noisy = "\n\n".join(
        f"Sample {index} was measured at {20 + index} C with an internal code {100 + index}."
        for index in range(10)
    )
    item = _item(
        "ev-journal-late-dispersion",
        "journal::Journal-071",
        (
            "Amino groups form hydrogen bonds with silica hydroxyls.\n\n"
            + noisy
            + "\n\nSilica aggregate size decreased from about 200 nm to 90-125 nm.\n\n"
            "Tan delta decreased at 60 C and increased at 0 C."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What mechanism and quantitative evidence does Journal-071 provide?",
        request_facets=("evidence_roles", "mechanism", "quantitative_effect"),
        max_units=3,
    )

    assert "200 nm" in excerpt
    assert "90-125 nm" in excerpt


def test_journal_evidence_role_prefers_chinese_aggregate_contrast_over_tbr() -> None:
    aggregate = (
        "\u767d\u70ad\u9ed1\u805a\u96c6\u4f53\u5c3a\u5bf8\u4ece\u7ea6200 nm"
        "\u663e\u8457\u964d\u4f4e\u81f390-125 nm\uff0c\u4e09\u7ef4TXM\u548cSEM\u5747\u8bc1\u5b9e\u5206\u6563\u6027\u63d0\u5347\u3002"
    )
    item = _item(
        "ev-journal-cn-dispersion", "journal::Journal-071",
        (
            "Amino groups form hydrogen bonds with silica hydroxyls.\n\n"
            "TBR layer thickness reached 25.6 nm versus 7.6 nm for the control.\n\n"
            + aggregate
            + "\n\nTan delta decreased at 60 C and increased at 0 C."
        ),
        source_type="journal", score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item, query="Journal-071 mechanism and quantitative evidence",
        request_facets=("evidence_roles", "mechanism", "quantitative_effect"),
        max_units=3,
    )

    assert "\u805a\u96c6\u4f53\u5c3a\u5bf8\u4ece\u7ea6200 nm" in excerpt
    assert "90-125 nm" in excerpt


def test_identifier_and_temperature_only_do_not_fill_quantitative_slot() -> None:
    trend = _item(
        "ev-trend-only", "journal::Journal-071",
        "A 1,1-diphenylethylene amino derivative forms hydrogen bonds with silica. "
        "The material has higher tan delta at 0 C and lower tan delta at 60 C.",
        source_type="journal", score=0.95,
    )
    measured = _item(
        "ev-measured-dispersion", "journal::Journal-071",
        "Silica aggregate size decreased from about 200 nm to 90-125 nm.",
        source_type="journal", score=0.80,
    )
    selection = select_evidence_context(
        [trend, measured],
        query="Explain the mechanism and quantitative effect in Journal-071.",
        explicit_entities=("journal::Journal-071",),
        request_facets=("mechanism", "evidence_roles", "quantitative_effect"),
    )
    assert "ev-measured-dispersion" in selection.diagnostics["selected_evidence_ids"]
    assert "facet:journal::Journal-071:quantitative_effect" in measured.metadata[
        "generation_context_selection_reasons"
    ]


def test_multidocument_quantitative_contrast_is_not_displaced_by_combined_summary() -> None:
    """A compact mechanism row must not hide a stronger before/after outcome."""

    candidates = [
        _item(
            "ev-journal-combined",
            "journal::Journal-071",
            "Amino groups hydrogen-bond to silica silanols and improve dispersion; "
            "the tightly bound rubber layer reaches 25.6 nm.",
            source_type="journal",
            score=0.99,
        ),
        _item(
            "ev-journal-contrast",
            "journal::Journal-071",
            "Amino functionalization reduces silica aggregate size from about "
            "200 nm to 90-125 nm.",
            source_type="journal",
            score=0.20,
        ),
        _item(
            "ev-thesis-main",
            "thesis::Thesis-038",
            "Siloxane groups react with silica silanols; TMPB performs best at "
            "3.8% grafting.",
            source_type="thesis",
            score=0.98,
        ),
        _item(
            "ev-patent-main",
            "patent::Patent-001",
            "Halosilane-end-capped SSBR reacts with 3-10 wt% nanosilica; Example 1 "
            "gives tan delta 0.417 at 0 C and 0.069 at 60 C.",
            source_type="patent",
            score=0.97,
        ),
        _item(
            "ev-thesis-extra-1", "thesis::Thesis-038",
            "VTPH1 gives tan delta 0.877 at 0 C.", source_type="thesis", score=0.96,
        ),
        _item(
            "ev-thesis-extra-2", "thesis::Thesis-038",
            "VTFS3 gives abrasion volume 0.431 cm3, 47% below control.",
            source_type="thesis", score=0.95,
        ),
        _item(
            "ev-patent-extra", "patent::Patent-001",
            "Example 1 improves wet grip relative to the control.",
            source_type="patent", score=0.94,
        ),
    ]

    selection = select_evidence_context(
        candidates,
        query=(
            "Synthesize Journal-071, Thesis-038, and Patent-001 mechanisms and "
            "quantitative effects for improving the SSBR/silica interface."
        ),
        explicit_entities=(
            "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
        ),
        request_facets=("mechanism", "quantitative_effect"),
        max_items=6,
    )

    assert "ev-journal-contrast" in selection.diagnostics["selected_evidence_ids"]
    assert (
        "quantitative_contrast:journal::Journal-071"
        in selection.diagnostics["required_slot_ids"]
    )


def test_generation_excerpt_reserves_aggregate_contrast_before_inferred_fields() -> None:
    item = _item(
        "ev-journal-summary",
        "journal::Journal-071",
        "\n\n".join(
            [
                "Amino groups hydrogen-bond to silica silanols and improve dispersion; "
                "the interface is strengthened. - The tightly bound rubber layer reaches 25.6 nm.",
                "Amino functionalization reduces silica aggregate size from about "
                "200 nm to 90-125 nm.",
                "The composite has higher tan delta at 0 C for wet grip.",
                "The composite has lower tan delta at 60 C for rolling resistance.",
                "Tensile strength and elongation at break are improved.",
                "The Payne effect reflects the filler network.",
                "The glass-transition temperature Tg is reported.",
            ]
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query=(
            "Synthesize Journal-071 mechanisms and quantitative effects for the "
            "SSBR/silica interface."
        ),
        request_facets=("mechanism", "evidence_roles", "quantitative_effect"),
        required_fields=(
            "tensile strength", "elongation at break", "Tg",
            "tan delta 0 C", "tan delta 60 C", "Payne effect",
        ),
        max_units=5,
    )

    assert "200 nm" in excerpt
    assert "90-125 nm" in excerpt
    assert "25.6 nm" not in excerpt


def test_thesis_benefit_limitation_bundle_keeps_cause_outcome_and_boundary() -> None:
    item = _item(
        "ev-thesis-benefit-boundary", "thesis::Thesis-035",
        "ESSBR epoxy groups undergo ring opening with silica silanols without VOC emission.\n\n"
        "The composite reached a maximum tensile strength of 22.8 MPa and had good wet grip and low rolling resistance.\n\n"
        "Mooney viscosity increased from 54.2 to 61.1, so high-epoxy ESSBR is only suitable as a coupling agent and not as matrix rubber.",
        source_type="thesis", score=0.9,
    )
    excerpt = generation_evidence_excerpt(
        item,
        query="What are the benefits and limitations of ESSBR as a VOC-free coupling agent?",
        request_facets=("benefits", "limitations"), max_units=5,
    )
    first_line = excerpt.splitlines()[0]
    assert "ring opening" in first_line
    assert "22.8 MPa" in first_line
    assert "54.2" in first_line and "61.1" in first_line
    assert all(value in excerpt for value in ("VOC", "wet grip", "rolling resistance"))


def test_patent_preparation_role_bundles_route_and_example_range() -> None:
    item = _item(
        "ev-patent-preparation-role", "patent::Patent-002",
        "H2O2 and formic acid generate peroxyformic acid in situ to epoxidize SSBR double bonds.\n\n"
        "Example 1 reacted for 2 h at 50 C and reached 32.68% epoxidation.\n\n"
        "Example 2 reacted for 2 h at 40 C and reached 14.73% epoxidation.\n\n"
        "Example 3 reacted for 2 h at 40 C and reached 6.87% epoxidation.",
        source_type="patent", score=0.9,
    )
    excerpt = generation_evidence_excerpt(
        item,
        query="How does Patent-002 preparation evidence complement application evidence?",
        request_facets=("preparation", "evidence_roles"), max_units=5,
    )
    first_line = excerpt.splitlines()[0]
    assert "peroxyformic acid" in first_line
    assert all(value in first_line for value in ("32.68%", "14.73%", "6.87%"))


def test_thesis_multi_system_role_bundles_all_quantitative_routes() -> None:
    item = _item(
        "ev-thesis-multi-system-role", "thesis::Thesis-038",
        "SYS-01 TMPB had the best overall performance at a 3.8% methoxy grafting rate.\n\n"
        "SYS-02 VTPH1 reported tan delta of 0.877 at 0 C and 0.079 at 60 C.\n\n"
        "SYS-03 VTFS3 had abrasion volume 0.431 cm3, 47% below the control.",
        source_type="thesis", score=0.9,
    )
    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize the evidence roles, mechanisms, and quantitative effects of the siloxane additive route.",
        request_facets=("mechanism", "evidence_roles", "quantitative_effect"), max_units=5,
    )
    first_line = excerpt.splitlines()[0]
    assert all(name in first_line for name in ("TMPB", "VTPH1", "VTFS3"))
    assert all(value in first_line for value in ("3.8%", "0.877", "0.079", "0.431", "47%"))


def test_summary_excerpt_reserves_late_measured_dispersion_for_quantitative_query() -> None:
    filler = "\n\n".join(
        f"Quantitative background block {index} about SSBR interface performance. "
        + ("general context " * 20)
        for index in range(8)
    )
    summary = (
        "# Journal-071\n\n"
        + filler
        + "\n\n## Measured dispersion\n\n"
        + "Silica aggregate size decreased from about 200 nm to 90-125 nm."
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Journal-071 interface mechanism and quantitative effect",
        max_chars=650,
    )

    assert "200 nm" in excerpt
    assert "90-125 nm" in excerpt


def test_summary_excerpt_reserves_role_evidence_for_natural_chinese_query() -> None:
    filler = "\n\n".join(
        f"## 制备与应用证据背景 {index}\n\n"
        "这段材料反复讨论 ESSBR 制备证据、复合材料应用证据及互补关系，"
        "但不包含问题要求的量化结果或应用边界。" for index in range(14)
    )
    summary = (
        "# Thesis-035\n\n"
        f"{filler}\n\n"
        "## 复合材料关键结果\n\n"
        "ESSBR/白炭黑复合材料拉伸强度最高达到 22.8 MPa。\n\n"
        "## 应用边界\n\n"
        "高环氧度使门尼黏度升高，因此 ESSBR 不能作为基体胶，仅适合作为偶联剂。"
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Patent-002 的制备证据与 Thesis-035 的复合材料应用证据如何互补？",
        max_chars=520,
    )

    assert "22.8 MPa" in excerpt
    assert "不能作为基体胶" in excerpt
    assert "仅适合作为偶联剂" in excerpt


def test_summary_excerpt_extracts_late_role_row_from_large_table_block() -> None:
    table_rows = "\n".join(
        f"| 通用指标 {index} | ESSBR 样品 | {index}.0 | 常规背景 | PDF p.{index} |"
        for index in range(18)
    )
    summary = (
        "# Thesis-035\n\n"
        "## 关键结果\n\n"
        "| 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 |\n"
        "|---|---|---|---|---|\n"
        f"{table_rows}\n"
        "| 拉伸强度 | 样品 g | 最高达到 22.8 MPa | 优于 TESPD 对照 | PDF p.98 |\n\n"
        "## 应用价值与限制\n\n"
        "高环氧度橡胶加工性变差，不能作为基体胶，仅适合作为偶联剂。"
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Patent-002 的制备证据与 Thesis-035 的复合材料应用证据如何互补？",
        max_chars=620,
    )

    assert "22.8 MPa" in excerpt
    assert "不能作为基体胶" in excerpt


def test_summary_excerpt_reserves_full_claim_for_process_window_query() -> None:
    filler = "\n\n".join(
        f"## 实施例工艺窗口背景 {index}\n\n"
        "Patent-001 实施例在 50°C 反应 3 小时后进行常规处理，"
        "本段仅为工艺窗口背景，不是完整权利要求。" for index in range(12)
    )
    summary = (
        "# Patent-001\n\n"
        f"{filler}\n\n"
        "## 权利要求 1\n\n"
        "白炭黑用量为 3~10 wt%，70~100°C 回流 2~5 小时，"
        "脱溶剂后于 60~120°C 反应 0.5~6 小时。\n\n"
        "## 动态性能\n\n"
        "实施例 1 的 0°C tanδ 为 0.417，60°C tanδ 为 0.069。"
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Patent-001 限定了哪些关键工艺窗口，实施例 1 的动态性能如何？",
        max_chars=560,
    )

    assert "3~10 wt%" in excerpt
    assert "70~100°C" in excerpt
    assert "60~120°C" in excerpt
    assert "0.417" in excerpt and "0.069" in excerpt


def test_summary_excerpt_reserves_complete_benefit_limitation_evidence() -> None:
    filler = "\n\n".join(
        f"## 收益与局限背景 {index}\n\n本段讨论 ESSBR 收益、局限和复合材料应用背景。"
        for index in range(12)
    )
    summary = (
        "# Thesis-035\n\n"
        f"{filler}\n\n"
        "## 作用机理\n\nESSBR 环氧基与白炭黑硅羟基发生开环反应。\n\n"
        "## 关键性能\n\n复合材料拉伸强度最高 22.8 MPa，兼具良好抗湿滑和低滚阻性能。\n\n"
        "## 环保收益\n\n作为大分子偶联剂可替代 TESPD，制造过程没有 VOC 排放。\n\n"
        "## 加工局限\n\n门尼黏度由 54.2 升至 61.1，高环氧度 ESSBR 不能作为基体胶，仅适合作为偶联剂。"
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
        max_chars=760,
    )

    for value in ("开环反应", "22.8 MPa", "抗湿滑", "低滚阻", "TESPD", "没有 VOC", "54.2", "61.1", "不能作为基体胶"):
        assert value in excerpt


def test_summary_excerpt_detects_units_followed_by_chinese_text() -> None:
    filler = "\n\n".join(
        f"Background block {index} about SSBR interface performance. "
        + ("general context " * 20)
        for index in range(8)
    )
    measured = (
        "\u767d\u70ad\u9ed1\u805a\u96c6\u4f53\u5c3a\u5bf8\u4ece\u7ea6200 nm"
        "\u663e\u8457\u964d\u4f4e\u81f390-125 nm\uff0c\u5206\u6563\u6027\u63d0\u5347\u3002"
    )
    excerpt = query_relevant_summary_excerpt(
        filler + "\n\n" + measured,
        "Journal-071 \u754c\u9762\u673a\u7406\u548c\u5b9a\u91cf\u6548\u679c quantitative_effect",
        max_chars=650,
    )

    assert measured in excerpt
    assert len(excerpt) <= 650


def test_role_query_reserves_dispersion_claim_and_named_example_evidence() -> None:
    journal_summary = "\n\n".join(
        [
            "# Journal-071",
            "Amino groups form hydrogen bonds with silica silanols.",
            "Amino functionalization reduces silica aggregates from about 200 nm to 90-125 nm.",
            "Generic research background and characterization methods. " * 30,
        ]
    )
    journal_excerpt = query_relevant_summary_excerpt(
        journal_summary,
        "How do Journal-071 and Patent-026 act in silica systems, and what evidence does each provide?",
        max_chars=420,
    )
    assert "200 nm" in journal_excerpt and "90-125 nm" in journal_excerpt

    patent_summary = "\n\n".join(
        [
            "# Patent-026",
            "The claim limits an in-chain amino-functional alkoxysilane-modified SBR and 80 phr to 150 phr inorganic reinforcing filler.",
            "Example W1 has G*@60 C of 0.87 MPa; wet-braking, dry-braking, and rolling-resistance indices are all 100.",
            "Example F1 has a wet-braking index of 97.0 and rolling-resistance index of 107.9.",
            "Other generic patent background. " * 30,
        ]
    )
    patent_excerpt = query_relevant_summary_excerpt(
        patent_summary,
        "How do Journal-071 and Patent-026 act in silica systems, and what evidence does each provide?",
        max_chars=520,
    )
    assert "80 phr to 150 phr" in patent_excerpt
    assert all(
        value in patent_excerpt
        for value in ("W1", "0.87 MPa", "rolling-resistance", "100")
    )


def test_generation_excerpt_prefers_the_named_patent_example_and_complete_roles() -> None:
    item = _item(
        "ev-patent-named-example",
        "patent::Patent-026",
        "\n\n".join(
            [
                "### Example W1",
                "Example W1 has G* at 60 C of 0.87 MPa.",
                "Example W1 has wet-braking and dry-braking indices of 100.",
                "Example W1 has a rolling-resistance index of 100.",
                "### Example F1",
                "Example F1 has wet-braking 97.0, dry-braking 99.7, and rolling-resistance 107.9.",
                "## Claim boundary",
                "The claim requires more than 80 phr in-chain amino-functional alkoxysilane SBR and 80 phr to 150 phr inorganic filler.",
            ]
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What evidence does Patent-026 Example W1 provide for the silica formulation?",
        request_facets=("evidence_roles", "quantitative_effect"),
        max_units=8,
    )

    first_line = excerpt.splitlines()[0]
    assert all(value in first_line for value in ("W1", "0.87 MPa", "wet-braking", "rolling-resistance", "80 phr to 150 phr"))
    assert "Example F1" not in first_line


def test_generation_excerpt_keeps_one_representative_row_per_thesis_system() -> None:
    item = _item(
        "ev-thesis-duplicate-system",
        "thesis::Thesis-038",
        "\n\n".join(
            [
                "SYS-01 TMPB reaches its best overall performance at 3.8% methoxy grafting.",
                "SYS-01 TMPB characterization methods include FTIR, NMR and DMA.",
                "SYS-02 VTPH1 gives tan delta 0.877 at 0 C and 0.079 at 60 C.",
                "SYS-03 VTFS3 gives abrasion volume 0.431 cm3, 47% below control.",
            ]
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize the mechanism, quantitative effects, and evidence roles of the siloxane additive route.",
        request_facets=("mechanism", "quantitative_effect", "evidence_roles"),
        max_units=5,
    )

    first_line = excerpt.splitlines()[0]
    assert all(value in first_line for value in ("SYS-01", "SYS-02", "SYS-03", "3.8%", "0.877", "0.079", "0.431", "47%"))
    assert "characterization methods" not in first_line


def test_generation_excerpt_reserves_claim_window_with_dynamic_results() -> None:
    item = _item(
        "ev-patent-process-window",
        "patent::Patent-001",
        "\n\n".join(
            [
                "Example 1 tan delta is 0.417 at 0 C and 0.069 at 60 C.",
                "Example 4 has a lower Payne effect and Example 2 reaches 17.6 MPa tensile strength.",
                "Claim 1 limits end-capping to 65-75 C for 0.5-2 h, silica to 3-10 wt%, reflux to 70-100 C for 2-5 h, and the final reaction to 60-120 C for 0.5-6 h.",
            ]
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What process windows does Patent-001 claim, and what are Example 1's dynamic results?",
        request_facets=("process_conditions", "formulation_boundaries", "dynamic_performance"),
        max_units=5,
    )

    assert all(value in excerpt for value in ("65-75 C", "3-10 wt%", "70-100 C", "60-120 C", "0.417", "0.069"))


def test_long_unsplit_patent_boundary_has_stable_role_ordering() -> None:
    item = _item(
        "ev-long-patent-boundary",
        "patent::Patent-001",
        (
            "Claim 1 polymerizes at 50 C for 3 h, then adds a halosilane coupling agent "
            "for end-capping at 65-75 C for 0.5-2 h to obtain end-functionalized SSBR; "
            "3-10 wt% nanosilica is refluxed at 70-100 C for 2-5 h before a final "
            "60-120 C reaction for 0.5-6 h, so the chain ends bond to the filler.\n\n"
            "Example 1 reports tan delta of 0.417 at 0 C and 0.069 at 60 C."
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize Patent-001 mechanism, quantitative effects, and evidence roles.",
        request_facets=("mechanism", "quantitative_effect", "evidence_roles"),
        max_units=5,
    )

    assert "halosilane" in excerpt and "3-10 wt%" in excerpt
    assert "0.417" in excerpt and "0.069" in excerpt
    assert "70-100 C" not in excerpt and "60-120 C" not in excerpt


def test_document_packet_uses_generation_facets_after_required_facets_are_present() -> None:
    item = _item(
        "ev-thesis-required-plus-optional",
        "thesis::Thesis-038",
        (
            "The siloxane additive improves the interface through stronger polymer-filler interaction.\n"
            "SYS-03 VTFS3 gives abrasion volume 0.431 cm3, 47% below control."
        ),
        source_type="thesis",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packets = build_document_evidence_packets(
        [item],
        query="Explain the mechanism and evidence supplied by Thesis-038.",
        diagnostics={
            "required_request_facets": ["mechanism"],
            "generation_request_facets": ["mechanism", "quantitative_effect"],
            "request_facets": ["mechanism", "quantitative_effect"],
        },
        locale="en",
    )

    assert "polymer-filler interaction" in packets[0]["evidence_text"]
    assert "0.431 cm3" in packets[0]["evidence_text"]
    assert "47%" in packets[0]["evidence_text"]
    assert "mechanism" in packets[0]["metadata"]["question_evidence_dimensions"]
    assert "quantitative_effect" in packets[0]["metadata"]["question_evidence_dimensions"]


def test_document_packet_does_not_reselect_adjacent_patent_example() -> None:
    item = _item(
        "ev-patent-primary-example",
        "patent::Patent-026",
        (
            "Example W1 has G* at 60 C of 0.87 MPa.\n"
            "Example W1 has wet-braking, dry-braking, and rolling-resistance indices of 100.\n"
            "Example F1 has wet-braking 97.0 and rolling-resistance 107.9.\n"
            "The claim requires more than 80 wt% SBR and 80 phr to 150 phr inorganic filler."
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packets = build_document_evidence_packets(
        [item],
        query="What complementary evidence does Patent-026 provide?",
        diagnostics={
            "required_request_facets": ["evidence_roles"],
            "generation_request_facets": ["evidence_roles", "quantitative_effect"],
            "request_facets": ["evidence_roles", "quantitative_effect"],
        },
        locale="en",
    )

    packet = packets[0]["evidence_text"]
    assert all(value in packet for value in ("W1", "0.87 MPa", "rolling-resistance", "80 phr to 150 phr"))
    assert "Example F1" not in packet


def test_document_packet_removes_conflicting_example_from_mixed_patent_bundle() -> None:
    item = _item(
        "ev-patent-mixed-primary-example",
        "patent::Patent-026",
        (
            "Example F1 has wet-braking 97.0 and rolling-resistance 107.9 / "
            "Example W1 has G* at 60 C of 0.87 MPa / "
            "Example W1 has wet-braking, dry-braking, and rolling-resistance indices of 100 / "
            "The claim requires more than 80 phr modified SBR and 80 phr to 150 phr inorganic filler."
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packets = build_document_evidence_packets(
        [item],
        query="What complementary evidence does Patent-026 provide?",
        diagnostics={
            "required_request_facets": ["evidence_roles"],
            "generation_request_facets": ["evidence_roles", "quantitative_effect"],
            "request_facets": ["evidence_roles", "quantitative_effect"],
        },
        locale="en",
    )

    packet = packets[0]["evidence_text"]
    assert all(
        value in packet
        for value in ("W1", "0.87 MPa", "rolling-resistance", "80 phr to 150 phr")
    )
    assert "Example F1" not in packet


def test_document_packet_keeps_named_patent_example_and_comparator_outcomes() -> None:
    item = _item(
        "ev-patent-w1-comparator",
        "patent::Patent-026",
        (
            "Example W1 has G* at 60 C of 0.87 MPa and wet-braking, dry-braking, and rolling-resistance indices of 100.\n"
            "Example F1 has wet-braking 97.0 and rolling-resistance 107.9.\n"
            "Comparative example C1 has wet-braking 88.1, dry-braking 96.4, and rolling-resistance 107.7.\n"
            "Claim 1 requires more than 80 phr modified SBR, 0 to 20 phr extra diene elastomer, and 80 phr to 150 phr inorganic filler."
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packet = build_document_evidence_packets(
        [item],
        query="Does Example W1 improve the braking and rolling-resistance balance?",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "generation_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-026": {"dynamic_performance": True, "formulation_boundaries": True},
            },
        },
        locale="en",
    )[0]["evidence_text"]

    assert all(value in packet for value in ("Example W1", "0.87 MPa", "88.1", "96.4", "107.7", "80 phr to 150 phr"))
    assert "Example F1" not in packet


def test_generation_excerpt_dynamic_question_excludes_adjacent_patent_example() -> None:
    item = _item(
        "ev-patent-dynamic-primary-example",
        "patent::Patent-026",
        (
            "Example F1 has wet-braking 97.0 and rolling-resistance 107.9.\n"
            "Example W1 has G* at 60 C of 0.87 MPa.\n"
            "Example W1 has wet-braking, dry-braking, and rolling-resistance indices of 100.\n"
            "Comparative example C1 has wet-braking 88.1, dry-braking 96.4, and rolling-resistance 107.7.\n"
            "Claim 1 requires more than 80 phr modified SBR, 0 to 20 phr extra diene elastomer, and 80 phr to 150 phr inorganic filler."
        ),
        source_type="patent",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Does Example W1 improve the braking and rolling-resistance balance?",
        request_facets=("dynamic_performance", "formulation_boundaries"),
        max_units=8,
    )

    assert all(value in excerpt for value in ("W1", "0.87 MPa", "100", "88.1", "107.7", "80 phr to 150 phr"))
    assert "Example F1" not in excerpt


def test_generation_and_packet_keep_requested_patent_example_with_full_comparator() -> None:
    item = _item(
        "ev-patent-real-comparator",
        "patent::Patent-026",
        (
            "### 实施例W1\n"
            "在轮胎测试中，湿制动、干制动和滚动阻力指数均为100。\n\n"
            "### 实施例F1\n"
            "在轮胎测试中，湿制动为97.0、干制动为99.7、滚动阻力为107.9。\n\n"
            "### 对比例C1\n"
            "60°C 下 G* 为1.0 MPa。\n"
            "在轮胎测试中，湿制动为88.1、干制动为96.4、滚动阻力为107.7。\n\n"
            "每100重量份橡胶(phr)包含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分，"
            "该组分在聚合物链内具有带胺官能团的烷氧基硅烷部分；并含80 phr至150 phr无机填料。"
        ),
        source_type="patent",
        score=0.9,
    )
    excerpt = generation_evidence_excerpt(
        item,
        query="实施例 W1 是否改善了制动与滚阻平衡？",
        request_facets=("dynamic_performance", "formulation_boundaries"),
        max_units=10,
    )
    item.metadata["generation_evidence_text"] = excerpt

    packet = build_document_evidence_packets(
        [item],
        query="实施例 W1 是否改善了制动与滚阻平衡？",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "generation_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-026": {
                    "dynamic_performance": True,
                    "formulation_boundaries": True,
                },
            },
        },
        locale="zh",
    )[0]["evidence_text"]

    assert all(value in packet for value in ("W1", "大于80 phr", "88.1", "96.4", "107.7", "80 phr至150 phr")), packet
    assert "F1" not in packet


def test_multidocument_patent_role_defaults_to_w1_without_adjacent_f1() -> None:
    item = _item(
        "ev-patent-role-w1",
        "patent::Patent-026",
        (
            "实施例W1的 G* 为0.87 MPa，湿制动、干制动和滚动阻力指数均为100。\n"
            "实施例F1的湿制动为97.0、干制动为99.7、滚动阻力为107.9。\n"
            "权利要求包含80 phr至150 phr无机增强填料。"
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packet = build_document_evidence_packets(
        [item],
        query="请综合该专利分别提供了什么含氨基官能化证据？",
        diagnostics={
            "required_request_facets": ["mechanism"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
        },
        locale="zh",
    )[0]["evidence_text"]

    assert "W1" in packet and "0.87 MPa" in packet
    assert "F1" not in packet


def test_relevant_summary_role_reserves_late_w1_outcomes_over_f1_block() -> None:
    summary = "\n\n".join(
        [
            "# Patent route",
            "### 实施例W1",
            "实施例W1的 G* 为0.87 MPa。",
            "### 实施例F1",
            "实施例F1在轮胎测试中的湿制动为97.0、干制动为99.7、滚动阻力为107.9。",
            "## 量化结果",
            "实施例W1的湿制动为100、干制动为100。",
            "实施例W1的滚动阻力为100。",
        ]
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "请综合该专利分别提供了什么 evidence_roles 证据？",
        max_chars=800,
    )

    assert "实施例W1的湿制动为100" in excerpt
    assert "实施例W1的滚动阻力为100" in excerpt


def test_thesis_system_alias_rows_keep_both_vtph_temperatures() -> None:
    item = _item(
        "ev-thesis-real-aliases",
        "thesis::Thesis-038",
        (
            "TMPB 在接枝率3.8%时综合性能最佳。\n\n"
            "| tanδ (0°C) | V4 组 | 0.877 | V4 > V5 (0.850) |\n"
            "| tanδ (60°C) | V5 组 | 0.097 | V5 > V4 (0.079) |\n"
            "| 阿克隆磨耗体积 | F4 组 (VTFS3) | 0.431 cm3 | 对比 F0 下降47% |"
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="综合硅氧烷添加剂路线的机理与量化效果。",
        request_facets=("mechanism", "quantitative_effect", "evidence_roles"),
        max_units=10,
    )

    assert all(value in excerpt for value in ("3.8%", "0.877", "0.079", "0.431 cm3", "47%"))

    item.metadata["generation_evidence_text"] = excerpt
    packet = build_document_evidence_packets(
        [item],
        query="综合硅氧烷添加剂路线的机理与量化效果。",
        diagnostics={
            "required_request_facets": ["mechanism", "quantitative_effect"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
        },
        locale="zh",
    )[0]["evidence_text"]
    assert all(value in packet for value in ("0°C", "0.877", "60°C", "0.079"))


def test_patent_quantitative_packet_keeps_both_tan_delta_temperatures() -> None:
    item = _item(
        "ev-patent-quantitative-tan-pair",
        "patent::Patent-001",
        (
            "实施例1的0°C tanδ为0.417，对照为0.269。\n"
            "实施例1的60°C tanδ为0.069，对照为0.076。\n"
            "卤代硅烷封端后与3~10wt%纳米白炭黑反应。"
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packet = build_document_evidence_packets(
        [item],
        query="说明卤代硅烷端封路线的机理与量化效果。",
        diagnostics={
            "required_request_facets": ["mechanism", "quantitative_effect"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
        },
        locale="zh",
    )[0]["evidence_text"]

    assert all(value in packet for value in ("0°C", "0.417", "0.269", "60°C", "0.069", "0.076"))


def test_document_packet_keeps_both_requested_tan_delta_temperatures() -> None:
    item = _item(
        "ev-patent-tan-pair",
        "patent::Patent-001",
        (
            "Example 1 tan delta at 0 C is 0.417 versus 0.269 for control.\n"
            "Example 1 tan delta at 60 C is 0.069 versus 0.076 for control.\n"
            "Claim 1 limits end-capping to 65-75 C for 0.5-2 h and final reaction to 60-120 C for 0.5-6 h."
        ),
        source_type="patent",
        score=0.9,
    )
    item.metadata["generation_evidence_text"] = item.evidence_text

    packets = build_document_evidence_packets(
        [item],
        query="What process window is claimed and what are Example 1's dynamic results?",
        diagnostics={
            "required_request_facets": ["process_conditions", "dynamic_performance"],
            "generation_request_facets": ["process_conditions", "dynamic_performance"],
            "request_facets": ["process_conditions", "dynamic_performance"],
            "document_facet_coverage": {
                "patent::Patent-001": {
                    "process_conditions": True,
                    "dynamic_performance": True,
                }
            },
        },
        locale="en",
    )

    packet = packets[0]["evidence_text"]
    assert all(value in packet for value in ("0.417", "0.269", "0.069", "0.076", "65-75 C", "60-120 C"))


def test_generation_excerpt_keeps_explicit_no_ethanol_voc_advantage() -> None:
    item = _item(
        "ev-journal-voc",
        "journal::Journal-029",
        (
            "BEP does not release ethanol or other volatile by-products.\n"
            "BEP is a VOC-free replacement that complies with environmental regulations.\n"
            "BEP epoxy groups undergo ring opening with silica silanols."
        ),
        source_type="journal",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="What mechanism and dynamic advantages does the VOC-free BEP have over Si-69?",
        request_facets=("mechanism", "dynamic_performance", "benefits"),
        max_units=5,
    )

    assert "does not release ethanol" in excerpt


def test_relevant_summary_reserves_measured_result_for_each_named_thesis_system() -> None:
    summary = "\n\n".join(
        [
            "# Siloxane additives",
            "### SYS-01 TMPB",
            "Variables and controls: grafting rate 2.5%, 3.8%, 5.4%, 7.5%.",
            "TMPB2 at 3.8% gives the best overall performance.",
            "### SYS-02 VTPH",
            "VTPH1 gives tan delta 0.877 at 0 C and 0.079 at 60 C.",
            "### SYS-03 VTFS",
            "Variables and controls: grafting rates 28%, 44%, 85%.",
            "VTFS3 gives abrasion volume 0.431 cm3, 47% below control.",
            "Generic background. " * 80,
        ]
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Synthesize Thesis-038 mechanism, quantitative_effect, and evidence_roles.",
        max_chars=850,
    )

    assert all(value in excerpt for value in ("3.8%", "0.877", "0.079", "0.431 cm3", "47%"))


def test_relevant_summary_reserves_route_bound_siloxane_mechanism() -> None:
    summary = "\n\n".join(
        [
            "# Siloxane additives",
            "TMPB, VTPH and VTFS are methoxy-grafted siloxane additives that react with silica and improve its dispersion.",
            "### SYS-01 TMPB",
            "TMPB2 at 3.8% gives the best overall performance.",
            "### SYS-02 VTPH",
            "VTPH1 gives tan delta 0.877 at 0 C and 0.079 at 60 C.",
            "### SYS-03 VTFS",
            "VTFS3 gives abrasion volume 0.431 cm3, 47% below control.",
            "Generic quantitative mechanism background. " * 80,
        ]
    )

    excerpt = query_relevant_summary_excerpt(
        summary,
        "Synthesize Thesis-038 mechanism and quantitative_effect.",
        max_chars=700,
    )

    assert "TMPB, VTPH and VTFS" in excerpt
    assert "methoxy-grafted" in excerpt
    assert "react with silica" in excerpt


def test_generation_excerpt_keeps_route_bound_siloxane_mechanism() -> None:
    item = _item(
        "ev-thesis-route-mechanism",
        "thesis::Thesis-038",
        "\n".join(
            [
                "Siloxane groups generally react with silica silanols.",
                "TMPB, VTPH and VTFS are methoxy-grafted siloxane additives that react with silica and improve its dispersion.",
                "TMPB2 at 3.8% gives the best overall performance.",
                "VTPH1 gives tan delta 0.877 at 0 C and 0.079 at 60 C.",
                "VTFS3 gives abrasion volume 0.431 cm3, 47% below control.",
            ]
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize the Thesis-038 siloxane-additive mechanism and quantitative effects.",
        request_facets=("mechanism", "quantitative_effect"),
        max_units=5,
    )

    assert "TMPB, VTPH and VTFS" in excerpt
    assert "methoxy-grafted" in excerpt
    assert "react with silica" in excerpt


def test_generation_excerpt_binds_unheaded_thesis_metric_rows_to_named_systems() -> None:
    item = _item(
        "ev-thesis-unheaded-metrics",
        "thesis::Thesis-038",
        "\n".join(
            [
                "| Overall performance | TMPB2 at 3.8% | Best across physical and dynamic metrics |",
                "| tan delta | VTPH1 | 0.877 at 0 C and 0.079 at 60 C |",
                "| Abrasion volume | VTFS3 | 0.431 cm3, 47% below control |",
                "### SYS-03 VTFS",
                "Variables and controls: grafting rates 28%, 44%, 85%.",
            ]
        ),
        source_type="thesis",
        score=0.9,
    )

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize Thesis-038 mechanism, quantitative effects, and evidence roles.",
        request_facets=("mechanism", "quantitative_effect", "evidence_roles"),
        max_units=8,
    )

    assert all(value in excerpt for value in ("TMPB2", "3.8%", "VTPH1", "0.877", "0.079", "VTFS3", "0.431 cm3", "47%"))


def test_patent_gstar_temperature_is_not_mistaken_for_tan_delta_temperature() -> None:
    assert not _tan_temperature_matches(
        "Example W1 has G* at 60 C of 0.87 MPa and maximum tan delta at 23 C of 0.385.",
        "60",
    )
    assert _tan_temperature_matches("Example 1 tan delta at 60 C is 0.069.", "60")

    item = _item(
        "ev-patent-temperature-binding",
        "patent::Patent-026",
        (
            "Example W1 has G* at 60 C of 0.87 MPa and maximum tan delta at 23 C of 0.385.\n"
            "Example W1 has wet-braking, dry-braking, and rolling-resistance indices of 100.\n"
            "Comparative example C1 has G* at 60 C of 1.0 MPa and maximum tan delta at 23 C of 0.325."
        ),
        source_type="patent",
        score=0.9,
    )
    packet = build_document_evidence_packets(
        [item],
        query="Does Example W1 improve the braking and rolling-resistance balance?",
        diagnostics={
            "required_request_facets": ["dynamic_performance"],
            "generation_request_facets": ["dynamic_performance", "quantitative_effect"],
        },
        locale="en",
        max_units_per_document=3,
    )[0]["evidence_text"]

    assert "rolling-resistance indices of 100" in packet
    assert "Example W1 has G*" in packet


def test_patent_preparation_packet_prefers_reagent_route_with_three_examples() -> None:
    item = _item(
        "ev-patent-preparation-route",
        "patent::Patent-002",
        (
            "H2O2 and HCOOH generate peroxyformic acid in situ to epoxidize double bonds; "
            "Example 1 reached 32.68%, Example 2 reached 14.73%, and Example 3 reached 6.87%.\n"
            "The material can be used in a silica composite and tire tread.\n"
            "The process was performed at controlled temperature and time."
        ),
        source_type="patent",
        score=0.9,
    )
    packet = build_document_evidence_packets(
        [item],
        query="Synthesize Patent-002 preparation evidence and Thesis-035 application evidence.",
        diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["preparation", "application", "evidence_roles"],
            "generation_request_facets": ["preparation", "application", "evidence_roles"],
        },
        locale="en",
        max_units_per_document=2,
    )[0]["evidence_text"]

    assert all(value in packet for value in ("H2O2", "HCOOH", "32.68%", "14.73%", "6.87%"))
def test_generation_excerpt_keeps_complete_patent_process_window_fact_cluster() -> None:
    text = "\n".join(
        [
            "Claim 1 polymerizes styrene and butadiene at 50 C for 3 h.",
            "Claim 1 then end-caps with halosilane at 65-75 C for 0.5-2 h.",
            "Claim 1 uses 3-10 wt% nanosilica and refluxes at 70-100 C for 2-5 h.",
            "Claim 1 reacts after solvent removal at 60-120 C for 0.5-6 h.",
            "Example 1 gives tan delta 0.417 at 0 C and 0.069 at 60 C.",
            "Example 4 has a lower Payne effect.",
        ]
    )
    item = _item("ev-window-cluster", "patent::Patent-001", text, source_type="patent", score=0.9)

    excerpt = generation_evidence_excerpt(
        item,
        query=(
            "Which key process windows does Patent-001 claim, and what dynamic "
            "performance is reported for Example 1?"
        ),
        request_facets=("process_conditions", "dynamic_performance"),
        max_chars=1800,
        max_units=10,
    )

    for value in ("50 C for 3 h", "65-75 C", "0.5-2 h", "3-10 wt%", "70-100 C", "2-5 h", "60-120 C", "0.5-6 h", "0.417", "0.069"):
        assert value in excerpt
    assert "Example 4" not in excerpt


def test_generation_excerpt_keeps_claim_boundary_and_named_example_fact_clusters() -> None:
    text = "\n".join(
        [
            "Claim 1 requires greater than 80 phr in-chain amino-functional alkoxysilane-modified SBR.",
            "Claim 1 permits 0-20 phr additional highly unsaturated diene elastomer.",
            "Claim 1 requires 80-150 phr inorganic reinforcing filler.",
            "Claim 1 sets G* at 60 C to 0.7-1.1 MPa.",
            "W1 has G* at 60 C of 0.87 MPa.",
            "W1 has wet-braking and dry-braking indices of 100.",
            "W1 has a rolling-resistance index of 100.",
            "Comparative Example C1 has indices 88.1, 96.4, and 107.7.",
            "Example F1 has unrelated performance values.",
        ]
    )
    item = _item("ev-boundary-cluster", "patent::Patent-026", text, source_type="patent", score=0.9)

    excerpt = generation_evidence_excerpt(
        item,
        query=(
            "What are the formulation boundaries in Patent-026, and does Example W1 "
            "improve the braking/rolling-resistance balance?"
        ),
        request_facets=("formulation_boundaries", "dynamic_performance"),
        max_chars=1800,
        max_units=10,
    )

    for value in ("greater than 80 phr", "0-20 phr", "80-150 phr", "0.7-1.1 MPa", "0.87 MPa", "wet-braking", "rolling-resistance index of 100", "88.1", "107.7"):
        assert value in excerpt
    assert "Example F1" not in excerpt


def test_generation_excerpt_keeps_preparation_route_conditions_and_outcome_cluster() -> None:
    text = "\n".join(
        [
            "H2O2 and HCOOH generate performic acid in situ to epoxidize SSBR double bonds.",
            "Example 1 reacts at 50 C for 2 h and gives an epoxidation degree of 32.68%.",
            "Example 2 reacts at 40 C for 2 h and gives an epoxidation degree of 14.73%.",
            "Example 3 reacts at 40 C for 2 h and gives an epoxidation degree of 6.87%.",
            "Generic scope boundaries and limitations.",
        ]
    )
    item = _item("ev-preparation-cluster", "patent::Patent-002", text, source_type="patent", score=0.9)

    excerpt = generation_evidence_excerpt(
        item,
        query="How does the preparation evidence in Patent-002 complement application evidence?",
        request_facets=("mechanism", "process_conditions", "preparation", "quantitative_effect", "evidence_roles"),
        required_fields=("temperature", "time", "functionalization degree"),
        max_chars=1800,
        max_units=10,
    )

    for value in ("performic acid", "50 C for 2 h", "40 C for 2 h", "32.68%", "14.73%", "6.87%"):
        assert value in excerpt
    assert "Generic scope" not in excerpt


def test_generation_excerpt_keeps_essbr_benefit_and_limitation_fact_cluster() -> None:
    text = "\n".join(
        [
            "ESSBR epoxy groups react with silica silanols by ring opening without VOC emissions.",
            "ESSBR may replace TESPD as a macromolecular coupling agent.",
            "The silica composite reaches 22.8 MPa tensile strength and has good wet-skid and low-rolling-resistance behavior.",
            "Mooney viscosity rises from 54.2 to 61.1 as epoxy degree increases.",
            "High-epoxy ESSBR has poor processability and is suitable only as a coupling agent, not as matrix rubber.",
            "Unrelated graphene background.",
        ]
    )
    item = _item("ev-essbr-cluster", "thesis::Thesis-035", text, source_type="thesis", score=0.9)

    excerpt = generation_evidence_excerpt(
        item,
        query="Assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent.",
        request_facets=("mechanism", "benefits", "limitations"),
        max_chars=1800,
        max_units=10,
    )

    for value in ("ring opening", "without VOC", "replace TESPD", "22.8 MPa", "wet-skid", "low-rolling-resistance", "54.2", "61.1", "not as matrix rubber"):
        assert value in excerpt
    assert "graphene" not in excerpt


def test_generation_excerpt_preserves_matrix_boundary_when_sentence_is_split() -> None:
    text = "\n".join([
        "ESSBR epoxy groups react with silica silanols by ring opening without VOC emissions.",
        "ESSBR may replace TESPD as a macromolecular coupling agent.",
        "The silica composite reaches 22.8 MPa tensile strength and has good wet-skid and low-rolling-resistance behavior.",
        "Mooney viscosity rises from 54.2 to 61.1 as epoxy degree increases.",
        "High-epoxy ESSBR cannot be used as matrix rubber;",
        "it is only suitable as a coupling agent.",
    ])
    item = _item("ev-essbr-split-boundary", "thesis::Thesis-035", text, source_type="thesis", score=0.9)

    excerpt = generation_evidence_excerpt(
        item,
        query="Synthesize BEP and ESSBR as VOC-free silica interface routes.",
        request_facets=("mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles"),
        max_chars=1800,
        max_units=10,
    )

    assert all(value in excerpt for value in ("22.8 MPa", "54.2", "61.1", "cannot be used as matrix rubber"))

def test_near_duplicate_uses_safe_upper_bound_before_expensive_ratio(monkeypatch) -> None:
    from types import SimpleNamespace
    from rag_v2 import evidence_context as module

    class _Matcher:
        def __init__(self, *_args) -> None:
            pass

        def real_quick_ratio(self) -> float:
            return 1.0

        def quick_ratio(self) -> float:
            return 0.2

        def ratio(self) -> float:
            raise AssertionError("exact ratio must not run below its quick upper bound")

    monkeypatch.setattr(module, "SequenceMatcher", _Matcher)
    left = SimpleNamespace(evidence_text="alpha mechanism evidence with silica and amino groups")
    right = SimpleNamespace(evidence_text="unrelated patent formulation boundaries and process window")

    assert module._near_duplicate(left, right) is False
