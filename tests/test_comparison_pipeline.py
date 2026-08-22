from __future__ import annotations

import json
import inspect
import sys
from dataclasses import dataclass, field
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from rag_v2.comparison_analysis import (
    ComparisonClaim,
    assess_comparison_source_identity,
    build_comparison_analysis,
    build_comparison_claim_prompt,
    comparison_claim_cache_key,
    comparison_pipeline_enabled,
    evidence_supports_comparison_arm,
    load_comparison_claim_cache,
    render_comparison_analysis,
    rich_comparison_matrix_enabled,
    store_comparison_claim_cache,
    validate_comparison_claims,
)
import rag_v2.comparison_analysis as comparison_analysis_module
from rag_v2.models import RAGWorkflowRequest
from rag_v2.models import SSBRFieldRecord
from rag_v2.evidence_fusion import EvidenceFusion
from rag_v2.query_planner import SSBRQueryPlanner
from rag_v2.workflow import (
    select_comparison_ranked_results,
    select_comparison_result_sets,
)


HYDROXYL = "functionalization:hydroxyl"
EPOXY = "functionalization:epoxy"


@dataclass
class FakeResult:
    sample_id: str
    content: str
    metadata: dict
    source_type: str = "journal"
    chunk_id: str = ""
    document_title: str = ""
    similarity: float = 0.8
    quality_score: float = 0.8
    final_score: float = 0.8

    @property
    def qualified_id(self) -> str:
        return f"{self.source_type}::{self.sample_id}"


def _plan():
    return SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="compare hydroxyl functionalization vs epoxy functionalization",
            original_query="compare hydroxyl functionalization vs epoxy functionalization",
            task_type="compare",
            top_k=10,
            constraints={
                "scheme_names": ["hydroxyl functionalization", "epoxy functionalization"],
                "top_k_per_scheme": 5,
            },
        )
    )


def test_comparison_planner_builds_isolated_scheme_by_metric_profiles() -> None:
    plan = _plan()

    hydroxyl = [item for item in plan.subqueries if item.entity_id == HYDROXYL]
    epoxy = [item for item in plan.subqueries if item.entity_id == EPOXY]
    assert len(hydroxyl) == len(epoxy) == 11
    assert all("epoxy" not in item.query.lower() for item in hydroxyl)
    assert all("hydroxyl" not in item.query.lower() for item in epoxy)
    assert {item.comparison_metric for item in hydroxyl} == {
        "",
        "functionalization_degree",
        "tensile_strength",
        "elongation_at_break",
        "glass_transition_temperature",
        "tan_delta_0c",
        "tan_delta_60c",
        "payne_effect",
        "mixing_cure",
        "bound_rubber",
        "voc",
    }
    tensile = next(item for item in hydroxyl if item.comparison_metric == "tensile_strength")
    assert tensile.required_fields == ["tensile strength"]
    assert tensile.comparison_dimension == "mechanical"
    assert "tensile strength" in plan.required_fields
    assert "Payne effect" in plan.required_fields
    assert plan.retrieval_policy.candidate_pool_size == 120
    assert plan.retrieval_policy.dense_top_k == 48


def test_hydroxyl_requires_a_polymer_subject_not_bare_silica_silanol() -> None:
    assert evidence_supports_comparison_arm(
        "Hydroxyl-terminated SSBR improves silica dispersion through hydrogen bonding.",
        HYDROXYL,
    )
    assert evidence_supports_comparison_arm(
        "HTSSBR was synthesized by anionic polymerization and used as the soft segment.",
        HYDROXYL,
    )
    assert not evidence_supports_comparison_arm(
        "The silanol and hydroxyl groups on the silica surface react with a silane.",
        HYDROXYL,
    )
    assert not evidence_supports_comparison_arm(
        "Ethylene glycol hydroxyl groups interact with silica in a natural-rubber compound.",
        HYDROXYL,
    )


def test_query_arm_tag_alone_does_not_prove_scheme_attribution() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-query-only",
                HYDROXYL,
                "Silica surface silanol groups interact with the rubber matrix.",
            )
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )

    assert analysis.coverage_by_scheme[HYDROXYL]["evidence_count"] == 0
    assert analysis.excluded_evidence_count == 1


