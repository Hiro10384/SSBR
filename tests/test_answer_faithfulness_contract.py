from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.claim_grounding import validate_claim_grounding
from utils.evidence_packer import validate_answer_against_packets
from utils.prompt_templates import build_synthesis_prompt, get_synthesis_system_prompt
from answer_generator import AnswerGenerator
from models import AnswerType
from rag_v2.models import EvidenceItem
from rag_v2.answer_contract import (
    _common_ground_line,
    _natural_evidence_statement,
    build_document_evidence_packets,
    derive_answer_obligations,
    ensure_answer_obligation_coverage,
    render_minimal_sufficient_answer,
    validate_numeric_conclusion_consistency,
)


PACKETS = [
    {
        "evidence_id": "ev-journal",
        "qualified_id": "journal::Journal-029",
        "evidence_text": "BEP gives tan delta at 60 C of 0.08 and emits no ethanol.",
    },
    {
        "evidence_id": "ev-thesis",
        "qualified_id": "thesis::Thesis-035",
        "evidence_text": "ESSBR composite tensile strength reaches 22.8 MPa; high epoxy degree raises Mooney viscosity.",
    },
]


class _FailingLLMClient:
    fallback_used = False
    fallback_reason = None

    def chat(self, **_kwargs):
        raise RuntimeError("OpenAI returned an empty response")

    def get_model_name(self) -> str:
        return "deepseek-v4-flash-0731"


class _RepairFailingLLMClient:
    fallback_used = False
    fallback_reason = None

    def __init__(self) -> None:
        self.calls = 0

    def chat(self, **_kwargs):
        self.calls += 1
        if self.calls == 1:
            return "该路线能够改善动态性能。", None
        raise RuntimeError("repair returned an empty response")

    def get_model_name(self) -> str:
        return "deepseek-v4-flash-0731"


class _IncompleteRepairLLMClient:
    fallback_used = False
    fallback_reason = None

    def __init__(self) -> None:
        self.calls = 0

    def chat(self, **_kwargs):
        self.calls += 1
        if self.calls == 1:
            return "### 收益\n- 该材料具有全面优势。", None
        return (
            "### 收益\n-\n\n"
            "### 局限\n- 高环氧度 ESSBR 只适合作为偶联剂，不能作为基体胶。[ev-thesis]",
            None,
        )

    def get_model_name(self) -> str:
        return "deepseek-v4-flash-0731"


def test_model_empty_response_uses_complete_multidocument_fallback() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    generator._llm_client = _FailingLLMClient()
    items = [
        EvidenceItem(
            evidence_id="ev-patent",
            chunk_id="chunk-p",
            qualified_id="patent::Patent-002",
            source_type="patent",
            claim_type="preparation",
            metric_name=None,
            value=None,
            unit=None,
            condition=None,
            page=None,
            citation_key="patent::Patent-002",
            evidence_text="H2O2 与甲酸原位生成过氧甲酸，对 SSBR 进行环氧化。",
            numeric_evidence_eligible=False,
            score_breakdown={"final_score": 0.9},
            metadata={"generation_evidence_text": "H2O2 与甲酸原位生成过氧甲酸，对 SSBR 进行环氧化。"},
        ),
        EvidenceItem(
            evidence_id="ev-thesis",
            chunk_id="chunk-t",
            qualified_id="thesis::Thesis-035",
            source_type="thesis",
            claim_type="application",
            metric_name=None,
            value=None,
            unit=None,
            condition=None,
            page=None,
            citation_key="thesis::Thesis-035",
            evidence_text="ESSBR 用于白炭黑复合材料；高环氧度使门尼黏度升高，只适合作为偶联剂。",
            numeric_evidence_eligible=False,
            score_breakdown={"final_score": 0.8},
            metadata={"generation_evidence_text": "ESSBR 用于白炭黑复合材料；高环氧度使门尼黏度升高，只适合作为偶联剂。"},
        ),
    ]
    diagnostics = {
        "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
        "selected_evidence_ids": ["ev-patent", "ev-thesis"],
        "required_request_facets": ["preparation", "application", "limitations", "evidence_roles"],
        "required_fields": [],
        "document_facet_coverage": {
            "patent::Patent-002": {"preparation": True, "application": False, "limitations": False, "evidence_roles": True},
            "thesis::Thesis-035": {"preparation": False, "application": True, "limitations": True, "evidence_roles": True},
        },
    }
    context = SimpleNamespace(
        query="Patent-002 的制备证据与 Thesis-035 的应用证据如何互补？",
        query_plan=SimpleNamespace(
            task_type="synthesize",
            question_type="cross_kb_synthesis",
            request_facets=["preparation", "application", "limitations", "evidence_roles"],
            required_fields=[],
        ),
        sufficiency=SimpleNamespace(
            status="sufficient",
            to_dict=lambda: {"status": "sufficient"},
        ),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary="",
        generation_evidence_ids=["ev-patent", "ev-thesis"],
        evidence_pool=SimpleNamespace(items=items),
        context_selection_diagnostics=diagnostics,
    )

    result = generator.generate_from_context(context)

    assert "Patent-002" in result.answer_text and "Thesis-035" in result.answer_text
    assert "跨文献" in result.answer_text or "证据关系" in result.answer_text
    assert result.post_generation_validation["generation_error"] == "RuntimeError"
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is True


def test_repair_empty_response_uses_packet_fallback_instead_of_failing_case() -> None:
    item = EvidenceItem(
        evidence_id="ev-journal",
        chunk_id="chunk-journal",
        qualified_id="journal::Journal-071",
        source_type="journal",
        claim_type="dynamic_performance",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="journal::Journal-071",
        evidence_text="0°C tanδ提高且60°C tanδ降低，分别改善湿抓与滚阻。",
        numeric_evidence_eligible=False,
        score_breakdown={"final_score": 0.9},
        metadata={"generation_evidence_text": "0°C tanδ提高且60°C tanδ降低，分别改善湿抓与滚阻。"},
    )
    context = SimpleNamespace(
        query="Journal-071 的动态性能如何？",
        query_plan=SimpleNamespace(
            task_type="answer",
            question_type="property_targeting",
            request_facets=["dynamic_performance"],
            required_fields=["tanδ@0℃", "tanδ@60℃"],
        ),
        sufficiency=SimpleNamespace(status="sufficient", to_dict=lambda: {"status": "sufficient"}),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary="0°C tanδ提高且60°C tanδ降低。[ev-journal]",
        generation_evidence_ids=["ev-journal"],
        evidence_pool=SimpleNamespace(items=[item]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071"],
            "required_request_facets": ["dynamic_performance"],
            "required_fields": ["tanδ@0℃", "tanδ@60℃"],
            "document_facet_coverage": {
                "journal::Journal-071": {"dynamic_performance": True}
            },
        },
    )
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    generator._llm_client = _RepairFailingLLMClient()

    result = generator.generate_from_context(context)

    assert "0°C" in result.answer_text and "60°C" in result.answer_text
    assert generator._llm_client.calls == 1
    assert result.post_generation_validation["generation_error"] is None
    assert result.post_generation_validation["grounding_repair_strategy"] == "deterministic_evidence_projection"
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is False


def test_repair_with_missing_required_facet_uses_complete_packet_fallback() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    generator._llm_client = _IncompleteRepairLLMClient()
    item = EvidenceItem(
        evidence_id="ev-thesis",
        chunk_id="chunk-thesis",
        qualified_id="thesis::Thesis-035",
        source_type="thesis",
        claim_type="application",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="thesis::Thesis-035",
        evidence_text=(
            "ESSBR 环氧基与白炭黑硅羟基发生开环反应且无 VOC 排放，可替代 TESPD。\n"
            "复合材料拉伸强度最高达到 22.8 MPa，并兼具良好抗湿滑和低滚阻。\n"
            "高环氧度 ESSBR 的门尼黏度由 54.2 升至 61.1，只适合作为偶联剂，不能作为基体胶。"
        ),
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={
            "generation_evidence_text": (
                "ESSBR 环氧基与白炭黑硅羟基发生开环反应且无 VOC 排放，可替代 TESPD。\n"
                "复合材料拉伸强度最高达到 22.8 MPa，并兼具良好抗湿滑和低滚阻。\n"
                "高环氧度 ESSBR 的门尼黏度由 54.2 升至 61.1，只适合作为偶联剂，不能作为基体胶。"
            )
        },
    )
    context = SimpleNamespace(
        query="Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
        query_plan=SimpleNamespace(
            task_type="answer",
            question_type="property_targeting",
            request_facets=["benefits", "limitations"],
            required_fields=["tensile strength", "Mooney viscosity"],
        ),
        sufficiency=SimpleNamespace(status="sufficient", to_dict=lambda: {"status": "sufficient"}),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary="",
        generation_evidence_ids=["ev-thesis"],
        evidence_pool=SimpleNamespace(items=[item]),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["benefits", "limitations"],
            "required_fields": ["tensile strength", "Mooney viscosity"],
            "document_facet_coverage": {
                "thesis::Thesis-035": {"benefits": True, "limitations": True}
            },
        },
    )

    result = generator.generate_from_context(context)

    assert "无 VOC" in result.answer_text and "22.8 MPa" in result.answer_text
    assert "54.2" in result.answer_text and "61.1" in result.answer_text
    coverage = result.post_generation_validation["answer_obligation_coverage"]
    assert coverage["missing_after"] == []
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is False
    assert result.post_generation_validation["grounding_repair_strategy"] == "deterministic_evidence_projection"


def test_local_completeness_projection_is_not_reported_as_model_fallback() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    generator._llm_client = _IncompleteRepairLLMClient()
    text = (
        "封端前加入 DPE（DPE/Li = 1.2）时封端效率为 75.3%。\n"
        "推荐 THF/Li > 5、POSS/Li = 1.1、60°C 反应 50 min，"
        "并将未稀释 POSS 粉末直接加入聚合液。"
    )
    item = EvidenceItem(
        evidence_id="ev-thesis-014", chunk_id="chunk-thesis-014",
        qualified_id="thesis::Thesis-014", source_type="thesis",
        claim_type="process_conditions", metric_name=None, value=None, unit=None,
        condition=None, page=None, citation_key="thesis::Thesis-014",
        evidence_text=text, numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={"generation_evidence_text": text},
    )
    context = SimpleNamespace(
        query="Thesis-014 推荐的 POSS 封端条件和封端效率是多少？",
        query_plan=SimpleNamespace(
            task_type="answer", question_type="condition_extraction",
            request_facets=["process_conditions", "efficiency", "recommendation"],
            required_fields=["temperature", "time", "mixing/cure condition", "end-capping efficiency"],
        ),
        sufficiency=SimpleNamespace(status="sufficient", to_dict=lambda: {"status": "sufficient"}),
        citation_requirements={"require_evidence_id": True},
        structured_evidence_summary=text,
        generation_evidence_ids=["ev-thesis-014"],
        evidence_pool=SimpleNamespace(items=[item]),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-014"],
            "required_request_facets": ["process_conditions", "efficiency", "recommendation"],
            "required_fields": ["temperature", "time", "mixing/cure condition", "end-capping efficiency"],
            "document_facet_coverage": {
                "thesis::Thesis-014": {
                    "process_conditions": True, "efficiency": True, "recommendation": True,
                }
            },
        },
    )

    result = generator.generate_from_context(context)

    assert generator._llm_client.calls == 1
    assert result.post_generation_validation["generation_error"] is None
    assert result.post_generation_validation["used_evidence_bounded_fallback"] is False


