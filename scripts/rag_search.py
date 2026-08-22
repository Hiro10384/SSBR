"""Unified semantic retrieval across the journal and Thesis knowledge bases."""

from __future__ import annotations

import logging
import argparse
import copy
from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

sys.path.insert(0, str(Path(__file__).parent))

from utils.embedding import EmbeddingService, get_embedding_service
from utils.env import get_bool, get_int, load_project_env
from utils.field_index import get_field_index
from utils.lexical_index import get_lexical_index
from utils.performance import StageTiming
from utils.query_planner import SSBRQueryPlanner
from utils.rag_v2_models import PlannedSubquery, RetrievalPolicy, SourcePolicy, SSBRQueryPlan, SufficiencyProfile
from utils.query_preprocessor import QueryPreprocessor
from utils.similarity import classify_relevance
from utils.vector_store import (
    VectorStoreAdapter,
    _chroma_metadata_value,
    get_knowledge_sources,
    get_vector_cache,
)
from utils.yaml_parser import extract_markdown_body
from utils.document_semantic_index import (
    DocumentSemanticIndex,
    is_exact_document_query,
    rerank_document_candidates,
)
from models import Candidate
from rag_v2.ingestion import PreparedChunk
from rag_v2.comparison_analysis import (
    comparison_text_is_bibliography_like,
    evidence_has_comparison_study_support,
    evidence_has_primary_comparison_study_support,
)
from rag_v2.domain_ontology import resolve_scheme
from rag_v2.models import SSBRFieldRecord as StrictSSBRFieldRecord
from rag_v2.models import SSBRQueryPlan as StrictSSBRQueryPlan

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_project_env()

PROJECT_ROOT = Path(__file__).parent.parent
INTERPRETATIONS_DIR = PROJECT_ROOT / "dataset" / "interpretations"
LITERATURE_KB_WEIGHT = float(os.environ.get("RAG_LITERATURE_WEIGHT", "1.0"))
THESIS_KB_WEIGHT = float(os.environ.get("RAG_THESIS_WEIGHT", "0.92"))
THESIS_QUERY_WEIGHT = float(os.environ.get("RAG_THESIS_QUERY_WEIGHT", "1.05"))


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    return Path(value).expanduser() if value else Path(default)


def _thesis_manifest_path(thesis_root: Path) -> Path:
    return _env_path("RAG_THESIS_MANIFEST", thesis_root / "manifest.jsonl")


def _env_int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, str(default)))
    except (TypeError, ValueError):
        return default


class SearchResult:
    def __init__(
        self,
        sample_id: str,
        similarity: float,
        summary_path: str,
        relevance: str,
        content: str = "",
        chunk_id: str = "",
        section_heading: str = "",
        metadata: Optional[Dict[str, Any]] = None,
        source_type: str = "journal",
        source_label: str = "期刊文献",
        document_title: str = "",
        ranking_score: Optional[float] = None,
    ):
        self.sample_id = sample_id
        self.similarity = similarity
        self.summary_path = summary_path
        self.relevance = relevance
        self.content = content
        self.chunk_id = chunk_id
        self.section_heading = section_heading
        self.metadata = metadata or {}
        self.source_type = source_type
        self.source_label = source_label
        self.document_title = document_title or self.metadata.get("document_title", "")
        self.ranking_score = float(ranking_score if ranking_score is not None else similarity)

    @property
    def entity_id(self) -> str:
        return self.sample_id

    @property
    def qualified_id(self) -> str:
        return f"{self.source_type}::{self.sample_id}"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "sample_id": self.sample_id,
            "entity_id": self.sample_id,
            "qualified_id": self.qualified_id,
            "source_type": self.source_type,
            "source_label": self.source_label,
            "document_title": self.document_title,
            "author": self.metadata.get("author", ""),
            "institution": self.metadata.get("institution", ""),
            "year": self.metadata.get("year", ""),
            "similarity": round(self.similarity, 4),
            "ranking_score": round(self.ranking_score, 6),
            "summary_path": self.summary_path,
            "relevance": self.relevance,
            "chunk_id": self.chunk_id,
            "section_heading": self.section_heading,
            "snippet": self.content[:220].replace("\n", " ") if self.content else "",
            "metadata": self.metadata,
        }

    def __repr__(self) -> str:
        return (
            f"SearchResult({self.qualified_id}, sim={self.similarity:.2f}, "
            f"{self.relevance})"
        )