def test_comparison_field_evidence_inherits_arm_only_from_same_local_chunk() -> None:
    plan = _plan()
    result = FakeResult(
        sample_id="hydroxyl-study",
        chunk_id="hydroxyl-study::p6",
        content=(
            "In this study, hydroxyl-terminated SSBR (HTSSBR) was prepared as the soft segment. "
            "The tensile strength increased relative to the control."
        ),
        metadata={
            "query_type": "comparison",
            "comparison_arm": HYDROXYL,
            "entity_ids": [HYDROXYL],
            "query_entity_ids": [HYDROXYL],
            "document_title": "A high-performance tire elastomer",
        },
    )
    record = SSBRFieldRecord(
        chunk_id=result.chunk_id,
        qualified_id="hydroxyl-study",
        source_type="journal",
        metric_name="tensile strength",
        raw_value="",
        normalized_value=None,
        unit=None,
        condition=None,
        material_entity=None,
        page="PDF p.6",
        evidence_text="The tensile strength increased relative to the control.",
        confidence=0.9,
        extractor_version="test",
        numeric_evidence_eligible=False,
        source_file="",
        document_title="A high-performance tire elastomer",
        metadata={},
    )

    pool = EvidenceFusion().fuse(
        query_plan=plan,
        ranked_results=[result],
        field_records=[record],
    )

    tensile = next(item for item in pool.items if item.metric_name == "tensile strength")
    assert tensile.entity_ids == [HYDROXYL]


def test_generic_metric_in_multi_functionalization_context_is_not_assigned_to_one_arm() -> None:
    plan = _plan()
    result = FakeResult(
        sample_id="multi-functionalization-study",
        chunk_id="multi-functionalization-study::p8",
        content=(
            "This study prepared hydroxyl-functionalized SSBR and carboxyl-functionalized SSBR. "
            "The tensile strength increased relative to the control."
        ),
        metadata={
            "query_type": "comparison",
            "comparison_arm": HYDROXYL,
            "entity_ids": [HYDROXYL, "functionalization:carboxyl"],
            "query_entity_ids": [HYDROXYL],
            "document_title": "Multiple functionalization routes for SSBR",
        },
    )
    record = SSBRFieldRecord(
        chunk_id=result.chunk_id,
        qualified_id="multi-functionalization-study",
        source_type="journal",
        metric_name="tensile strength",
        raw_value="",
        normalized_value=None,
        unit=None,
        condition=None,
        material_entity=None,
        page="PDF p.8",
        evidence_text="The tensile strength increased relative to the control.",
        confidence=0.9,
        extractor_version="test",
        numeric_evidence_eligible=False,
        source_file="",
        document_title="Multiple functionalization routes for SSBR",
        metadata={},
    )

    pool = EvidenceFusion().fuse(
        query_plan=plan,
        ranked_results=[result],
        field_records=[record],
    )

    tensile = next(item for item in pool.items if item.metric_name == "tensile strength")
    assert tensile.entity_ids == []


def test_bibliography_mentions_are_not_promoted_to_scheme_evidence() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-reference-list",
                HYDROXYL,
                "参考文献 [57] 端羟基聚丁二烯的合成研究[J]. [58] 端羟基聚合物的表征[J].",
            )
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )

    assert analysis.coverage_by_scheme[HYDROXYL]["evidence_count"] == 0


def test_comparison_selector_preserves_five_results_per_arm_and_document_diversity() -> None:
    plan = _plan()
    candidates = []
    for arm, token in ((HYDROXYL, "hydroxyl-terminated SSBR"), (EPOXY, "epoxidized SSBR")):
        for index in range(8):
            candidates.append(
                FakeResult(
                    sample_id=f"{arm.rsplit(':', 1)[-1]}-{index // 2}",
                    chunk_id=f"{arm}-{index}",
                    content=f"{token} silica interaction evidence {index}",
                    metadata={"comparison_arm": arm, "entity_ids": [arm]},
                    similarity=0.99 - index * 0.01,
                    final_score=0.99 - index * 0.01,
                )
            )

    def rerank(query, rows, quality_scores, top_k):
        assert ("hydroxyl" in query.lower()) ^ ("epoxy" in query.lower())
        return list(rows)[:top_k]

    selected, diagnostics = select_comparison_ranked_results(
        plan,
        candidates,
        {},
        rerank,
        top_k_per_scheme=5,
    )

    counts = diagnostics["selected_by_arm"]
    assert counts == {HYDROXYL: 5, EPOXY: 5}
    assert len(selected) == 10
    for arm in (HYDROXYL, EPOXY):
        documents = {
            item.qualified_id for item in selected if item.metadata["comparison_arm"] == arm
        }
        assert len(documents) >= 3


