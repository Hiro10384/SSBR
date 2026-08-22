from scripts.rag_search import RAGSearchEngine, SearchResult
from scripts.models import Candidate
from scripts.rag_v2.domain_ontology import entity_ids_in_text, entity_matches, resolve_scheme
from scripts.rag_v2.evidence_fusion import EvidenceFusion
from scripts.rag_v2.models import PreparedChunk, RAGWorkflowRequest, SSBRFieldRecord
from scripts.rag_v2.field_index import FIELD_INDEX_SCHEMA_VERSION, SSBRFieldIndex
from scripts.rag_v2.query_planner import SSBRQueryPlanner
from scripts.rag_v2.sufficiency import EvidenceSufficiencyEvaluator
from scripts.rag_v2.graded_output import (
    comparison_traceability_table,
    comparison_evidence_report,
    ensure_comparison_evidence_table,
    evidence_bounded_fallback,
    qualitative_formula_guidance,
    recommendation_evidence_report,
    result_matches_entity,
    sanitize_comparison,
    sanitize_formula,
)
from scripts.rag_v2.strategy_metadata import infer_strategy_metadata
from demo.data_formatter import parse_summary_content
from scripts.rag_v2.models import EvidenceSufficiencyReport
from scripts.utils.evidence_packer import remove_unsupported_numeric_sentences


FORMULA_CATEGORIES = {
    "structure_modification", "filler_coupling", "performance_metrics", "mechanism"
}


def _record(
    chunk_id: str,
    value: str,
    *,
    entity_id: str,
    condition: str = "60 degC, 7% strain",
    category: str = "performance_metrics",
) -> SSBRFieldRecord:
    return SSBRFieldRecord(
        chunk_id=chunk_id,
        qualified_id=f"journal::{chunk_id}",
        source_type="journal",
        metric_name="tanδ@60℃",
        raw_value=value,
        normalized_value=float(value),
        unit=None,
        condition=condition,
        material_entity=entity_id,
        page="p. 7",
        evidence_text=f"{entity_id} reports tan delta at {condition}: {value}.",
        confidence=0.9,
        extractor_version="test",
        metadata={
            "entity_id": entity_id,
            "evidence_categories": [category],
            "material_system": "SSBR/silica",
            "formulation_id": "base-formula",
            "control_group": "unmodified SSBR",
        },
    )


def _candidate(chunk_id: str, entity_id: str, category: str) -> Candidate:
    return Candidate(
        sample_id=f"journal::{chunk_id}",
        similarity=0.9,
        content=f"Evidence for {entity_id} in an SSBR/silica compound.",
        summary_path="",
        metadata={
            "source_type": "journal",
            "entity_ids": [entity_id],
            "entity_labels": [entity_id],
            "entity_aliases": [entity_id],
            "evidence_categories": [category],
            "target_entities": [entity_id],
            "score_breakdown": {"final_score": 0.9},
        },
        chunk_id=chunk_id,
        evidence_view=f"Evidence for {entity_id} in an SSBR/silica compound.",
    )


def test_bilingual_scheme_aliases_resolve_to_canonical_entities():
    amino = resolve_scheme("DPE-NMe2 氨基官能化")
    epoxy = resolve_scheme("ESSBR")
    tespt = resolve_scheme("Si69")
    silane = resolve_scheme("硅烷偶联剂")

    assert amino.entity_id == "functionalization:amino"
    assert epoxy.entity_id == "functionalization:epoxy"
    assert tespt.entity_id == "coupling:tespt"
    assert silane.entity_id == "coupling:silane"
    assert entity_matches(tespt.entity_id, silane.entity_id)


def test_silica_surface_hydroxyl_is_not_polymer_hydroxyl_functionalization():
    epoxy_context = "环氧基团与白炭黑表面硅羟基相互作用，改善填料分散。"
    explicit_hydroxyl = "羟基官能化 SSBR 用于白炭黑复合材料。"
    assert "functionalization:hydroxyl" not in entity_ids_in_text(epoxy_context)
    assert "functionalization:hydroxyl" in entity_ids_in_text(explicit_hydroxyl)


