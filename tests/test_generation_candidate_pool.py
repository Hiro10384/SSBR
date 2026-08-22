from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.models import (
    EvidenceItem,
    EvidencePool,
    EvidenceSufficiencyReport,
    RAGWorkflowRequest,
)
from rag_v2.workflow import RAGWorkflowV2


def _candidate(index: int) -> SimpleNamespace:
    text = f"Journal-001 mechanism evidence passage {index} with silica interaction."
    return SimpleNamespace(
        sample_id="Journal-001",
        qualified_id="journal::Journal-001",
        source_type="journal",
        source_label="journal",
        document_title="Journal 001",
        summary_path="journal/Journal-001/summary.md",
        chunk_id=f"Journal-001::p{index + 1:04d}::c00",
        section_heading="Results",
        similarity=1.0 - index / 100,
        rerank_score=1.0 - index / 100,
        final_score=1.0 - index / 100,
        quality_score=0.9,
        final_score_components={},
        content=text,
        evidence_view=text,
        metadata={"hit_chunk": text, "document_title": "Journal 001"},
    )


class _SearchEngine:
    last_v2_field_records = []
    last_v2_index_versions = {"lexical": "test"}

    def __init__(self, candidates):
        self.candidates = candidates

    def search_v2(self, _plan):
        return list(self.candidates)


class _Fusion:
    def __init__(self):
        self.seen = []

    def fuse(self, *, query_plan, ranked_results, field_records):
        del query_plan, field_records
        self.seen = list(ranked_results)
        return EvidencePool(
            items=[
                EvidenceItem(
                    evidence_id=f"ev-{index}",
                    chunk_id=row.chunk_id,
                    qualified_id=row.qualified_id,
                    source_type=row.source_type,
                    claim_type="claim",
                    metric_name=None,
                    value=None,
                    unit=None,
                    condition=None,
                    page=None,
                    citation_key=row.qualified_id,
                    evidence_text=row.content,
                    numeric_evidence_eligible=False,
                    score_breakdown={"final_score": row.final_score},
                    metadata=dict(row.metadata),
                )
                for index, row in enumerate(self.seen)
            ]
        )


class _Sufficiency:
    def evaluate(self, _plan, _pool):
        return EvidenceSufficiencyReport(
            status="sufficient",
            missing_requirements=[],
            allowed_answer_modes=["answer"],
            blocked_claim_types=[],
            rationale="test evidence",
        )


def _run(task_type: str, query: str, top_k: int, monkeypatch, candidates=None):
    monkeypatch.setenv("RAG_GENERATION_CANDIDATE_TOP_K_ANSWER", "12")
    monkeypatch.setenv("RAG_GENERATION_CANDIDATE_TOP_K_SYNTHESIS", "24")
    candidates = candidates or [_candidate(index) for index in range(30)]
    rerank_limits = []
    fusion = _Fusion()

    def rerank(_query, rows, _quality, limit):
        rerank_limits.append(limit)
        return list(rows[:limit])

    workflow = RAGWorkflowV2(
        search_engine=_SearchEngine(candidates),
        quality_fn=lambda _rows: {},
        rerank_fn=rerank,
        evidence_fusion=fusion,
        sufficiency_evaluator=_Sufficiency(),
    )
    result = workflow.run(
        RAGWorkflowRequest(
            query=query,
            original_query=query,
            task_type=task_type,
            top_k=top_k,
        )
    )
    return result, fusion, rerank_limits


def test_answer_retains_twelve_generation_candidates_but_exposes_top_k(monkeypatch):
    result, fusion, rerank_limits = _run(
        "answer", "Summarize Journal-001 mechanism evidence.", 3, monkeypatch
    )

    assert rerank_limits == [12]
    assert len(result.ranked_results) == 3
    assert len(fusion.seen) == 12
    assert result.trace.candidate_counts["visible_ranked_results"] == 3
    assert result.trace.candidate_counts["generation_candidates"] == 12
    assert result.trace.validation_result["candidate_pool"] == {
        "visible_source_distribution": {"journal": 3},
        "generation_source_distribution": {"journal": 12},
    }
    assert [row.chunk_id for row in result.ranked_results] == [
        row.chunk_id for row in fusion.seen[:3]
    ]


def test_synthesis_retains_twenty_four_generation_candidates(monkeypatch):
    result, fusion, rerank_limits = _run(
        "synthesize",
        "Synthesize Journal-001 and Thesis-001 evidence.",
        5,
        monkeypatch,
    )

    assert rerank_limits == [24]
    assert len(result.ranked_results) == 5
    assert len(fusion.seen) == 24
    assert "quantitative_effect" in result.query_plan.request_facets
    assert "limitations" in result.query_plan.request_facets
    assert "quantitative_effect" in result.answer_context.context_selection_diagnostics["request_facets"]
    assert "limitations" in result.answer_context.context_selection_diagnostics["request_facets"]
    assert (
        result.answer_context.context_selection_diagnostics["required_request_facets"]
        == ["evidence_roles"]
    )


def test_synthesis_optional_facets_do_not_depend_on_question_type_label(monkeypatch):
    result, _fusion, _rerank_limits = _run(
        "synthesize",
        "Explain the mechanism evidence in Journal-001.",
        5,
        monkeypatch,
    )

    assert result.query_plan.question_type != "cross_kb_synthesis"
    assert "quantitative_effect" in result.query_plan.request_facets
    assert "limitations" in result.query_plan.request_facets
    assert (
        result.answer_context.context_selection_diagnostics["generation_request_facets"]
        == result.query_plan.request_facets
    )


def test_expanded_pool_preserves_named_documents_in_public_top_k(monkeypatch):
    candidates = [_candidate(index) for index in range(12)]
    thesis = _candidate(12)
    thesis.sample_id = "Thesis-001"
    thesis.qualified_id = "thesis::Thesis-001"
    thesis.source_type = "thesis"
    thesis.source_label = "thesis"
    patent = _candidate(13)
    patent.sample_id = "Patent-001"
    patent.qualified_id = "patent::Patent-001"
    patent.source_type = "patent"
    patent.source_label = "patent"

    result, fusion, rerank_limits = _run(
        "synthesize",
        "Synthesize Journal-001, Thesis-001 and Patent-001 evidence.",
        3,
        monkeypatch,
        candidates=[*candidates, thesis, patent],
    )

    assert rerank_limits == [14]
    assert len(fusion.seen) == 14
    assert {row.qualified_id for row in result.ranked_results} == {
        "journal::Journal-001",
        "thesis::Thesis-001",
        "patent::Patent-001",
    }


@pytest.mark.parametrize(
    ("task_type", "query"),
    [
        ("search_only", "Search Journal-001 evidence."),
        ("compare", "Compare hydroxyl and epoxy functionalization."),
        ("design_formula", "Design an SSBR formulation for wet grip."),
    ],
)
def test_non_generation_routes_keep_original_rerank_limit(
    task_type, query, monkeypatch
):
    result, fusion, rerank_limits = _run(task_type, query, 4, monkeypatch)

    assert rerank_limits == [4]
    assert len(result.ranked_results) == 4
    assert len(fusion.seen) == 4