def test_comparison_selector_keeps_a_larger_metric_diverse_internal_evidence_pool() -> None:
    plan = _plan()
    candidates = []
    metrics = [
        "mechanism",
        "functionalization_degree",
        "tensile_strength",
        "elongation_at_break",
        "glass_transition_temperature",
        "tan_delta_0c",
        "tan_delta_60c",
        "payne_effect",
    ]
    for arm, token, arm_index in (
        (HYDROXYL, "hydroxyl-terminated SSBR", 1),
        (EPOXY, "epoxidized SSBR", 2),
    ):
        for index, metric in enumerate(metrics):
            candidates.append(
                FakeResult(
                    sample_id=f"{arm.rsplit(':', 1)[-1]}-{index}",
                    chunk_id=f"{arm}-{metric}",
                    content=f"{token} reports {metric} evidence in an SSBR silica compound.",
                    metadata={
                        "comparison_arm": arm,
                        "entity_ids": [arm],
                        "subquery_ids": [f"sq-compare-{arm_index}-{metric}"],
                        "comparison_metrics": [metric],
                        "comparison_dimensions": [
                            "mechanism" if metric == "mechanism" else "performance"
                        ],
                    },
                    similarity=0.99 - index * 0.01,
                    final_score=0.99 - index * 0.01,
                )
            )

    def rerank(query, rows, quality_scores, top_k):
        assert ("hydroxyl" in query.lower()) ^ ("epoxy" in query.lower())
        return list(rows)[:top_k]

    display, evidence, diagnostics = select_comparison_result_sets(
        plan,
        candidates,
        {},
        rerank,
        top_k_per_scheme=5,
        evidence_k_per_scheme=8,
    )

    assert len(display) == 10
    assert len(evidence) == 16
    for arm in (HYDROXYL, EPOXY):
        arm_evidence = [row for row in evidence if row.metadata["comparison_arm"] == arm]
        assert len(arm_evidence) == 8
        assert len({metric for row in arm_evidence for metric in row.metadata["comparison_metrics"]}) == 8
    assert diagnostics["evidence_selected_by_arm"] == {HYDROXYL: 8, EPOXY: 8}


def test_comparison_selector_allows_four_distinct_metrics_but_not_duplicate_chunks_from_one_document() -> None:
    plan = _plan()
    candidates = []
    for arm, token, arm_index in (
        (HYDROXYL, "hydroxyl-terminated SSBR", 1),
        (EPOXY, "epoxidized SSBR", 2),
    ):
        for index, metric in enumerate(
            [
                "tensile_strength",
                "elongation_at_break",
                "glass_transition_temperature",
                "payne_effect",
                "tan_delta_60c",
                "payne_effect",
            ]
        ):
            candidates.append(
                FakeResult(
                    sample_id=f"{arm.rsplit(':', 1)[-1]}-single-document",
                    chunk_id=f"{arm}-single-document-{index}",
                    content=f"{token} reports {metric} in the same SSBR/silica experimental section.",
                    metadata={
                        "comparison_arm": arm,
                        "entity_ids": [arm],
                        "indexed_entity_ids": [arm],
                        "subquery_ids": [f"sq-compare-{arm_index}-{metric}"],
                        "comparison_metrics": [metric],
                    },
                )
            )

    def rerank(query, rows, quality_scores, top_k):
        return list(rows)[:top_k]

    _display, evidence, diagnostics = select_comparison_result_sets(
        plan,
        candidates,
        {},
        rerank,
        top_k_per_scheme=5,
        evidence_k_per_scheme=8,
    )

    assert diagnostics["evidence_selected_by_arm"] == {HYDROXYL: 4, EPOXY: 4}
    for arm in (HYDROXYL, EPOXY):
        rows = [item for item in evidence if item.metadata["comparison_arm"] == arm]
        assert len(rows) == 4
        assert len({metric for row in rows for metric in row.metadata["comparison_metrics"]}) == 4


