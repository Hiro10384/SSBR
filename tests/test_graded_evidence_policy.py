from scripts.models import Candidate
from scripts.rag_search import RAGSearchEngine, SearchResult
from scripts.rag_v2.domain_ontology import entity_ids_in_text, entity_matches, resolve_scheme
from scripts.rag_v2.evidence_fusion import EvidenceFusion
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
from scripts.utils.display_language import contains_cjk, sanitize_english_markdown
from scripts.rag_v2.models import (
    EvidenceSufficiencyReport,
    PreparedChunk,
    RAGWorkflowRequest,
    SSBRFieldRecord,
)
from scripts.rag_v2.field_index import FIELD_INDEX_SCHEMA_VERSION, SSBRFieldIndex
from scripts.rag_v2.query_planner import SSBRQueryPlanner
from scripts.rag_v2.sufficiency import EvidenceSufficiencyEvaluator


FORMULA_CATEGORIES = {
    "structure_modification", "filler_coupling", "performance_metrics", "mechanism"
}


def _record(chunk_id, value, entity_id, condition="60 degC, 7% strain", category="performance_metrics"):
    return SSBRFieldRecord(
        chunk_id=chunk_id,
        qualified_id=f"journal::{chunk_id}",
        source_type="journal",
        metric_name="tan delta at 60 C",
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


def _candidate(chunk_id, entity_id, category):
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


def test_bilingual_aliases_and_family_matching():
    assert resolve_scheme("DPE-NMe2").entity_id == "functionalization:amino"
    assert resolve_scheme("ESSBR").entity_id == "functionalization:epoxy"
    assert resolve_scheme("Si69").entity_id == "coupling:tespt"
    assert entity_matches("coupling:tespt", "coupling:silane")


def test_silanol_or_surface_hydroxyl_does_not_confirm_hydroxyl_ssbr():
    epoxy_context = "Epoxy groups interact with silica surface silanol and hydroxyl groups."
    explicit_hydroxyl = "Hydroxyl-functionalized SSBR was evaluated with silica."
    assert "functionalization:hydroxyl" not in entity_ids_in_text(epoxy_context)
    assert "functionalization:hydroxyl" in entity_ids_in_text(explicit_hydroxyl)


def test_plan_uses_canonical_entities_and_formula_categories():
    planner = SSBRQueryPlanner()
    comparison = planner.plan(
        RAGWorkflowRequest(
            "Compare amino and ESSBR",
            "compare",
            6,
            constraints={"scheme_names": ["amino", "ESSBR"]},
        )
    )
    assert [item.entity_id for item in comparison.subqueries] == [
        "functionalization:amino",
        "functionalization:epoxy",
    ]
    formula = planner.plan(RAGWorkflowRequest("High wet grip and low rolling resistance", "design_formula", 8))
    assert {item.evidence_category for item in formula.subqueries} == {
        "structure_modification",
        "filler_coupling",
        "performance_metrics",
        "mechanism",
    }


def test_english_dedupe_keeps_multi_entity_and_category_provenance():
    engine = RAGSearchEngine(use_cache=False)
    first = SearchResult("SSBR-001", 0.9, "path", "high", chunk_id="chunk-1", metadata={
        "entity_ids": ["functionalization:amino"],
        "evidence_categories": ["structure_modification"],
        "subquery_ids": ["sq-a"],
    })
    second = SearchResult("SSBR-001", 0.8, "path", "high", chunk_id="chunk-1", metadata={
        "entity_ids": ["functionalization:epoxy"],
        "evidence_categories": ["performance_metrics"],
        "subquery_ids": ["sq-b"],
    })
    engine._merge_v2_provenance(first, second)
    assert set(first.metadata["entity_ids"]) == {"functionalization:amino", "functionalization:epoxy"}
    assert set(first.metadata["evidence_categories"]) == {"structure_modification", "performance_metrics"}
    assert set(first.metadata["subquery_ids"]) == {"sq-a", "sq-b"}


def test_context_scoped_conflicts_and_partial_formula_mode():
    planner = SSBRQueryPlanner()
    compare_plan = planner.plan(RAGWorkflowRequest(
        "Compare amino and epoxy", "compare", 8,
        constraints={"scheme_names": ["amino", "epoxy"]},
    ))
    amino = "functionalization:amino"
    epoxy = "functionalization:epoxy"
    candidates = [
        _candidate("a", amino, "performance_metrics"),
        _candidate("b", epoxy, "performance_metrics"),
        _candidate("c", amino, "performance_metrics"),
    ]
    records = [
        _record("a", "0.10", amino),
        _record("b", "0.20", epoxy),
        _record("c", "0.15", amino, condition="0 degC, 7% strain"),
    ]
    pool = EvidenceFusion().fuse(
        query_plan=compare_plan, ranked_results=candidates, field_records=records
    )
    assert pool.conflicts == []

    formula_plan = planner.plan(RAGWorkflowRequest("high wet grip formula", "design_formula", 8))
    formula_candidates = [
        _candidate("s", amino, "structure_modification"),
        _candidate("p", amino, "performance_metrics"),
    ]
    formula_records = [
        _record("s", "0.09", amino, category="structure_modification"),
        _record("p", "0.10", amino, category="performance_metrics"),
    ]
    report = EvidenceSufficiencyEvaluator().evaluate(
        formula_plan,
        EvidenceFusion().fuse(
            query_plan=formula_plan,
            ranked_results=formula_candidates,
            field_records=formula_records,
        ),
    )
    assert report.status == "partial"
    assert report.output_mode == "qualitative_formula"
    assert report.coverage["covered_count"] == 2


def test_field_hits_keep_same_source_qualitative_context():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest("Explain how amino-functionalized SSBR improves silica dispersion", "answer", 4)
    )
    candidate = _candidate("context", "functionalization:amino", "mechanism")
    candidate.content = candidate.evidence_view = (
        "Amino-functionalized SSBR improves filler dispersion through polymer-silica interaction."
    )
    record = _record("context", "0.10", "functionalization:amino")
    pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=[candidate], field_records=[record])
    qualitative = [item for item in pool.items if not item.metric_name]
    assert qualitative
    assert "improves filler dispersion" in qualitative[0].evidence_text
    assert not qualitative[0].numeric_evidence_eligible