def test_minimal_sufficient_answer_removes_internal_table_noise_and_optional_facts() -> None:
    item = EvidenceItem(
        evidence_id="ev-thesis",
        chunk_id="chunk-thesis",
        qualified_id="thesis::Thesis-035",
        source_type="thesis",
        claim_type="application",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page="PDF p.70",
        citation_key="thesis::Thesis-035",
        evidence_text=(
            "SYS-01:ESSBR preparation | 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 | "
            "拉伸强度 | 样品 g | 最高达到 22.8 MPa | 高于 TESPD 对照 | PDF p.98,L1,reported | | "
            "性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 | 门尼黏度 | "
            "ESSBR 1%-7% | 从 54.2 升至 61.1 | 环氧度升高使加工性变差，只宜作偶联剂 | PDF p.70,L1,reported\n"
            "[SYS-02] 表征方法：FTIR、NMR、DMA。"
        ),
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    context = SimpleNamespace(
        query="Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
        query_plan=SimpleNamespace(
            task_type="answer",
            request_facets=["benefits", "limitations"],
            required_fields=["tensile strength", "Mooney viscosity"],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["benefits", "limitations"],
            "generation_request_facets": ["benefits", "limitations", "characterization"],
            "required_fields": ["tensile strength", "Mooney viscosity"],
            "document_facet_coverage": {
                "thesis::Thesis-035": {"benefits": True, "limitations": True}
            },
        },
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context,
        evidence_items=[item],
        locale="zh",
    )

    assert "22.8 MPa" in answer
    assert "54.2" in answer and "61.1" in answer
    assert "FTIR" not in answer and "NMR" not in answer
    assert "SYS-" not in answer and "reported" not in answer and "|" not in answer
    assert (
        diagnostics["optional_suppressed_count"]
        + diagnostics.get("suppressed_internal_evidence_count", 0)
    ) >= 1
    assert diagnostics["numeric_consistency"]["valid"] is True


def test_multidocument_minimal_answer_states_roles_and_fixes_numeric_direction() -> None:
    journal = EvidenceItem(
        evidence_id="ev-journal",
        chunk_id="chunk-j",
        qualified_id="journal::Journal-071",
        source_type="journal",
        claim_type="mechanism",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="journal::Journal-071",
        evidence_text=(
            "氨基与白炭黑硅羟基形成氢键，使聚集体由约 200 nm 降至 90-125 nm。"
        ),
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    patent = EvidenceItem(
        evidence_id="ev-patent",
        chunk_id="chunk-p",
        qualified_id="patent::Patent-026",
        source_type="patent",
        claim_type="formulation_boundaries",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="patent::Patent-026",
        evidence_text=(
            "胎面含 80-150 phr 无机填料；W1 的 G*@60°C 为 0.87 MPa，"
            "滚动阻力指数为 100，低于对照 C1 的 107.7。"
        ),
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    context = SimpleNamespace(
        query="Journal-071 与 Patent-026 的证据如何互补？",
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
        evidence_items=[journal, patent],
        locale="zh",
    )

    assert "共同点" in answer
    assert "证据角色" in answer or "证据关系" in answer
    assert "Journal-071" in answer and "Patent-026" in answer
    assert "100" in answer and "107.7" in answer
    assert "100，高于" not in answer and "100 higher" not in answer.casefold()
    assert diagnostics["structure_used"] == "multi_document"
    assert diagnostics["numeric_consistency"]["valid"] is True


def test_numeric_conclusion_validator_detects_and_repairs_reversed_comparison() -> None:
    text = "W1 的滚动阻力指数为 100，高于对照 C1 的 107.7，因此滚阻更低。[ev-patent]"

    repaired, diagnostics = validate_numeric_conclusion_consistency(text, locale="zh")

    assert "100，低于对照 C1 的 107.7" in repaired
    assert diagnostics["valid"] is True
    assert diagnostics["repair_count"] == 1


def test_minimal_answer_keeps_voc_benefit_and_signed_bep_table_changes() -> None:
    item = EvidenceItem(
        evidence_id="ev-bep",
        chunk_id="chunk-bep",
        qualified_id="journal::Journal-029",
        source_type="journal",
        claim_type="mechanism",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="journal::Journal-029",
        evidence_text=(
            "[2.] 环氧基开环与 SiO2 硅羟基反应，多硫键参与硫化交联。\n"
            "3. | 指标 | Si-69 | BEP | 改善幅度 | tan δ @ 0°C | 0.35 | 0.40 | +14% | | "
            "指标 | Si-69 | BEP | 改善幅度 | tan δ @ 60°C | 0.12 | 0.08 | -33%\n"
            "[1.] VOC-Free 技术优势：BEP 不释放乙醇等挥发性副产物。"
        ),
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    context = SimpleNamespace(
        query="Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？",
        query_plan=SimpleNamespace(
            task_type="answer",
            request_facets=["mechanism", "dynamic_performance", "benefits"],
            required_fields=["tanδ@0℃", "tanδ@60℃"],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "dynamic_performance", "benefits"],
            "required_fields": ["tanδ@0℃", "tanδ@60℃"],
            "document_facet_coverage": {
                "journal::Journal-029": {
                    "mechanism": True, "dynamic_performance": True, "benefits": True,
                }
            },
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context,
        evidence_items=[item],
        locale="zh",
    )

    assert "不释放乙醇" in answer
    assert "Si-69 0.35" in answer and "BEP 0.40" in answer and "+14%" in answer
    assert "Si-69 0.12" in answer and "BEP 0.08" in answer and "-33%" in answer


def test_multidocument_projection_omits_generic_meta_claims() -> None:
    journal = EvidenceItem(
        evidence_id="ev-j",
        chunk_id="j",
        qualified_id="journal::Journal-071",
        source_type="journal",
        claim_type="mechanism",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="journal::Journal-071",
        evidence_text="氨基与硅羟基形成氢键，使聚集体由 200 nm 降至 90-125 nm。",
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    patent = EvidenceItem(
        evidence_id="ev-p",
        chunk_id="p",
        qualified_id="patent::Patent-026",
        source_type="patent",
        claim_type="formulation_boundaries",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page=None,
        citation_key="patent::Patent-026",
        evidence_text="权利要求限定 80-150 phr 填料；W1 的 G* 为 0.87 MPa，滚阻指数为 100。",
        numeric_evidence_eligible=True,
        score_breakdown={"final_score": 0.9},
        metadata={},
    )
    context = SimpleNamespace(
        query="请综合 Journal-071 与 Patent-026 的互补证据。",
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

    answer, _ = render_minimal_sufficient_answer(
        context=context,
        evidence_items=[journal, patent],
        locale="zh",
    )

    assert "这些文献针对问题中的" not in answer
    assert "各文献均为问题所要求" not in answer
    assert "Journal-071提供机理与微观分散证据" in answer
    assert "Patent-026提供权利要求边界与实施例性能证据" in answer


def test_cross_library_prompt_is_evidence_synthesis_not_forced_recommendation() -> None:
    prompt = build_synthesis_prompt(
        query="How do the BEP and ESSBR evidence routes complement each other?",
        samples=[],
        data_ranges=None,
        question_type="cross_kb_synthesis",
        request_facets=("evidence_roles", "benefits", "limitations"),
        selected_evidence_ids=("ev-journal", "ev-thesis"),
        locale="en",
    )
    system = get_synthesis_system_prompt(
        locale="en",
        question_type="cross_kb_synthesis",
    )

    assert "Common ground" in prompt
    assert "Differences and evidence roles" in prompt
    assert "Key evidence by document" in prompt
    assert "[ev-journal]" in prompt and "[ev-thesis]" in prompt
    assert "Every factual" in system
    assert "Recommended functional group" not in prompt
    assert "recommendation table" not in prompt.lower()


def test_claim_grounding_requires_valid_citations_for_factual_claims() -> None:
    valid = validate_claim_grounding(
        "- BEP emits no ethanol [ev-journal].\n- ESSBR reaches 22.8 MPa [ev-thesis].",
        PACKETS,
    )
    uncited = validate_claim_grounding(
        "- BEP emits no ethanol.\n- ESSBR reaches 22.8 MPa [ev-thesis].",
        PACKETS,
    )
    invalid = validate_claim_grounding(
        "- BEP emits no ethanol [ev-missing].",
        PACKETS,
    )

    assert valid["valid"] is True
    assert valid["citation_coverage"] == 1.0
    assert uncited["valid"] is False
    assert uncited["citation_coverage"] < 1.0
    assert invalid["valid"] is False
    assert invalid["invalid_citations"] == ["ev-missing"]


def test_claim_grounding_ignores_markdown_table_header_but_not_data_rows() -> None:
    valid = validate_claim_grounding(
        "| 指标 | 结果 |\n|---|---|\n| tan δ | 0.08 [ev-journal] |",
        PACKETS,
    )
    invalid = validate_claim_grounding(
        "| 指标 | 结果 |\n|---|---|\n| tan δ | 0.08 |",
        PACKETS,
    )

    assert valid["valid"] is True
    assert invalid["valid"] is False


def test_claim_grounding_ignores_question_scope_anchor_but_not_following_facts() -> None:
    grounded = validate_claim_grounding(
        "针对\u201cBEP 如何改善动态性能？\u201d，基于证据的结论如下：\n"
        "- BEP emits no ethanol [ev-journal].",
        PACKETS,
    )

    assert grounded["valid"] is True
    assert grounded["claim_count"] == 1
    assert grounded["cited_claim_count"] == 1


def test_qa_engine_passes_chinese_locale_to_answer_generator(monkeypatch) -> None:
    import qa_engine as qa_engine_module

    captured = {}
    sentinel = object()
    monkeypatch.setattr(
        qa_engine_module,
        "get_answer_generator",
        lambda **kwargs: captured.update(kwargs) or sentinel,
    )
    engine = object.__new__(qa_engine_module.QAEngine)
    engine.config = SimpleNamespace(generation_timeout=30, locale="zh")
    engine._answer_generator = None

    assert engine.answer_generator is sentinel
    assert captured == {"timeout": 30, "locale": "zh"}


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


def test_numeric_validation_normalizes_fullwidth_thesis_ocr() -> None:
    result = validate_answer_against_packets(
        "封端效率分别为 75.3% 和 63.8%，DPE/Li=1.2，封端温度为 60°C。",
        [
            {
                "evidence_text": (
                    "经计算封端效率为 ７５ ．３％；另一条件为 ６３ ．８％；"
                    "ＤＰＥ／Ｌｉ＝１ ．２；６０ ’Ｃ封端。"
                )
            }
        ],
    )

    assert result["valid"] is True, result
    assert result["unsupported_numbers"] == []


def test_numeric_validation_accepts_unsigned_magnitude_of_signed_source_change() -> None:
    supported = validate_answer_against_packets(
        "60°C tan δ 降低 33%，0°C tan δ 提高 14%。",
        [{"evidence_text": "60°C tan δ: -33%; 0°C tan δ: +14%."}],
    )
    opposite = validate_answer_against_packets(
        "60°C tan δ 变化 +33%。",
        [{"evidence_text": "60°C tan δ: -33%."}],
    )

    assert supported["valid"] is True
    assert opposite["valid"] is False


def test_grounding_fallback_extracts_query_relevant_evidence_not_raw_ocr_dump() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？",
        query_plan=SimpleNamespace(
            request_facets=["process_conditions", "efficiency", "recommendation"],
            required_fields=["temperature", "end-capping efficiency"],
        ),
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-background",
            evidence_text=(
                "[不可识别符号，见原 PDF 第 24 页页图] 本章回顾轮胎行业发展历史，"
                "并介绍多种改性材料的研究背景。"
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-condition",
            evidence_text=(
                "[不可识别符号，见原 PDF 第 63 页页图] 基本条件为：５０ ℃ 聚合、"
                "６０ ℃ 封端、POSS/Li=１．１、THF/Li=２０。"
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-efficiency",
            evidence_text=(
                "[不可识别符号，见原 PDF 第 66 页页图] 封端前加入 DPE（DPE/Li=１．２）"
                "可避免副反应，封端效率为７５．３％。"
            ),
        ),
    ]

    answer = generator._build_grounding_fallback(context, items)

    assert "50 ℃" in answer and "60 ℃" in answer
    assert "75.3%" in answer and "DPE/Li=1.2" in answer
    assert "轮胎行业发展历史" not in answer
    assert "不可识别符号" not in answer
    assert len(answer) < 800
    grounding = validate_claim_grounding(
        answer,
        [
            {"evidence_id": item.evidence_id, "evidence_text": item.evidence_text}
            for item in items
        ],
    )
    assert grounding["valid"] is True, grounding


def test_grounding_fallback_round_robins_documents_and_facets() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="Patent-002 的 ESSBR 制备证据与 Thesis-035 的应用证据如何互补？",
        query_plan=SimpleNamespace(request_facets=["evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "request_facets": ["preparation", "application", "quantitative_effect", "limitations", "evidence_roles"]
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-patent",
            source_type="patent",
            qualified_id="patent::Patent-002",
            metadata={},
            evidence_text=(
                "H2O2 与甲酸原位生成过氧甲酸，对 SSBR 进行环氧化。"
                "在 40–50°C 反应 2 h，环氧度为 6.87%、14.73% 和 32.68%。"
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-thesis",
            source_type="thesis",
            qualified_id="thesis::Thesis-035",
            metadata={},
            evidence_text=(
                "ESSBR 用作无 VOC 大分子偶联剂，复合材料拉伸强度达到 22.8 MPa。"
                "高环氧度使门尼黏度升高，只适合作为偶联剂。"
            ),
        ),
    ]

    answer = generator._build_grounding_fallback(context, items)

    assert "H2O2" in answer and "32.68%" in answer
    assert "22.8 MPa" in answer and "门尼黏度" in answer
    assert "[ev-patent]" in answer and "[ev-thesis]" in answer
    assert "Patent-002" in answer and "Thesis-035" in answer
    assert "跨文献" in answer or "证据关系" in answer


def test_packet_fallback_does_not_treat_comprehensive_performance_as_a_relation() -> None:
    from rag_v2.answer_contract import _relation_requested

    assert _relation_requested("综合性能更优") is False
    assert _relation_requested("请综合 Journal-029 与 Thesis-035 的两种无 VOC 路线。") is True
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="请综合 Journal-029 与 Thesis-035 的两种无 VOC 路线。",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "evidence_roles", "quantitative_effect"],
            "required_fields": [],
            "required_slots": [
                {"type": "document_facet", "entity": "journal::Journal-029", "dimension": "mechanism"},
                {"type": "document_facet", "entity": "thesis::Thesis-035", "dimension": "mechanism"},
            ],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True},
                "thesis::Thesis-035": {"mechanism": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-journal",
            source_type="journal",
            qualified_id="journal::Journal-029",
            metadata={"generation_evidence_text": "BEP 与白炭黑表面硅羟基发生反应，形成填料-偶联剂-橡胶网络，综合性能更优。"},
            evidence_text="BEP 与白炭黑表面硅羟基发生反应，形成填料-偶联剂-橡胶网络，综合性能更优。",
        ),
        SimpleNamespace(
            evidence_id="ev-thesis",
            source_type="thesis",
            qualified_id="thesis::Thesis-035",
            metadata={"generation_evidence_text": "ESSBR 的环氧基与硅羟基反应，拉伸强度达到 22.8 MPa。"},
            evidence_text="ESSBR 的环氧基与硅羟基反应，拉伸强度达到 22.8 MPa。",
        ),
    ]

    answer = generator._build_grounding_fallback(context, items)

    assert "跨文献证据关系" in answer
    assert "Journal-029" in answer and "Thesis-035" in answer
    assert "机理:" in answer


def test_answer_completeness_appends_only_missing_cited_obligations() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="Patent-002 的 ESSBR 制备证据与 Thesis-035 的应用证据如何互补？",
        query_plan=SimpleNamespace(
            request_facets=["preparation", "application", "limitations", "evidence_roles"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["preparation", "application", "limitations", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-002": {
                    "preparation": True,
                    "application": False,
                    "limitations": False,
                    "evidence_roles": True,
                },
                "thesis::Thesis-035": {
                    "preparation": False,
                    "application": True,
                    "limitations": True,
                    "evidence_roles": True,
                },
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-patent",
            source_type="patent",
            qualified_id="patent::Patent-002",
            metadata={"generation_evidence_text": "H2O2 与甲酸原位生成过氧甲酸，对 SSBR 双键进行环氧化。"},
            evidence_text="H2O2 与甲酸原位生成过氧甲酸，对 SSBR 双键进行环氧化。",
        ),
        SimpleNamespace(
            evidence_id="ev-thesis",
            source_type="thesis",
            qualified_id="thesis::Thesis-035",
            metadata={"generation_evidence_text": "ESSBR 用于白炭黑复合材料；高环氧度使门尼黏度升高，只适合作为偶联剂。"},
            evidence_text="ESSBR 用于白炭黑复合材料；高环氧度使门尼黏度升高，只适合作为偶联剂。",
        ),
    ]
    draft = "Patent-002 使用 H2O2 与甲酸原位生成过氧甲酸。[ev-patent]"

    answer, diagnostics = ensure_answer_obligation_coverage(
        draft,
        context=context,
        evidence_items=items,
        locale="zh",
    )

    assert "[ev-thesis]" in answer
    assert "只适合作为偶联剂" in answer
    assert "跨文献" in answer or "证据关系" in answer
    assert diagnostics["missing_after"] == []
    grounded = validate_claim_grounding(
        answer,
        [
            {"evidence_id": item.evidence_id, "evidence_text": item.evidence_text}
            for item in items
        ],
    )
    assert grounded["valid"] is True, grounded


def test_document_facet_coverage_is_not_borrowed_from_another_document() -> None:
    context = SimpleNamespace(
        query="综合 Patent-002 与 Thesis-035 的界面机理。",
        query_plan=SimpleNamespace(request_facets=["mechanism"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-002": {"mechanism": True},
                "thesis::Thesis-035": {"mechanism": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-patent",
            qualified_id="patent::Patent-002",
            source_type="patent",
            metadata={"generation_evidence_text": "过氧甲酸与 SSBR 双键反应完成环氧化。"},
            evidence_text="过氧甲酸与 SSBR 双键反应完成环氧化。",
        ),
        SimpleNamespace(
            evidence_id="ev-thesis",
            qualified_id="thesis::Thesis-035",
            source_type="thesis",
            metadata={"generation_evidence_text": "ESSBR 环氧基与白炭黑硅羟基开环反应。"},
            evidence_text="ESSBR 环氧基与白炭黑硅羟基开环反应。",
        ),
    ]
    draft = (
        "Patent-002 通过过氧甲酸与 SSBR 双键反应完成环氧化。[ev-patent]\n"
        "Thesis-035 提供应用证据。[ev-thesis]"
    )

    answer, diagnostics = ensure_answer_obligation_coverage(
        draft,
        context=context,
        evidence_items=items,
        locale="zh",
    )

    assert "document_facet:thesis::Thesis-035:mechanism" in diagnostics["missing_before"]
    assert "ESSBR 环氧基与白炭黑硅羟基开环反应" in answer
    assert diagnostics["missing_after"] == []


def test_packet_fields_do_not_crowd_out_exact_dynamic_and_boundary_evidence() -> None:
    text = "\n".join(
        [
            "实施例1在50°C聚合3小时，65°C封端1小时，加入5 wt%白炭黑。",
            "实施例2在50°C聚合3小时，68°C封端1.5小时，加入10 wt%白炭黑。",
            "实施例3在50°C聚合3小时，70°C封端1小时，加入7.5 wt%白炭黑。",
            "权利要求限定65–75°C封端0.5–2小时，白炭黑为3–10 wt%，70–100°C回流2–5小时。",
            "实施例1的0°C tanδ为0.417，对照为0.269，抗湿滑提高。",
            "实施例1的60°C tanδ为0.069，对照为0.076，滚动阻力降低。",
            "Payne效应低于非官能化对照，表明填料分散改善。",
        ]
    )
    item = SimpleNamespace(
        evidence_id="ev-patent",
        chunk_id="chunk-patent",
        qualified_id="patent::Patent-001",
        source_type="patent",
        page="PDF p.8",
        metadata={"generation_evidence_text": text},
        evidence_text=text,
    )
    diagnostics = {
        "explicit_entities": ["patent::Patent-001"],
        "required_request_facets": ["process_conditions", "dynamic_performance"],
        "required_fields": [
            "temperature", "time", "solvent", "initiator", "mixing/cure condition",
            "tanδ@0℃", "tanδ@60℃", "Payne effect", "filler",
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
        query="Patent-001 的工艺边界与动态性能如何？",
        diagnostics=diagnostics,
        locale="zh",
        max_units_per_document=5,
    )[0]["evidence_text"]

    assert "3–10 wt%" in packet
    assert "0.417" in packet and "0.269" in packet
    assert "0.069" in packet and "0.076" in packet
    assert "Payne效应" in packet
    assert packet.count("实施例2") + packet.count("实施例3") <= 1


def test_answer_obligations_do_not_force_unasked_standard_dynamic_fields() -> None:
    diagnostics = {
        "explicit_entities": ["journal::Journal-071"],
        "required_request_facets": ["mechanism", "dispersion", "dynamic_performance"],
        "required_fields": ["tanδ@0℃", "tanδ@60℃", "Payne effect", "modulus"],
        "document_facet_coverage": {
            "journal::Journal-071": {
                "mechanism": True,
                "dispersion": True,
                "dynamic_performance": True,
            }
        },
    }

    obligations = derive_answer_obligations(
        "Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？",
        diagnostics,
    )
    ids = {row["obligation_id"] for row in obligations}

    assert "field:tanδ@0℃" in ids and "field:tanδ@60℃" in ids
    assert "field:Payne effect" not in ids
    assert "field:modulus" not in ids


def test_grounding_fallback_prefers_accepted_summary_over_noisy_page_fragment() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="How does Patent-002 preparation complement Thesis-035 application evidence?",
        query_plan=SimpleNamespace(
            request_facets=["preparation", "application"],
            required_fields=["functionalization degree", "tensile strength", "Mooney viscosity"],
        ),
        context_selection_diagnostics={"request_facets": ["preparation", "application"]},
    )
    summary_metadata = {"generation_context": "accepted_localized_canonical_summary"}
    items = [
        SimpleNamespace(
            evidence_id="ev-summary-patent", source_type="patent",
            qualified_id="patent::Patent-002", metadata=summary_metadata,
            evidence_text=(
                "Hydrogen peroxide and formic acid generate performic acid. "
                "At 50 C for 2 h the epoxy degree is 32.68%. "
                "At 40 C for 2 h the epoxy degrees are 14.73% and 6.87%."
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-summary-thesis", source_type="thesis",
            qualified_id="thesis::Thesis-035", metadata=summary_metadata,
            evidence_text=(
                "The silica composite reaches 22.8 MPa tensile strength. "
                "Higher epoxy degree raises Mooney viscosity."
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-raw-noise", source_type="patent",
            qualified_id="patent::Patent-002", metadata={},
            evidence_text="Unrelated waterproof test: 0.1-0.2 MPa and viscosity 175 Pa s.",
        ),
    ]

    answer = generator._build_grounding_fallback(context, items)

    assert all(value in answer for value in ("6.87%", "14.73%", "32.68%", "22.8 MPa", "Mooney"))
    assert "0.1-0.2 MPa" not in answer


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
    item = SimpleNamespace(
        evidence_id="ev-p026", chunk_id="chunk-p026",
        qualified_id="patent::Patent-026", source_type="patent", page="PDF p.12",
        metadata={"generation_evidence_text": text}, evidence_text=text,
    )
    packet = build_document_evidence_packets(
        [item],
        query="What are Patent-026's claim boundary and the W1 wet-braking and rolling-resistance results?",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["formulation_boundaries", "dynamic_performance"],
            "required_fields": ["filler", "wet braking", "rolling resistance"],
            "document_facet_coverage": {
                "patent::Patent-026": {
                    "formulation_boundaries": True, "dynamic_performance": True,
                }
            },
        },
        locale="zh", max_units_per_document=4,
    )[0]["evidence_text"]

    assert "3-10 wt%" in packet
    assert "W1 has G* of 0.87 MPa" in packet
    assert "For W1, wet-braking and rolling-resistance indices are both 100" in packet


def test_multidocument_packet_keeps_essbr_outcome_and_limitation() -> None:
    journal_text = "BEP reacts with silica and avoids ethanol release."
    thesis_text = "\n".join(
        [
            "The thesis varies epoxidation degree and studies ESSBR as a macromolecular coupling agent.",
            "ESSBR epoxy groups react with silica silanols by ring opening.",
            "The ESSBR silica composite reaches 22.8 MPa tensile strength.",
            "High epoxidation raises Mooney viscosity and is only suitable when ESSBR acts as a coupling agent.",
            "The route avoids volatile organic compound emissions.",
        ]
    )
    items = [
        SimpleNamespace(evidence_id="ev-bep", chunk_id="chunk-bep", qualified_id="journal::Journal-029", source_type="journal", page="PDF p.7", metadata={"generation_evidence_text": journal_text}, evidence_text=journal_text),
        SimpleNamespace(evidence_id="ev-essbr", chunk_id="chunk-essbr", qualified_id="thesis::Thesis-035", source_type="thesis", page="PDF p.55", metadata={"generation_evidence_text": thesis_text}, evidence_text=thesis_text),
    ]
    packets = build_document_evidence_packets(
        items,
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
        locale="zh", max_units_per_document=4,
    )
    thesis_packet = next(row["evidence_text"] for row in packets if row["qualified_id"] == "thesis::Thesis-035")

    assert "react with silica silanols by ring opening" in thesis_packet
    assert "22.8 MPa" in thesis_packet
    assert "Mooney viscosity" in thesis_packet


def test_multidocument_role_packet_omits_unrequested_process_metadata() -> None:
    items = [
        SimpleNamespace(
            evidence_id="ev-bep", chunk_id="chunk-bep",
            qualified_id="journal::Journal-029", source_type="journal", page="PDF p.7",
            metadata={"generation_evidence_text": "\n".join([
                "BEP epoxy groups react with silica silanols and polysulfide groups join vulcanization; tan delta is 0.40 at 0 C and 0.08 at 60 C.",
                "The journal tensile strength is 18 MPa under its own formulation.",
                "The study uses commercial SSBR and reviews generic research background.",
            ])},
            evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-essbr", chunk_id="chunk-essbr",
            qualified_id="thesis::Thesis-035", source_type="thesis", page="PDF p.55",
            metadata={"generation_evidence_text": "\n".join([
                "ESSBR epoxy groups react with silica silanols by ring opening without VOC emission.",
                "The ESSBR silica composite reaches 22.8 MPa tensile strength.",
                "High epoxidation raises Mooney viscosity and ESSBR cannot be used as matrix rubber; it is only suitable as a coupling agent.",
                "Characterization methods include FTIR, NMR, Mooney testing and DMA.",
                "Variables and controls include 1%, 3%, 5%, and 7% epoxidation, reaction time and temperature.",
            ])},
            evidence_text="",
        ),
    ]
    packets = build_document_evidence_packets(
        items,
        query="How do Journal-029 BEP and Thesis-035 ESSBR evidence roles complement each other?",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "limitations", "evidence_roles"],
            "required_fields": ["temperature", "time", "tensile strength", "Mooney viscosity"],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "evidence_roles": True},
                "thesis::Thesis-035": {
                    "mechanism": True, "limitations": True, "evidence_roles": True,
                },
            },
        },
        locale="zh",
        max_units_per_document=4,
    )
    journal_packet = next(row["evidence_text"] for row in packets if row["qualified_id"] == "journal::Journal-029")
    thesis_packet = next(row["evidence_text"] for row in packets if row["qualified_id"] == "thesis::Thesis-035")

    assert "0.40" in journal_packet and "0.08" in journal_packet
    assert "18 MPa" not in journal_packet
    assert "research background" not in journal_packet
    assert all(value in thesis_packet for value in ("ring opening", "22.8 MPa", "cannot be used as matrix rubber"))
    assert "Characterization methods" not in thesis_packet
    assert "Variables and controls" not in thesis_packet


def test_bep_synthesis_packet_keeps_both_coupling_reactions_and_dynamic_pair() -> None:
    text = "\n".join(
        [
            "BEP epoxy groups react with silica silanols by ring opening.",
            "BEP polysulfide bonds participate in rubber vulcanization crosslinking.",
            "BEP does not release ethanol or other VOC by-products.",
            "BEP tan delta is 0.40 at 0 C and 0.08 at 60 C.",
            "The study uses commercial SSBR and reviews generic research background.",
        ]
    )
    item = SimpleNamespace(
        evidence_id="ev-bep",
        chunk_id="chunk-bep",
        qualified_id="journal::Journal-029",
        source_type="journal",
        page="PDF p.7",
        metadata={"generation_evidence_text": text},
        evidence_text=text,
    )

    packet = build_document_evidence_packets(
        [item],
        query="Synthesize Journal-029 BEP and Thesis-035 ESSBR as VOC-free silica coupling routes.",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "benefits", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "evidence_roles": True}
            },
        },
        locale="en",
        max_units_per_document=5,
    )[0]["evidence_text"]

    assert "ring opening" in packet
    assert "polysulfide bonds participate" in packet
    assert "0.40 at 0 C" in packet and "0.08 at 60 C" in packet
    assert "research background" not in packet