def test_comparison_selector_rejects_opposite_scheme_paper_with_incidental_prior_art() -> None:
    plan = _plan()
    candidate = FakeResult(
        sample_id="epoxy-paper",
        chunk_id="epoxy-paper::p2",
        document_title="Performance of Epoxidized SSBR/Silica Compounds",
        content=(
            "Hydroxyl-terminated polymers have previously been reported [26]. "
            "This study investigates epoxidized SSBR and its reaction with silica hydroxyl groups."
        ),
        metadata={
            "comparison_arm": HYDROXYL,
            "entity_ids": [HYDROXYL],
            "document_title": "Performance of Epoxidized SSBR/Silica Compounds",
        },
    )

    selected, diagnostics = select_comparison_ranked_results(
        plan,
        [candidate],
        {},
        lambda query, rows, quality_scores, top_k: list(rows),
        top_k_per_scheme=5,
    )

    assert selected == []
    assert diagnostics["rejected_unconfirmed_by_arm"][HYDROXYL] == 1


def _evidence(
    evidence_id: str,
    arm: str,
    text: str,
    *,
    metric: str | None = None,
    title: str = "Relevant paper",
) -> dict:
    return {
        "evidence_id": evidence_id,
        "chunk_id": evidence_id,
        "qualified_id": f"journal::{evidence_id}",
        "source_type": "journal",
        "claim_type": "comparison",
        "metric_name": metric,
        "value": None,
        "unit": None,
        "condition": None,
        "page": "p. 3",
        "citation_key": evidence_id,
        "evidence_text": text,
        "numeric_evidence_eligible": False,
        "entity_ids": [arm],
        "evidence_categories": ["mechanism"],
        "metadata": {"document_title": title},
    }


def test_analysis_accepts_bounded_bilingual_claim_only_with_both_arms() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-oh",
                HYDROXYL,
                "Hydroxyl-terminated SSBR forms hydrogen bonds and improves silica dispersion.",
            ),
            _evidence(
                "ev-epoxy",
                EPOXY,
                "Epoxidized SSBR reacts with silanol groups and strengthens interfacial coupling.",
            ),
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )
    claims = validate_comparison_claims(
        {
            "claims": [
                {
                    "dimension": "mechanism",
                    "claim_type": "bounded_inference",
                    "scheme_ids": [HYDROXYL, EPOXY],
                    "evidence_ids": ["ev-oh", "ev-epoxy"],
                    "confidence": "medium",
                    "text_zh": "现有机理证据表明，羟基官能化SSBR与环氧官能化SSBR分别偏向氢键作用和反应型界面耦合。",
                    "text_en": "The mechanism evidence indicates that hydroxyl-functionalized SSBR and epoxy-functionalized SSBR favor hydrogen bonding and reactive interfacial coupling, respectively.",
                    "conditions": "Analogous SSBR/silica systems",
                    "limitations": ["No matched head-to-head formulation"],
                }
            ]
        },
        analysis,
        pool,
    )

    assert len(claims) == 1
    assert claims[0].claim_id == "cmp-claim-1"
    analysis.claims = claims
    zh = render_comparison_analysis(analysis, locale="zh")
    en = render_comparison_analysis(analysis, locale="en")
    assert "审慎外推" in zh
    assert "Bounded Inference" in en
    assert "[ev-oh]" in zh and "[ev-epoxy]" in en
    assert "Analogous SSBR/silica systems" not in zh
    assert "### 证据分级对比" in zh  # The v2 contract always renders the fixed core rows.