def test_query_plan_carries_canonical_comparison_entities_and_formula_categories():
    planner = SSBRQueryPlanner()
    comparison = planner.plan(
        RAGWorkflowRequest(
            "对比氨基官能化和ESSBR",
            "compare",
            6,
            constraints={"scheme_names": ["氨基官能化", "ESSBR"]},
        )
    )
    assert [item.entity_id for item in comparison.subqueries].count(
        "functionalization:amino"
    ) == 11
    assert [item.entity_id for item in comparison.subqueries].count(
        "functionalization:epoxy"
    ) == 11
    assert {item.evidence_category for item in comparison.subqueries} == {
        "mechanism",
        "performance_metrics",
    }
    assert all(item.entity_aliases for item in comparison.subqueries)

    formula = planner.plan(
        RAGWorkflowRequest("高湿抓、低滚阻配方", "design_formula", 8)
    )
    assert {item.evidence_category for item in formula.subqueries} == {
        "structure_modification",
        "filler_coupling",
        "performance_metrics",
        "mechanism",
    }


def test_result_provenance_merge_keeps_all_entities_and_categories():
    engine = RAGSearchEngine(use_cache=False)
    first = SearchResult(
        "SSBR-001",
        0.9,
        "path",
        "high",
        chunk_id="chunk-1",
        metadata={
            "target_entities": ["functionalization:amino"],
            "evidence_categories": ["structure_modification"],
            "subquery_ids": ["sq-a"],
        },
    )
    second = SearchResult(
        "SSBR-001",
        0.8,
        "path",
        "high",
        chunk_id="chunk-1",
        metadata={
            "target_entities": ["functionalization:epoxy"],
            "evidence_categories": ["performance_metrics"],
            "subquery_ids": ["sq-b"],
        },
    )

    engine._merge_result_provenance(first, second)

    assert set(first.metadata["target_entities"]) == {
        "functionalization:amino",
        "functionalization:epoxy",
    }
    assert set(first.metadata["evidence_categories"]) == {
        "structure_modification",
        "performance_metrics",
    }
    assert set(first.metadata["subquery_ids"]) == {"sq-a", "sq-b"}


def test_conflicts_are_scoped_by_entity_and_test_condition():
    planner = SSBRQueryPlanner()
    plan = planner.plan(
        RAGWorkflowRequest(
            "Compare amino and epoxy functionalization",
            "compare",
            8,
            constraints={"scheme_names": ["amino", "epoxy"]},
        )
    )
    amino = "functionalization:amino"
    epoxy = "functionalization:epoxy"
    candidates = [
        _candidate("chunk-a", amino, "performance_metrics"),
        _candidate("chunk-b", epoxy, "performance_metrics"),
        _candidate("chunk-c", amino, "performance_metrics"),
    ]
    records = [
        _record("chunk-a", "0.10", entity_id=amino),
        _record("chunk-b", "0.20", entity_id=epoxy),
        _record("chunk-c", "0.15", entity_id=amino, condition="0 degC, 7% strain"),
    ]

    pool = EvidenceFusion().fuse(
        query_plan=plan, ranked_results=candidates, field_records=records
    )

    assert pool.conflicts == []

    same_context = records + [
        _record("chunk-d", "0.30", entity_id=amino),
    ]
    pool = EvidenceFusion().fuse(
        query_plan=plan,
        ranked_results=candidates + [_candidate("chunk-d", amino, "performance_metrics")],
        field_records=same_context,
    )
    assert len(pool.conflicts) == 1
    assert pool.conflicts[0]["entity_id"] == amino
    assert pool.conflicts[0]["condition_signature"]


def test_field_hits_keep_same_source_qualitative_context():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest("解释氨基官能化改善白炭黑分散的机理", "answer", 4)
    )
    candidate = _candidate("context", "functionalization:amino", "mechanism")
    candidate.content = candidate.evidence_view = (
        "氨基官能化 SSBR 通过聚合物-白炭黑界面相互作用改善填料分散。"
    )
    record = _record("context", "0.10", entity_id="functionalization:amino")
    pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=[candidate], field_records=[record])
    qualitative = [item for item in pool.items if not item.metric_name]
    assert qualitative
    assert "改善填料分散" in qualitative[0].evidence_text
    assert not qualitative[0].numeric_evidence_eligible