def test_bep_packet_recovers_missing_mechanism_subslot_from_same_canonical_summary() -> None:
    item = SimpleNamespace(
        evidence_id="ev-bep",
        chunk_id="canonical-summary::journal::Journal-029",
        qualified_id="journal::Journal-029",
        source_type="journal",
        page=None,
        metadata={
            "generation_context": "accepted_localized_canonical_summary",
            "generation_evidence_text": (
                "BEP epoxy groups react with silica silanols by ring opening.\n"
                "BEP tan delta is 0.40 at 0 C and 0.08 at 60 C."
            ),
        },
        evidence_text=(
            "BEP epoxy groups react with silica silanols by ring opening.\n"
            "BEP polysulfide bonds participate in vulcanization crosslinking.\n"
            "BEP tan delta is 0.40 at 0 C and 0.08 at 60 C.\n"
            "Generic research background and test methods."
        ),
    )

    packet = build_document_evidence_packets(
        [item],
        query="Synthesize Journal-029 BEP and Thesis-035 ESSBR as VOC-free silica routes.",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "evidence_roles": True}
            },
        },
        locale="en",
        max_units_per_document=5,
    )[0]["evidence_text"]

    assert "polysulfide bonds participate" in packet
    assert "Generic research background" not in packet


def test_journal_evidence_role_packet_keeps_split_zero_and_sixty_degree_trends() -> None:
    text = "\n".join(
        [
            "Amino groups form hydrogen bonds with silica silanols.",
            "Silica aggregates decrease from about 200 nm to 90-125 nm.",
            "End-functional alpha-SSBR has higher tan delta at 0 C and better wet grip.",
            "F-SSBR has lower tan delta at 60 C and lower rolling resistance.",
        ]
    )
    item = SimpleNamespace(
        evidence_id="ev-journal",
        chunk_id="chunk-journal",
        qualified_id="journal::Journal-071",
        source_type="journal",
        page="PDF p.9",
        metadata={"generation_evidence_text": text},
        evidence_text=text,
    )

    packet = build_document_evidence_packets(
        [item],
        query="How does Journal-071 act on silica and what evidence does it provide?",
        diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "benefits", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True, "evidence_roles": True}
            },
        },
        locale="en",
        max_units_per_document=5,
    )[0]["evidence_text"]

    assert "200 nm" in packet and "90-125 nm" in packet
    assert "tan delta at 0 C" in packet
    assert "tan delta at 60 C" in packet