class RAGSearchEngine:
    """Search all configured knowledge sources and globally rank the results."""

    def __init__(
        self,
        interpretations_dir: Path = INTERPRETATIONS_DIR,
        embedding_service: Optional[EmbeddingService] = None,
        use_cache: bool = True,
        source_types: Optional[List[str]] = None,
        fusion_mode: Optional[str] = None,
        per_source_k: Optional[int] = None,
        auto_update_index: Optional[bool] = None,
        workflow_version: Optional[str] = None,
        document_ranker: Optional[Any] = None,
    ):
        self.interpretations_dir = Path(interpretations_dir)
        self.embedding_service = embedding_service or get_embedding_service()
        self.query_preprocessor = QueryPreprocessor()
        self.use_cache = use_cache
        self.workflow_version = "v2"
        self.index_version = "v2"
        self.strict_v2 = get_bool("RAG_V2_STRICT_INDEX", True)
        self.query_planner = SSBRQueryPlanner()
        self.fusion_mode = (fusion_mode or os.environ.get(
            "RAG_FUSION_MODE",
            "source_balanced",
        )).strip().lower()
        if self.fusion_mode not in {"global", "source_balanced"}:
            raise ValueError(
                "RAG_FUSION_MODE must be either 'global' or 'source_balanced'"
            )
        self.fusion_method = os.environ.get("RAG_FUSION_METHOD", "rrf").strip().lower()
        if self.fusion_method != "rrf":
            raise ValueError("RAG_FUSION_METHOD currently supports 'rrf'")
        self.per_source_k = per_source_k or get_int("RAG_PER_SOURCE_K", 25, minimum=1)
        self.auto_update_index = (
            get_bool("RAG_AUTO_UPDATE_INDEX", False)
            if auto_update_index is None
            else auto_update_index
        )
        self.enable_hybrid = get_bool("RAG_ENABLE_HYBRID", True)
        self.verify_lexical_index = get_bool(
            "RAG_VERIFY_LEXICAL_INDEX",
            self.auto_update_index,
        )
        self.rrf_k = get_int("RAG_RRF_K", 60, minimum=1)
        self.lexical_weight = float(os.environ.get("RAG_LEXICAL_WEIGHT", "1.0"))
        self.dense_weight = float(os.environ.get("RAG_DENSE_WEIGHT", "1.0"))
        self.source_intent_boost = float(os.environ.get("RAG_SOURCE_INTENT_BOOST", "0.02"))
        self.cross_kb_min_per_source = get_int("RAG_CROSS_KB_MIN_PER_SOURCE", 3, minimum=0)
        available = get_knowledge_sources(self.index_version)
        self.source_types = source_types or list(available)
        unknown = set(self.source_types) - set(available)
        if unknown:
            raise ValueError(f"Unknown knowledge sources: {sorted(unknown)}")
        self._vector_caches: Dict[str, VectorStoreAdapter] = {}
        self._cache_initialized: set[str] = set()
        self._lexical_initialized: set[str] = set()
        self._field_initialized: set[str] = set()
        self.last_trace: Dict[str, Any] = {}
        self.last_v2_field_records: List[StrictSSBRFieldRecord] = []
        self.last_v2_index_versions: Dict[str, Any] = {}
        self.last_stage_timings_ms: Dict[str, int] = {}
        self.last_diagnostics: Dict[str, Any] = {}
        self.enable_document_semantic_rerank = get_bool(
            "RAG_ENABLE_DOCUMENT_SEMANTIC_RERANK",
            True,
        )
        self._document_ranker = document_ranker

    def _get_document_ranker(self) -> Any:
        if self._document_ranker is None:
            self._document_ranker = DocumentSemanticIndex()
        return self._document_ranker

    def preload_document_semantic_ranker(self) -> int:
        """Warm the ordinary-QA document ranker during application startup."""

        if not self.enable_document_semantic_rerank:
            return 0
        return int(self._get_document_ranker().warmup())

    def _get_vector_cache(self, source_type: str = "journal") -> VectorStoreAdapter:
        cached = self._vector_caches.get(source_type)
        # Tests and supported integrations may inject a cache-compatible
        # adapter.  Only system-owned VectorStoreAdapter instances participate
        # in generation hot switching.
        if cached is not None and not isinstance(cached, VectorStoreAdapter):
            return cached
        current = get_vector_cache(source_type, index_version=self.index_version)
        if cached is not current:
            self._vector_caches[source_type] = current
            self._cache_initialized.discard(source_type)
        return current

    def ensure_cache(self, force_rebuild: bool = False) -> int:
        if not self.use_cache:
            return 0
        if self.index_version == "v2" and self.strict_v2:
            if force_rebuild:
                raise RuntimeError(
                    "Strict RAG v2 indexes must be rebuilt with scripts/build_rag_v2_indexes.py --force."
                )
            for source_type in self.source_types:
                cache = self._get_vector_cache(source_type)
                cache.load()
                if cache.store.count() <= 0:
                    raise RuntimeError(
                        f"[{cache.source_label}] strict RAG v2 vector index is empty; run the atomic index builder."
                    )
                self._cache_initialized.add(source_type)
            return 0
        updated = 0
        for source_type in self.source_types:
            cache = self._get_vector_cache(source_type)
            updated += cache.build_cache(
                self.embedding_service,
                force_rebuild=force_rebuild,
            )
            self._cache_initialized.add(source_type)
        return updated

    def get_cache_stats(self) -> Dict[str, Any]:
        if not self.use_cache:
            return {"cache_enabled": False}
        source_stats = {
            source_type: self._get_vector_cache(source_type).get_stats()
            for source_type in self.source_types
        }
        total_documents = sum(
            int(stats.get("total_documents", 0) or 0)
            for stats in source_stats.values()
        )
        source_documents = sum(
            int(stats.get("source_documents", 0) or 0)
            for stats in source_stats.values()
        )
        chunk_count = sum(
            int(stats.get("chunk_count", 0) or 0)
            for stats in source_stats.values()
        )
        return {
            "cache_enabled": True,
            "workflow_version": self.workflow_version,
            "index_version": self.index_version,
            "total_documents": total_documents,
            "source_documents": source_documents,
            "chunk_count_current_config": chunk_count,
            "fusion_mode": self.fusion_mode,
            "fusion_method": self.fusion_method,
            "per_source_k": self.per_source_k,
            "cross_kb_min_per_source": self.cross_kb_min_per_source,
            "enable_hybrid": self.enable_hybrid,
            "rrf_k": self.rrf_k,
            "auto_update_index": self.auto_update_index,
            "sources": source_stats,
        }

    def _get_all_summaries(self) -> List[Dict[str, Any]]:
        summaries: List[Dict[str, Any]] = []
        for source_type in self.source_types:
            cache = self._get_vector_cache(source_type)
            for item in cache._source_summaries():
                item = item.copy()
                item["source_type"] = source_type
                item["source_label"] = cache.source_label
                summaries.append(item)
        return summaries

    def search(
        self,
        query: str,
        k: int = 3,
        threshold: float = 0.0,
    ) -> List[SearchResult]:
        processed_query, warning = self.query_preprocessor.process(query)
        if warning:
            logger.info("查询预处理警告: %s", warning)
        if k < 1:
            return []
        query_plan = self.query_planner.plan(processed_query, task_type="answer")
        planned_results = self.search_with_plan(query_plan, k=max(k * 3, k), threshold=threshold)
        selected: List[SearchResult] = []
        seen_documents: set[str] = set()
        for result in planned_results:
            document_key = result.qualified_id.lower()
            if document_key in seen_documents:
                continue
            selected.append(result)
            seen_documents.add(document_key)
            if len(selected) >= k:
                break
        return selected

    def search_with_plan(
        self,
        query_plan: SSBRQueryPlan,
        k: Optional[int] = None,
        threshold: float = 0.0,
    ) -> List[SearchResult]:
        """Execute strict RAG v2 multi-route retrieval from an explicit query plan."""

        if self.index_version != "v2":
            raise RuntimeError("search_with_plan requires RAGSearchEngine(workflow_version='v2').")
        started = time.time()
        trace = StageTiming()
        final_k = k or query_plan.retrieval_policy.final_k
        if final_k < 1 or not query_plan.subqueries:
            self.last_trace = {
                "workflow_version": "v2",
                "query_plan": query_plan.to_dict(),
                "total_search": 0,
            }
            return []

        candidates: Dict[str, SearchResult] = {}
        comparison_embeddings: Dict[str, List[float]] = {}
        if query_plan.question_type == "comparison":
            texts = [subquery.text for subquery in query_plan.subqueries]
            with trace.time("comparison.embedding_batch"):
                if hasattr(self.embedding_service, "embed_batch_cached"):
                    vectors = self.embedding_service.embed_batch_cached(texts)
                elif hasattr(self.embedding_service, "embed_batch"):
                    vectors = self.embedding_service.embed_batch(texts)
                else:
                    vectors = [self.embedding_service.embed(text) for text in texts]
            comparison_embeddings = {
                subquery.subquery_id: vector
                for subquery, vector in zip(query_plan.subqueries, vectors)
            }
        subquery_results: List[tuple[PlannedSubquery, List[SearchResult]]] = []
        if comparison_embeddings:
            allowed_sources = [
                source
                for source in self.source_types
                if source in set(query_plan.source_policy.allowed_sources or self.source_types)
            ]
            # Initialize shared read-only indexes before worker threads enter
            # Chroma/lexical/field search.  This avoids first-load races while
            # keeping the parallel branch strictly comparison-only.
            for source_type in allowed_sources:
                self._ensure_source_cache(source_type)
                if self.enable_hybrid:
                    self._ensure_lexical_index(source_type)
                if query_plan.retrieval_policy.require_field_index:
                    self._ensure_field_index(source_type)

            def retrieve_comparison(subquery: PlannedSubquery) -> tuple[PlannedSubquery, List[SearchResult]]:
                return (
                    subquery,
                    self._search_with_cache_v2(
                        query_embedding=comparison_embeddings[subquery.subquery_id],
                        threshold=threshold,
                        query_plan=query_plan,
                        subquery=subquery,
                        trace=None,
                    ),
                )

            workers = min(
                len(query_plan.subqueries),
                get_int("RAG_COMPARISON_RETRIEVAL_WORKERS", 6, minimum=1),
            )
            with trace.time("comparison.parallel_retrieval", workers=workers):
                with ThreadPoolExecutor(max_workers=workers) as executor:
                    subquery_results = list(executor.map(retrieve_comparison, query_plan.subqueries))
        else:
            for subquery in query_plan.subqueries:
                with trace.time(f"{subquery.subquery_id}.embedding"):
                    query_embedding = self.embedding_service.embed(subquery.text)
                with trace.time(f"{subquery.subquery_id}.retrieval"):
                    sub_results = self._search_with_cache_v2(
                        query_embedding=query_embedding,
                        threshold=threshold,
                        query_plan=query_plan,
                        subquery=subquery,
                        trace=trace,
                    )
                subquery_results.append((subquery, sub_results))

        for subquery, sub_results in subquery_results:
            for result in sub_results:
                result.metadata["subquery_id"] = subquery.subquery_id
                result.metadata["retrieval_route"] = subquery.route
                self._apply_subquery_provenance(result, subquery)
                comparison_arm = (
                    str(subquery.comparison_arm or "")
                    if query_plan.question_type == "comparison"
                    else ""
                )
                key = self._comparison_candidate_key(result, comparison_arm)
                previous = candidates.get(key)
                if previous is None:
                    candidates[key] = result
                elif result.ranking_score > previous.ranking_score:
                    self._merge_result_provenance(result, previous)
                    candidates[key] = result
                else:
                    self._merge_result_provenance(previous, result)

        results = list(candidates.values())
        results.sort(key=lambda result: result.ranking_score, reverse=True)
        if query_plan.question_type == "comparison":
            top_k = self._comparison_balanced_results_v2(
                results,
                final_k,
                list(query_plan.sufficiency_profile.require_comparison_arms or []),
            )
        else:
            top_k = self._document_diverse_results_v2(results, final_k, query_plan.explicit_entities)
        trace.add("total_search", (time.time() - started) * 1000)
        self.last_trace = trace.to_dict()
        self.last_trace.update(
            {
                "workflow_version": "v2",
                "query_plan": query_plan.to_dict(),
                "candidate_count": len(results),
                "returned_count": len(top_k),
                "source_distribution": self._source_distribution(top_k),
                "score_breakdowns": [
                    result.metadata.get("score_breakdown", {})
                    for result in top_k
                ],
            }
        )
        return top_k

    @staticmethod
    def _comparison_candidate_key(result: SearchResult, comparison_arm: str = "") -> str:
        """Keep identical chunks separate across comparison arms only."""

        base = f"{result.source_type}:{result.chunk_id or result.qualified_id}"
        return f"{base}:{comparison_arm}" if comparison_arm else base

    @staticmethod
    def _merge_result_provenance(target: SearchResult, source: SearchResult) -> None:
        """Merge multi-subquery provenance without changing the winning score/content."""
        list_fields = (
            "target_entities",
            "entity_ids",
            "query_entity_ids",
            "entity_labels",
            "entity_aliases",
            "evidence_categories",
            "query_evidence_categories",
            "subquery_ids",
            "comparison_dimensions",
            "comparison_metrics",
        )
        for field_name in list_fields:
            values = []
            for metadata in (target.metadata, source.metadata):
                raw = metadata.get(field_name, [])
                if isinstance(raw, str):
                    raw = [raw]
                values.extend(str(item) for item in (raw or []) if str(item).strip())
            target.metadata[field_name] = list(dict.fromkeys(values))
        if not target.metadata.get("target_entity") and source.metadata.get("target_entity"):
            target.metadata["target_entity"] = source.metadata["target_entity"]
        if not target.metadata.get("comparison_arm") and source.metadata.get("comparison_arm"):
            target.metadata["comparison_arm"] = source.metadata["comparison_arm"]
        profile_scores: Dict[str, float] = {}
        for metadata in (target.metadata, source.metadata):
            for subquery_id, raw_score in dict(
                metadata.get("comparison_profile_scores", {}) or {}
            ).items():
                try:
                    score = float(raw_score)
                except (TypeError, ValueError):
                    continue
                profile_scores[str(subquery_id)] = max(
                    score,
                    profile_scores.get(str(subquery_id), float("-inf")),
                )
        if profile_scores:
            target.metadata["comparison_profile_scores"] = profile_scores
        profile_fields: Dict[str, List[str]] = {}
        for metadata in (target.metadata, source.metadata):
            for subquery_id, fields in dict(
                metadata.get("comparison_profile_matched_fields", {}) or {}
            ).items():
                raw_fields = fields if isinstance(fields, list) else [fields]
                profile_fields[str(subquery_id)] = list(
                    dict.fromkeys(
                        [
                            *profile_fields.get(str(subquery_id), []),
                            *(str(field) for field in raw_fields if str(field).strip()),
                        ]
                    )
                )
        if profile_fields:
            target.metadata["comparison_profile_matched_fields"] = profile_fields

    @staticmethod
    def _merge_v2_provenance(target: SearchResult, source: SearchResult) -> None:
        RAGSearchEngine._merge_result_provenance(target, source)

    @staticmethod
    def _apply_subquery_provenance(result: SearchResult, subquery: PlannedSubquery) -> None:
        metadata = result.metadata
        metadata["subquery_ids"] = list(
            dict.fromkeys([*(metadata.get("subquery_ids") or []), subquery.subquery_id])
        )
        entity_id = subquery.entity_id or subquery.comparison_arm
        if entity_id:
            metadata["target_entity"] = entity_id
            metadata["comparison_arm"] = entity_id
            metadata["target_entities"] = list(
                dict.fromkeys([*(metadata.get("target_entities") or []), entity_id])
            )
            metadata["entity_ids"] = list(
                dict.fromkeys([*(metadata.get("entity_ids") or []), entity_id])
            )
            metadata["query_entity_ids"] = list(
                dict.fromkeys([*(metadata.get("query_entity_ids") or []), entity_id])
            )
        if subquery.entity_label:
            metadata["entity_labels"] = list(
                dict.fromkeys([*(metadata.get("entity_labels") or []), subquery.entity_label])
            )
        metadata["entity_aliases"] = list(
            dict.fromkeys([*(metadata.get("entity_aliases") or []), *subquery.entity_aliases])
        )
        if subquery.evidence_category:
            metadata["evidence_categories"] = list(
                dict.fromkeys(
                    [*(metadata.get("evidence_categories") or []), subquery.evidence_category]
                )
            )
        if subquery.comparison_dimension:
            metadata["comparison_dimensions"] = list(
                dict.fromkeys(
                    [
                        *(metadata.get("comparison_dimensions") or []),
                        subquery.comparison_dimension,
                    ]
                )
            )
        if subquery.comparison_metric:
            metadata["comparison_metrics"] = list(
                dict.fromkeys(
                    [
                        *(metadata.get("comparison_metrics") or []),
                        subquery.comparison_metric,
                    ]
                )
            )
        if subquery.comparison_arm:
            profile_scores = dict(metadata.get("comparison_profile_scores", {}) or {})
            profile_scores[subquery.subquery_id] = float(
                getattr(result, "ranking_score", 0.0)
                or metadata.get("fused_score", 0.0)
                or getattr(result, "similarity", 0.0)
                or 0.0
            )
            metadata["comparison_profile_scores"] = profile_scores
            profile_fields = dict(
                metadata.get("comparison_profile_matched_fields", {}) or {}
            )
            profile_fields[subquery.subquery_id] = list(
                dict.fromkeys(
                    str(field)
                    for field in (metadata.get("matched_fields", []) or [])
                    if str(field).strip()
                )
            )
            metadata["comparison_profile_matched_fields"] = profile_fields
            metadata["query_evidence_categories"] = list(
                dict.fromkeys(
                    [
                        *(metadata.get("query_evidence_categories") or []),
                        subquery.evidence_category,
                    ]
                )
            )

    def search_v2(self, plan: StrictSSBRQueryPlan) -> List[Candidate]:
        """Execute the shared strict RAG v2 query-plan contract.

        The Chinese project keeps its mature multi-source retrieval engine. This
        adapter lets the shared Chinese/English v2 workflow call the same
        ``search_v2`` entrypoint while reusing that existing retrieval backend.
        """

        started = time.time()
        self.workflow_version = "v2"
        self.index_version = "v2"
        self.last_v2_field_records = []
        legacy_plan = self._legacy_plan_from_strict(plan)
        results = self.search_with_plan(
            legacy_plan,
            k=max(1, plan.retrieval_policy.candidate_pool_size),
        )
        if self._should_document_semantic_rerank(plan):
            results = self._document_semantic_rerank(
                # The normalized retrieval query is language-independent for
                # equivalent Chinese/English questions.  Keep user wording for
                # generation, but rank the shared corpus identically.
                plan.normalized_query,
                results,
                limit=max(1, plan.retrieval_policy.candidate_pool_size),
            )
        self.last_v2_field_records = self._strict_field_records_from_results(results)
        self.last_v2_index_versions = self._v2_index_versions()
        self.last_stage_timings_ms = {
            key: int(value)
            for key, value in getattr(self, "last_trace", {}).items()
            if isinstance(value, (int, float))
        }
        self.last_stage_timings_ms["v2_search_total"] = int((time.time() - started) * 1000)
        self.last_diagnostics = dict(getattr(self, "last_trace", {}) or {})
        self.last_diagnostics.update(
            {
                "rag_workflow_version": "v2",
                "strict_query_plan": plan.to_dict(),
                "field_record_count": len(self.last_v2_field_records),
                "index_versions": self.last_v2_index_versions,
            }
        )
        return [self._candidate_from_search_result(result) for result in results]

    def _should_document_semantic_rerank(self, plan: StrictSSBRQueryPlan) -> bool:
        """Keep strict extraction/design workflows on their existing ranking path."""

        if not self.enable_document_semantic_rerank:
            return False
        if is_exact_document_query(plan.original_query):
            return False
        return (
            str(plan.task_type) in {"answer", "search_only"}
            and str(plan.question_type)
            in {"direct_lookup", "mechanism_explanation", "property_targeting"}
        )

    def _document_semantic_rerank(
        self,
        query: str,
        results: List[SearchResult],
        *,
        limit: int,
    ) -> List[SearchResult]:
        started = time.time()
        semantic_scores: Dict[str, float] = {}
        try:
            semantic_scores = self._get_document_ranker().rank(query)
        except Exception as exc:
            # Retrieval remains available if the optional local model/cache is
            # unavailable.  We still collapse duplicate chunks so a top-k
            # answer never wastes multiple recommendations on one document.
            logger.warning("Document semantic rerank unavailable: %s", exc)
        reranked = rerank_document_candidates(
            results,
            semantic_scores,
            limit=limit,
        )
        self.last_trace["document_semantic_rerank_ms"] = int(
            (time.time() - started) * 1000
        )
        self.last_trace["document_semantic_candidate_documents"] = len(reranked)
        self.last_trace["document_semantic_enabled"] = bool(semantic_scores)
        return reranked

    def _legacy_plan_from_strict(self, plan: StrictSSBRQueryPlan) -> SSBRQueryPlan:
        allowed_sources = self._allowed_sources_from_strict(plan)
        expected_sources = self._expected_sources_from_strict(plan, allowed_sources)
        source_policy = SourcePolicy(
            allowed_sources=allowed_sources,
            expected_sources=expected_sources,
            min_per_source=plan.source_policy.min_per_required_source
            if getattr(plan.source_policy, "mode", "any") == "balanced"
            else 0,
        )
        required_fields = self._legacy_required_fields(plan.required_fields)
        retrieval_policy = RetrievalPolicy(
            initial_k=max(
                plan.retrieval_policy.dense_top_k,
                plan.retrieval_policy.lexical_top_k,
                plan.retrieval_policy.field_top_k,
            ),
            final_k=plan.retrieval_policy.candidate_pool_size,
            dense_weight=1.0,
            lexical_weight=1.0,
            field_weight=1.35,
            require_field_index=bool(required_fields)
            or any(subquery.route in {"field", "hybrid"} and subquery.required_fields for subquery in plan.subqueries),
            require_source_balance=getattr(plan.source_policy, "mode", "any") == "balanced",
        )
        subqueries: List[PlannedSubquery] = []
        for subquery in plan.subqueries:
            route = "field_first" if subquery.route == "field" else "hybrid_field" if subquery.required_fields else "hybrid"
            subqueries.append(
                PlannedSubquery(
                    subquery_id=subquery.subquery_id,
                    text=subquery.query,
                    route=route,
                    required_fields=self._legacy_required_fields(subquery.required_fields or plan.required_fields),
                    expected_sources=expected_sources,
                    comparison_arm=subquery.entity_id or subquery.target_entity,
                    entity_id=subquery.entity_id,
                    entity_label=subquery.entity_label,
                    entity_aliases=list(subquery.entity_aliases),
                    evidence_category=subquery.evidence_category,
                    comparison_dimension=subquery.comparison_dimension,
                    comparison_metric=subquery.comparison_metric,
                )
            )
        profile = SufficiencyProfile(
            require_numeric_evidence=plan.sufficiency_profile.require_numeric,
            require_comparison_arms=plan.sufficiency_profile.require_comparison_sides,
            require_source_coverage=expected_sources if plan.sufficiency_profile.require_cross_kb else [],
            require_evidence_categories=plan.sufficiency_profile.require_formula_categories,
            min_supporting_items=plan.sufficiency_profile.minimum_evidence_items,
        )
        return SSBRQueryPlan(
            original_query=plan.original_query,
            normalized_query=plan.normalized_query,
            task_type=plan.task_type,
            question_type=plan.question_type,
            subqueries=subqueries,
            required_fields=required_fields,
            source_policy=source_policy,
            retrieval_policy=retrieval_policy,
            sufficiency_profile=profile,
            explicit_entities=list(getattr(plan, "explicit_entities", []) or []),
        )

    def _allowed_sources_from_strict(self, plan: StrictSSBRQueryPlan) -> List[str]:
        mode = getattr(plan.source_policy, "mode", "any")
        if mode == "journal_only":
            return ["journal"]
        if mode == "thesis_only":
            return ["thesis"]
        if mode == "patent_only":
            return ["patent"]
        return list(self.source_types) or list(get_knowledge_sources(self.index_version))

    def _expected_sources_from_strict(self, plan: StrictSSBRQueryPlan, allowed_sources: List[str]) -> List[str]:
        required = []
        if plan.source_policy.require_journal:
            required.append("journal")
        if plan.source_policy.require_thesis:
            required.append("thesis")
        if getattr(plan.source_policy, "require_patent", False):
            required.append("patent")
        return [source for source in required if source in allowed_sources]

    def _legacy_required_fields(self, fields: List[str]) -> List[str]:
        aliases = {
            "tensile strength": "tensile_strength",
            "elongation at break": "elongation",
            "functionalization degree": "functionalization_degree",
            "functional group": "functional_group",
            "coupling agent": "coupling_agent",
            "payne effect": "payne_effect",
            "styrene content": "styrene_content",
            "vinyl content": "vinyl_content",
            "mixing/cure condition": "mixing/cure condition",
            "tan delta at 0": "tan_delta_0c",
            "tan delta at 60": "tan_delta_60c",
            "tg": "tg",
            "mn": "mn",
            "mw": "mw",
            "pdi": "pdi",
        }
        output: List[str] = []
        for field in fields:
            normalized = str(field).strip()
            key = aliases.get(normalized.lower(), normalized)
            if key not in output:
                output.append(key)
        return output

    def _strict_field_records_from_results(self, results: List[SearchResult]) -> List[StrictSSBRFieldRecord]:
        records: List[StrictSSBRFieldRecord] = []
        seen: set[str] = set()
        for result in results:
            for raw in result.metadata.get("field_records", []) or []:
                if not isinstance(raw, dict):
                    continue
                key = "|".join(
                    str(raw.get(part) or result.metadata.get(part) or "")
                    for part in ("chunk_id", "metric_name", "raw_value", "evidence_text")
                )
                if key in seen:
                    continue
                seen.add(key)
                records.append(
                    StrictSSBRFieldRecord(
                        chunk_id=str(raw.get("chunk_id") or result.chunk_id),
                        qualified_id=str(raw.get("qualified_id") or result.sample_id),
                        source_type=str(raw.get("source_type") or result.source_type),
                        metric_name=str(raw.get("metric_name") or ""),
                        raw_value=str(raw.get("raw_value") or ""),
                        normalized_value=raw.get("normalized_value"),
                        unit=raw.get("unit"),
                        condition=raw.get("condition"),
                        material_entity=raw.get("material_entity"),
                        page=raw.get("page"),
                        evidence_text=str(raw.get("evidence_text") or result.content),
                        confidence=float(raw.get("confidence") or result.metadata.get("field_score") or result.similarity),
                        extractor_version=str(raw.get("extractor_version") or "legacy-field-index-v2"),
                        numeric_evidence_eligible=bool(raw.get("numeric_evidence_eligible", True)),
                        source_file=str(raw.get("source_file") or result.summary_path),
                        document_title=str(raw.get("document_title") or result.document_title),
                        metadata=dict(raw.get("metadata") or result.metadata),
                    )
                )
        return records

    def _candidate_from_search_result(self, result: SearchResult) -> Candidate:
        metadata = dict(result.metadata or {})
        metadata.setdefault("source_type", result.source_type)
        metadata.setdefault("source_label", result.source_label)
        metadata.setdefault("document_title", result.document_title)
        metadata.setdefault("score_breakdown", metadata.get("score_breakdown", {}))
        return Candidate(
            sample_id=result.sample_id,
            similarity=result.ranking_score,
            content=result.content,
            summary_path=result.summary_path,
            source_type=result.source_type,
            source_label=result.source_label,
            document_title=result.document_title,
            metadata=metadata,
            chunk_id=result.chunk_id,
            section_heading=result.section_heading,
            evidence_view=result.content,
        )

    def expand_generation_context(
        self,
        ranked_results: List[Any],
        plan: StrictSSBRQueryPlan,
    ) -> List[Any]:
        """Merge read-only canonical neighbors into cloned generation anchors."""

        if str(getattr(plan, "task_type", "")) not in {"answer", "synthesize"}:
            return list(ranked_results)
        diagnostics: Dict[str, Any] = {
            "anchor_count": len(ranked_results),
            "expanded_count": 0,
            "member_chunk_count": 0,
            "errors": [],
        }
        self.last_context_expansion_diagnostics = diagnostics
        try:
            index = getattr(self, "_lexical_index_v2", None) or get_lexical_index("v2")
        except Exception as exc:
            diagnostics["errors"].append(str(exc))
            return list(ranked_results)
        if not hasattr(index, "context_window"):
            return list(ranked_results)

        radius = get_int("RAG_CONTEXT_NEIGHBOR_RADIUS", 1, minimum=0)
        ordinary_limit = get_int("RAG_CONTEXT_ORDINARY_MAX_CHARS", 1800, minimum=200)
        table_limit = get_int("RAG_CONTEXT_TABLE_MAX_CHARS", 2600, minimum=400)
        focus_terms = _context_focus_terms(plan)
        expanded: List[Any] = []
        for anchor in ranked_results:
            chunk_id = str(getattr(anchor, "chunk_id", "") or "")
            anchor_text = str(
                getattr(anchor, "evidence_view", "")
                or getattr(anchor, "content", "")
                or ""
            ).strip()
            if not chunk_id or not anchor_text:
                expanded.append(anchor)
                continue
            structured = _needs_structural_context(anchor_text, plan)
            try:
                rows = index.context_window(
                    chunk_id,
                    radius=radius,
                    include_same_page=structured,
                    same_page_limit=4,
                )
            except Exception as exc:
                diagnostics["errors"].append(f"{chunk_id}: {exc}")
                expanded.append(anchor)
                continue
            members = [row for row in rows if str(row.get("chunk_id") or "") != chunk_id]
            if not members:
                expanded.append(anchor)
                continue

            max_chars = table_limit if structured else ordinary_limit
            anchor_budget = min(
                len(anchor_text),
                max(600, int(max_chars * (0.52 if structured else 0.55))),
            )
            focused_anchor = _focused_context_fragment(
                anchor_text, plan, anchor_budget, focus_terms=focus_terms
            )
            focus_applied = len(anchor_text) > anchor_budget
            member_rows = []
            for row_index, row in enumerate(members):
                text = str(row.get("content") or "").strip()
                if not text or text in anchor_text:
                    continue
                member_rows.append(
                    (
                        _context_fragment_score(text, plan, focus_terms=focus_terms),
                        row_index,
                        row,
                        text,
                    )
                )
            member_limit = 3 if structured else 2
            chosen_rows = sorted(
                sorted(member_rows, key=lambda value: (-value[0], value[1]))[:member_limit],
                key=lambda value: value[1],
            )
            sections = [focused_anchor]
            label_chars = sum(
                len(str(row.get("section") or f"PDF p.{row.get('page_number')}")) + 4
                for _score_value, _row_index, row, _text_value in chosen_rows
            )
            remaining = max(0, max_chars - len(focused_anchor) - label_chars - 2 * len(chosen_rows))
            for position, (_score_value, _row_index, row, text) in enumerate(chosen_rows):
                rows_left = len(chosen_rows) - position
                row_budget = max(1, remaining // max(1, rows_left))
                fragment = _focused_context_fragment(
                    text, plan, row_budget, focus_terms=focus_terms
                )
                focus_applied = focus_applied or len(text) > row_budget
                remaining = max(0, remaining - len(fragment))
                locator = str(row.get("section") or f"PDF p.{row.get('page_number')}")
                sections.append(f"[{locator}]\n{fragment}")
            merged = "\n\n".join(section for section in sections if section).strip()
            if len(merged) > max_chars:
                merged = merged[:max_chars].rstrip()
            if merged == anchor_text:
                expanded.append(anchor)
                continue

            clone = copy.copy(anchor)
            metadata = dict(getattr(anchor, "metadata", {}) or {})
            metadata.update(
                {
                    "hit_chunk": merged,
                    "context_expansion_applied": True,
                    "context_window_anchor_chunk_id": chunk_id,
                    "context_window_chunk_ids": [
                        str(row.get("chunk_id") or "")
                        for row in rows
                        if str(row.get("chunk_id") or "") == chunk_id
                        or str(row.get("chunk_id") or "") in {
                            str(value.get("chunk_id") or "")
                            for _score_value, _row_index, value, _text_value in chosen_rows
                        }
                    ],
                    "context_window_available_chunk_ids": [
                        str(row.get("chunk_id") or "") for row in rows
                    ],
                    "context_window_pages": list(
                        dict.fromkeys(
                            int(row["page_number"])
                            for row in [
                                *[
                                    value
                                    for value in rows
                                    if str(value.get("chunk_id") or "") == chunk_id
                                ],
                                *[
                                    value
                                    for _score_value, _row_index, value, _text_value in chosen_rows
                                ],
                            ]
                            if row.get("page_number") is not None
                        )
                    ),
                    "context_window_source_locators": [
                        str(row.get("source_locator") or "")
                        for _score_value, _row_index, row, _text_value in chosen_rows
                    ],
                    "context_window_structured": structured,
                    "context_window_focus_applied": focus_applied,
                }
            )
            clone.metadata = metadata
            clone.content = merged
            clone.evidence_view = merged
            expanded.append(clone)
            diagnostics["expanded_count"] += 1
            diagnostics["member_chunk_count"] += 1 + len(chosen_rows)
        return expanded

    def _v2_index_versions(self) -> Dict[str, Any]:
        sources: List[Dict[str, Any]] = []
        for source_type in self.source_types:
            try:
                cache = self._get_vector_cache(source_type)
                sources.append(
                    {
                        "knowledge_base": source_type,
                        "collection_name": cache.store.collection_name,
                        "persist_dir": str(cache.store.persist_dir),
                        "count": cache.store.count(),
                    }
                )
            except Exception as exc:
                sources.append({"knowledge_base": source_type, "error": str(exc)})
        return {
            "workflow": "v2",
            "vector_collections": sources,
            "legacy_field_index": str(get_field_index().db_path),
        }

    def _clear_v2_vector_store(self, cache: VectorStoreAdapter) -> None:
        cache.store.clear()
        if hasattr(cache.store, "close"):
            cache.store.close()

    def _build_v2_vector_cache_from_prepared_chunks(
        self,
        cache: VectorStoreAdapter,
        chunks: List[PreparedChunk],
        *,
        force_rebuild: bool = False,
    ) -> int:
        source = str(
            getattr(cache, "source_type", "")
            or getattr(cache, "knowledge_base", "")
            or "journal"
        )
        source_chunks = [chunk for chunk in chunks if chunk.source_type == source]
        if force_rebuild:
            self._clear_v2_vector_store(cache)
        if not source_chunks:
            return 0

        embedding_signature = (
            self.embedding_service.embedding_signature()
            if hasattr(self.embedding_service, "embedding_signature")
            else "unknown"
        )
        existing = {} if force_rebuild else cache.store.get_all_metadatas()
        if force_rebuild:
            to_update = list(source_chunks)
        else:
            to_update = [
                chunk
                for chunk in source_chunks
                if chunk.chunk_id not in existing
                or existing.get(chunk.chunk_id, {}).get("content_hash") != chunk.content_hash
                or existing.get(chunk.chunk_id, {}).get("ingestion_schema_version") != "ssbr-rag-v2"
                or existing.get(chunk.chunk_id, {}).get("embedding_signature") != embedding_signature
            ]
        source_chunk_ids = {chunk.chunk_id for chunk in source_chunks}
        stale_ids = [
            doc_id
            for doc_id, metadata in existing.items()
            if metadata.get("ingestion_schema_version") == "ssbr-rag-v2"
            and metadata.get("source_type") == source
            and doc_id not in source_chunk_ids
        ]
        if stale_ids:
            cache.store.delete_documents(stale_ids)
        if not to_update:
            return 0

        model = getattr(self.embedding_service, "model", "")
        backend = getattr(self.embedding_service, "backend", "")
        batch_size = max(1, _env_int("RAG_V2_VECTOR_UPSERT_BATCH_SIZE", 256))
        updated = 0
        for start in range(0, len(to_update), batch_size):
            batch_chunks = to_update[start:start + batch_size]
            texts = [chunk.content for chunk in batch_chunks]
            try:
                embeddings = self.embedding_service.embed_batch(texts)
            except AttributeError:
                embeddings = [self.embedding_service.embed(text) for text in texts]
            if len(embeddings) != len(texts):
                raise RuntimeError(f"Expected {len(texts)} embeddings, got {len(embeddings)}")
            metadatas = []
            for chunk in batch_chunks:
                metadata = dict(chunk.metadata)
                metadata["ingestion_schema_version"] = chunk.ingestion_schema_version
                metadata["chunk_id"] = chunk.chunk_id
                metadata["qualified_id"] = chunk.qualified_id
                metadata["content_hash"] = chunk.content_hash
                metadata["embedding_signature"] = embedding_signature
                metadata["embedding_backend"] = backend
                metadata["embedding_model"] = model
                metadata["rag_workflow_version"] = "v2"
                metadatas.append({key: _chroma_metadata_value(value) for key, value in metadata.items()})
            cache.store.add_documents(
                [chunk.chunk_id for chunk in batch_chunks],
                texts,
                embeddings,
                metadatas,
            )
            updated += len(batch_chunks)
        return updated

    def _source_bucket(self, result: SearchResult) -> str:
        return str((result.metadata or {}).get("source_type") or result.source_type or "journal")

    @staticmethod
    def _kb_weight(metadata: Dict[str, Any], query: str) -> float:
        source = str(
            metadata.get("knowledge_base")
            or metadata.get("source_type")
            or "journal"
        ).strip().lower()
        if source == "thesis":
            if re.search(r"\b(?:thesis|dissertation)\b", query or "", flags=re.IGNORECASE):
                return THESIS_QUERY_WEIGHT
            return THESIS_KB_WEIGHT
        return LITERATURE_KB_WEIGHT

    def _adjust_similarity_for_kb_status(
        self,
        similarity: float,
        query: str,
        sample_id: str,
        metadata: Dict[str, Any],
    ) -> float:
        adjusted = float(similarity) * self._kb_weight(metadata, query)
        if str(metadata.get("kb_status", "")).strip().lower() != "rejected":
            metadata["kb_status_adjustment"] = "none"
            return adjusted
        explicit_ids = {
            item.upper() for item in self._explicit_sample_ids_from_query(query or "")
        }
        if str(sample_id).upper() in explicit_ids:
            metadata["kb_status_adjustment"] = "none"
            return adjusted
        metadata["kb_status_adjustment"] = "rejected_penalty"
        return adjusted * float(os.environ.get("RAG_REJECTED_SAMPLE_WEIGHT", "0.35"))

    @staticmethod
    def _explicit_sample_ids_from_query(query: str) -> List[str]:
        """Compatibility helper for the pre-v2 English retrieval API."""

        range_match = re.search(
            r"\bSSBR-(\d{3})\s+(?:to|through|[-–—])\s+SSBR-(\d{3})\b",
            query,
            flags=re.IGNORECASE,
        )
        if range_match:
            start, end = (int(value) for value in range_match.groups())
            if start <= end and end - start <= 100:
                return [f"SSBR-{number:03d}" for number in range(start, end + 1)]
        return list(dict.fromkeys(re.findall(r"\bSSBR-\d{3}\b", query, flags=re.IGNORECASE)))

    def _fuse_dense_and_lexical(
        self,
        dense: List[SearchResult],
        lexical: List[SearchResult],
    ) -> List[SearchResult]:
        for result in dense:
            result.metadata["retrieval_channels"] = list(
                dict.fromkeys([*(result.metadata.get("retrieval_channels") or []), "dense"])
            )
            result.metadata["dense_score"] = result.similarity
        for result in lexical:
            result.metadata["retrieval_channels"] = list(
                dict.fromkeys([*(result.metadata.get("retrieval_channels") or []), "lexical"])
            )
            result.metadata["lexical_score"] = result.similarity
        merged = self._merge_v2_results([*dense, *lexical])
        return sorted(merged, key=lambda item: item.ranking_score, reverse=True)

    def _select_top_k_with_source_floor(
        self,
        results: List[SearchResult],
        intent: str,
        k: int,
    ) -> List[SearchResult]:
        if k < 1:
            return []
        if intent == "thesis_pure":
            ranked = sorted(results, key=lambda row: self._source_bucket(row) == "thesis", reverse=True)
            return ranked[:k]
        if intent == "journal_pure":
            ranked = sorted(results, key=lambda row: self._source_bucket(row) == "journal", reverse=True)
            return ranked[:k]
        selected: List[SearchResult] = []
        if intent in {"cross_kb", "comparison", "formula/design"}:
            for source_type in ("journal", "thesis", "patent"):
                hit = next((row for row in results if self._source_bucket(row) == source_type), None)
                if hit is not None and hit not in selected:
                    selected.append(hit)
                    if len(selected) >= k:
                        return selected
        selected.extend(row for row in results if row not in selected)
        return selected[:k]

    def _v2_dedupe_key(self, result: SearchResult) -> tuple[str, str, str]:
        source = self._source_bucket(result)
        metadata = result.metadata or {}
        qualified_id = str(metadata.get("qualified_id") or result.sample_id)
        chunk_or_hash = str(result.chunk_id or metadata.get("content_hash") or result.content[:120])
        return source, qualified_id, chunk_or_hash

    def _merge_v2_results(self, results: List[SearchResult]) -> List[SearchResult]:
        merged: Dict[tuple[str, str, str], SearchResult] = {}
        for result in results:
            key = self._v2_dedupe_key(result)
            existing = merged.get(key)
            if existing is None:
                merged[key] = result
                continue
            existing_channels = set(existing.metadata.get("retrieval_channels", []))
            new_channels = set(result.metadata.get("retrieval_channels", []))
            existing.metadata["retrieval_channels"] = sorted(existing_channels | new_channels)
            for score_key in ("dense_score", "lexical_score", "field_score"):
                existing.metadata[score_key] = max(
                    float(existing.metadata.get(score_key) or 0.0),
                    float(result.metadata.get(score_key) or 0.0),
                )
            existing.metadata["matched_fields"] = sorted(
                set(existing.metadata.get("matched_fields", []))
                | set(result.metadata.get("matched_fields", []))
            )
            if result.similarity > existing.similarity:
                existing.similarity = result.similarity
                existing.ranking_score = result.ranking_score
                existing.content = result.content or existing.content
                existing.section_heading = result.section_heading or existing.section_heading
        return list(merged.values())

    def _finalize_v2_score(self, result: SearchResult, subquery_id: str) -> None:
        metadata = result.metadata
        dense_score = float(metadata.get("dense_score") or 0.0)
        lexical_score = float(metadata.get("lexical_score") or 0.0)
        field_score = float(metadata.get("field_score") or 0.0)
        source_boost = 0.04 if metadata.get("source_floor_selected") else 0.0
        final_score = (
            max(result.similarity, dense_score)
            + min(0.18, lexical_score * 0.18)
            + min(0.32, field_score * 0.32)
            + source_boost
        )
        result.similarity = final_score
        result.ranking_score = final_score
        channels = sorted(set(metadata.get("retrieval_channels", [])))
        metadata["retrieval_channels"] = channels
        metadata["retrieval_route"] = "+".join(channels) if channels else metadata.get("retrieval_route", "hybrid")
        metadata["source_boost"] = source_boost
        metadata["final_score"] = final_score
        metadata["score_breakdown"] = {
            "dense_score": dense_score,
            "lexical_score": lexical_score,
            "field_score": field_score,
            "quality_score": float(metadata.get("quality_score") or 0.0),
            "rerank_score": metadata.get("rerank_score"),
            "source_boost": source_boost,
            "final_score": final_score,
            "matched_fields": metadata.get("matched_fields", []),
            "retrieval_route": metadata["retrieval_route"],
            "subquery_id": metadata.get("subquery_id") or subquery_id,
        }

    def _ensure_source_cache(self, source_type: str) -> VectorStoreAdapter:
        cache = self._get_vector_cache(source_type)
        if source_type in self._cache_initialized:
            return cache
        cache.load()
        if getattr(cache, "read_only", False):
            if not cache.manifest_path.is_file():
                raise RuntimeError(
                    f"[{cache.source_label}] canonical index manifest is missing: "
                    f"{cache.manifest_path}"
                )
            if cache.store.count() == 0:
                raise RuntimeError(
                    f"[{cache.source_label}] canonical vector collection is empty"
                )
            self._cache_initialized.add(source_type)
            return cache
        if self.index_version == "v2" and self.strict_v2:
            if cache.store.count() == 0:
                raise RuntimeError(
                    f"[{cache.source_label}] strict RAG v2 vector index is empty; "
                    "run scripts/build_rag_v2_indexes.py --force."
                )
            self._cache_initialized.add(source_type)
            return cache
        if not self.auto_update_index:
            if cache.store.count() == 0:
                raise RuntimeError(
                    f"[{cache.source_label}] 向量索引为空，且 RAG_AUTO_UPDATE_INDEX=false。"
                    "请先运行索引构建脚本，或临时启用自动更新。"
                )
            self._cache_initialized.add(source_type)
            return cache
        chunks = cache.get_all_summaries()
        to_update, to_delete = cache.check_updates(chunks)
        if to_update or to_delete:
            logger.info(
                "[%s] 索引变化：更新 %s，删除 %s",
                cache.source_label,
                len(to_update),
                len(to_delete),
            )
            cache.build_cache(self.embedding_service)
        self._cache_initialized.add(source_type)
        return cache

    def _search_with_cache_v2(
        self,
        query_embedding: List[float],
        threshold: float,
        query_plan: SSBRQueryPlan,
        subquery: PlannedSubquery,
        trace: Optional[StageTiming] = None,
    ) -> List[SearchResult]:
        dense_by_source: Dict[str, List[SearchResult]] = {}
        lexical_by_source: Dict[str, List[SearchResult]] = {}
        field_by_source: Dict[str, List[SearchResult]] = {}
        source_types = [
            source for source in self.source_types
            if source in set(query_plan.source_policy.allowed_sources or self.source_types)
        ]
        comparison_profile_limit = (
            get_int("RAG_COMPARISON_PROFILE_TOP_K", 24, minimum=4)
            if query_plan.question_type == "comparison"
            else 0
        )
        search_limit = (
            max(query_plan.retrieval_policy.initial_k, comparison_profile_limit)
            if comparison_profile_limit
            else max(query_plan.retrieval_policy.initial_k, query_plan.retrieval_policy.final_k)
        )

        for source_type in source_types:
            with (trace.time(f"{subquery.subquery_id}.{source_type}.cache_ready") if trace else _nullcontext()):
                cache = self._ensure_source_cache(source_type)
            collection_count = cache.store.count()
            if collection_count == 0:
                continue
            dense_limit = min(collection_count, max(search_limit, self.per_source_k))
            explicit_hits = self._explicit_entity_hits(
                cache,
                source_type,
                query_plan.explicit_entities,
                limit_per_entity=dense_limit,
            )
            for result in explicit_hits:
                result.metadata["explicit_entity_score"] = 1.0
                lexical_by_source.setdefault(result.source_type, []).append(result)
            with (trace.time(f"{subquery.subquery_id}.{source_type}.dense_search") if trace else _nullcontext()):
                hits = cache.store.search(query_embedding, top_k=dense_limit)
            for doc_id, similarity, content, metadata in hits:
                if similarity < threshold:
                    continue
                result = self._result_from_hit(doc_id, similarity, content, metadata, source_type, cache.source_label)
                result.metadata["dense_similarity"] = similarity
                result.metadata["dense_score"] = similarity
                dense_by_source.setdefault(result.source_type, []).append(result)

            if self.enable_hybrid:
                with (trace.time(f"{subquery.subquery_id}.{source_type}.lexical_ready") if trace else _nullcontext()):
                    self._ensure_lexical_index(source_type)
                with (trace.time(f"{subquery.subquery_id}.{source_type}.lexical_search") if trace else _nullcontext()):
                    lexical_hits = get_lexical_index(self.index_version).search(subquery.text, source_type, dense_limit)
                for doc_id, lexical_score, content, metadata in lexical_hits:
                    result = self._result_from_hit(doc_id, lexical_score, content, metadata, source_type, cache.source_label)
                    result.metadata["lexical_score"] = lexical_score
                    lexical_by_source.setdefault(result.source_type, []).append(result)

            if query_plan.retrieval_policy.require_field_index or subquery.route in {"hybrid_field", "field_first"}:
                with (trace.time(f"{subquery.subquery_id}.{source_type}.field_ready") if trace else _nullcontext()):
                    self._ensure_field_index(source_type)
                with (trace.time(f"{subquery.subquery_id}.{source_type}.field_search") if trace else _nullcontext()):
                    field_hits = get_field_index().search(
                        subquery.text,
                        source_type,
                        top_k=dense_limit,
                        required_fields=subquery.required_fields or query_plan.required_fields,
                    )
                for doc_id, field_score, content, metadata in field_hits:
                    result = self._result_from_hit(doc_id, field_score, content, metadata, source_type, cache.source_label)
                    result.metadata["field_score"] = field_score
                    result.metadata["matched_fields"] = metadata.get("matched_fields", [])
                    result.metadata["field_records"] = metadata.get("field_records", [])
                    field_by_source.setdefault(result.source_type, []).append(result)

        fused = self._fuse_v2(dense_by_source, lexical_by_source, field_by_source, query_plan, subquery)
        results_by_source: Dict[str, List[SearchResult]] = {}
        for result in fused.values():
            results_by_source.setdefault(result.source_type, []).append(result)
        for source_results in results_by_source.values():
            source_results.sort(key=lambda result: result.ranking_score, reverse=True)

        result_limit = comparison_profile_limit or query_plan.retrieval_policy.final_k
        if query_plan.retrieval_policy.require_source_balance:
            selected = self._source_balanced_results_v2(
                results_by_source,
                result_limit,
                min_per_source=query_plan.source_policy.min_per_source,
                preferred_ids=query_plan.explicit_entities,
            )
        else:
            results = list(fused.values())
            results.sort(key=lambda result: result.ranking_score, reverse=True)
            selected = self._document_diverse_results_v2(
                results, result_limit, query_plan.explicit_entities
            )
        required_sources = list(query_plan.source_policy.expected_sources or [])
        if required_sources:
            for result in selected:
                result.metadata["rerank_required_sources"] = required_sources
                result.metadata["rerank_required_source"] = (
                    result.source_type in required_sources
                )
        return selected

    def _fuse_v2(
        self,
        dense_by_source: Dict[str, List[SearchResult]],
        lexical_by_source: Dict[str, List[SearchResult]],
        field_by_source: Dict[str, List[SearchResult]],
        query_plan: SSBRQueryPlan,
        subquery: PlannedSubquery,
    ) -> Dict[str, SearchResult]:
        fused: Dict[str, SearchResult] = {}
        all_sources = set(dense_by_source) | set(lexical_by_source) | set(field_by_source)
        policy = query_plan.retrieval_policy
        for source_type in all_sources:
            dense_rank = self._rank_by_chunk(dense_by_source.get(source_type, []))
            lexical_rank = self._rank_by_chunk(lexical_by_source.get(source_type, []))
            field_rank = self._rank_by_chunk(field_by_source.get(source_type, []))
            candidates: Dict[str, SearchResult] = {}
            for result in dense_by_source.get(source_type, []):
                candidates.setdefault(result.chunk_id or result.qualified_id, result)
            for result in lexical_by_source.get(source_type, []):
                key = result.chunk_id or result.qualified_id
                previous = candidates.get(key)
                if previous is None:
                    candidates[key] = result
                else:
                    previous.metadata["lexical_score"] = result.metadata.get("lexical_score", 0.0)
                    previous.metadata["lexical_rank"] = lexical_rank.get(key)
            for result in field_by_source.get(source_type, []):
                key = result.chunk_id or result.qualified_id
                previous = candidates.get(key)
                if previous is None:
                    candidates[key] = result
                else:
                    previous.metadata["field_score"] = result.metadata.get("field_score", 0.0)
                    previous.metadata["matched_fields"] = result.metadata.get("matched_fields", [])
                    previous.metadata["field_records"] = result.metadata.get("field_records", [])
                    previous.metadata["field_rank"] = field_rank.get(key)

            for key, result in candidates.items():
                score = 0.0
                if key in dense_rank:
                    score += policy.dense_weight / (self.rrf_k + dense_rank[key])
                    result.metadata["dense_rank"] = dense_rank[key]
                if key in lexical_rank:
                    score += policy.lexical_weight / (self.rrf_k + lexical_rank[key])
                    result.metadata["lexical_rank"] = lexical_rank[key]
                if key in field_rank:
                    score += policy.field_weight / (self.rrf_k + field_rank[key])
                    result.metadata["field_rank"] = field_rank[key]
                score += float(result.metadata.get("dense_similarity", 0.0)) * 0.001
                score += float(result.metadata.get("lexical_score", 0.0)) * 0.0005
                score += float(result.metadata.get("field_score", 0.0)) * 0.001
                if result.source_type in query_plan.source_policy.expected_sources and policy.source_boost:
                    score += policy.source_boost
                explicit_boost = 0.0
                if result.qualified_id.lower() in {item.lower() for item in query_plan.explicit_entities}:
                    explicit_boost = 5.0
                    score += explicit_boost
                    result.metadata["explicit_entity_match"] = True
                result.ranking_score = score if score > 0 else result.similarity
                result.metadata["fused_score"] = result.ranking_score
                result.metadata["query_type"] = query_plan.question_type
                result.metadata["subquery_id"] = subquery.subquery_id
                result.metadata["retrieval_route"] = subquery.route
                result.metadata["score_breakdown"] = {
                    "dense_score": result.metadata.get("dense_similarity", 0.0),
                    "lexical_score": result.metadata.get("lexical_score", 0.0),
                    "field_score": result.metadata.get("field_score", 0.0),
                    "dense_rank": result.metadata.get("dense_rank"),
                    "lexical_rank": result.metadata.get("lexical_rank"),
                    "field_rank": result.metadata.get("field_rank"),
                    "final_score": result.ranking_score,
                    "retrieval_route": subquery.route,
                    "subquery_id": subquery.subquery_id,
                    "matched_fields": result.metadata.get("matched_fields", []),
                    "explicit_entity_boost": explicit_boost,
                }
                fused_key = f"{result.source_type}:{key}"
                previous = fused.get(fused_key)
                if previous is None or result.ranking_score > previous.ranking_score:
                    fused[fused_key] = result
        return fused

    def _rank_by_chunk(self, results: List[SearchResult]) -> Dict[str, int]:
        ranks: Dict[str, int] = {}
        for rank, result in enumerate(results, 1):
            ranks.setdefault(result.chunk_id or result.qualified_id, rank)
        return ranks

    def _source_balanced_results_v2(
        self,
        results_by_source: Dict[str, List[SearchResult]],
        k: int,
        min_per_source: int = 0,
        preferred_ids: Optional[List[str]] = None,
    ) -> List[SearchResult]:
        selected: List[SearchResult] = []
        selected_keys: set[str] = set()
        doc_counts: Dict[str, int] = {}
        if min_per_source > 0:
            for source_type in self.source_types:
                source_added = 0
                for result in results_by_source.get(source_type, []):
                    if source_added >= min_per_source:
                        break
                    key = f"{result.source_type}:{result.chunk_id or result.qualified_id}"
                    if key in selected_keys:
                        continue
                    if not self._can_add_document_v2(result, doc_counts, preferred_ids):
                        continue
                    result.metadata["source_floor_selected"] = True
                    selected.append(result)
                    selected_keys.add(key)
                    self._note_document_v2(result, doc_counts)
                    source_added += 1
        remaining = [
            result
            for source_results in results_by_source.values()
            for result in source_results
            if f"{result.source_type}:{result.chunk_id or result.qualified_id}" not in selected_keys
        ]
        remaining.sort(key=lambda result: result.ranking_score, reverse=True)
        selected.extend(
            self._document_diverse_results_v2(
                remaining,
                max(0, k - len(selected)),
                preferred_ids,
                existing_doc_counts=doc_counts,
                existing_keys=selected_keys,
            )
        )
        selected.sort(key=lambda result: result.ranking_score, reverse=True)
        return selected[:k]

    def _preferred_document_limit_v2(self, result: SearchResult, preferred_ids: Optional[List[str]]) -> int:
        preferred = {item.lower() for item in (preferred_ids or [])}
        return 4 if result.qualified_id.lower() in preferred else 2

    def _can_add_document_v2(
        self,
        result: SearchResult,
        doc_counts: Dict[str, int],
        preferred_ids: Optional[List[str]],
    ) -> bool:
        qualified_id = result.qualified_id.lower()
        return doc_counts.get(qualified_id, 0) < self._preferred_document_limit_v2(result, preferred_ids)

    def _note_document_v2(self, result: SearchResult, doc_counts: Dict[str, int]) -> None:
        qualified_id = result.qualified_id.lower()
        doc_counts[qualified_id] = doc_counts.get(qualified_id, 0) + 1

    def _document_diverse_results_v2(
        self,
        results: List[SearchResult],
        k: int,
        preferred_ids: Optional[List[str]] = None,
        existing_doc_counts: Optional[Dict[str, int]] = None,
        existing_keys: Optional[set[str]] = None,
    ) -> List[SearchResult]:
        if k <= 0:
            return []
        selected: List[SearchResult] = []
        deferred: List[SearchResult] = []
        doc_counts = dict(existing_doc_counts or {})
        selected_keys = set(existing_keys or set())
        for result in results:
            key = f"{result.source_type}:{result.chunk_id or result.qualified_id}"
            if key in selected_keys:
                continue
            if self._can_add_document_v2(result, doc_counts, preferred_ids):
                selected.append(result)
                selected_keys.add(key)
                self._note_document_v2(result, doc_counts)
                if len(selected) >= k:
                    return selected[:k]
            else:
                deferred.append(result)
        for result in deferred:
            key = f"{result.source_type}:{result.chunk_id or result.qualified_id}"
            if key in selected_keys:
                continue
            selected.append(result)
            selected_keys.add(key)
            if len(selected) >= k:
                break
        return selected[:k]

    def _comparison_balanced_results_v2(
        self,
        results: List[SearchResult],
        k: int,
        comparison_arms: List[str],
    ) -> List[SearchResult]:
        """Reserve an equal, document-diverse candidate pool for each arm."""

        arms = list(dict.fromkeys(str(arm) for arm in comparison_arms if str(arm)))
        if not arms:
            arms = list(
                dict.fromkeys(
                    str(result.metadata.get("comparison_arm") or "")
                    for result in results
                    if result.metadata.get("comparison_arm")
                )
            )
        if not arms:
            return self._document_diverse_results_v2(results, k)

        per_arm = min(60, max(1, k // len(arms)))
        candidate_document_cap = get_int(
            "RAG_COMPARISON_CANDIDATE_CHUNKS_PER_DOCUMENT",
            8,
            minimum=2,
        )
        selected_by_arm: Dict[str, List[SearchResult]] = {arm: [] for arm in arms}
        counts_by_arm: Dict[str, Dict[str, int]] = {arm: {} for arm in arms}
        for arm in arms:
            raw_arm_results = [
                result
                for result in results
                if str(result.metadata.get("comparison_arm") or "") == arm
            ]
            confirmed_documents: set[str] = set()
            for result in raw_arm_results:
                metadata = dict(result.metadata or {})
                title = str(
                    metadata.get("document_title")
                    or metadata.get("paper_title")
                    or getattr(result, "document_title", "")
                    or ""
                )
                local_text = "\n".join(
                    str(value or "")
                    for value in (
                        getattr(result, "evidence_view", ""),
                        getattr(result, "content", ""),
                        metadata.get("hit_chunk"),
                    )
                )
                title_resolution = resolve_scheme(title)
                if (
                    title_resolution.resolved
                    and title_resolution.entity_id == arm
                ) or result.sample_id.lower() == arm.lower() or evidence_has_primary_comparison_study_support(
                    local_text,
                    arm,
                ) or evidence_has_comparison_study_support(local_text, arm):
                    confirmed_documents.add(result.qualified_id.lower())
            arm_results: List[SearchResult] = []
            for result in raw_arm_results:
                metadata = dict(result.metadata or {})
                document = result.qualified_id.lower()
                if document not in confirmed_documents:
                    continue
                local_text = "\n".join(
                    str(value or "")
                    for value in (
                        getattr(result, "evidence_view", ""),
                        getattr(result, "content", ""),
                        metadata.get("hit_chunk"),
                    )
                )
                if comparison_text_is_bibliography_like(local_text):
                    continue
                metadata["comparison_document_arm"] = arm
                metadata["comparison_document_assignment_basis"] = "primary_study_support"
                result.metadata = metadata
                arm_results.append(result)
            profiles = sorted(
                {
                    str(profile)
                    for result in arm_results
                    for profile in dict(
                        result.metadata.get("comparison_profile_scores", {}) or {}
                    )
                }
            )
            buckets = {
                profile: sorted(
                    [
                        result
                        for result in arm_results
                        if profile
                        in dict(result.metadata.get("comparison_profile_scores", {}) or {})
                    ],
                    key=lambda result: (
                        bool(
                            dict(
                                result.metadata.get(
                                    "comparison_profile_matched_fields",
                                    {},
                                )
                                or {}
                            ).get(profile, [])
                        ),
                        float(
                            dict(
                                result.metadata.get("comparison_profile_scores", {})
                                or {}
                            ).get(profile, 0.0)
                            or 0.0
                        ),
                    ),
                    reverse=True,
                )
                for profile in profiles
            }
            offsets = {profile: 0 for profile in profiles}
            selected_keys: set[str] = set()
            global_reserve = max(1, per_arm // 2)
            for result in arm_results:
                if len(selected_by_arm[arm]) >= global_reserve:
                    break
                key = self._comparison_candidate_key(result, arm)
                document = result.qualified_id.lower()
                if key in selected_keys:
                    continue
                if counts_by_arm[arm].get(document, 0) >= candidate_document_cap:
                    continue
                selected_by_arm[arm].append(result)
                selected_keys.add(key)
                counts_by_arm[arm][document] = counts_by_arm[arm].get(document, 0) + 1
            while profiles and len(selected_by_arm[arm]) < per_arm:
                progressed = False
                for profile in profiles:
                    rows = buckets[profile]
                    while offsets[profile] < len(rows):
                        result = rows[offsets[profile]]
                        offsets[profile] += 1
                        key = self._comparison_candidate_key(result, arm)
                        document = result.qualified_id.lower()
                        if key in selected_keys:
                            continue
                        if counts_by_arm[arm].get(document, 0) >= candidate_document_cap:
                            continue
                        selected_by_arm[arm].append(result)
                        selected_keys.add(key)
                        counts_by_arm[arm][document] = counts_by_arm[arm].get(document, 0) + 1
                        progressed = True
                        break
                    if len(selected_by_arm[arm]) >= per_arm:
                        break
                if not progressed:
                    break

            # Fill a sparse arm from its remaining globally ranked candidates.
            # The final selector still enforces two chunks per document.
            for result in arm_results:
                if len(selected_by_arm[arm]) >= per_arm:
                    break
                key = self._comparison_candidate_key(result, arm)
                if key in selected_keys:
                    continue
                document = result.qualified_id.lower()
                if counts_by_arm[arm].get(document, 0) >= candidate_document_cap:
                    continue
                selected_by_arm[arm].append(result)
                selected_keys.add(key)
                counts_by_arm[arm][document] = counts_by_arm[arm].get(document, 0) + 1

        interleaved: List[SearchResult] = []
        for index in range(per_arm):
            for arm in arms:
                if index < len(selected_by_arm[arm]):
                    interleaved.append(selected_by_arm[arm][index])
        self.last_trace["comparison_candidates_by_arm"] = {
            arm: len(selected_by_arm[arm]) for arm in arms
        }
        return interleaved[:k]

    def _explicit_entity_hits(
        self,
        cache: VectorStoreAdapter,
        source_type: str,
        explicit_entities: List[str],
        limit_per_entity: int,
    ) -> List[SearchResult]:
        wanted_values = [
            item.split("::", 1)[1]
            for item in explicit_entities
            if item.lower().startswith(f"{source_type.lower()}::")
        ]
        wanted = {value.lower() for value in wanted_values}
        if not wanted:
            return []
        counts: Dict[str, int] = {}
        hits: List[SearchResult] = []
        if getattr(cache, "read_only", False):
            collection = cache.store._get_collection()
            for visible_id in dict.fromkeys(wanted_values):
                result_set = collection.get(
                    where={"visible_id": visible_id},
                    limit=max(1, limit_per_entity),
                    include=["documents", "metadatas"],
                )
                for index, doc_id in enumerate(result_set.get("ids") or []):
                    metadata = dict((result_set.get("metadatas") or [])[index] or {})
                    content = str((result_set.get("documents") or [])[index] or "")
                    result = self._result_from_hit(
                        str(doc_id), 1.0, content, metadata, source_type, cache.source_label
                    )
                    result.metadata["explicit_entity_match"] = True
                    result.metadata["retrieval_route"] = "explicit_entity"
                    hits.append(result)
            return hits
        for chunk in cache.get_all_summaries():
            metadata = dict(chunk.get("metadata", {}) or {})
            sample_id = str(metadata.get("sample_id") or metadata.get("entity_id") or chunk.get("sample_id") or "")
            if sample_id.lower() not in wanted:
                continue
            if counts.get(sample_id.lower(), 0) >= limit_per_entity:
                continue
            result = self._result_from_hit(
                str(chunk.get("id") or metadata.get("chunk_id") or ""),
                1.0,
                str(chunk.get("content") or ""),
                metadata,
                source_type,
                cache.source_label,
            )
            result.metadata["explicit_entity_match"] = True
            result.metadata["retrieval_route"] = "explicit_entity"
            hits.append(result)
            counts[sample_id.lower()] = counts.get(sample_id.lower(), 0) + 1
        return hits

    def _source_distribution(self, results: List[SearchResult]) -> Dict[str, int]:
        distribution: Dict[str, int] = {}
        for result in results:
            distribution[result.source_type] = distribution.get(result.source_type, 0) + 1
        return distribution

    def _result_from_hit(
        self,
        doc_id: str,
        similarity: float,
        content: str,
        metadata: Dict[str, Any],
        source_type: str,
        source_label: str,
    ) -> SearchResult:
        metadata = metadata.copy()
        if metadata.get("library"):
            metadata.setdefault("source_type", metadata["library"])
        if metadata.get("visible_id"):
            metadata.setdefault("sample_id", metadata["visible_id"])
            metadata.setdefault("entity_id", metadata["visible_id"])
            metadata.setdefault(
                "qualified_id",
                f"{metadata.get('source_type', source_type)}::{metadata['visible_id']}",
            )
        metadata.setdefault("source_file", metadata.get("source_locator", ""))
        metadata.setdefault("section_heading", metadata.get("section", ""))
        metadata.setdefault("document_title", metadata.get("title", ""))
        entity_id = metadata.get("entity_id") or metadata.get("sample_id")
        if not entity_id:
            parts = doc_id.split("::")
            entity_id = parts[1] if len(parts) > 1 else parts[0]
        result_source = metadata.get("source_type", source_type)
        metadata["hit_chunk"] = content
        metadata["hit_section"] = metadata.get("section_heading", "")
        return SearchResult(
            sample_id=entity_id,
            similarity=similarity,
            summary_path=metadata.get("source_file", ""),
            relevance=classify_relevance(similarity),
            content=content,
            chunk_id=metadata.get("chunk_id", doc_id),
            section_heading=metadata.get("section_heading", ""),
            metadata=metadata,
            source_type=result_source,
            source_label=metadata.get("source_label", source_label),
            document_title=metadata.get("document_title", ""),
            ranking_score=similarity,
        )

    def _ensure_lexical_index(self, source_type: str) -> None:
        if source_type in self._lexical_initialized:
            return
        index = get_lexical_index(self.index_version)
        if getattr(index, "read_only", False):
            if index.source_count(source_type) < 1:
                raise RuntimeError(
                    f"Canonical lexical index has no chunks for {source_type}"
                )
            self._lexical_initialized.add(source_type)
            return
        if not self.verify_lexical_index and index.source_count(source_type) > 0:
            self._lexical_initialized.add(source_type)
            return
        cache = self._get_vector_cache(source_type)
        chunks = cache.get_all_summaries()
        if index.needs_rebuild(source_type, chunks):
            index.rebuild_source(source_type, chunks)
        self._lexical_initialized.add(source_type)

    def _ensure_field_index(self, source_type: str) -> None:
        if source_type in self._field_initialized:
            return
        cache = self._ensure_source_cache(source_type)
        index = get_field_index()
        if getattr(index, "read_only", False):
            if self.strict_v2 and index.source_count(source_type) == 0:
                logger.warning(
                    "[%s] canonical field index has no structured records",
                    cache.source_label,
                )
            self._field_initialized.add(source_type)
            return
        chunks = cache.get_all_summaries()
        if index.needs_rebuild(source_type, chunks):
            record_count = index.rebuild_source(source_type, chunks)
            logger.info("[%s] RAG v2 field index rebuilt: %s records", cache.source_label, record_count)
        if self.strict_v2 and index.source_count(source_type) == 0:
            logger.warning("[%s] RAG v2 field index has no structured records", cache.source_label)
        self._field_initialized.add(source_type)

    def get_summary_content(
        self,
        sample_id: str,
        source_type: Optional[str] = None,
        summary_path: Optional[str] = None,
    ) -> Optional[str]:
        candidates: List[Path] = []
        if summary_path:
            candidates.append(Path(summary_path))
        sources = get_knowledge_sources()
        source_names = [source_type] if source_type else self.source_types
        for name in source_names:
            if name in sources:
                candidates.append(sources[name].root_dir / sample_id / "summary.md")
        for path in candidates:
            if path.exists():
                try:
                    return _read_summary_cached(str(path), path.stat().st_mtime)
                except OSError:
                    logger.exception("读取摘要失败: %s", path)
        return None

    def is_available(self) -> bool:
        if not self.embedding_service.is_available():
            return False
        if self.use_cache:
            return any(self._get_vector_cache(source).store.count() > 0 for source in self.source_types)
        return bool(self._get_all_summaries())


class _nullcontext:
    def __enter__(self):
        return None

    def __exit__(self, *args):
        return False


from functools import lru_cache


@lru_cache(maxsize=512)
def _read_summary_cached(path: str, _mtime: float) -> str:
    return Path(path).read_text(encoding="utf-8")


def _needs_structural_context(text: str, plan: Any) -> bool:
    normalized = str(text or "").lower().replace("δ", " delta ")
    table_like = any(line.count("|") >= 2 for line in normalized.splitlines())
    has_number = bool(re.search(r"(?<![a-z])[-+]?\d+(?:\.\d+)?", normalized))
    numeric_request = bool(getattr(plan, "required_fields", []) or []) or (
        "quantitative_effect" in set(getattr(plan, "request_facets", []) or [])
    )
    return table_like or (has_number and numeric_request)


def _context_focus_terms(plan: Any) -> List[str]:
    query = " ".join(
        str(value or "")
        for value in (
            getattr(plan, "original_query", ""),
            getattr(plan, "normalized_query", ""),
        )
    ).casefold()
    terms = {
        token
        for token in re.findall(r"[a-z][a-z0-9δ*+-]{2,}", query)
        if token not in {"the", "and", "with", "from", "what", "which", "how"}
    }
    facet_terms = {
        "mechanism": ("mechanism", "interaction", "hydrogen bond", "dispersion", "机理", "机制", "相互作用", "氢键", "分散"),
        "process_conditions": ("temperature", "reaction time", "mixing", "curing", "ratio", "温度", "时间", "混炼", "硫化", "比例"),
        "dynamic_performance": ("tan delta", "tanδ", "payne", "wet grip", "rolling resistance", "动态性能", "湿抓", "滚动阻力"),
        "preparation": ("preparation", "synthesis", "grafting", "制备", "合成", "接枝"),
        "application": ("application", "composite", "应用", "复合材料"),
        "benefits": ("benefit", "advantage", "improve", "优势", "收益", "提高"),
        "limitations": ("limitation", "drawback", "trade off", "局限", "限制", "代价"),
        "quantitative_effect": ("tan delta", "payne", "tensile", "elongation", "modulus", "mooney", "viscosity", "mpa", "phr", "拉伸", "伸长", "模量", "门尼"),
    }
    for facet in getattr(plan, "request_facets", []) or []:
        terms.update(facet_terms.get(str(facet), ()))
    field_terms = {
        "tan delta 0 c": ("tan delta", "tanδ", "wet grip", "湿抓"),
        "tan delta 60 c": ("tan delta", "tanδ", "rolling resistance", "滚动阻力"),
        "payne effect": ("payne", "filler network", "填料网络"),
        "tensile strength": ("tensile strength", "拉伸强度"),
        "elongation at break": ("elongation at break", "断裂伸长"),
        "mooney viscosity": ("mooney", "viscosity", "门尼", "黏度", "粘度"),
        "mixing cure condition": ("mixing", "curing", "vulcanization", "混炼", "硫化"),
    }
    for field in getattr(plan, "required_fields", []) or []:
        normalized = str(field or "").casefold()
        terms.add(normalized)
        terms.update(field_terms.get(normalized, ()))
    return sorted((term for term in terms if len(term.strip()) >= 2), key=lambda value: (-len(value), value))


def _context_fragment_score(
    text: str,
    plan: Any,
    *,
    focus_terms: Optional[List[str]] = None,
) -> float:
    lowered = str(text or "").casefold()
    terms = focus_terms if focus_terms is not None else _context_focus_terms(plan)
    matched = sum(1 for term in terms if term in lowered)
    numeric = len(
        re.findall(
            r"[-+]?\d+(?:\.\d+)?\s*(?:%|mpa|kpa|pa|phr|nm|kn/m)?",
            lowered,
        )
    )
    table_bonus = 2 if any(line.count("|") >= 2 for line in lowered.splitlines()) else 0
    return matched * 10.0 + min(8, numeric) + table_bonus


def _focused_context_fragment(
    text: str,
    plan: Any,
    max_chars: int,
    *,
    focus_terms: Optional[List[str]] = None,
) -> str:
    source = str(text or "").strip()
    limit = max(1, int(max_chars))
    if len(source) <= limit:
        return source
    lowered = source.casefold()
    radius = min(260, max(90, limit // 3))
    windows: List[tuple[float, int, int]] = []
    terms = focus_terms if focus_terms is not None else _context_focus_terms(plan)
    for term in terms:
        start = 0
        while True:
            hit = lowered.find(term.casefold(), start)
            if hit < 0:
                break
            left = max(0, hit - radius)
            right = min(len(source), hit + len(term) + radius)
            payload = source[left:right]
            windows.append((
                _context_fragment_score(payload, plan, focus_terms=terms),
                left,
                right,
            ))
            start = hit + max(1, len(term))
    if not windows:
        return source[:limit].rstrip()
    selected: List[tuple[int, int]] = []
    remaining = limit
    for _score_value, left, right in sorted(windows, key=lambda value: (-value[0], value[1], value[2])):
        if any(not (right <= used_left or left >= used_right) for used_left, used_right in selected):
            continue
        take = min(remaining, right - left)
        if take <= 0:
            break
        selected.append((left, left + take))
        remaining -= take
        if remaining <= 1:
            break
    if not selected:
        return source[:limit].rstrip()
    fragments = [source[left:right].strip() for left, right in sorted(selected)]
    joined = " … ".join(fragment for fragment in fragments if fragment)
    return joined[:limit].rstrip()


def search(query: str, k: int = 3, threshold: float = 0.0) -> List[Dict[str, Any]]:
    return [result.to_dict() for result in RAGSearchEngine().search(query, k, threshold)]


def format_search_results_for_skill(
    results: List[Dict[str, Any]],
    include_content: bool = True,
) -> str:
    if not results:
        return "## 检索结果\n\n未找到相关文献。"
    lines = ["## 检索到的相关文献", ""]
    engine = RAGSearchEngine()
    for index, result in enumerate(results, 1):
        lines.append(
            f"### 来源 {index}: [{result.get('source_label', '文献')}] "
            f"{result.get('document_title') or result['sample_id']}"
        )
        lines.append(f"- 相似度: {result['similarity']}")
        lines.append(f"- 命中章节: {result.get('section_heading', '')}")
        if include_content:
            content = engine.get_summary_content(
                result["sample_id"],
                source_type=result.get("source_type"),
                summary_path=result.get("summary_path"),
            )
            if content:
                lines.extend(["", content])
        lines.extend(["", "---", ""])
    return "\n".join(lines)


def _format_cli_results(results: List[SearchResult]) -> str:
    if not results:
        return "未找到相关文献。"

    lines = ["检索结果", ""]
    for index, result in enumerate(results, 1):
        title = result.document_title or result.sample_id
        snippet = result.content[:220].replace("\n", " ") if result.content else ""
        lines.extend(
            [
                f"{index}. [{result.source_label}] {title}",
                f"   ID: {result.qualified_id}",
                f"   相似度: {result.similarity:.4f} ({result.relevance})",
            ]
        )
        if result.section_heading:
            lines.append(f"   命中章节: {result.section_heading}")
        if result.summary_path:
            lines.append(f"   来源文件: {result.summary_path}")
        if snippet:
            lines.append(f"   片段: {snippet}")
        lines.append("")
    return "\n".join(lines).rstrip()


def _parse_args() -> argparse.Namespace:
    sources = ["all", *get_knowledge_sources().keys()]
    parser = argparse.ArgumentParser(
        description="Search the SSBR journal and thesis knowledge bases."
    )
    parser.add_argument("--query", "-q", help="自然语言检索问题")
    parser.add_argument("--top-k", "-k", type=int, default=5, help="返回结果数量")
    parser.add_argument("--threshold", type=float, default=0.0, help="最低相似度阈值")
    parser.add_argument(
        "--source",
        choices=sources,
        default="all",
        help="指定检索来源，默认检索全部知识库",
    )
    parser.add_argument(
        "--fusion-mode",
        choices=["source_balanced", "global"],
        help="覆盖 RAG_FUSION_MODE",
    )
    parser.add_argument("--json", action="store_true", help="以 JSON 输出检索结果")
    parser.add_argument("--stats", action="store_true", help="输出向量索引统计")
    parser.add_argument(
        "--force-rebuild",
        action="store_true",
        help="检索前强制重建所选知识库索引",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    source_types = None if args.source == "all" else [args.source]
    engine = RAGSearchEngine(
        source_types=source_types,
        fusion_mode=args.fusion_mode,
    )

    if args.force_rebuild:
        updated = engine.ensure_cache(force_rebuild=True)
        logger.info("索引重建完成，更新 %s 条向量", updated)

    if args.stats or not args.query:
        stats = engine.get_cache_stats()
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        if not args.query:
            return 0

    results = engine.search(args.query, k=args.top_k, threshold=args.threshold)
    if args.json:
        print(json.dumps([result.to_dict() for result in results], ensure_ascii=False, indent=2))
    else:
        print(_format_cli_results(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