def test_partial_formula_evidence_uses_graded_output_instead_of_global_block():
    planner = SSBRQueryPlanner()
    plan = planner.plan(
        RAGWorkflowRequest("High wet grip and low rolling resistance", "design_formula", 8)
    )
    candidates = [
        _candidate("chunk-structure", "functionalization:amino", "structure_modification"),
        _candidate("chunk-performance", "functionalization:amino", "performance_metrics"),
    ]
    records = [
        _record(
            "chunk-structure",
            "0.09",
            entity_id="functionalization:amino",
            category="structure_modification",
        ),
        _record(
            "chunk-performance",
            "0.10",
            entity_id="functionalization:amino",
            category="performance_metrics",
        ),
    ]
    pool = EvidenceFusion().fuse(
        query_plan=plan, ranked_results=candidates, field_records=records
    )

    report = EvidenceSufficiencyEvaluator().evaluate(plan, pool)

    assert report.status == "partial"
    assert report.output_mode == "qualitative_formula"
    assert report.coverage["covered_count"] == 2
    assert "qualitative_formula" in report.allowed_answer_modes
    assert "all" not in report.blocked_claim_types


def test_ranked_result_matches_normalized_comparison_entity():
    class Result:
        metadata = {"entity_ids": ["functionalization:amino"]}
        evidence_view = "DPE-NMe2 amino-functionalized SSBR"
        content = evidence_view

    assert result_matches_entity(Result(), "amino functionalization")
    assert not result_matches_entity(Result(), "epoxidized SSBR")


def test_query_provenance_alone_does_not_confirm_comparison_entity():
    class Result:
        metadata = {
            "entity_ids": ["functionalization:amino"],
            "query_entity_ids": ["functionalization:amino"],
        }
        evidence_view = "Epoxidized SSBR improves silica dispersion."
        content = evidence_view

    assert not result_matches_entity(Result(), "amino functionalization")
    assert result_matches_entity(Result(), "epoxidized SSBR")


def test_flat_aliases_do_not_cross_confirm_comparison_arms():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            "compare amino-functionalized and epoxidized SSBR",
            "compare",
            4,
            constraints={"scheme_names": ["amino-functionalized SSBR", "epoxidized SSBR"]},
        )
    )
    candidate = Candidate(
        sample_id="journal::epoxy-only",
        similarity=0.9,
        content="ESSBR improves silica dispersion and reduces the Payne effect.",
        summary_path="",
        metadata={
            "entity_ids": ["functionalization:amino", "functionalization:epoxy"],
            "query_entity_ids": ["functionalization:amino", "functionalization:epoxy"],
            "entity_aliases": ["amino", "ESSBR"],
        },
        chunk_id="epoxy-only",
        evidence_view="ESSBR improves silica dispersion and reduces the Payne effect.",
    )

    pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=[candidate], field_records=[])

    assert {entity for item in pool.items for entity in item.entity_ids} == {
        "functionalization:epoxy"
    }


def test_unrelated_items_do_not_trigger_comparison_llm_mode():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            "compare TESPT with no coupling agent",
            "compare",
            4,
            constraints={"scheme_names": ["TESPT", "no coupling agent"]},
        )
    )
    candidate = Candidate(
        sample_id="journal::unrelated",
        similarity=0.8,
        content="Hydroxyl-functionalized SSBR was investigated.",
        summary_path="",
        metadata={},
        chunk_id="unrelated",
        evidence_view="Hydroxyl-functionalized SSBR was investigated.",
    )
    pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=[candidate], field_records=[])

    report = EvidenceSufficiencyEvaluator().evaluate(plan, pool)

    assert report.status == "insufficient"
    assert report.output_mode == "no_evidence"
    assert report.blocked_claim_types == ["all"]
    text = evidence_bounded_fallback(report, pool, "Comparison", locale="en")
    assert "No qualified evidence was found" in text
    assert "Hydroxyl-functionalized" not in text