def test_patent_role_packet_focuses_w1_and_requested_c1_comparator() -> None:
    text = "\n".join([
        "Example W1 has G* at 60 C of 0.87 MPa and wet and dry braking indices of 100 relative to C1.",
        "Example W1 rolling resistance is 100 versus C1 at 107.7 and C3 at 111.2.",
        "The claim includes more than 80 phr modified SBR with in-chain amino alkoxysilane and 80-150 phr inorganic filler.",
    ])
    item = SimpleNamespace(
        evidence_id="ev-patent", chunk_id="summary",
        qualified_id="patent::Patent-026", source_type="patent", page="PDF p.17",
        metadata={"generation_evidence_text": text}, evidence_text=text,
    )

    packet = build_document_evidence_packets(
        [item],
        query="What evidence does Patent-026 provide for its amino-functional route?",
        diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["evidence_roles"],
            "generation_request_facets": ["quantitative_effect", "benefits", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-026": {"evidence_roles": True, "preparation": True}
            },
        },
        locale="en", max_units_per_document=5,
    )[0]["evidence_text"]

    assert "W1" in packet and "C1 at 107.7" in packet
    assert "C3" not in packet and "111.2" not in packet


def test_source_specific_role_wording_does_not_cross_assign_facets() -> None:
    items = [
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-002",
            source_type="patent", page="PDF p.4", metadata={"generation_evidence_text": (
                "Patent-002 uses H2O2 and formic acid at 40 C for 2 h to prepare ESSBR.\n"
                "Patent-002 also mentions a generic green-tire application."
            )}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t", chunk_id="t", qualified_id="thesis::Thesis-035",
            source_type="thesis", page="PDF p.98", metadata={"generation_evidence_text": (
                "Thesis-035 reports a generic ESSBR laboratory preparation method.\n"
                "Thesis-035 applies ESSBR as a coupling agent and reaches 22.8 MPa tensile strength."
            )}, evidence_text="",
        ),
    ]
    packets = build_document_evidence_packets(
        items,
        query="Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？",
        diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["preparation", "application", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "patent::Patent-002": {"preparation": True, "application": True},
                "thesis::Thesis-035": {"preparation": True, "application": True},
            },
        },
        locale="zh", max_units_per_document=1,
    )
    patent = next(row["evidence_text"] for row in packets if row["qualified_id"] == "patent::Patent-002")
    thesis = next(row["evidence_text"] for row in packets if row["qualified_id"] == "thesis::Thesis-035")
    assert "H2O2" in patent and "generic green-tire application" not in patent
    assert "22.8 MPa" in thesis and "laboratory preparation" not in thesis
    obligation_ids = {
        row["obligation_id"]
        for row in derive_answer_obligations(
            "Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？",
            {
                "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
                "required_request_facets": ["preparation", "application", "evidence_roles"],
                "document_facet_coverage": {
                    "patent::Patent-002": {"preparation": True, "application": True, "evidence_roles": True},
                    "thesis::Thesis-035": {"preparation": True, "application": True, "evidence_roles": True},
                },
            },
        )
    }
    assert "document_facet:patent::Patent-002:preparation" in obligation_ids
    assert "document_facet:thesis::Thesis-035:application" in obligation_ids
    assert "document_facet:patent::Patent-002:application" not in obligation_ids
    assert "document_facet:thesis::Thesis-035:preparation" not in obligation_ids
    assert not any(value.endswith(":evidence_roles") for value in obligation_ids)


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
    item = SimpleNamespace(evidence_id="ev-routes", chunk_id="chunk-routes", qualified_id="thesis::Thesis-014", source_type="thesis", page="PDF p.66", metadata={"generation_evidence_text": text}, evidence_text=text)
    packet = build_document_evidence_packets(
        [item], query="Compare the TMPB, VTPH and VTFS routes reported in Thesis-014.",
        diagnostics={
            "explicit_entities": ["thesis::Thesis-014"],
            "required_request_facets": ["mechanism", "dynamic_performance", "limitations"],
            "required_fields": [],
            "document_facet_coverage": {"thesis::Thesis-014": {"mechanism": True, "dynamic_performance": True, "limitations": True}},
        },
        locale="zh", max_units_per_document=5,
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
        SimpleNamespace(evidence_id="ev-bep", chunk_id="chunk-bep", qualified_id="journal::Journal-029", source_type="journal", page=None, metadata={"generation_evidence_text": "BEP reacts with silica. BEP reduces aggregate size from 200 nm to 90-125 nm."}, evidence_text="BEP reacts with silica. BEP reduces aggregate size from 200 nm to 90-125 nm."),
        SimpleNamespace(evidence_id="ev-essbr", chunk_id="chunk-essbr", qualified_id="thesis::Thesis-035", source_type="thesis", page=None, metadata={"generation_evidence_text": "ESSBR epoxy groups react with silica silanols by ring opening. The composite reaches 22.8 MPa tensile strength."}, evidence_text="ESSBR epoxy groups react with silica silanols by ring opening. The composite reaches 22.8 MPa tensile strength."),
    ]
    draft = (
        "Journal-029 BEP reacts with silica. [ev-bep]\n"
        "Thesis-035 ESSBR reacts by ring opening. [ev-essbr]\n"
        "The two documents provide complementary evidence roles. [ev-bep] [ev-essbr]"
    )

    answer, diagnostics = ensure_answer_obligation_coverage(
        draft, context=context, evidence_items=items, locale="zh",
    )

    assert "90-125 nm" in answer
    assert "22.8 MPa" in answer
    assert diagnostics["missing_outcomes_after"] == []


def test_extractive_packet_fallback_uses_one_fact_per_line_and_relation() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"
    context = SimpleNamespace(
        query="请综合 Journal-071 与 Patent-026 分别提供的证据。",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True},
                "patent::Patent-026": {"quantitative_effect": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None,
            metadata={"generation_evidence_text": "氨基与硅羟基形成氢键。\n聚集体由 200 nm 降至 90-125 nm。"},
            evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-026",
            source_type="patent", page=None,
            metadata={"generation_evidence_text": "实施例 W1 的 G* 为 0.87 MPa，湿制动、干制动和滚阻指数均为 100。\n权利要求包含 80-150 phr 无机填料。"},
            evidence_text="",
        ),
    ]

    answer = generator._build_grounding_fallback(context, items)

    assert "### Journal-071" in answer and "### Patent-026" in answer
    assert "跨文献证据关系" in answer
    assert all(
        line.count("[") == 1
        for line in answer.splitlines()
        if line.startswith("-") and "跨文献证据关系" not in line
    )


def test_document_headings_do_not_satisfy_cross_document_relation_obligation() -> None:
    context = SimpleNamespace(
        query="请综合 Journal-071 与 Patent-026 分别提供的证据。",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True},
                "patent::Patent-026": {"quantitative_effect": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None,
            metadata={"generation_evidence_text": "氨基与硅羟基形成氢键，聚集体由 200 nm 降至 90-125 nm。"},
            evidence_text="氨基与硅羟基形成氢键，聚集体由 200 nm 降至 90-125 nm。",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-026",
            source_type="patent", page=None,
            metadata={"generation_evidence_text": "实施例 W1 的 G* 为 0.87 MPa，湿制动、干制动和滚阻指数均为 100。"},
            evidence_text="实施例 W1 的 G* 为 0.87 MPa，湿制动、干制动和滚阻指数均为 100。",
        ),
    ]
    draft = (
        "### Journal-071\n- 氨基与硅羟基形成氢键。[ev-j]\n"
        "### Patent-026\n- W1 的 G* 为 0.87 MPa。[ev-p]"
    )

    answer, diagnostics = ensure_answer_obligation_coverage(
        draft, context=context, evidence_items=items, locale="zh",
    )

    assert "cross_document_relation" in diagnostics["missing_before"]
    assert "跨文献证据关系" in answer
    assert diagnostics["missing_after"] == []


def test_patent_evidence_relation_prefers_claim_and_performance_over_optional_preparation() -> None:
    context = SimpleNamespace(
        query="请综合 Journal-071 与 Patent-026 分别提供的证据。",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True, "dispersion": True},
                "patent::Patent-026": {
                    "preparation": True,
                    "formulation_boundaries": True,
                    "quantitative_effect": True,
                },
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None,
            metadata={"generation_evidence_text": "氨基与白炭黑硅羟基形成氢键，聚集体由 200 nm 降至 90-125 nm。"},
            evidence_text="氨基与白炭黑硅羟基形成氢键，聚集体由 200 nm 降至 90-125 nm。",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-026",
            source_type="patent", page=None,
            metadata={"generation_evidence_text": "权利要求限定 80-150 phr 填料；W1 的 G* 为 0.87 MPa，制动和滚阻指数均为 100。"},
            evidence_text="权利要求限定 80-150 phr 填料；W1 的 G* 为 0.87 MPa，制动和滚阻指数均为 100。",
        ),
    ]

    answer, _ = ensure_answer_obligation_coverage(
        "", context=context, evidence_items=items, locale="zh",
    )

    relation = next(line for line in answer.splitlines() if "跨文献证据关系" in line)
    assert "Patent-026提供权利要求边界与实施例性能证据" in relation
    assert "回答材料如何制备" not in relation


def test_relation_line_uses_visible_id_when_packet_title_is_only_qualified_id() -> None:
    context = SimpleNamespace(
        query="请综合 Journal-029 与 Thesis-035 的证据关系。",
        query_plan=SimpleNamespace(request_facets=["mechanism", "evidence_roles"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "required_fields": [],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True},
                "thesis::Thesis-035": {"mechanism": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-029",
            source_type="journal", page=None, metadata={},
            evidence_text="BEP 环氧基与硅羟基开环反应。",
        ),
        SimpleNamespace(
            evidence_id="ev-t", chunk_id="t", qualified_id="thesis::Thesis-035",
            source_type="thesis", page=None, metadata={},
            evidence_text="ESSBR 环氧基与硅羟基开环反应。",
        ),
    ]

    answer, diagnostics = ensure_answer_obligation_coverage(
        "", context=context, evidence_items=items, locale="zh",
    )

    relation = next(line for line in answer.splitlines() if "跨文献证据关系" in line)
    assert "Journal-029" in relation and "Thesis-035" in relation
    assert "###" not in answer
    assert diagnostics["missing_after"] == []


def test_multidocument_interface_projection_removes_off_question_same_document_metrics() -> None:
    query = (
        "Synthesize Journal-071, Thesis-038 and Patent-001: explain how amino, "
        "siloxane-additive and halosilane end-capping routes improve the SSBR/silica "
        "interface and report their quantitative effects."
    )
    diagnostics = {
        "explicit_entities": [
            "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
        ],
        "required_request_facets": ["mechanism", "quantitative_effect"],
        "generation_request_facets": [
            "mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles",
        ],
        "document_facet_coverage": {
            entity: {"mechanism": True, "quantitative_effect": True}
            for entity in (
                "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
            )
        },
    }
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
                "Amino groups hydrogen-bond to silica silanols.",
                "Silica aggregates decrease from 200 nm to 90-125 nm.",
                "Tensile strength and elongation are higher than unmodified SSBR.",
                "The Payne effect is also discussed.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t", chunk_id="t", qualified_id="thesis::Thesis-038",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
                "Methoxy groups react with silica silanols to improve dispersion.",
                "TMPB is best at a grafting ratio of 3.8%.",
                "VTPH1 gives tan delta of 0.877 at 0 C and 0.079 at 60 C.",
                "tan delta at 60 C | V5 group | 0.097 | V5 > V4 (0.079).",
                "VTFS3 gives abrasion volume 0.431 cm3, down 47%.",
                "A generic V5 row gives 0.097 at 60 C.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-001",
            source_type="patent", page=None, metadata={"generation_evidence_text": (
                "Halosilane end-capped SSBR reacts with 3-10 wt% nanosilica. / - "
                "Example 1 gives tan delta 0.069 at 60 °C. / - "
                "Example 1 gives tan delta 0.417 at 0 °C. / - "
                "Example 2 tensile strength is 17.6 MPa. / - "
                "Example 4 has a lower Payne effect."
            )}, evidence_text="",
        ),
    ]

    packets = build_document_evidence_packets(
        items, query=query, diagnostics=diagnostics, locale="en",
    )
    by_id = {row["qualified_id"]: row["evidence_text"] for row in packets}

    assert "200 nm" in by_id["journal::Journal-071"]
    assert "Tensile strength" not in by_id["journal::Journal-071"]
    assert "Payne effect" not in by_id["journal::Journal-071"]
    assert "3.8%" in by_id["thesis::Thesis-038"]
    assert "0.877" in by_id["thesis::Thesis-038"] and "0.079" in by_id["thesis::Thesis-038"]
    assert "0.097" not in by_id["thesis::Thesis-038"]
    assert "0.431" in by_id["thesis::Thesis-038"] and "47%" in by_id["thesis::Thesis-038"]
    assert "3-10 wt%" in by_id["patent::Patent-001"]
    assert "0.069" in by_id["patent::Patent-001"] and "0.417" in by_id["patent::Patent-001"]
    assert "17.6 MPa" not in by_id["patent::Patent-001"]
    assert "Payne effect" not in by_id["patent::Patent-001"]


