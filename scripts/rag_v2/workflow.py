"""Unified RAG v2 orchestration."""

from __future__ import annotations

import re
import time
from typing import Any, Callable, Dict, Iterable, List, Optional

from .evidence_fusion import EvidenceFusion
from .evidence_context import (
    explicit_query_facets,
    render_selected_evidence_summary,
    select_evidence_context,
)
from .comparison_analysis import (
    evidence_has_comparison_study_support,
    evidence_has_primary_comparison_study_support,
    evidence_supports_comparison_arm,
)
from .domain_ontology import resolve_scheme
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
        comparison_diagnostics: Dict[str, Any] = {}
        visible_selection_diagnostics: Dict[str, Any] = {}
        fusion_results: List[Any]
        if (
            raw_candidates
            and query_plan.question_type == "comparison"
            and bool(request.constraints.get("comparison_enhanced", False))
        ):
            ranked_results, fusion_results, comparison_diagnostics = select_comparison_result_sets(
                query_plan,
                raw_candidates,
                quality_scores,
                self.rerank_fn,
                top_k_per_scheme=int(request.constraints.get("top_k_per_scheme", 5) or 5),
                evidence_k_per_scheme=int(
                    request.constraints.get("comparison_evidence_k_per_scheme", 12) or 12
                ),
            )
        else:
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
                ("patent", query_plan.source_policy.require_patent),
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
        # Consumers of the selected generation context (including the existing
        # evidence-bounded fallback) must see every selected generation
        # dimension. Preserve the required/optional distinction separately so
        # optional synthesis facets still cannot displace required slots.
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
                "comparison_evidence_results": len(fusion_results),
                "field_records": len(field_records),
                "evidence_items": len(evidence_pool.items),
                "generation_evidence_items": len(context_selection.items),
            },
            source_distribution=evidence_pool.source_distribution(),
            score_breakdowns=[_score_breakdown(result) for result in ranked_results],
            sufficiency_status=sufficiency.status,
            validation_result={
                "query_rewrite": dict(request.constraints.get("query_rewrite", {}) or {}),
                "query_planning": dict(getattr(query_plan, "diagnostics", {}) or {}),
                "comparison_selection": comparison_diagnostics,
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


def _candidate_supports_arm(candidate: Any, arm: str) -> bool:
    metadata = dict(getattr(candidate, "metadata", {}) or {})
    explicit: List[str] = []
    for key in ("indexed_entity_ids", "source_entity_ids"):
        raw = metadata.get(key, [])
        if isinstance(raw, str):
            raw = [raw]
        explicit.extend(str(value) for value in (raw or []) if str(value).strip())
    local_text = "\n".join(
        str(value or "")
        for value in (
            getattr(candidate, "evidence_view", ""),
            getattr(candidate, "content", ""),
            metadata.get("hit_chunk"),
        )
    )
    title = str(
        metadata.get("document_title")
        or getattr(candidate, "document_title", "")
        or metadata.get("paper_title")
        or ""
    )
    title_resolution = resolve_scheme(title)
    if title_resolution.resolved and title_resolution.entity_id != arm:
        return evidence_has_primary_comparison_study_support(local_text, arm)
    if arm in explicit:
        return arm != "functionalization:hydroxyl" or evidence_supports_comparison_arm(local_text, arm)
    if not evidence_supports_comparison_arm(f"{title}\n{local_text}", arm):
        return False
    if evidence_supports_comparison_arm(title, arm):
        return True
    return evidence_has_comparison_study_support(local_text, arm)


def _result_key(result: Any) -> str:
    return str(
        getattr(result, "chunk_id", "")
        or f"{getattr(result, 'source_type', '')}:{getattr(result, 'qualified_id', '')}"
        or id(result)
    )


def _result_document(result: Any) -> str:
    return str(
        getattr(result, "qualified_id", "")
        or getattr(result, "sample_id", "")
        or _result_key(result)
    ).lower()


def _round_robin_profile_selection(
    arm: str,
    arm_subqueries: List[Any],
    ordered: List[Any],
    limit: int,
) -> tuple[List[Any], Dict[str, int]]:
    order_index = {_result_key(result): index for index, result in enumerate(ordered)}
    buckets: List[tuple[str, List[Any]]] = []
    for subquery in arm_subqueries:
        rows = [
            result
            for result in ordered
            if subquery.subquery_id
            in set(dict(getattr(result, "metadata", {}) or {}).get("subquery_ids", []) or [])
        ]
        required = {
            re.sub(r"[^a-z0-9]+", "", str(field).lower())
            for field in (subquery.required_fields or [])
        }

        def profile_field_match(result: Any) -> int:
            metadata = dict(getattr(result, "metadata", {}) or {})
            fields = dict(
                metadata.get("comparison_profile_matched_fields", {}) or {}
            ).get(subquery.subquery_id, [])
            normalized = {
                re.sub(r"[^a-z0-9]+", "", str(field).lower())
                for field in (fields or [])
            }
            return int(bool(required and required & normalized))

        rows.sort(
            key=lambda result: (
                -profile_field_match(result),
                -float(
                    dict(getattr(result, "metadata", {}) or {})
                    .get("comparison_profile_scores", {})
                    .get(subquery.subquery_id, 0.0)
                    or 0.0
                ),
                order_index.get(_result_key(result), 10**9),
            )
        )
        if rows:
            buckets.append((subquery.subquery_id, rows))
    if not buckets:
        buckets = [("unclassified", list(ordered))]

    selected: List[Any] = []
    selected_keys: set[str] = set()
    document_counts: Dict[str, int] = {}
    document_metrics: Dict[str, set[str]] = {}
    selected_profiles: Dict[str, int] = {}
    offsets = {profile: 0 for profile, _rows in buckets}
    while len(selected) < limit:
        progressed = False
        for profile, rows in buckets:
            while offsets[profile] < len(rows):
                result = rows[offsets[profile]]
                offsets[profile] += 1
                key = _result_key(result)
                document = _result_document(result)
                metadata = dict(getattr(result, "metadata", {}) or {})
                metrics = {
                    str(metric).strip().lower()
                    for metric in (
                        list(metadata.get("comparison_metrics", []) or [])
                        + [metadata.get("metric_name"), getattr(result, "metric_name", None)]
                    )
                    if str(metric or "").strip()
                }
                count = document_counts.get(document, 0)
                introduces_metric = bool(metrics - document_metrics.get(document, set()))
                if key in selected_keys or count >= 4 or (count >= 2 and not introduces_metric):
                    continue
                metadata["comparison_arm"] = arm
                metadata["comparison_arm_id"] = arm
                result.metadata = metadata
                selected.append(result)
                selected_keys.add(key)
                document_counts[document] = document_counts.get(document, 0) + 1
                document_metrics.setdefault(document, set()).update(metrics)
                selected_profiles[profile] = selected_profiles.get(profile, 0) + 1
                progressed = True
                break
            if len(selected) >= limit:
                break
        if not progressed:
            break

    # Sparse arms may not have enough distinct documents.  Relax the document
    # cap only within that same arm; never borrow candidates from the other arm.
    if len(selected) < limit:
        for result in ordered:
            key = _result_key(result)
            if key in selected_keys:
                continue
            metadata = dict(getattr(result, "metadata", {}) or {})
            document = _result_document(result)
            metrics = {
                str(metric).strip().lower()
                for metric in (
                    list(metadata.get("comparison_metrics", []) or [])
                    + [metadata.get("metric_name"), getattr(result, "metric_name", None)]
                )
                if str(metric or "").strip()
            }
            count = document_counts.get(document, 0)
            introduces_metric = bool(metrics - document_metrics.get(document, set()))
            if count >= 4 or (count >= 2 and not introduces_metric):
                continue
            metadata["comparison_arm"] = arm
            metadata["comparison_arm_id"] = arm
            result.metadata = metadata
            selected.append(result)
            selected_keys.add(key)
            document_counts[document] = count + 1
            document_metrics.setdefault(document, set()).update(metrics)
            if len(selected) >= limit:
                break
    return selected[:limit], selected_profiles


def select_comparison_result_sets(
    query_plan: Any,
    candidates: List[Any],
    quality_scores: Dict[str, Any],
    rerank_fn: RerankFn,
    *,
    top_k_per_scheme: int,
    evidence_k_per_scheme: int = 12,
) -> tuple[List[Any], List[Any], Dict[str, Any]]:
    """Return a 5+5 display set and a larger metric-diverse fusion set."""

    arms = list(dict.fromkeys(query_plan.sufficiency_profile.require_comparison_sides))
    raw_grouped: Dict[str, List[Any]] = {arm: [] for arm in arms}
    grouped: Dict[str, List[Any]] = {arm: [] for arm in arms}
    rejected_by_arm: Dict[str, int] = {arm: 0 for arm in arms}
    for candidate in candidates:
        metadata = dict(getattr(candidate, "metadata", {}) or {})
        arm = str(metadata.get("comparison_arm") or metadata.get("target_entity") or "")
        if arm not in raw_grouped:
            continue
        raw_grouped[arm].append(candidate)
    for arm in arms:
        directly_confirmed = {
            _result_document(candidate)
            for candidate in raw_grouped[arm]
            if _candidate_supports_arm(candidate, arm)
        }
        for candidate in raw_grouped[arm]:
            direct = _candidate_supports_arm(candidate, arm)
            document = _result_document(candidate)
            if not direct and document not in directly_confirmed:
                rejected_by_arm[arm] += 1
                continue
            metadata = dict(getattr(candidate, "metadata", {}) or {})
            metadata["comparison_document_arm"] = arm
            metadata["comparison_document_assignment_basis"] = "primary_study_support"
            candidate.metadata = metadata
            grouped[arm].append(candidate)

    display_by_arm: Dict[str, List[Any]] = {arm: [] for arm in arms}
    evidence_by_arm: Dict[str, List[Any]] = {arm: [] for arm in arms}
    candidate_counts: Dict[str, int] = {}
    profile_candidates: Dict[str, Dict[str, int]] = {}
    selected_profiles: Dict[str, Dict[str, int]] = {}
    evidence_limit = max(top_k_per_scheme, min(16, int(evidence_k_per_scheme or 12)))
    for arm in arms:
        arm_candidates = grouped[arm][:60]
        candidate_counts[arm] = len(arm_candidates)
        arm_subqueries = [
            subquery
            for subquery in query_plan.subqueries
            if str(subquery.entity_id or subquery.target_entity or "") == arm
        ]
        profile_candidates[arm] = {
            subquery.subquery_id: sum(
                subquery.subquery_id
                in set(dict(getattr(result, "metadata", {}) or {}).get("subquery_ids", []) or [])
                for result in arm_candidates
            )
            for subquery in arm_subqueries
        }
        arm_query = " ".join(subquery.query for subquery in arm_subqueries) or arm
        reranked = (
            rerank_fn(
                arm_query,
                arm_candidates,
                quality_scores,
                len(arm_candidates),
            )
            if arm_candidates
            else []
        )
        ordered_keys = {_result_key(result) for result in reranked}
        ordered = [*reranked, *(row for row in arm_candidates if _result_key(row) not in ordered_keys)]
        evidence_selected, profile_selected = _round_robin_profile_selection(
            arm,
            arm_subqueries,
            ordered,
            evidence_limit,
        )
        evidence_by_arm[arm] = evidence_selected
        display_by_arm[arm] = evidence_selected[:top_k_per_scheme]
        selected_profiles[arm] = profile_selected

    display: List[Any] = []
    evidence: List[Any] = []
    for index in range(top_k_per_scheme):
        for arm in arms:
            if index < len(display_by_arm[arm]):
                display.append(display_by_arm[arm][index])
    for index in range(evidence_limit):
        for arm in arms:
            if index < len(evidence_by_arm[arm]):
                evidence.append(evidence_by_arm[arm][index])
    diagnostics = {
        "candidate_by_arm": candidate_counts,
        "profile_candidates_by_arm": profile_candidates,
        "rejected_unconfirmed_by_arm": rejected_by_arm,
        "selected_by_arm": {arm: len(display_by_arm[arm]) for arm in arms},
        "evidence_selected_by_arm": {arm: len(evidence_by_arm[arm]) for arm in arms},
        "selected_profiles_by_arm": selected_profiles,
        "distinct_sources_by_arm": {
            arm: len({_result_document(result) for result in display_by_arm[arm]})
            for arm in arms
        },
        "evidence_distinct_sources_by_arm": {
            arm: len({_result_document(result) for result in evidence_by_arm[arm]})
            for arm in arms
        },
    }
    return display, evidence, diagnostics


def select_comparison_ranked_results(
    query_plan: Any,
    candidates: List[Any],
    quality_scores: Dict[str, Any],
    rerank_fn: RerankFn,
    *,
    top_k_per_scheme: int,
) -> tuple[List[Any], Dict[str, Any]]:
    """Compatibility wrapper returning only the public display set."""

    display, _evidence, diagnostics = select_comparison_result_sets(
        query_plan,
        candidates,
        quality_scores,
        rerank_fn,
        top_k_per_scheme=top_k_per_scheme,
        evidence_k_per_scheme=top_k_per_scheme,
    )
    return display, diagnostics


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
    """Return an internal generation pool size without changing public top-k."""

    defaults = {
        "answer": ("RAG_GENERATION_CANDIDATE_TOP_K_ANSWER", 12),
        "synthesize": ("RAG_GENERATION_CANDIDATE_TOP_K_SYNTHESIS", 24),
    }
    setting = defaults.get(str(task_type))
    requested = max(1, int(visible_top_k))
    if setting is None:
        return min(requested, max(0, int(available)))
    env_name, default = setting
    internal = max(requested, get_int(env_name, default, minimum=1))
    return min(internal, max(0, int(available)))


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
    locale = "zh" if re.search(r"[\u4e00-\u9fff]", str(query or "")) else "en"
    return render_selected_evidence_summary(
        items,
        query=query,
        diagnostics=diagnostics,
        locale=locale,
    )