def test_query_category_alone_does_not_qualify_formula_coverage():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest("design a high wet-grip formula", "design_formula", 4)
    )
    candidate = Candidate(
        sample_id="journal::query-only",
        similarity=0.9,
        content="This document discusses publication history only.",
        summary_path="",
        metadata={
            "query_evidence_categories": ["filler_coupling"],
            "evidence_categories": ["filler_coupling"],
        },
        chunk_id="query-only",
        evidence_view="This document discusses publication history only.",
    )

    pool = EvidenceFusion().fuse(
        query_plan=plan, ranked_results=[candidate], field_records=[]
    )
    report = EvidenceSufficiencyEvaluator().evaluate(plan, pool)

    assert "filler_coupling" not in report.coverage["covered"]


def test_stale_index_category_labels_require_source_text_confirmation():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest("设计高湿抓低滚阻配方", "design_formula", 4)
    )
    evidence = "At 75 phr silica, tan delta at 60 C was measured for SSBR."
    candidate = Candidate(
        sample_id="journal::rolling", similarity=0.9, content=evidence,
        summary_path="", metadata={"query_evidence_categories": list(FORMULA_CATEGORIES)},
        chunk_id="rolling", evidence_view=evidence,
    )
    record = SSBRFieldRecord(
        chunk_id="rolling", qualified_id="journal::rolling", source_type="journal",
        metric_name="tanδ@60℃", raw_value="0.10", normalized_value=0.10,
        unit=None, condition="60 C", material_entity="SSBR/silica", page="p. 2",
        evidence_text=evidence, confidence=0.9, extractor_version="field-index-v2",
        metadata={"indexed_evidence_categories": list(FORMULA_CATEGORIES)},
    )
    pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=[candidate], field_records=[record])
    categories = {category for item in pool.items for category in item.evidence_categories}
    assert "filler_coupling" in categories
    assert "performance_metrics" in categories
    assert "structure_modification" not in categories
    assert "mechanism" not in categories


def test_empty_comparison_table_gets_traceable_evidence_rows():
    class Item:
        entity_ids = ["functionalization:amino"]
        metric_name = "Payne effect"
        evidence_categories = ["performance_metrics"]
        value = unit = condition = ""
        numeric_evidence_eligible = False
        evidence_text = "Amino-functionalized SSBR reduced filler networking."
        citation_key = "SSBR-001"
        qualified_id = "journal::SSBR-001"
        page = "p. 7"
        metadata = {
            "document_title": "Amino-functionalized SSBR study",
            "source_type": "journal",
        }

    class Pool:
        items = [Item()]

    enriched = ensure_comparison_evidence_table(
        "| Aspect | A | B |\n|---|---|---|",
        None,
        Pool(),
        ["amino-functionalized SSBR", "epoxidized SSBR"],
        locale="en",
    )
    assert "Evidence-Graded Comparison" in enriched
    assert "Amino-functionalized SSBR study" in enriched
    assert "p. 7" in enriched
    assert "SSBR-001" not in enriched


def test_filler_strategy_is_not_presented_as_unknown_functionalization():
    content = """---
document_id: EXT-TEST
---
# In-situ silica study

通过 TEOS 溶胶-凝胶路线在 SSBR 中原位生成白炭黑，并考察 TESPT 辅助分散。
"""
    inferred = infer_strategy_metadata(content)
    parsed = parse_summary_content(content)

    assert inferred is not None
    assert inferred.entity_id == "filler:in_situ_silica"
    assert parsed["functional_group"] == "原位白炭黑分散策略"
    assert parsed["strategy_type"] == "filler_strategy"
    assert "未知" not in parsed["reagent"]


