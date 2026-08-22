"""Compatibility wrapper for the strict SSBR RAG v2 workflow.

The Chinese project historically exposed ``RAGWorkflowV2`` from this module.
The canonical v2 implementation now lives in ``rag_v2.workflow`` so the Chinese
and English projects share the same workflow contract.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from models import Candidate, RankedResult
from rag_search import RAGSearchEngine
from rag_v2.workflow import RAGWorkflowV2 as CoreRAGWorkflowV2


class RAGWorkflowV2(CoreRAGWorkflowV2):
    """Backwards-compatible constructor around the shared v2 workflow."""

    def __init__(
        self,
        *,
        search_engine: Optional[RAGSearchEngine] = None,
        quality_scorer: Any = None,
        reranker: Any = None,
        enable_quality_scoring: bool = True,
        enable_rerank: bool = True,
        load_content: Any = None,
    ):
        self.quality_scorer = quality_scorer
        self.reranker = reranker
        self.enable_quality_scoring = enable_quality_scoring
        self.enable_rerank = enable_rerank
        self.load_content = load_content
        engine = search_engine or RAGSearchEngine(use_cache=True, workflow_version="v2")
        engine.workflow_version = "v2"
        engine.index_version = "v2"
        super().__init__(
            search_engine=engine,
            quality_fn=self._score_candidates,
            rerank_fn=self._rerank_candidates,
        )

    def _score_candidates(self, candidates: List[Candidate]) -> Dict[str, Any]:
        if not self.enable_quality_scoring or not self.quality_scorer or not candidates:
            return {}
        samples = [
            {
                "sample_id": candidate.qualified_id,
                "content": candidate.content,
                "source_type": candidate.source_type,
            }
            for candidate in candidates
        ]
        return self.quality_scorer.batch_score(samples, use_cache=True)

    def _rerank_candidates(
        self,
        query: str,
        candidates: List[Candidate],
        quality_scores: Dict[str, Any],
        top_k: int,
    ) -> List[RankedResult]:
        if not candidates:
            return []
        if self.enable_rerank and self.reranker:
            return self.reranker.rerank_with_quality(
                query=query,
                candidates=candidates,
                quality_scores=quality_scores,
                top_k=top_k,
            )
        results: List[RankedResult] = []
        for index, candidate in enumerate(candidates[:top_k]):
            quality = quality_scores.get(candidate.qualified_id)
            results.append(
                RankedResult(
                    sample_id=candidate.sample_id,
                    original_rank=index + 1,
                    rerank_score=candidate.similarity,
                    final_rank=index + 1,
                    similarity=candidate.similarity,
                    quality_score=quality.overall_score if quality else 0.5,
                    content=candidate.content,
                    summary_path=candidate.summary_path,
                    source_type=candidate.source_type,
                    source_label=candidate.source_label,
                    document_title=candidate.document_title,
                    metadata=candidate.metadata,
                    chunk_id=candidate.chunk_id,
                    section_heading=candidate.section_heading,
                    evidence_view=candidate.evidence_view or candidate.content,
                    final_score=candidate.similarity,
                    final_score_components={"similarity": candidate.similarity},
                    diagnostics={"rerank_status": "disabled"},
                )
            )
        return results