def test_siloxane_projection_prefers_route_bound_methoxy_mechanism() -> None:
    """The mechanism row must bind all three named routes to the silica action."""

    item = SimpleNamespace(
        evidence_id="ev-t",
        chunk_id="t",
        qualified_id="thesis::Thesis-038",
        source_type="thesis",
        page=None,
        metadata={"generation_evidence_text": "\n".join([
            "Siloxane groups react with silica silanols to improve dispersion.",
            "TMPB, VTPH and VTFS are methoxy-grafted siloxane additives that react with silica and improve its dispersion.",
            "TMPB is best at a grafting ratio of 3.8%.",
            "VTPH1 gives tan delta of 0.877 at 0 C and 0.079 at 60 C.",
            "VTFS3 gives abrasion volume 0.431 cm3, down 47%.",
        ])},
        evidence_text="",
    )

    packet = build_document_evidence_packets(
        [item],
        query=(
            "Synthesize Thesis-038 with the amino and halosilane routes; explain "
            "the TMPB, VTPH and VTFS siloxane-additive mechanism and quantitative effects."
        ),
        diagnostics={
            "explicit_entities": ["thesis::Thesis-038"],
            "required_request_facets": ["mechanism", "quantitative_effect"],
            "generation_request_facets": ["mechanism", "quantitative_effect"],
            "document_facet_coverage": {
                "thesis::Thesis-038": {"mechanism": True, "quantitative_effect": True},
            },
        },
        locale="en",
    )[0]["evidence_text"]

    assert "TMPB, VTPH and VTFS" in packet
    assert "methoxy-grafted" in packet
    assert "react with silica" in packet


def test_patent_comparator_clipping_removes_later_c3_clause_from_realistic_sentence() -> None:
    text = (
        "Example W1 rolling-resistance index is 100, better than control C1 at 107.7 "
        "and comparative example C3 at 111.2; wet and dry braking indices are 100."
    )
    item = SimpleNamespace(
        evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-026",
        source_type="patent", page=None,
        metadata={"generation_evidence_text": text}, evidence_text=text,
    )
    packet = build_document_evidence_packets(
        [item], query="What evidence does Patent-026 Example W1 provide versus C1?",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance"],
            "generation_request_facets": ["dynamic_performance", "evidence_roles"],
            "document_facet_coverage": {
                "patent::Patent-026": {"dynamic_performance": True},
            },
        }, locale="en",
    )[0]["evidence_text"]

    assert "C1" in packet
    assert "C3" not in packet


def test_chinese_multidocument_interface_projection_can_be_triggered_by_evidence_role_slot() -> None:
    query = "综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供什么证据？"
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
                "氨基与白炭黑表面羟基形成氢键。",
                "白炭黑聚集体由约 200 nm 降至 90-125 nm。",
                "拉伸强度和撕裂强度均提高。",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-026",
            source_type="patent", page=None, metadata={"generation_evidence_text": "\n".join([
                "每100 phr橡胶含大于80 phr链内含氨基烷氧基硅烷改性SBR和80-150 phr无机填料。",
                "实施例W1的G*@60°C为0.87 MPa。",
                "实施例W1的湿制动、干制动和滚动阻力指数均为100。",
                "实施例W2的拉伸强度为18.1 MPa。",
            ])}, evidence_text="",
        ),
    ]
    packets = build_document_evidence_packets(
        items, query=query, diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": [
                "mechanism", "quantitative_effect", "benefits", "evidence_roles",
            ],
            "document_facet_coverage": {
                "journal::Journal-071": {"mechanism": True, "evidence_roles": True},
                "patent::Patent-026": {"evidence_roles": True},
            },
        }, locale="zh",
    )
    by_id = {row["qualified_id"]: row for row in packets}

    assert "200 nm" in by_id["journal::Journal-071"]["evidence_text"]
    assert "拉伸强度" not in by_id["journal::Journal-071"]["evidence_text"]
    assert "80-150 phr" in by_id["patent::Patent-026"]["evidence_text"]
    assert "0.87 MPa" in by_id["patent::Patent-026"]["evidence_text"]
    assert "W2" not in by_id["patent::Patent-026"]["evidence_text"]
    assert by_id["patent::Patent-026"]["metadata"]["multidocument_interface_projection_applied"] is True


def test_chinese_w1_context_clips_c3_and_three_document_amino_context_skips_optional_tan() -> None:
    query = "综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷和卤代硅烷端封改善白炭黑界面的机理与量化效果。"
    items = [
        SimpleNamespace(
            evidence_id="ev-j", chunk_id="j", qualified_id="journal::Journal-071",
            source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
                "氨基与白炭黑表面羟基形成氢键。",
                "白炭黑聚集体由约 200 nm 降至 90-125 nm。",
                "α-SSBR 在0°C下 tanδ 较高。",
                "F-SSBR 在60°C下 tanδ 降低。",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t", chunk_id="t", qualified_id="thesis::Thesis-038",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "硅氧烷甲氧基与白炭黑硅羟基反应。"},
            evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-p", chunk_id="p", qualified_id="patent::Patent-001",
            source_type="patent", page=None, metadata={"generation_evidence_text": "卤代硅烷端封 SSBR 后加入 3-10 wt% 纳米白炭黑。"},
            evidence_text="",
        ),
    ]
    packets = build_document_evidence_packets(
        items, query=query, diagnostics={
            "explicit_entities": [
                "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
            ],
            "required_request_facets": ["mechanism", "quantitative_effect"],
            "generation_request_facets": [
                "mechanism", "quantitative_effect", "benefits", "evidence_roles",
            ],
        }, locale="zh",
    )
    journal = next(row["evidence_text"] for row in packets if row["qualified_id"] == "journal::Journal-071")
    assert "200 nm" in journal
    assert "tanδ" not in journal

    w1_text = "实施例W1的滚动阻力指数为100,优于对比例C1的107.7和对比例C3的111.2,且湿制动和干制动均为100。"
    w1_item = SimpleNamespace(
        evidence_id="ev-w1", chunk_id="w1", qualified_id="patent::Patent-026",
        source_type="patent", page=None,
        metadata={"generation_evidence_text": w1_text}, evidence_text=w1_text,
    )
    w1_packet = build_document_evidence_packets(
        [w1_item], query="Patent-026 实施例 W1 相对 C1 的表现如何？",
        diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance"],
            "generation_request_facets": ["dynamic_performance", "evidence_roles"],
        }, locale="zh",
    )[0]["evidence_text"]
    assert "C1" in w1_packet
    assert "C3" not in w1_packet


def test_evidence_item_packet_exposes_generation_context_identity_and_title() -> None:
    item = EvidenceItem(
        evidence_id="ev-123",
        chunk_id="chunk-1",
        qualified_id="thesis::Thesis-014",
        source_type="thesis",
        claim_type="claim",
        metric_name="end-capping efficiency",
        value="75.3",
        unit="%",
        condition="DPE/Li=1.2",
        page="PDF p.66",
        citation_key="Thesis-014 p.66",
        evidence_text="The end-capping efficiency was 75.3%.",
        numeric_evidence_eligible=True,
        metadata={"document_title": "POSS 双端基官能化 SSBR 合成研究"},
    )

    packet = item.to_dict()

    assert packet["qualified_evidence_id"] == "ev-123"
    assert packet["document_title"] == "POSS 双端基官能化 SSBR 合成研究"


def test_single_patent_packet_preserves_both_process_window_subslots() -> None:
    text = "\n".join([
        "Under nitrogen, styrene and butadiene are polymerized with a dilithium initiator at 50°C for 3 h, then end-capped with halosilane at 65-75°C for 0.5-2 h.",
        "Nano-silica at 3-10 wt% is added, refluxed at 70-100°C for 2-5 h, followed by solvent removal and reaction at 60-120°C for 0.5-6 h.",
        "Example 1 gives tan delta at 0°C of 0.417 versus 0.269 for the control.",
        "Example 1 gives tan delta at 60°C of 0.069 versus 0.076 for the control.",
    ])
    item = SimpleNamespace(
        evidence_id="ev-p001", chunk_id="p001", qualified_id="patent::Patent-001",
        source_type="patent", page="PDF p.1",
        metadata={"generation_evidence_text": text}, evidence_text=text,
    )

    packet = build_document_evidence_packets(
        [item],
        query=(
            "Which key process windows does Patent-001 claim for an end-functionalized "
            "SSBR/silica composite, and what dynamic performance is reported for Example 1?"
        ),
        diagnostics={
            "explicit_entities": ["patent::Patent-001"],
            "required_request_facets": ["process_conditions", "dynamic_performance"],
            "generation_request_facets": ["process_conditions", "dynamic_performance"],
            "document_facet_coverage": {
                "patent::Patent-001": {
                    "process_conditions": True, "dynamic_performance": True,
                },
            },
        },
        locale="en",
        max_units_per_document=4,
    )[0]["evidence_text"]

    assert all(value in packet for value in (
        "50°C for 3 h", "65-75°C for 0.5-2 h", "3-10 wt%",
        "70-100°C for 2-5 h", "60-120°C for 0.5-6 h",
        "0.417", "0.269", "0.069", "0.076",
    ))


def test_multidocument_essbr_projection_preserves_outcome_and_matrix_boundary() -> None:
    items = [
        SimpleNamespace(
            evidence_id="ev-bep", chunk_id="bep", qualified_id="journal::Journal-029",
            source_type="journal", page="PDF p.7",
            metadata={"generation_evidence_text": "\n".join([
                "BEP epoxy groups react with silica silanols by ring opening.",
                "BEP polysulfide bonds participate in vulcanization crosslinking.",
                "BEP gives tan delta of 0.40 at 0°C and 0.08 at 60°C without VOC emission.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-essbr", chunk_id="essbr", qualified_id="thesis::Thesis-035",
            source_type="thesis", page="PDF p.98",
            metadata={"generation_evidence_text": "\n".join([
                "ESSBR epoxy groups react with silica silanols by ring opening without VOC emission.",
                "The ESSBR silica composite reaches 22.8 MPa tensile strength and has good wet skid and low rolling resistance.",
                "Mooney viscosity rises from 54.2 to 61.1 as epoxy degree increases.",
                "High-epoxy ESSBR is only suitable as a coupling agent and cannot be used as matrix rubber.",
            ])}, evidence_text="",
        ),
    ]

    packets = build_document_evidence_packets(
        items,
        query=(
            "Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route "
            "for VOC-free silica interface modification."
        ),
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "quantitative_effect", "benefits"],
            "generation_request_facets": [
                "mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles",
            ],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "quantitative_effect": True},
                "thesis::Thesis-035": {"mechanism": True, "quantitative_effect": True},
            },
        },
        locale="en",
        max_units_per_document=5,
    )
    thesis_packet = next(
        row["evidence_text"] for row in packets
        if row["qualified_id"] == "thesis::Thesis-035"
    )

    assert "22.8 MPa" in thesis_packet
    assert "54.2" in thesis_packet and "61.1" in thesis_packet
    assert "cannot be used as matrix rubber" in thesis_packet


def test_dynamic_required_fields_follow_the_metric_named_by_the_question() -> None:
    bep_obligations = derive_answer_obligations(
        "Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？",
        {
            "explicit_entities": ["journal::Journal-029"],
            "required_request_facets": ["mechanism", "dynamic_performance", "benefits"],
            "required_fields": ["tanδ@0℃", "tanδ@60℃", "tensile strength"],
            "document_facet_coverage": {
                "journal::Journal-029": {
                    "mechanism": True, "dynamic_performance": True, "benefits": True,
                },
            },
        },
    )
    bep_fields = {
        row["dimension"] for row in bep_obligations if row["type"] == "field"
    }
    assert bep_fields == {"tanδ@0℃", "tanδ@60℃"}

    w1_obligations = derive_answer_obligations(
        "Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？",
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
    w1_fields = {
        row["dimension"] for row in w1_obligations if row["type"] == "field"
    }
    assert "tanδ@0℃" not in w1_fields and "tanδ@60℃" not in w1_fields
    assert {"G*", "rolling resistance"}.issubset(w1_fields)


def test_minimal_renderer_suppresses_internal_extraction_quality_labels() -> None:
    context = SimpleNamespace(
        query="如何改善白炭黑分散性？",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "benefits"], required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-016"],
            "required_request_facets": ["dispersion", "benefits"],
            "generation_request_facets": ["dispersion", "benefits"],
            "document_facet_coverage": {
                "thesis::Thesis-016": {"dispersion": True, "benefits": True},
            },
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-t016",
        chunk_id="t016",
        qualified_id="thesis::Thesis-016",
        source_type="thesis",
        page="PDF p.133",
        metadata={"generation_evidence_text": "\n".join([
            "分散：形貌表征；partial；白炭黑分散性从 p.133 SEM 分析提取，但粒径和分布精确数值未可靠提取。",
            "在密炼阶段加入促进剂 D 可减弱白炭黑团聚并改善其在 SSBR 中的分散。",
        ])},
        evidence_text="",
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="zh",
    )

    assert "促进剂 D" in answer and "改善" in answer
    assert all(marker not in answer for marker in (
        "partial", "未可靠提取", "形貌表征", "p.133", "数据完整性",
    ))
    assert "针对“" not in answer
    assert answer.startswith("## 直接回答：如何改善白炭黑分散性")
    assert diagnostics["suppressed_internal_evidence_count"] == 1