def test_comparison_matrix_scopes_direct_and_qualitative_inference():
    items = [
        {
            "entity_ids": [entity],
            "metric_name": "tanδ@60℃",
            "value": value,
            "unit": "-",
            "normalized_unit": "dimensionless",
            "condition": "60℃，7% 应变",
            "condition_signature": "temperature=60c|strain=7%",
            "material_system": "SSBR/silica",
            "control_group": "unmodified SSBR",
            "numeric_evidence_eligible": True,
            "evidence_text": f"在 60℃、7% 应变下 tanδ 为 {value}。",
            "citation_key": source,
            "evidence_id": f"ev-{source}",
            "evidence_categories": ["performance_metrics"],
            "metadata": {
                "document_title": f"{entity} evidence study",
                "source_type": "journal",
            },
        }
        for entity, value, source in (
            ("functionalization:hydroxyl", "0.10", "SSBR-H"),
            ("functionalization:epoxy", "0.12", "SSBR-E"),
        )
    ]
    matrix = comparison_traceability_table(
        {"items": items}, ["羟基官能化", "环氧官能化"], locale="zh"
    )
    assert "同指标、同单位、同条件，可直接数值比较" in matrix
    assert "羟基官能化 evidence study" in matrix
    assert "环氧官能化 evidence study" in matrix
    assert "SSBR-H" not in matrix and "SSBR-E" not in matrix


def test_formula_guidance_converts_evidence_into_bounded_candidate_actions():
    report = {
        "output_mode": "qualitative_formula",
        "coverage": {
            "covered_count": 2,
            "required_count": 4,
            "covered": ["filler_coupling", "performance_metrics"],
            "missing": ["structure_modification", "mechanism"],
        },
    }
    pool = {"items": [
        {
            "entity_ids": ["coupling:tespt"],
            "evidence_categories": ["filler_coupling"],
            "evidence_text": "文献在所述 SSBR/白炭黑体系中采用 TESPT。",
            "citation_key": "SSBR-001",
            "evidence_id": "ev-1",
            "metadata": {"document_title": "白炭黑偶联研究", "source_type": "journal"},
        },
        {
            "entity_ids": ["functionalization:epoxy"],
            "evidence_categories": ["performance_metrics"],
            "evidence_text": "该体系报告了湿抓与滚阻代理指标。",
            "citation_key": "SSBR-002",
            "evidence_id": "ev-2",
            "metadata": {"document_title": "湿抓与滚阻研究", "source_type": "journal"},
        },
    ]}
    text = qualitative_formula_guidance(report, pool, locale="zh")
    assert "## 建议配方与证据" in text
    assert "TESPT（Si69）偶联体系" in text
    assert "## 实验验证方案" in text
    assert "待实验确定" in text
    assert "白炭黑偶联研究" in text
    assert "SSBR-001" not in text and "ev-" not in text
    assert "structure_modification" not in text and "mechanism" not in text


def test_partial_formula_sanitizes_unsupported_parameters():
    class Formula:
        target_properties = {"wet_grip": "high"}
        recommended_functional_group = "amino"
        recommended_degree = "3.2%"
        recommended_filler = "silica/TESPT 80 phr"
        expected_performance = {"wet_grip": "12% higher"}
        warnings = []

    report = EvidenceSufficiencyReport(
        status="partial",
        missing_requirements=[],
        allowed_answer_modes=["qualitative_formula"],
        blocked_claim_types=["unsupported_numeric_claims"],
        rationale="partial",
        coverage={
            "covered": ["structure_modification", "performance_metrics"],
            "missing": ["filler_coupling", "mechanism"],
        },
        output_mode="qualitative_formula",
    )
    formula = sanitize_formula(Formula(), report, locale="zh")

    assert formula.recommended_functional_group == "待实验确定"
    assert formula.recommended_degree == "待实验确定"
    assert formula.recommended_filler == "待实验确定"
    assert formula.expected_performance == {
        "wet_grip": "定性改善方向有文献证据，改善幅度待实验确定"
    }
    assert formula.warnings


