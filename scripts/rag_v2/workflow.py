"""Unified RAG v2 orchestration."""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, Iterable, List, Optional

from .evidence_context import (
    explicit_query_facets,
    render_selected_evidence_summary,
    select_evidence_context,
)
from .evidence_fusion import EvidenceFusion
from .models import AnswerContext, RAGWorkflowRequest, RAGWorkflowResult, RetrievalTrace
from .query_planner import SSBRQueryPlanner
from .sufficiency import EvidenceSufficiencyEvaluator
from utils.env import get_int
from utils.retrieval_constraints import select_constraint_aware_results


QualityFn = Callable[[List[Any]], Dict[str, float]]
RerankFn = Callable[[str, List[Any], Dict[str, float], int], List[Any]]


class RAGWorkflowV2:
    """Single orchestration layer for all four QA task types."""

    def __init__(
        self,
        *,
        search_engine: Any,
        quality_fn: QualityFn,
        rerank_fn: RerankFn,
        planner: Optional[SSBRQueryPlanner] = None,
        evidence_fusion: Optional[EvidenceFusion] = None,
        sufficiency_evaluator: Optional[EvidenceSufficiencyEvaluator] = None,
    ):
        self.search_engine = search_engine
        self.quality_fn = quality_fn
        self.rerank_fn = rerank_fn
        self.planner = planner or SSBRQueryPlanner()
        self.evidence_fusion = evidence_fusion or EvidenceFusion()
        self.sufficiency_evaluator = sufficiency_evaluator or EvidenceSufficiencyEvaluator()

    def run(self, request: RAGWorkflowRequest) -> RAGWorkflowResult:
        timings: Dict[str, int] = {}
        errors: List[str] = []
        total_start = time.time()

        plan_start = time.time()
        query_plan = self.planner.plan(request)
        timings["query_planning"] = _elapsed_ms(plan_start)

        search_start = time.time()
        if query_plan.question_type == "abstention":
            raw_candidates: List[Any] = []
            field_records: List[Any] = []
        else:
            raw_candidates = self.search_engine.search_v2(query_plan)
            field_records = list(getattr(self.search_engine, "last_v2_field_records", []) or [])
        timings["v2_retrieval"] = _elapsed_ms(search_start)

        quality_start = time.time()
        quality_scores = self.quality_fn(raw_candidates) if raw_candidates else {}
        timings["quality_scoring"] = _elapsed_ms(quality_start)

        rerank_start = time.time()
        generation_limit = _generation_candidate_limit(
            request.task_type,
            request.top_k,
            len(raw_candidates),
        )
        generation_ranked = (
            self.rerank_fn(
                query_plan.normalized_query,
                raw_candidates,
                quality_scores,
                generation_limit,
            )
            if raw_candidates
            else []
        )
        ranked_results, visible_selection_diagnostics = select_constraint_aware_results(
            generation_ranked,
            request.original_query or query_plan.normalized_query,
            min(request.top_k, len(generation_ranked)),
        )
        fusion_results = generation_ranked
        if (
            request.task_type in {"answer", "synthesize"}
            and fusion_results
            and hasattr(self.search_engine, "expand_generation_context")
        ):
            try:
                fusion_results = self.search_engine.expand_generation_context(
                    fusion_results,
                    query_plan,
                )
            except Exception as exc:
                errors.append(f"context_expansion: {exc}")
        for result in fusion_results:
            metadata = dict(getattr(result, "metadata", {}) or {})
            metadata.setdefault("score_breakdown", _score_breakdown(result))
            result.metadata = metadata
        timings["rerank"] = _elapsed_ms(rerank_start)

        fusion_start = time.time()
        evidence_pool = self.evidence_fusion.fuse(
            query_plan=query_plan,
            ranked_results=fusion_results,
            field_records=field_records,
        )
        timings["evidence_fusion"] = _elapsed_ms(fusion_start)

        context_start = time.time()
        required_sources = [
            source
            for source, required in (
                ("journal", query_plan.source_policy.require_journal),
                ("thesis", query_plan.source_policy.require_thesis),
                ("extended", query_plan.source_policy.mode == "extended_only"),
            )
            if required
        ]
        planner_facets = list(query_plan.request_facets)
        user_facets = explicit_query_facets(request.original_query or request.query)
        # Only dimensions explicitly present in the user's wording become
        # mandatory document×facet slots.  Broad planner expansions remain a
        # retrieval aid, but must not force unrelated page fragments into the
        # generation prompt.  Fall back to planner facets for genuinely vague
        # questions where no explicit dimension can be recognized.
        selection_facets = list(user_facets or planner_facets)
        optional_facets: List[str] = []
        if request.task_type == "synthesize":
            for facet in (
                "mechanism",
                "quantitative_effect",
                "benefits",
                "limitations",
                "evidence_roles",
            ):
                if facet not in selection_facets and facet not in optional_facets:
                    optional_facets.append(facet)
        context_selection = select_evidence_context(
            evidence_pool.items,
            query=request.original_query or request.query,
            explicit_entities=query_plan.explicit_entities,
            required_sources=required_sources,
            request_facets=selection_facets,
            optional_facets=optional_facets,
            required_fields=query_plan.required_fields,
            max_items=20,
            max_chars=24000,
        )
        # Downstream canonical-summary excerpting must use the same explicit
        # question dimensions that the deterministic coverage matrix used.
        # This keeps slot coverage and the actual generation prompt aligned.
        aligned_facets = list(
            context_selection.diagnostics.get("request_facets")
            or query_plan.request_facets
        )
        for facet in context_selection.diagnostics.get("optional_facets", []):
            if facet not in aligned_facets:
                aligned_facets.append(facet)
        query_plan.request_facets = aligned_facets
        context_selection.diagnostics["required_request_facets"] = list(
            context_selection.diagnostics.get("request_facets", [])
        )
        context_selection.diagnostics["planner_request_facets"] = planner_facets
        context_selection.diagnostics["explicit_query_facets"] = list(user_facets)
        context_selection.diagnostics["generation_request_facets"] = list(aligned_facets)
        context_selection.diagnostics["request_facets"] = list(aligned_facets)
        timings["generation_context_selection"] = _elapsed_ms(context_start)

        sufficiency_start = time.time()
        sufficiency = self.sufficiency_evaluator.evaluate(query_plan, evidence_pool)
        timings["evidence_sufficiency"] = _elapsed_ms(sufficiency_start)

        answer_context = AnswerContext(
            query=request.original_query or request.query,
            query_plan=query_plan,
            evidence_pool=evidence_pool,
            sufficiency=sufficiency,
            structured_evidence_summary=_structured_summary(
                context_selection.items,
                query=request.original_query or request.query,
                diagnostics=context_selection.diagnostics,
            ),
            citation_requirements={
                "require_evidence_id": True,
                "require_numeric_eligibility": query_plan.sufficiency_profile.require_numeric,
                "blocked_claim_types": sufficiency.blocked_claim_types,
                "selected_evidence_ids": context_selection.diagnostics["selected_evidence_ids"],
            },
            generation_evidence_ids=context_selection.diagnostics["selected_evidence_ids"],
            context_selection_diagnostics=context_selection.diagnostics,
        )

        trace = RetrievalTrace(
            workflow_version="v2",
            question_type=query_plan.question_type,
            subqueries=[subquery.to_dict() for subquery in query_plan.subqueries],
            index_versions=dict(getattr(self.search_engine, "last_v2_index_versions", {}) or {}),
            candidate_counts={
                "raw_candidates": len(raw_candidates),
                "ranked_results": len(ranked_results),
                "visible_ranked_results": len(ranked_results),
                "generation_candidates": len(fusion_results),
                "field_records": len(field_records),
                "evidence_items": len(evidence_pool.items),
                "generation_evidence_items": len(context_selection.items),
            },
            source_distribution=evidence_pool.source_distribution(),
            score_breakdowns=[_score_breakdown(result) for result in ranked_results],
            sufficiency_status=sufficiency.status,
            validation_result={
                **(
                    {"query_rewrite": request.constraints["query_rewrite"]}
                    if isinstance(request.constraints.get("query_rewrite"), dict)
                    else {}
                ),
                "query_planning": dict(getattr(query_plan, "diagnostics", {}) or {}),
                "context_selection": context_selection.diagnostics,
                "candidate_pool": {
                    "visible_source_distribution": _candidate_source_distribution(
                        ranked_results
                    ),
                    "generation_source_distribution": _candidate_source_distribution(
                        fusion_results
                    ),
                },
                "visible_selection": visible_selection_diagnostics,
                "context_expansion": dict(
                    getattr(
                        self.search_engine,
                        "last_context_expansion_diagnostics",
                        {},
                    )
                    or {}
                ),
            },
            timings_ms={**timings, "workflow_total": _elapsed_ms(total_start)},
            errors=errors,
        )
        return RAGWorkflowResult(
            query_plan=query_plan,
            raw_candidates=raw_candidates,
            ranked_results=ranked_results,
            fused_evidence=evidence_pool,
            sufficiency=sufficiency,
            answer_context=answer_context,
            trace=trace,
        )