def test_comparison_prompt_allows_multiple_dimension_tradeoffs_and_more_evidence() -> None:
    pool = {
        "items": [
            _evidence("oh-mech", HYDROXYL, "Hydroxyl-functionalized SSBR forms hydrogen bonds."),
            _evidence("oh-tg", HYDROXYL, "Hydroxyl-functionalized SSBR shows a measured Tg.", metric="Tg"),
            _evidence("oh-tan0", HYDROXYL, "Hydroxyl-functionalized SSBR reports tan delta at 0 C.", metric="tan_delta_0c"),
            _evidence("oh-payne", HYDROXYL, "Hydroxyl-functionalized SSBR changes the Payne effect.", metric="Payne effect"),
            _evidence("oh-tensile", HYDROXYL, "Hydroxyl-functionalized SSBR reports tensile strength.", metric="tensile strength"),
            _evidence("ep-mech", EPOXY, "Epoxidized SSBR reacts with silica silanol groups."),
            _evidence("ep-tg", EPOXY, "Epoxidized SSBR shows a measured Tg.", metric="Tg"),
            _evidence("ep-tan0", EPOXY, "Epoxidized SSBR reports tan delta at 0 C.", metric="tan_delta_0c"),
            _evidence("ep-payne", EPOXY, "Epoxidized SSBR changes the Payne effect.", metric="Payne effect"),
            _evidence("ep-tensile", EPOXY, "Epoxidized SSBR reports tensile strength.", metric="tensile strength"),
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )
    prompt = build_comparison_claim_prompt(analysis, pool)
    instruction = prompt.split("\n\nQualified evidence:", 1)[0]
    evidence_payload = json.loads(prompt.split("\n\nQualified evidence:\n", 1)[1])

    assert "at most six useful claims" in instruction
    assert "exactly one bounded_inference" not in instruction
    assert "hydroxyl-functionalized polymer with epoxy-functionalized polymer" not in instruction
    assert len(evidence_payload) == 10
    assert {row["scheme_id"] for row in evidence_payload} == {HYDROXYL, EPOXY}
    assert any(
        row["dimension"] == "dynamic_tire" and all(row["evidence_by_scheme"].values())
        for row in analysis.dimension_rows
    )


def test_comparison_matrix_excludes_synthesis_descriptors_but_keeps_engineering_metrics() -> None:
    pool = {
        "items": [
            _evidence(
                "oh-group",
                HYDROXYL,
                "Hydroxyl-functionalized SSBR contains a hydroxyl functional group.",
                metric="functional group",
            ),
            _evidence(
                "oh-payne",
                HYDROXYL,
                "Hydroxyl-functionalized SSBR reports the Payne effect.",
                metric="Payne effect",
            ),
        ]
    }

    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )

    metric_ids = [row["metric"] for row in analysis.metric_rows]
    assert metric_ids[:7] == [
        "interfacial_mechanism",
        "elongation_at_break",
        "tensile_strength",
        "glass_transition_temperature",
        "payne_effect",
        "tan_delta_0c",
        "tan_delta_60c",
    ]
    assert "functionalization_degree" not in metric_ids
    assert analysis.coverage_by_scheme[HYDROXYL]["metric_count"] == 1


def test_analysis_rejects_one_sided_relative_claim_and_unsupported_number() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-epoxy",
                EPOXY,
                "Epoxidized SSBR strengthens interfacial coupling.",
            )
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )
    claims = validate_comparison_claims(
        {
            "claims": [
                {
                    "dimension": "mechanism",
                    "claim_type": "bounded_inference",
                    "scheme_ids": [HYDROXYL, EPOXY],
                    "evidence_ids": ["ev-epoxy"],
                    "confidence": "high",
                    "text_zh": "环氧方案总体更优，并提高20%。",
                    "text_en": "Epoxy is better overall and improves performance by 20%.",
                    "conditions": "",
                    "limitations": [],
                }
            ]
        },
        analysis,
        pool,
    )

    assert claims == []
    assert analysis.validation_issues


def test_analysis_rejects_proxy_promotion_and_shared_one_sided_outcome() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-oh",
                HYDROXYL,
                "Hydroxyl-terminated SSBR in a polyurethane elastomer reports tan delta at 0 C.",
                metric="tan_delta_0c",
            ),
            _evidence(
                "ev-epoxy",
                EPOXY,
                "Epoxidized SSBR reduces the Payne effect in a silica compound.",
                metric="Payne effect",
            ),
            _evidence(
                "ev-oh-payne-field",
                HYDROXYL,
                "Hydroxyl-functionalized SSBR changes filler interactions.",
                metric="Payne effect",
            ),
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )
    claims = validate_comparison_claims(
        {
            "claims": [
                {
                    "dimension": "dynamic_tire",
                    "claim_type": "scheme_specific_evidence",
                    "scheme_ids": [HYDROXYL],
                    "evidence_ids": ["ev-oh"],
                    "confidence": "medium",
                    "text_zh": "羟基官能化SSBR的0℃损耗因子意味着更好的抗湿滑性能。",
                    "text_en": "The loss factor at 0 C implies better wet grip for hydroxyl-functionalized SSBR.",
                },
                {
                    "dimension": "dispersion_payne",
                    "claim_type": "bounded_inference",
                    "scheme_ids": [HYDROXYL, EPOXY],
                    "evidence_ids": ["ev-oh-payne-field", "ev-epoxy"],
                    "confidence": "low",
                    "text_zh": "羟基和环氧官能化SSBR均可降低Payne效应。",
                    "text_en": "Both hydroxyl- and epoxy-functionalized SSBR can reduce the Payne effect.",
                },
            ]
        },
        analysis,
        pool,
    )

    assert claims == []
    assert "claim_1:unsupported_outcome:wet_grip" in analysis.validation_issues
    assert "claim_2:unsupported_outcome:payne_effect" in analysis.validation_issues