def test_recommendation_without_structure_evidence_blocks_dependent_fields():
    report = {"status": "partial", "coverage": {"ratio": 0.5}}
    pool = {"items": [{
        "evidence_id": "ev-filler",
        "entity_ids": ["coupling:tespt"],
        "evidence_categories": ["filler_coupling"],
        "evidence_text": "TESPT was used to improve silica dispersion.",
        "metadata": {"document_title": "Silica coupling study", "source_type": "journal"},
    }]}

    text = recommendation_evidence_report(report, pool, locale="zh")

    assert "暂无可支持的官能团推荐" in text
    assert "不代表聚合物官能团" in text
    assert "官能化程度" in text and "待实验确定" in text
    assert "无证据" in text
    assert "EXT-" not in text and "ev-" not in text


def test_weak_structure_evidence_becomes_candidate_with_validation_warning():
    pool = {"items": [{
        "evidence_id": "ev-weak",
        "entity_ids": ["functionalization:epoxy"],
        "evidence_categories": ["structure_modification"],
        "evidence_text": "Epoxy-functionalized SSBR may improve polymer-filler interaction.",
        "metadata": {"document_title": "Related epoxy mechanism study", "source_type": "journal"},
    }]}

    text = recommendation_evidence_report({"status": "partial"}, pool, locale="zh")

    assert "环氧官能化" in text
    assert "候选推荐" in text
    assert "仍需实验验证" in text


def test_direct_functionalization_degree_is_recommended_but_styrene_is_composition():
    pool = {"items": [
        {
            "evidence_id": "ev-degree",
            "entity_ids": ["functionalization:epoxy"],
            "evidence_categories": ["structure_modification"],
            "metric_name": "functionalization_degree",
            "value": "3.2",
            "unit": "wt%",
            "condition": "SSBR/silica, 25°C",
            "condition_signature": "temperature=25c",
            "material_system": "SSBR/silica",
            "numeric_evidence_eligible": True,
            "page": "12",
            "evidence_text": "Epoxy-functionalized SSBR at 3.2 wt% was tested directly.",
            "metadata": {"document_title": "Direct epoxy experiment", "source_type": "journal"},
        },
        {
            "evidence_id": "ev-styrene",
            "evidence_categories": ["structure_modification"],
            "metric_name": "styrene_content",
            "value": "35-40",
            "unit": "%",
            "numeric_evidence_eligible": True,
            "evidence_text": "The SSBR styrene content was 35-40%.",
            "metadata": {"document_title": "SSBR composition study", "source_type": "journal"},
        },
    ]}

    text = recommendation_evidence_report({"status": "sufficient"}, pool, locale="zh")

    assert "环氧官能化" in text and "3.2 wt%" in text
    assert "具有直接实验支持" in text
    assert "苯乙烯含量" in text and "聚合物组成参数" in text
    degree_row = next(line for line in text.splitlines() if "官能化程度" in line and line.startswith("|"))
    assert "35-40" not in degree_row


def _comparison_item(entity, value, condition, title, *, metric="tensile_strength", numeric=True):
    return {
        "evidence_id": f"ev-{entity}-{value}",
        "entity_ids": [entity],
        "evidence_categories": ["performance_metrics"],
        "metric_name": metric,
        "value": value,
        "unit": "MPa" if metric == "tensile_strength" else "-",
        "condition": condition,
        "condition_signature": condition.lower().replace(" ", ""),
        "material_system": "SSBR/silica",
        "control_group": "unmodified SSBR",
        "numeric_evidence_eligible": numeric,
        "page": "7",
        "evidence_text": f"The reported {metric} result was {value} under {condition}.",
        "score_breakdown": {"final_score": 0.9},
        "metadata": {"document_title": title, "source_type": "journal"},
    }


def test_table_shaped_condition_metadata_is_not_rendered_as_an_applicability_condition():
    item = _comparison_item(
        "functionalization:epoxy",
        "18.5",
        "| Tensile strength | 18.5 MPa | PDF p.7 | L2 | reported |",
        "Epoxy evidence",
    )
    item["condition_signature"] = ""
    text = comparison_evidence_report(
        {"items": [item]},
        ["羟基官能化", "环氧官能化"],
        locale="zh",
    )

    assert "| PDF p.7 |" not in text
    assert "适用条件：** SSBR/silica" in text