def test_minimal_renderer_suppresses_prior_art_background_as_a_benefit() -> None:
    context = SimpleNamespace(
        query="Patent-011 如何改善白炭黑分散性和湿地抓地力？",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance", "benefits"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-011"],
            "required_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "generation_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "document_facet_coverage": {
                "patent::Patent-011": {
                    "dispersion": True, "dynamic_performance": True, "benefits": True,
                },
            },
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-p011",
        chunk_id="p011",
        qualified_id="patent::Patent-011",
        source_type="patent",
        page=12,
        metadata={"generation_evidence_text": "\n".join([
            "收益：现有技术中的交联产物硬度不足，且白炭黑容易团聚。",
            "实施例采用硅烷改性 SSBR，白炭黑聚集体尺寸由 180 nm 降至 105 nm。",
            "实施例的 0°C tanδ 由 0.31 提高到 0.39，表明湿地抓地力提高。",
        ])},
        evidence_text="",
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="zh",
    )

    assert all(value in answer for value in ("180 nm", "105 nm", "0.31", "0.39"))
    assert all(marker not in answer for marker in ("现有技术", "硬度不足"))
    assert diagnostics["suppressed_background_evidence_count"] == 1


def test_english_minimal_renderer_uses_the_same_evidence_sanitization() -> None:
    context = SimpleNamespace(
        query="How can silica dispersion be improved?",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "benefits"], required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-016"],
            "required_request_facets": ["dispersion", "benefits"],
            "generation_request_facets": ["dispersion", "benefits"],
            "document_facet_coverage": {
                "thesis::Thesis-016": {"dispersion": True, "benefits": True},
            },
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-t016-en",
        chunk_id="t016-en",
        qualified_id="thesis::Thesis-016",
        source_type="thesis",
        page="PDF p.133",
        metadata={"generation_evidence_text": "\n".join([
            "Dispersion: morphology characterization; partial; exact particle-size values were not reliably extracted.",
            "Adding accelerator D during internal mixing reduces silica agglomeration and improves dispersion in SSBR.",
        ])},
        evidence_text="",
    )

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="en",
    )

    assert "accelerator D" in answer and "improves dispersion" in answer
    assert all(marker not in answer.casefold() for marker in (
        "partial", "not reliably extracted", "morphology characterization",
    ))
    assert "for the question" not in answer.casefold()
    assert diagnostics["suppressed_internal_evidence_count"] == 1


def test_frontend_projection_repairs_interleaved_publication_metadata() -> None:
    context = SimpleNamespace(
        query="如何改善白炭黑分散性和湿地抓地力？",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance", "benefits"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-042", "journal::Journal-044"],
            "required_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "generation_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "document_facet_coverage": {
                "journal::Journal-042": {"dispersion": True, "dynamic_performance": True, "benefits": True},
                "journal::Journal-044": {"dynamic_performance": True, "benefits": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j042", chunk_id="j042", qualified_id="journal::Journal-042",
            source_type="journal", page=1, metadata={"generation_evidence_text": "\n".join([
                "By incorporation of 20 phr of ESSBRFunding information 15% (15% of double bonds on main chain was epoxidized), the wet grip was National Natural Science Foundation of improved by 40%, and DIN abrasion and rolling resistance were reduced by China, Grant/Award Number: 52103058.",
                "Enhancing silica dispersion and interfacial interaction in styrene butadiene/silica rubber composites by using epoxidized styrene butadiene rubber as interfacial compatibilizer.",
                "compatibilizer, dispersion, epoxidized SSBR, interfacial interaction, silica Received: 28 December 2022 Revised: 17 March 2023 Accepted: 12 April 2023.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-j044", chunk_id="j044", qualified_id="journal::Journal-044",
            source_type="journal", page=8, metadata={"generation_evidence_text": (
                "The value of tanδ at 60°C for the M-SSBR mainly attributed to the surface of silica-containing hydrophilic relative to that of SSBR is reduced by up to 19%. silanol groups which have a very strong filler-filler interaction through hydrogen bonding by Van Der Waals force and produces Conclusions large sizes agglomeration of silica."
            )}, evidence_text="",
        ),
    ]

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="zh",
    )

    for value in (
        "20 phr", "15%", "湿抓地力提高 40%", "界面相容剂", "60°C tanδ", "19%",
    ):
        assert value in answer, answer
    assert all(noise not in answer for noise in (
        "Funding information", "National Natural Science Foundation", "Grant/Award",
        "Received:", "Revised:", "Accepted:", "Conclusions", "compatibilizer, dispersion",
        "Enhancing silica dispersion",
    ))
    assert diagnostics["suppressed_internal_evidence_count"] >= 1


def test_english_frontend_projection_repairs_the_same_interleaved_facts() -> None:
    context = SimpleNamespace(
        query="How can silica dispersion and wet grip be improved?",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance", "benefits"], required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-042"],
            "required_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "generation_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "document_facet_coverage": {
                "journal::Journal-042": {"dispersion": True, "dynamic_performance": True, "benefits": True},
            },
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-j042", chunk_id="j042", qualified_id="journal::Journal-042",
        source_type="journal", page=1, metadata={"generation_evidence_text": (
            "By incorporation of 20 phr of ESSBRFunding information 15% (15% of double bonds on main chain was epoxidized), the wet grip was National Natural Science Foundation of improved by 40%, and DIN abrasion and rolling resistance were reduced by China, Grant/Award Number: 52103058."
        )}, evidence_text="",
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="en",
    )

    assert all(value in answer for value in ("20 phr", "15%", "wet grip by 40%"))
    assert all(noise not in answer for noise in (
        "Funding information", "National Natural Science Foundation", "Grant/Award",
    ))


def test_english_projection_drops_methods_and_generic_indicator_background() -> None:
    context = SimpleNamespace(
        query="How can silica dispersion and wet grip be improved?",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance", "benefits"], required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-072", "journal::Journal-062"],
            "required_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "generation_request_facets": ["dispersion", "dynamic_performance", "benefits"],
            "document_facet_coverage": {
                "thesis::Thesis-072": {"dispersion": True, "dynamic_performance": True},
                "journal::Journal-062": {"dispersion": True, "dynamic_performance": True, "benefits": True},
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-t072", chunk_id="t072", qualified_id="thesis::Thesis-072",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
                "The usage of silica functionalized SBR in a green tire tread compound results in slightly improved wet grip and rolling resistance indicators compared to compounds using non silica functionalized SBR.",
                "Payne effect measurements using the RPA are implemented for several investigations, including micro-dispersion of the filler.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-j062", chunk_id="j062", qualified_id="journal::Journal-062",
            source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
                "The tan δ value at 0 °C is typically considered an indicator of wet grip performance within... within the SSBR.",
                "rating higher styrene content demonstrated enhanced physical and mechanical properties, along with improved performance attributes such as abrasion resistance and rolling resistance.",
                "The DIN abrasion performance of tire treads is subject to numerous factors, t... e tread compound formulated with the SSBR possessing the highest styrene content (6431H) demonstrated notable inprovements in filler–rubber interaction, silica dispersion, and crosslink density.",
            ])}, evidence_text="",
        ),
    ]

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="en",
    )

    assert "slightly improves wet-grip" in answer
    assert all(value in answer for value in (
        "6431H", "stronger filler-rubber interaction", "better silica dispersion",
    ))
    assert all(noise not in answer for noise in (
        "measurements using the RPA", "typically considered an indicator",
        "within... within", "t... e", "rating higher styrene content",
    ))
    assert diagnostics["suppressed_internal_evidence_count"] >= 1
    assert diagnostics["suppressed_background_evidence_count"] >= 1


def test_required_tan_delta_zero_completion_is_a_compact_caveat_not_a_dump() -> None:
    context = SimpleNamespace(
        query="How can silica dispersion and wet grip be improved?",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance"],
            required_fields=["tanδ@0℃"],
        ),
        context_selection_diagnostics={
            "required_request_facets": ["dispersion", "dynamic_performance"],
            "generation_request_facets": ["dispersion", "dynamic_performance"],
            "required_fields": ["tanδ@0℃"],
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-t076", chunk_id="t076", qualified_id="thesis::Thesis-076",
        source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
            "The optimal formulation uses functionalized SSBR 4602 in a 70/30 blend with BR at silica loading of 75-80 phr, achieving sufficient wet traction.",
            "Better filler dispersion and stronger polymer-filler interactions through functionalization.",
            "Abrasion resistance; 4601/CB24 blends; Superior wet traction but poor abrasion resistance and high rolling resistance; Inferior overall compound performance compared to other blend systems;... SSBR 4602 and BR; Unusually high tan δ values at 0°C in DMA; Distinct deviation compared to other blend ratios;.",
        ])}, evidence_text="",
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="en",
    )
    completed, diagnostics = ensure_answer_obligation_coverage(
        answer, context=context, evidence_items=[item], locale="en",
    )

    assert diagnostics["missing_after"] == []
    assert "Required evidence completion" not in completed
    assert "SSBR 4602/BR blend shows unusually high tan δ at 0°C" in completed
    assert "Abrasion resistance; 4601/CB24 blends" not in completed


def test_synthesis_projection_repairs_real_bilingual_pdf_fragments() -> None:
    context_en = SimpleNamespace(
        query="How can silica dispersion and wet grip be improved together?",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance"], required_fields=[],
        ),
        context_selection_diagnostics={
            "required_request_facets": ["dispersion", "dynamic_performance"],
            "generation_request_facets": ["dispersion", "dynamic_performance"],
        },
    )
    english_items = [
        SimpleNamespace(
            evidence_id="ev-j022", chunk_id="j022", qualified_id="journal::Journal-022",
            source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
                "Evaluation: Good] 1. Bound rubber content: 55.28%, higher than the blank sample 2. Tg shift magnitude: ΔTg = 23.9°C, significantly higher than the blank group's 19.8°C 3. Wet Grip Characteristics] Evaluation: Excellent] - tan δ (0°C) = 1.004: High tan δ value indicates good braking performance on wet roads.",
                "Evaluation: Good] 5C) shows that silica is dispersed quite uniformly in the functionalized SSBR composite, with fewer aggregates and voids.",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t041", chunk_id="t041", qualified_id="thesis::Thesis-041",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
                "wet grip by 25%, and rolling resistance reduced by 20%. (Source: Thesis-041; 2024)",
                "The best dispersion and wet skid resistance can be achieved by thermal treatment at 150°C using a twin-screw extruder.... rimental results showed tensile strength increased by 37.9% and tear strength by approximately 16.7%.",
            ])}, evidence_text="",
        ),
    ]
    answer_en, _ = render_minimal_sufficient_answer(
        context=context_en, evidence_items=english_items, locale="en",
    )
    assert "tan δ at 0°C of 1.004" in answer_en
    assert "bound rubber content is 55.28%" in answer_en
    assert "150°C in a twin-screw extruder" in answer_en
    assert "improves wet grip by 25% and reduces rolling resistance by 20%" in answer_en
    assert "tensile and tear strength increase by 37.9% and about 16.7%" in answer_en
    assert all(noise not in answer_en for noise in (
        "Evaluation: Good]", "Wet Grip Characteristics]", "rimental results",
        "mechan...", "....", "(Source:",
    ))

    context_zh = SimpleNamespace(
        query="如何同时改善白炭黑分散性和湿地抓地力？",
        query_plan=SimpleNamespace(
            request_facets=["dispersion", "dynamic_performance"], required_fields=[],
        ),
        context_selection_diagnostics={
            "required_request_facets": ["dispersion", "dynamic_performance"],
            "generation_request_facets": ["dispersion", "dynamic_performance"],
        },
    )
    chinese_items = [
        SimpleNamespace(
            evidence_id="ev-t021", chunk_id="t021", qualified_id="thesis::Thesis-021",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
                "滚动阻力；白炭黑含量增加；降低；60°Ctanδ值从 0.144(80/0) 变化至 0.165(30/50)；潜在代价:抗湿滑性与滚动阻力相互制约;。",
                "可复用策略:采用白炭黑/炭黑双相填料并用策略,通过优化并用比、选择合适粒径炭黑、添加适量 Si69 偶联剂、优化混炼工艺参数来平衡滚动阻力、抗湿滑性和耐磨性。",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t016", chunk_id="t016", qualified_id="thesis::Thesis-016",
            source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
                "分段混炼有效改善白炭黑的分散;。",
                "转速提升促进硅烷化反应效率,填料分散性改善;。",
            ])}, evidence_text="",
        ),
    ]
    answer_zh, _ = render_minimal_sufficient_answer(
        context=context_zh, evidence_items=chinese_items, locale="zh",
    )
    assert "60°C tanδ 从 0.144（80/0）变为 0.165（30/50）" in answer_zh
    assert "需与湿抓地性能协同权衡" in answer_zh
    assert "联合优化并用比、炭黑粒径、Si69 用量和混炼参数" in answer_zh
    assert "提高混炼转速可促进硅烷化反应" in answer_zh
    assert all(noise not in answer_zh for noise in (
        "收益:", ";。", "潜在代价:", "可复用策略:", "转速提升促进", "分散:",
    ))