def _elapsed_ms(start: float) -> int:
    return int((time.time() - start) * 1000)


def _candidate_source_distribution(items: Iterable[Any]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for item in items:
        metadata = dict(getattr(item, "metadata", {}) or {})
        source = str(
            getattr(item, "source_type", "")
            or metadata.get("source_type")
            or metadata.get("knowledge_base")
            or "unknown"
        )
        counts[source] = counts.get(source, 0) + 1
    return counts


def _generation_candidate_limit(
    task_type: str,
    visible_top_k: int,
    available: int,
) -> int:
    """Return the single-rerank internal pool without changing public top-k."""

    visible = max(0, int(visible_top_k))
    if task_type == "answer":
        desired = get_int("RAG_GENERATION_CANDIDATE_TOP_K_ANSWER", 12, minimum=1)
    elif task_type == "synthesize":
        desired = get_int("RAG_GENERATION_CANDIDATE_TOP_K_SYNTHESIS", 24, minimum=1)
    else:
        desired = visible
    return min(max(visible, desired), max(0, int(available)))


def _score_breakdown(result: Any) -> Dict[str, Any]:
    metadata = dict(getattr(result, "metadata", {}) or {})
    existing = metadata.get("score_breakdown")
    if isinstance(existing, dict):
        return existing
    return {
        "dense_score": metadata.get("dense_score", getattr(result, "similarity", 0.0)),
        "lexical_score": metadata.get("lexical_score", 0.0),
        "field_score": metadata.get("field_score", 0.0),
        "quality_score": getattr(result, "quality_score", metadata.get("quality_score", 0.0)),
        "rerank_score": getattr(result, "rerank_score", metadata.get("rerank_score")),
        "source_boost": metadata.get("source_boost", 0.0),
        "final_score": getattr(result, "final_score", metadata.get("final_score", getattr(result, "similarity", 0.0))),
        "matched_fields": metadata.get("matched_fields", []),
        "retrieval_route": metadata.get("retrieval_route", ",".join(metadata.get("retrieval_channels", [])) or "hybrid"),
        "subquery_id": metadata.get("subquery_id", ""),
    }


def _structured_summary(
    items: Iterable[Any],
    *,
    query: str = "",
    diagnostics: Optional[Dict[str, Any]] = None,
) -> str:
    return render_selected_evidence_summary(
        items,
        query=query,
        diagnostics=diagnostics,
        locale="en",
    )