def test_evidence_comparison_directly_compares_only_matched_conditions():
    pool = {"items": [
        _comparison_item("functionalization:hydroxyl", "18", "25°C", "Hydroxyl experiment"),
        _comparison_item("functionalization:epoxy", "20", "25°C", "Epoxy experiment"),
    ]}

    text = comparison_evidence_report(pool, ["羟基官能化", "环氧官能化"], locale="zh")

    assert "可直接比较" in text
    assert "当前证据支持环氧官能化在拉伸强度指标上的方向" in text
    assert "优势方" not in text


def test_evidence_comparison_keeps_one_sided_value_without_declaring_other_worse():
    pool = {"items": [
        _comparison_item("functionalization:epoxy", "20", "25°C", "Epoxy experiment"),
    ]}

    text = comparison_evidence_report(pool, ["羟基官能化", "环氧官能化"], locale="zh")

    assert "20 MPa" in text
    assert "仅有单方案数据" in text
    assert "无法据此判断羟基官能化性能更差" in text


def test_evidence_comparison_marks_mismatched_conditions_and_qualitative_trends():
    pool = {"items": [
        _comparison_item("functionalization:hydroxyl", "18", "23°C", "Hydroxyl experiment"),
        _comparison_item("functionalization:epoxy", "20", "100°C", "Epoxy experiment"),
        _comparison_item(
            "functionalization:hydroxyl", "reduced", "reported system", "Hydroxyl Payne study",
            metric="payne_effect", numeric=False,
        ),
        _comparison_item(
            "functionalization:epoxy", "reduced", "reported system", "Epoxy Payne study",
            metric="payne_effect", numeric=False,
        ),
    ]}

    text = comparison_evidence_report(pool, ["羟基官能化", "环氧官能化"], locale="zh")

    assert "测试条件不一致，无法直接比较" in text
    assert "Payne效应" in text and "仅有定性趋势" in text
    assert "functionalization:" not in text and "payne_effect" not in text
    assert "ev-" not in text


def test_comparison_report_excludes_ambiguous_multi_arm_evidence_and_raw_references():
    ambiguous = _comparison_item(
        "functionalization:hydroxyl",
        "reported",
        "reported system",
        "Ambiguous review page",
        metric="glass_transition_temperature",
        numeric=False,
    )
    ambiguous["entity_ids"] = [
        "functionalization:hydroxyl",
        "functionalization:epoxy",
    ]
    ambiguous["evidence_text"] = (
        "7 References [25] A. Author et al. Journal 2020. "
        "[26] B. Author et al. Journal 2021."
    )
    epoxy = _comparison_item(
        "functionalization:epoxy",
        "reduced",
        "reported system",
        "Epoxy Payne evidence",
        metric="payne_effect",
        numeric=False,
    )
    epoxy["evidence_text"] = (
        "References [8] Example citation. "
        "Epoxidation improved interaction on the with silica nanoparticles and reduced the Payne effect."
    )

    text = comparison_evidence_report(
        {"items": [ambiguous, epoxy]},
        ["羟基官能化", "环氧官能化"],
        locale="zh",
    )

    assert "已排除 1 条无法唯一归属" in text
    assert "A. Author et al." not in text
    assert "Epoxidation improved interaction on the silica nanoparticles" in text
    assert "on the with" not in text
    assert "##### 玻璃化转变温度" not in text
    assert "| 指标 |" not in text


def test_comparison_report_does_not_infer_metrics_from_unstructured_abstract_keywords():
    item = _comparison_item(
        "functionalization:epoxy",
        "reported",
        "reported system",
        "Broad review",
        metric="",
        numeric=False,
    )
    item["evidence_text"] = (
        "This review mentions Tg, tan delta at 60 C, Payne effect and tensile strength. "
        "Epoxidation improved interaction with silica in the reported system."
    )

    text = comparison_evidence_report(
        {"items": [item]},
        ["羟基官能化", "环氧官能化"],
        locale="zh",
    )

    assert "##### 定性证据" in text
    assert "##### 玻璃化转变温度" not in text
    assert "##### 60℃损耗因子" not in text
    assert "##### Payne效应" not in text