def test_partial_presentations_remove_unsupported_certainty():
    class Result:
        metadata = {"entity_ids": ["functionalization:amino"]}
        evidence_view = "DPE-NMe2 amino-functionalized SSBR"
        content = evidence_view

    assert result_matches_entity(Result(), "amino")
    assert not result_matches_entity(Result(), "epoxy")

    report = EvidenceSufficiencyReport(
        status="partial",
        missing_requirements=[],
        allowed_answer_modes=["qualitative_formula"],
        blocked_claim_types=["unsupported_numeric_claims"],
        rationale="partial",
        coverage={"covered": ["structure_modification"], "missing": ["filler_coupling"]},
        output_mode="qualitative_formula",
    )

    class Formula:
        target_properties = {"wet_grip": "high"}
        recommended_functional_group = "amino"
        recommended_degree = "3.2%"
        recommended_filler = "80 phr silica"
        expected_performance = {"wet_grip": "12% higher"}
        warnings = []

    formula = sanitize_formula(Formula(), report, locale="en")
    assert formula.recommended_degree == "To be determined experimentally"
    assert formula.recommended_filler == "To be determined experimentally"

    class Table:
        summary = "A is globally superior."

    report.output_mode = "one_sided_comparison"
    report.coverage = {"missing": ["functionalization:epoxy"]}
    assert "globally superior" not in sanitize_comparison(Table(), report, locale="en").summary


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