def test_analysis_rejects_silica_surface_hydroxyl_as_hydroxyl_scheme_claim() -> None:
    pool = {
        "items": [
            _evidence(
                "ev-oh",
                HYDROXYL,
                "Hydroxyl-functionalized SSBR contains hydroxyl groups on the polymer chain.",
            ),
            _evidence(
                "ev-epoxy",
                EPOXY,
                "Epoxidized SSBR reacts with silanol groups on silica.",
            ),
        ]
    }
    analysis = build_comparison_analysis(
        pool,
        ["hydroxyl functionalization", "epoxy functionalization"],
    )
    claims = validate_comparison_claims(
        {
            "claims": [
                {
                    "dimension": "mechanism",
                    "claim_type": "bounded_inference",
                    "scheme_ids": [HYDROXYL, EPOXY],
                    "evidence_ids": ["ev-oh", "ev-epoxy"],
                    "confidence": "low",
                    "text_zh": "羟基方案是白炭黑表面羟基与传统硅烷的反应。",
                    "text_en": "The hydroxyl scheme is the reaction of silica surface hydroxyls with a conventional silane.",
                    "conditions": "",
                    "limitations": [],
                }
            ]
        },
        analysis,
        pool,
    )

    assert claims == []
    assert "claim_1:hydroxyl_polymer_subject_missing" in analysis.validation_issues


def test_pipeline_switch_defaults_to_enhanced_and_supports_legacy(monkeypatch) -> None:
    monkeypatch.delenv("RAG_COMPARISON_PIPELINE", raising=False)
    assert comparison_pipeline_enabled()
    monkeypatch.setenv("RAG_COMPARISON_PIPELINE", "legacy")
    assert not comparison_pipeline_enabled()


def test_rich_matrix_switch_defaults_on_and_falls_back_to_current_enhanced_output(monkeypatch) -> None:
    monkeypatch.delenv("RAG_COMPARISON_RICH_MATRIX", raising=False)
    assert rich_comparison_matrix_enabled()
    monkeypatch.setenv("RAG_COMPARISON_RICH_MATRIX", "off")
    assert not rich_comparison_matrix_enabled()


def test_metric_recovery_dependency_is_confined_to_compare_method() -> None:
    from qa_engine import QAEngine

    assert "comparison_metric_evidence" in inspect.getsource(QAEngine._compare_v2)
    for method in (
        QAEngine.answer,
        QAEngine.search_only,
        QAEngine.synthesize,
        QAEngine.design_formula,
    ):
        assert "comparison_metric_evidence" not in inspect.getsource(method)


def test_comparison_claim_cache_is_shared_by_evidence_fingerprint(
    monkeypatch, tmp_path
) -> None:
    cache_path = tmp_path / "claim.json"
    monkeypatch.setattr(
        comparison_analysis_module,
        "_comparison_claim_cache_path",
        lambda _cache_key: cache_path,
    )
    cache_key = comparison_claim_cache_key("same evidence", model="model", temperature=0)
    claim = ComparisonClaim(
        claim_id="cmp-claim-1",
        dimension="mechanism",
        claim_type="mechanism_support",
        scheme_ids=[HYDROXYL],
        evidence_ids=["ev-oh"],
        confidence="low",
        text_zh="羟基方案存在氢键机理证据。",
        text_en="Hydrogen-bonding mechanism evidence supports the hydroxyl scheme.",
    )

    store_comparison_claim_cache(cache_key, [claim])

    cached = load_comparison_claim_cache(cache_key)
    assert cached is not None
    assert cached["claims"][0]["text_zh"] == claim.text_zh


def test_source_identity_conflict_is_quarantined_only_when_metadata_is_decisive() -> None:
    item = _evidence(
        "ev-conflict",
        EPOXY,
        "Epoxidized SSBR strengthens interfacial coupling.",
        title="Interfacial interaction modes of functionalized SSBR and silica",
    )
    item["metadata"].update(
        {
            "record_doi": "10.1000/original",
            "pdf_doi": "10.1000/different",
        }
    )
    assert assess_comparison_source_identity(item) == ("quarantined", "doi_conflict")

    item["metadata"].pop("record_doi")
    item["metadata"].pop("pdf_doi")
    assert assess_comparison_source_identity(item)[0] == "unknown"