def test_comparison_report_never_uses_article_header_as_a_finding():
    item = _comparison_item(
        "functionalization:epoxy",
        "reported",
        "reported system",
        "Epoxy study",
        metric="",
        numeric=False,
    )
    item["value"] = "7"
    item["unit"] = None
    item["numeric_evidence_eligible"] = True
    item["evidence_text"] = (
        "Industrial & Engineering Chemistry Research pubs.acs.org/IECR Article Figure 1. "
        "Schematic diagram of the modification mechanism and interaction with silica."
    )

    text = comparison_evidence_report(
        {"items": [item]},
        ["羟基官能化", "环氧官能化"],
        locale="zh",
    )

    assert "pubs.acs.org" not in text
    assert "Schematic diagram" not in text
    assert "未抽取到可核验的指标级结果" in text
    assert "证据摘录" in text


def test_english_comparison_uses_vertical_decision_first_structure():
    pool = {"items": [
        _comparison_item("functionalization:hydroxyl", "18", "25°C", "Hydroxyl experiment"),
        _comparison_item("functionalization:epoxy", "20", "25°C", "Epoxy experiment"),
    ]}

    text = comparison_evidence_report(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
        locale="en",
    )

    assert "#### Decision Summary" in text
    assert "#### Metric-Level Evidence" in text
    assert "##### Tensile strength" in text
    assert "Direct comparison is valid" in text
    assert "| Metric |" not in text


def test_partial_comparison_cannot_claim_global_superiority():
    class Table:
        summary = "A is globally superior to B."

    report = EvidenceSufficiencyReport(
        status="partial",
        missing_requirements=[],
        allowed_answer_modes=["one_sided_comparison"],
        blocked_claim_types=["comparative_superiority_for_missing_sides"],
        rationale="partial",
        coverage={"missing": ["functionalization:epoxy"]},
        output_mode="one_sided_comparison",
    )
    table = sanitize_comparison(Table(), report, locale="en")

    assert "globally superior" not in table.summary
    assert "Epoxy functionalization" in table.summary
    assert "functionalization:epoxy" not in table.summary


def test_numeric_validation_removes_only_unsupported_sentence():
    text = "The mechanism is supported. Tensile strength is 99.9 MPa. Dispersion improves."
    cleaned = remove_unsupported_numeric_sentences(text, ["99.9 MPa"])

    assert "mechanism is supported" in cleaned
    assert "99.9 MPa" not in cleaned
    assert "Dispersion improves" in cleaned


def test_field_index_v2_persists_normalized_metadata_and_backup(tmp_path):
    chunk = PreparedChunk(
        chunk_id="chunk-index-v2",
        source_type="journal",
        source_file="paper.md",
        qualified_id="SSBR-INDEX-V2",
        document_title="Indexed evidence",
        section_path=["Results"],
        content=(
            "Amino-functionalized SSBR with silica and TESPT showed improved dispersion. "
            "The tensile strength was 18 MPa at 25 degC."
        ),
        content_hash="hash-v2",
    )
    path = tmp_path / "field.sqlite"
    index = SSBRFieldIndex(path)
    assert index.build([chunk], manifest_signature="sig-a", force=True) > 0
    assert index.index_versions()["schema_version"] == FIELD_INDEX_SCHEMA_VERSION
    records = index.search("tensile strength", required_fields=["tensile strength"])
    assert records
    metadata = records[0].metadata
    assert "functionalization:amino" in metadata["entity_ids"]
    assert "functionalization:amino" in metadata["indexed_entity_ids"]
    assert "performance_metrics" in metadata["evidence_categories"]
    assert "performance_metrics" in metadata["indexed_evidence_categories"]
    assert metadata["material_system"]
    assert metadata["formulation_id"] == "SSBR-INDEX-V2"
    assert "condition_signature" in metadata

    assert index.build([chunk], manifest_signature="sig-b", force=True) > 0
    assert path.with_name(path.name + ".backup").exists()