def test_stale_index_categories_do_not_fake_full_formula_coverage():
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest("design high wet grip and low rolling resistance", "design_formula", 4)
    )
    evidence = "At 75 phr silica, tan delta at 60 C was measured for SSBR."
    candidate = Candidate(
        sample_id="journal::rolling", similarity=0.9, content=evidence,
        summary_path="", metadata={"query_evidence_categories": list(FORMULA_CATEGORIES)},
        chunk_id="rolling", evidence_view=evidence,
    )
    record = SSBRFieldRecord(
        chunk_id="rolling", qualified_id="journal::rolling", source_type="journal",
        metric_name="tan delta at 60 C", raw_value="0.10", normalized_value=0.10,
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


def test_in_situ_silica_is_classified_as_a_filler_strategy():
    inferred = infer_strategy_metadata(
        "In-situ silica was generated from a TEOS sol-gel precursor in SSBR."
    )
    assert inferred is not None
    assert inferred.entity_id == "filler:in_situ_silica"
    assert inferred.label("en") == "in-situ silica dispersion strategy"


def test_english_display_guard_removes_front_matter_and_cjk_residue():
    raw = """---
title: 中文题名
author: 张三
---
# English title

The SSBR/silica result is reported here.
备注：原始来源保留。
"""
    rendered = sanitize_english_markdown(raw)
    assert "English title" in rendered
    assert "SSBR/silica" in rendered
    assert not contains_cjk(rendered)
    assert "author:" not in rendered


def test_english_formula_guidance_is_actionable_and_traceable():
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
            "evidence_text": "TESPT was used in the reported SSBR/silica system.",
            "citation_key": "SSBR-001",
            "evidence_id": "ev-1",
            "metadata": {"document_title": "Silica coupling study", "source_type": "journal"},
        },
        {
            "entity_ids": ["functionalization:epoxy"],
            "evidence_categories": ["performance_metrics"],
            "evidence_text": "Wet-grip and rolling-resistance proxies were reported.",
            "citation_key": "SSBR-002",
            "evidence_id": "ev-2",
            "metadata": {"document_title": "Wet grip and rolling resistance study", "source_type": "journal"},
        },
    ]}
    text = qualitative_formula_guidance(report, pool, locale="en")
    assert "## Recommended Formulation and Evidence" in text
    assert "TESPT (Si69) coupling system" in text
    assert "## Experimental Validation Plan" in text
    assert "Silica coupling study" in text
    assert "SSBR-001" not in text and "ev-" not in text
    assert "structure_modification" not in text
    assert "formula_decision:" not in text
    assert not contains_cjk(text)


def test_english_recommendation_dependency_and_composition_semantics():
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

    text = recommendation_evidence_report({"status": "sufficient"}, pool, locale="en")

    assert "Epoxy functionalization" in text and "3.2 wt%" in text
    assert "Direct experimental support" in text
    assert "Styrene content" in text and "Polymer composition parameter" in text
    degree_row = next(line for line in text.splitlines() if "Functionalization degree" in line and line.startswith("|"))
    assert "35-40" not in degree_row
    assert not contains_cjk(text)


def test_english_recommendation_without_structure_evidence_uses_no_evidence_grade():
    pool = {"items": [{
        "evidence_id": "ev-filler",
        "entity_ids": ["coupling:tespt"],
        "evidence_categories": ["filler_coupling"],
        "evidence_text": "TESPT was used to improve silica dispersion.",
        "metadata": {"document_title": "Silica coupling study", "source_type": "journal"},
    }]}

    text = recommendation_evidence_report({"status": "partial"}, pool, locale="en")

    assert "No evidence-supported functional-group recommendation" in text
    assert "No evidence" in text
    assert "ev-" not in text and not contains_cjk(text)


def test_english_table_shaped_condition_is_not_rendered_as_applicability():
    item = {
        "evidence_id": "ev-epoxy-table-condition",
        "entity_ids": ["functionalization:epoxy"],
        "evidence_categories": ["performance_metrics"],
        "metric_name": "tensile_strength",
        "value": "18.5",
        "unit": "MPa",
        "condition": "| Tensile strength | 18.5 MPa | PDF p.7 | L2 | reported |",
        "condition_signature": "",
        "material_system": "",
        "numeric_evidence_eligible": True,
        "page": "7",
        "evidence_text": "Tensile strength was reported as 18.5 MPa.",
        "metadata": {"document_title": "Epoxy evidence", "source_type": "journal"},
    }
    text = comparison_evidence_report(
        {"items": [item]},
        ["Hydroxyl functionalization", "Epoxy functionalization"],
        locale="en",
    )

    assert "| PDF p.7 |" not in text
    assert "Analogous system or incompletely reported conditions" in text


def test_english_one_sided_comparison_is_readable_and_bounded():
    pool = {"items": [{
        "evidence_id": "ev-epoxy",
        "entity_ids": ["functionalization:epoxy"],
        "evidence_categories": ["performance_metrics"],
        "metric_name": "tensile_strength",
        "value": "20",
        "unit": "MPa",
        "condition": "25°C",
        "condition_signature": "25c",
        "material_system": "SSBR/silica",
        "numeric_evidence_eligible": True,
        "page": "7",
        "evidence_text": "Tensile strength was 20 MPa at 25°C.",
        "metadata": {"document_title": "Epoxy experiment", "source_type": "journal"},
    }]}

    text = comparison_evidence_report(
        pool, ["Hydroxyl functionalization", "Epoxy functionalization"], locale="en"
    )

    assert "20 MPa" in text
    assert "Single-scheme data only" in text
    assert "cannot show that Hydroxyl functionalization performs worse" in text
    assert "functionalization:" not in text and "ev-" not in text
    assert not contains_cjk(text)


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