def test_minimal_renderer_synthesizes_bep_and_essbr_without_evidence_dump() -> None:
    context = SimpleNamespace(
        query="请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。",
        query_plan=SimpleNamespace(
            request_facets=["mechanism", "evidence_roles"], required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": [
                "mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles",
            ],
            "document_facet_coverage": {
                "journal::Journal-029": {
                    "mechanism": True, "quantitative_effect": True, "benefits": True,
                },
                "thesis::Thesis-035": {
                    "mechanism": True, "quantitative_effect": True,
                    "benefits": True, "limitations": True,
                },
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-bep", chunk_id="bep", qualified_id="journal::Journal-029",
            source_type="journal", page="PDF p.7", metadata={"generation_evidence_text": "\n".join([
                "BEP 环氧基与白炭黑硅羟基发生开环反应，多硫键参与硫化。",
                "指标 | Si-69 | BEP | 改善幅度 | tan δ @ 60°C | 0.12 | 0.08 | -33% | 指标 | Si-69 | BEP | 改善幅度 | tan δ @ 0°C | 0.35 | 0.40 | +14%",
                "BEP 不释放乙醇等 VOC 副产物。",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-essbr", chunk_id="essbr", qualified_id="thesis::Thesis-035",
            source_type="thesis", page="PDF p.98", metadata={"generation_evidence_text": "\n".join([
                "ESSBR 环氧基与白炭黑硅羟基发生开环反应，且不产生 VOC；ESSBR 用作大分子偶联剂。",
                "拉伸强度 | 不同复合材料 | 最高达到 22.8 MPa | 抗湿滑和低滚阻性能良好 | PDF p.98,L1,reported",
                "门尼黏度随环氧度由 54.2 升至 61.1；高环氧度 ESSBR 不能作为基体胶，仅适合作为偶联剂。",
            ])}, evidence_text="",
        ),
    ]

    answer, diagnostics = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="zh",
    )

    assert all(section in answer for section in ("共同点", "差异与证据角色", "适用边界"))
    assert all(value in answer for value in ("0.08", "0.40", "22.8 MPa", "仅适合作为偶联剂"))
    assert all(noise not in answer for noise in ("|", "reported", "PDF p.", "SYS-"))
    assert len(answer) < 900
    assert diagnostics["structure_used"] == "multi_document"


def test_minimal_renderer_aligns_single_essbr_claims_with_packet_facts() -> None:
    context = SimpleNamespace(
        query="Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
        query_plan=SimpleNamespace(
            request_facets=["benefits", "limitations"], required_fields=["拉伸强度"],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["benefits", "limitations"],
            "generation_request_facets": [
                "mechanism", "benefits", "limitations", "dynamic_performance",
            ],
            "document_facet_coverage": {
                "thesis::Thesis-035": {
                    "mechanism": True, "benefits": True, "limitations": True,
                }
            },
        },
    )
    item = SimpleNamespace(
        evidence_id="ev-essbr", chunk_id="essbr",
        qualified_id="thesis::Thesis-035", source_type="thesis", page="PDF p.98",
        metadata={"generation_evidence_text": "\n".join([
            "ESSBR 可部分替代 SSBR；其环氧基与白炭黑硅羟基反应，因此可作为大分子偶联剂。",
            "ESSBR 可作为传统 TESPD 的无 VOC 替代候选。",
            "ESSBR 复合材料拉伸强度最高达到 22.8 MPa，并兼具良好抗湿滑和低滚阻性能。",
            "门尼黏度随环氧度由 54.2 升至 61.1；高环氧度 ESSBR 仅适合作为偶联剂，不能作为基体胶。",
        ])},
        evidence_text="",
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="zh",
    )

    assert all(value in answer for value in (
        "部分替代 SSBR", "环氧基与白炭黑硅羟基反应", "传统 TESPD",
        "无 VOC", "22.8 MPa", "抗湿滑", "低滚阻", "54.2", "61.1",
    ))
    assert answer.count("22.8 MPa") == 1
    assert "开环反应且无 VOC" not in answer


def test_post_processing_preserves_visible_thesis_id_but_removes_internal_hash() -> None:
    generator = AnswerGenerator.__new__(AnswerGenerator)
    generator.locale = "zh"

    processed = generator._post_process_answer(
        "### THESIS-035\n- ESSBR reaches 22.8 MPa.\n### [THESIS-FDB583170EF8]",
        AnswerType.DIRECT,
    )

    assert "THESIS-035" in processed
    assert "THESIS-FDB583170EF8" not in processed
    assert "### 该学位论文" in processed


def test_single_patent_answer_keeps_primary_boundary_and_w1_balance() -> None:
    item = SimpleNamespace(
        evidence_id="ev-p026", chunk_id="p026", qualified_id="patent::Patent-026",
        source_type="patent", page=17, metadata={},
        evidence_text="\n".join([
            "实施例W1的G*@60°C为0.87 MPa，湿制动和干制动指数均为100；滚动阻力指数为100，优于C1的107.7。",
            "权利要求的G*@60°C范围为0.7-1.1 MPa。",
            "每100重量份橡胶含大于80 phr链内带胺官能团烷氧基硅烷的改性苯乙烯-丁二烯橡胶、0-20 phr额外二烯弹性体和80-150 phr无机填料。",
        ]),
    )
    context = SimpleNamespace(
        query="Patent-026 的胎面配方边界是什么，实施例 W1 是否改善制动与滚阻平衡？",
        query_plan=SimpleNamespace(request_facets=["dynamic_performance", "formulation_boundaries"], required_fields=[]),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["dynamic_performance", "formulation_boundaries"],
            "required_fields": [],
            "document_facet_coverage": {"patent::Patent-026": {"dynamic_performance": True, "formulation_boundaries": True}},
        },
    )

    answer, _ = render_minimal_sufficient_answer(context=context, evidence_items=[item], locale="zh")

    assert "大于80 phr" in answer
    assert "链内" in answer and "胺官能团" in answer
    assert all(value in answer for value in ("0.87", "100", "107.7"))


def test_minimal_renderer_preserves_scope_after_mooney_table_and_compacts_series() -> None:
    item = SimpleNamespace(
        evidence_id="ev-t035", chunk_id="t035", qualified_id="thesis::Thesis-035",
        source_type="thesis", page=None, metadata={},
        evidence_text=(
            "SYS-01:ESSBR 制备 | 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 | "
            "门尼粘度 | 不同环氧度 | SSBR2557 为 54.2,ESSBR 1% 为 54.7,3% 为 56.5,"
            "5% 为 58.8,7% 为 61.1,随环氧化程度增加明显提升 | 环氧化后门尼粘度升高 | "
            "PDF p.70,L1,reported; - **不可外推范围**:高环氧度丁苯橡胶不能作为基体胶,"
            "仅适合作为偶联剂使用"
        ),
    )
    context = SimpleNamespace(
        query="Thesis-035 如何评价 ESSBR 作为大分子偶联剂的局限？",
        query_plan=SimpleNamespace(request_facets=["limitations"], required_fields=["Mooney viscosity"]),
        context_selection_diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["limitations"],
            "required_fields": ["Mooney viscosity"],
            "document_facet_coverage": {"thesis::Thesis-035": {"limitations": True}},
        },
    )

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=[item], locale="zh",
    )

    assert "54.2" in answer and "61.1" in answer
    assert "不能作为基体胶" in answer and "仅适合作为偶联剂" in answer
    assert all(value not in answer for value in ("54.7", "56.5", "58.8", "reported", "PDF p."))


def test_three_distinct_interface_routes_do_not_claim_all_are_amino_routes() -> None:
    context = SimpleNamespace(
        query=(
            "综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、"
            "硅氧烷添加剂和卤代硅烷端封改善 SSBR/白炭黑界面的机理与量化效果。"
        ),
        query_plan=SimpleNamespace(
            request_facets=["mechanism", "quantitative_effect", "evidence_roles"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": [
                "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
            ],
            "required_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "evidence_roles"],
            "document_facet_coverage": {
                entity: {"mechanism": True, "quantitative_effect": True}
                for entity in (
                    "journal::Journal-071", "thesis::Thesis-038", "patent::Patent-001",
                )
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-j071", chunk_id="j071", qualified_id="journal::Journal-071",
            source_type="journal", page=None, metadata={},
            evidence_text="氨基与硅羟基形成氢键，聚集体由 200 nm 降至 90-125 nm。",
        ),
        SimpleNamespace(
            evidence_id="ev-t038", chunk_id="t038", qualified_id="thesis::Thesis-038",
            source_type="thesis", page=None, metadata={},
            evidence_text=(
                "TMPB、VTPH、VTFS 的甲氧基与白炭黑反应。TMPB 接枝率 3.8% 时最佳；"
                "VTPH1 的 tanδ@0°C/60°C 为 0.877/0.079；VTFS3 磨耗 0.431 cm3，下降 47%。"
            ),
        ),
        SimpleNamespace(
            evidence_id="ev-p001", chunk_id="p001", qualified_id="patent::Patent-001",
            source_type="patent", page=None, metadata={},
            evidence_text="卤代硅烷端封 SSBR 后加入 3-10 wt% 白炭黑；tanδ@0°C/60°C 为 0.417/0.069。",
        ),
    ]

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="zh",
    )

    assert "都利用含氨基" not in answer
    assert "不同路线" in answer
    assert all(value in answer for value in ("3.8%", "0.877", "0.079", "0.431", "47%")), answer


def test_minimal_renderer_keeps_tunable_patent_examples_and_thesis_boundary() -> None:
    context = SimpleNamespace(
        query="Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？",
        query_plan=SimpleNamespace(
            request_facets=["preparation", "application", "evidence_roles"],
            required_fields=[],
        ),
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-002", "thesis::Thesis-035"],
            "required_request_facets": ["preparation", "application", "evidence_roles"],
            "generation_request_facets": [
                "preparation", "application", "quantitative_effect", "limitations", "evidence_roles",
            ],
            "document_facet_coverage": {
                "patent::Patent-002": {"preparation": True, "quantitative_effect": True},
                "thesis::Thesis-035": {
                    "application": True, "quantitative_effect": True, "limitations": True,
                },
            },
        },
    )
    items = [
        SimpleNamespace(
            evidence_id="ev-p002", chunk_id="p002", qualified_id="patent::Patent-002",
            source_type="patent", page="PDF p.4", metadata={"generation_evidence_text": "\n".join([
                "H2O2 与甲酸原位生成过氧甲酸，对 SSBR 双键进行环氧化。",
                "实施例1在 50°C 反应 2 h，环氧度为 32.68%。",
                "实施例2在 40°C 反应 2 h，环氧度为 14.73%。",
                "实施例3在 40°C 反应 2 h，环氧度为 6.87%。",
            ])}, evidence_text="",
        ),
        SimpleNamespace(
            evidence_id="ev-t035", chunk_id="t035", qualified_id="thesis::Thesis-035",
            source_type="thesis", page="PDF p.98", metadata={"generation_evidence_text": "\n".join([
                "ESSBR 作为无 VOC 大分子偶联剂用于白炭黑复合材料。",
                "复合材料拉伸强度最高达到 22.8 MPa。",
                "高环氧度会提高门尼黏度，ESSBR 不能作为基体胶，仅适合作为偶联剂。",
            ])}, evidence_text="",
        ),
    ]

    packets = build_document_evidence_packets(
        items,
        query=context.query,
        diagnostics=context.context_selection_diagnostics,
        locale="zh",
    )
    patent_packet = next(
        row["evidence_text"] for row in packets
        if row["qualified_id"] == "patent::Patent-002"
    )
    assert all(value in patent_packet for value in ("32.68%", "14.73%", "6.87%")), patent_packet

    answer, _ = render_minimal_sufficient_answer(
        context=context, evidence_items=items, locale="zh",
    )

    assert all(value in answer for value in ("32.68%", "14.73%", "6.87%", "22.8 MPa")), answer
    assert "仅适合作为偶联剂" in answer
    assert "Patent-002" in answer and "Thesis-035" in answer
    assert len(answer) < 1000


def test_reference_granularity_compaction_for_current_chinese_fact_clusters() -> None:
    packet = {"evidence_id": "ev", "member_evidence_ids": ["ev"]}
    patent_process = _natural_evidence_statement(
        "在氮气保护下加入环己烷、质量比为1:3~4的苯乙烯和丁二烯、双锂引发剂，"
        "50°C反应3小时后升温到65~75°C，加入卤代硅烷封端0.5~2小时；"
        "卤代硅烷与双锂引发剂摩尔比为0.5~5:1；加入3~10wt%纳米白炭黑，"
        "70~100°C回流2~5小时，脱除溶剂后于60~120°C反应0.5~6小时。",
        packet=packet,
        locale="zh",
    )
    assert all(value in patent_process for value in (
        "50°C", "3 小时", "65-75°C", "0.5-2 小时", "3-10 wt%",
        "70-100°C", "2-5 小时", "60-120°C", "0.5-6 小时",
    ))
    assert "1:3~4" not in patent_process and "0.5~5:1" not in patent_process

    poss_conditions = _natural_evidence_statement(
        "关键工艺条件:最佳条件:THF/Li摩尔比大于5,POSS/Li摩尔比等于1.1,"
        "反应温度60°C,反应时间50 min,封端剂不用稀释直接以粉末加入聚合液。",
        packet=packet,
        locale="zh",
    )
    poss_efficiency = _natural_evidence_statement(
        "封端前加入DPE(DPE/Li=1.2)，封端效率为75.3%，未加DPE易发生副反应；"
        "封端前加入PS，封端效率为63.8%，未加PS易发生副反应。",
        packet=packet,
        locale="zh",
    )
    assert all(value in poss_conditions for value in (
        "THF/Li > 5", "POSS/Li = 1.1", "60°C", "50 min", "直接以粉末",
    ))
    assert all(value in poss_efficiency for value in (
        "DPE/Li = 1.2", "75.3%", "PS", "63.8%", "抑制副反应",
    ))

    patent_claim = _natural_evidence_statement(
        "胎面组合物每100重量份橡胶包含大于80 phr链内具有胺官能团烷氧基硅烷部分的改性SBR，"
        "以及80 phr至150 phr无机增强填料。",
        packet=packet,
        locale="zh",
    )
    assert all(value in patent_claim for value in (
        "大于80 phr", "链内", "胺官能团", "烷氧基硅烷", "80-150 phr",
    ))
    assert "每100重量份" not in patent_claim

    thesis_packet = {
        "evidence_id": "ev",
        "member_evidence_ids": ["ev"],
        "evidence_text": "tanδ (0°C) | V4组 | 0.877。\nVTPH1(V4组):tanδ@60°C=0.079。",
    }
    vtph = _natural_evidence_statement(
        "tanδ (0°C) | V4组 | 0.877 | V4 > V5 (0.850)。",
        packet=thesis_packet,
        locale="zh",
    )
    assert "VTPH1" in vtph and "0°C/60°C" in vtph and "0.877/0.079" in vtph
    assert "0.850" not in vtph and "|" not in vtph


def test_chinese_amino_common_ground_recognizes_amine_wording() -> None:
    packets = [
        {"evidence_id": "ev-j", "qualified_id": "journal::Journal-071", "evidence_text": "氨基与白炭黑硅羟基形成氢键。"},
        {"evidence_id": "ev-p", "qualified_id": "patent::Patent-026", "evidence_text": "链内具有胺官能团的烷氧基硅烷改性SBR。"},
    ]
    line = _common_ground_line(
        packets,
        query="综合两种含氨基官能化路线如何作用于白炭黑体系。",
        locale="zh",
    )
    assert "这些路线都利用含氨基官能化" in line


def test_multidocument_generation_packets_compact_bep_and_patent_026_precision_noise() -> None:
    bep = SimpleNamespace(
        evidence_id="ev-bep", chunk_id="bep", qualified_id="journal::Journal-029",
        source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
            "环氧基开环与SiO2硅羟基反应 - 多硫键(-Sx-)参与硫化交联 / 指标 | Si-69 | BEP | 改善幅度 | tanδ@60°C | 0.12 | 0.08 | -33% | tanδ@0°C | 0.35 | 0.40 | +14%",
            "VOC-Free技术优势 - BEP不释放乙醇等挥发性副产物 - 符合环保法规 - 改善混炼车间空气质量",
        ])}, evidence_text="",
    )
    essbr = SimpleNamespace(
        evidence_id="ev-essbr", chunk_id="essbr", qualified_id="thesis::Thesis-035",
        source_type="thesis", page=None, metadata={"generation_evidence_text": "\n".join([
            "ESSBR环氧基与硅羟基开环反应且不产生VOC，用作大分子偶联剂。",
            "拉伸强度 | 不同样品 | 最高22.8 MPa | 良好抗湿滑和低滚阻 | PDF p.98,L1,reported",
            "门尼黏度由54.2升至61.1；高环氧度ESSBR不能作为基体胶，仅适合作为偶联剂。",
        ])}, evidence_text="",
    )
    packets = build_document_evidence_packets(
        [bep, essbr],
        query="请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。",
        diagnostics={
            "explicit_entities": ["journal::Journal-029", "thesis::Thesis-035"],
            "required_request_facets": ["mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "benefits", "limitations", "evidence_roles"],
        },
        locale="zh",
    )
    joined = "\n".join(row["evidence_text"] for row in packets)
    assert all(value in joined for value in ("0.08", "0.40", "22.8 MPa", "54.2", "61.1"))
    assert all(noise not in joined for noise in ("|", "PDF p.", "reported", "环保法规", "车间空气质量"))

    patent = SimpleNamespace(
        evidence_id="ev-p026", chunk_id="p026", qualified_id="patent::Patent-026",
        source_type="patent", page=None, metadata={"generation_evidence_text": "\n".join([
            "本发明胎面组合物基于每100重量份橡胶包含大于80 phr链内带胺官能团烷氧基硅烷的改性SBR、0-20 phr额外弹性体和80 phr至150 phr无机填料。",
            "实施例W1的G*@60°C为0.87 MPa，目标范围0.7-1.1 MPa，湿制动和干制动为100；滚动阻力指数100，优于C1的107.7。",
        ])}, evidence_text="",
    )
    journal = SimpleNamespace(
        evidence_id="ev-j071", chunk_id="j071", qualified_id="journal::Journal-071",
        source_type="journal", page=None, metadata={"generation_evidence_text": "\n".join([
            "通过活性阴离子聚合将含氨基DPE衍生物引入SSBR链中或链端，利用氨基与白炭黑羟基的氢键改善分散并提升综合性能。",
            "白炭黑聚集体由约200 nm降至90-125 nm，三维TXM和SEM均证实分散性提升。",
            "α-SSBR在0°C下tanδ较高，抗湿滑性更好。",
            "F-SSBR在60°C下tanδ降低，滚动阻力减小。",
        ])}, evidence_text="",
    )
    packets = build_document_evidence_packets(
        [journal, patent],
        query="请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供什么证据？",
        diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": ["mechanism", "quantitative_effect", "formulation_boundaries", "evidence_roles"],
        },
        locale="zh",
    )
    patent_text = next(row["evidence_text"] for row in packets if row["qualified_id"] == "patent::Patent-026")
    journal_text = next(row["evidence_text"] for row in packets if row["qualified_id"] == "journal::Journal-071")
    assert all(value in patent_text for value in ("大于80 phr", "80-150 phr", "0.87 MPa", "107.7"))
    assert all(noise not in patent_text for noise in ("每100重量份", "0-20 phr", "目标范围"))
    assert all(value in journal_text for value in ("链中或链端", "氢键", "200 nm", "90-125 nm", "0°C", "60°C"))
    assert all(noise not in journal_text for noise in ("综合性能", "三维TXM", "SEM"))


def test_multidocument_minimal_answer_keeps_all_route_defining_quantitative_facts() -> None:
    def item(evidence_id: str, qualified_id: str, source_type: str, text: str) -> SimpleNamespace:
        return SimpleNamespace(
            evidence_id=evidence_id,
            chunk_id=evidence_id,
            qualified_id=qualified_id,
            source_type=source_type,
            page=None,
            metadata={"generation_evidence_text": text},
            evidence_text=text,
        )

    items = [
        item(
            "ev-j071", "journal::Journal-071", "journal",
            "含氨基 DPE 衍生物被引入 SSBR 链中或链端，氨基与白炭黑硅羟基形成氢键。\n"
            "白炭黑聚集体由约 200 nm 降至 90-125 nm；同时测得 25.6 nm 结合胶层。",
        ),
        item(
            "ev-t038", "thesis::Thesis-038", "thesis",
            "TMPB、VTPH 和 VTFS 是含甲氧基的硅氧烷添加剂，可与白炭黑硅羟基作用。\n"
            "TMPB 在接枝率 3.8% 时综合性能最佳。\n"
            "VTPH1 的 0°C tanδ 为 0.877。\n"
            "VTPH1 的 60°C tanδ 为 0.079。\n"
            "VTFS3 的阿克隆磨耗体积为 0.431 cm3，较对照下降 47%。",
        ),
        item(
            "ev-p001", "patent::Patent-001", "patent",
            "端基官能化 SSBR 与 3-10 wt% 纳米白炭黑反应，使链端与填料结合。\n"
            "实施例 1 的 0°C tanδ 为 0.417，对照为 0.269。\n"
            "实施例 1 的 60°C tanδ 为 0.069，对照为 0.076。\n"
            "实施例 4 的 Payne 效应较低。\n实施例 2 拉伸强度为 17.6 MPa。",
        ),
    ]
    entities = [value.qualified_id for value in items]
    context = SimpleNamespace(
        query=(
            "综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线"
            "改善 SSBR/白炭黑界面的机理与量化效果。"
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

    answer, _ = render_minimal_sufficient_answer(context=context, evidence_items=items, locale="zh")

    assert all(value in answer for value in (
        "200 nm", "90-125 nm", "3.8%", "0.877", "0.079", "0.431", "47%", "3-10 wt%", "0.417", "0.069",
    )), answer
    assert all(noise not in answer for noise in ("25.6 nm", "Payne", "17.6 MPa")), answer
    assert all(answer.count(value) == 1 for value in ("0.877", "0.079", "0.431", "47%", "0.417", "0.069")), answer


def test_numeric_validator_accepts_compact_paired_tan_delta_temperatures() -> None:
    answer = "VTPH1 的 0°C/60°C tanδ 为 0.877/0.079。"
    packets = [{
        "evidence_text": (
            "VTPH1 的 0°C tanδ 为 0.877。\n"
            "VTPH1 的 60°C tanδ 为 0.079。"
        )
    }]

    assert validate_answer_against_packets(answer, packets)["valid"] is True


def test_numeric_validator_uses_the_same_generation_evidence_text_as_the_answer() -> None:
    packet = {
        "hit_chunk": "锚点分块仅说明硅氧烷官能化 SSBR。",
        "metadata": {
            "generation_evidence_text": (
                "VTPH1 的 0°C tanδ 为 0.877。\n"
                "VTPH1 的 60°C tanδ 为 0.079。"
            )
        },
    }

    result = validate_answer_against_packets(
        "VTPH1 的 0°C/60°C tanδ 为 0.877/0.079。",
        [packet],
    )

    assert result["valid"] is True


def test_generation_packet_recovers_required_subslots_from_same_canonical_document() -> None:
    journal = SimpleNamespace(
        evidence_id="ev-j071",
        chunk_id="j071",
        qualified_id="journal::Journal-071",
        source_type="journal",
        page=None,
        metadata={
            "generation_context": "accepted_localized_canonical_summary",
            "generation_evidence_text": "\n".join([
                "Amino-containing DPE groups hydrogen-bond to silica silanols.",
                "Silica aggregates decrease from about 200 nm to 90-125 nm.",
                "Journal-071 reports a lower tan delta at 60°C, indicating reduced rolling resistance.",
            ]),
        },
        evidence_text="\n".join([
            "Amino-containing DPE groups are introduced in-chain or at chain ends and hydrogen-bond to silica silanols.",
            "Silica aggregates decrease from about 200 nm to 90-125 nm.",
            "Journal-071 reports a higher tan delta at 0°C, indicating better wet grip.",
            "Journal-071 reports a lower tan delta at 60°C, indicating reduced rolling resistance.",
        ]),
    )
    thesis = SimpleNamespace(
        evidence_id="ev-t035",
        chunk_id="t035",
        qualified_id="thesis::Thesis-035",
        source_type="thesis",
        page=None,
        metadata={
            "generation_context": "accepted_localized_canonical_summary",
            "generation_evidence_text": "\n".join([
                "ESSBR epoxy groups ring-open with silica silanols without VOC emission.",
                "The ESSBR composite reaches a maximum tensile strength of 22.8 MPa.",
                "Mooney viscosity rises from 54.2 to 61.1; high-epoxy ESSBR cannot be matrix rubber.",
            ]),
        },
        evidence_text="\n".join([
            "ESSBR epoxy groups ring-open with silica silanols without VOC emission.",
            "ESSBR is a macromolecular coupling agent and a candidate to replace traditional TESPD.",
            "The ESSBR composite reaches a maximum tensile strength of 22.8 MPa.",
            "Mooney viscosity rises from 54.2 to 61.1; high-epoxy ESSBR is only a coupling agent and cannot be matrix rubber.",
        ]),
    )
    patent = SimpleNamespace(
        evidence_id="ev-p026",
        chunk_id="p026",
        qualified_id="patent::Patent-026",
        source_type="patent",
        page=None,
        metadata={
            "generation_evidence_text": (
                "Patent-026 claims 80-150 phr inorganic filler; "
                "W1 gives G*=0.87 MPa at 60°C."
            )
        },
        evidence_text="",
    )

    amino_packets = build_document_evidence_packets(
        [journal, patent],
        query=(
            "Synthesize the amino-functional routes in Journal-071 and Patent-026: "
            "how do they act in silica systems, and what evidence does each provide?"
        ),
        diagnostics={
            "explicit_entities": ["journal::Journal-071", "patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": [
                "mechanism", "dispersion", "dynamic_performance", "evidence_roles",
            ],
        },
        locale="en",
    )
    journal_text = next(
        row["evidence_text"] for row in amino_packets
        if row["qualified_id"] == "journal::Journal-071"
    )
    assert all(
        value in journal_text
        for value in ("in-chain or at chain ends", "0°C", "60°C")
    ), journal_text

    essbr_packet = build_document_evidence_packets(
        [thesis],
        query=(
            "How does Thesis-035 assess the benefits and limitations of ESSBR "
            "as a VOC-free macromolecular coupling agent?"
        ),
        diagnostics={
            "explicit_entities": ["thesis::Thesis-035"],
            "required_request_facets": ["benefits", "limitations"],
            "generation_request_facets": [
                "benefits", "limitations", "mechanism", "dynamic_performance",
            ],
        },
        locale="en",
    )[0]["evidence_text"]
    assert "replace traditional TESPD" in essbr_packet
    assert all(
        value in essbr_packet
        for value in ("22.8 MPa", "54.2", "61.1", "cannot be")
    )


def test_compact_synthesis_prompt_serializes_each_evidence_fact_once() -> None:
    from utils.prompt_templates import build_compact_evidence_synthesis_prompt

    evidence = (
        "## Document evidence: journal::Journal-071\n"
        "Aggregate size decreases from about 200 nm to 90-125 nm. [ev-j071]\n\n"
        "## Document evidence: patent::Patent-026\n"
        "W1 gives G* at 60°C of 0.87 MPa. [ev-p026]"
    )
    prompt = build_compact_evidence_synthesis_prompt(
        query="Synthesize the two routes.",
        structured_evidence_summary=evidence,
        question_type="cross_kb_synthesis",
        request_facets=["mechanism", "evidence_roles"],
        selected_evidence_ids=["ev-j071", "ev-p026"],
        locale="en",
    )

    assert prompt.count("200 nm to 90-125 nm") == 1
    assert prompt.count("0.87 MPa") == 1
    assert "Observed data ranges" not in prompt
    assert "Selected literature records" not in prompt


def test_synthesis_grounding_repair_does_not_make_a_second_model_call() -> None:
    source = (
        Path(__file__).resolve().parents[1] / "scripts" / "qa_engine.py"
    ).read_text(encoding="utf-8")
    synthesis = source.split("def _synthesize_v2", 1)[1].split(
        "def _design_formula_v2", 1
    )[0]

    assert synthesis.count("llm_client.chat(") == 1
    assert "deterministic_evidence_projection" in synthesis
    assert "render_answer_obligation_prompt(" not in synthesis
