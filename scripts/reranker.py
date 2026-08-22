"""
Reranker Module for RAG QA System

This module implements cross-encoder reranking using BAAI/bge-reranker-base
to improve retrieval precision by reranking initial candidates.
"""

import os
import re
import time
import json
import hashlib
import sqlite3
from typing import List, Optional, Tuple
from pathlib import Path

# Import from project modules
import sys
sys.path.insert(0, str(Path(__file__).parent))

from models import Candidate, RankedResult
from utils.env import get_float, get_int, load_project_env
from utils.query_expansion import classify_query_intent, query_targets_source
from utils.retrieval_constraints import select_constraint_aware_results


load_project_env()


EXPLICIT_RESULT_BOOST = max(0.0, get_float("RAG_EXPLICIT_RESULT_BOOST", 1.0))
RERANK_SCORE_CACHE = os.environ.get("RERANK_SCORE_CACHE", "true").strip().lower() in {"1", "true", "yes", "on"}
RERANK_CACHE_VERSION = os.environ.get("RERANK_CACHE_VERSION", "golden_set_v1")
RERANK_CALIBRATION_PROFILE = os.environ.get("RERANK_CALIBRATION_PROFILE", "golden_set_v1")
RERANK_WEIGHT = max(0.0, get_float("RERANK_WEIGHT", 1.0))
RERANK_FUSED_WEIGHT = max(0.0, get_float("RERANK_FUSED_WEIGHT", 0.25))
RERANK_SOURCE_INTENT_WEIGHT = max(0.0, get_float("RERANK_SOURCE_INTENT_WEIGHT", 0.05))
RERANK_LEXICAL_WEIGHT = max(0.0, get_float("RERANK_LEXICAL_WEIGHT", 0.05))


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else Path(__file__).resolve().parent.parent / path


class RerankScoreCache:
    """SQLite cache for cross-encoder scores."""

    def __init__(self, path: Optional[Path] = None, enabled: bool = True):
        self.path = path or _env_path("RERANK_CACHE_PATH", Path(".cache") / "rerank_scores.sqlite")
        self.enabled = enabled
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.last_hits = 0
        self.last_misses = 0

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.path))
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rerank_scores (
                cache_key TEXT PRIMARY KEY,
                score REAL NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        return conn

    def key_for(self, query: str, candidate: Candidate, model_name: str, evidence_view: str) -> str:
        candidate_id = candidate.chunk_id or candidate.sample_id
        payload = {
            "query": re.sub(r"\s+", " ", query.strip().lower()),
            "candidate_id": candidate_id,
            "model_name": model_name,
            "evidence_view_hash": hashlib.sha256(evidence_view.encode("utf-8")).hexdigest(),
            "version": RERANK_CACHE_VERSION,
        }
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()

    def get_many(self, keys: List[str]) -> dict[str, float]:
        self.last_hits = 0
        self.last_misses = 0
        if not self.enabled or not keys:
            self.last_misses = len(keys)
            return {}
        try:
            placeholders = ",".join("?" for _ in keys)
            with self._connect() as conn:
                rows = conn.execute(
                    f"SELECT cache_key, score FROM rerank_scores WHERE cache_key IN ({placeholders})",
                    keys,
                ).fetchall()
            values = {str(row[0]): float(row[1]) for row in rows}
            self.last_hits = len(values)
            self.last_misses = len(keys) - len(values)
            return values
        except Exception:
            self.last_misses = len(keys)
            return {}

    def put_many(self, values: dict[str, float]) -> None:
        if not self.enabled or not values:
            return
        try:
            with self._connect() as conn:
                conn.executemany(
                    "INSERT OR REPLACE INTO rerank_scores (cache_key, score, created_at) VALUES (?, ?, ?)",
                    [(key, score, time.time()) for key, score in values.items()],
                )
        except Exception:
            return


class Reranker:
    """
    Cross-encoder reranker using bge-reranker-base.
    
    This class reranks candidate samples from vector search
    using a cross-encoder model for more accurate relevance scoring.
    """
    
    DEFAULT_MODEL = "BAAI/bge-reranker-base"
    MAX_LENGTH = 512
    
    def __init__(
        self,
        model_name: Optional[str] = None,
        device: Optional[str] = None,
        lazy_load: bool = True
    ):
        """
        Initialize Reranker.
        
        Args:
            model_name: HuggingFace model name for cross-encoder
            device: Device to run model on ('cpu', 'cuda', or None for auto)
            lazy_load: If True, defer model loading until first use
        """
        self.model_name = model_name or os.environ.get("RERANK_MODEL", self.DEFAULT_MODEL)
        configured_device = device or os.environ.get("RERANK_DEVICE", "auto")
        self.device = None if str(configured_device).lower() == "auto" else configured_device
        self.max_length = max(128, get_int("RERANK_MAX_LENGTH", 384, minimum=1))
        self.batch_size = max(1, get_int("RERANK_BATCH_SIZE", 8, minimum=1))
        self.max_document_chars = max(1200, get_int("RERANK_MAX_DOCUMENT_CHARS", 3200, minimum=1))
        self._score_cache = RerankScoreCache(enabled=RERANK_SCORE_CACHE)
        self.last_diagnostics = {
            "model": self.model_name,
            "device": configured_device,
            "score_cache_enabled": RERANK_SCORE_CACHE,
            "calibration_profile": RERANK_CALIBRATION_PROFILE,
        }
        self.last_constraint_diagnostics: dict[str, object] = {}
        self._model = None
        self._load_time_ms = 0
        
        if not lazy_load:
            self._load_model()
    
    def _load_model(self) -> None:
        """Load the cross-encoder model."""
        if self._model is not None:
            return
        
        start_time = time.time()
        
        try:
            from sentence_transformers import CrossEncoder
            
            # Determine device
            if self.device is None:
                import torch
                self.device = "cuda" if torch.cuda.is_available() else "cpu"
                if self.device == "cpu":
                    threads = max(1, get_int("RERANK_CPU_THREADS", min(8, os.cpu_count() or 4), minimum=1))
                    torch.set_num_threads(threads)
            
            model_name = self._resolve_model_name()
            print(f"Loading reranker model: {model_name} on {self.device}...")
            
            is_local_path = Path(model_name).exists()
            tokenizer_args = {"local_files_only": True} if is_local_path else {}
            automodel_args = {"local_files_only": True} if is_local_path else {}
            
            self._model = CrossEncoder(
                model_name,
                max_length=self.max_length,
                device=self.device,
                tokenizer_args=tokenizer_args,
                automodel_args=automodel_args
            )
            
            self._load_time_ms = int((time.time() - start_time) * 1000)
            self.last_diagnostics["device_resolved"] = self.device
            self.last_diagnostics["load_time_ms"] = self._load_time_ms
            print(f"Reranker loaded in {self._load_time_ms}ms")
            
        except ImportError as exc:
            raise ImportError(
                "sentence-transformers is required for reranking. "
                "Install with: pip install sentence-transformers>=2.2.0"
            ) from exc
        except Exception as e:
            from utils.exceptions import RerankError
            raise RerankError(f"Failed to load reranker model: {e}", original_error=e) from e
    
    def _resolve_model_name(self) -> str:
        """Use an existing local Hugging Face snapshot before falling back to Hub."""
        if self.model_name != self.DEFAULT_MODEL:
            return self.model_name
        
        hf_home = Path(os.environ.get("HF_HOME", ".cache/huggingface"))
        if not hf_home.is_absolute():
            hf_home = Path(__file__).resolve().parent.parent / hf_home
        
        model_cache = hf_home / "hub" / "models--BAAI--bge-reranker-base" / "snapshots"
        if not model_cache.exists():
            return self.model_name
        
        weight_names = {
            "pytorch_model.bin",
            "model.safetensors",
            "tf_model.h5",
            "model.ckpt.index",
            "flax_model.msgpack",
        }
        snapshots = sorted(
            (
                p for p in model_cache.iterdir()
                if (p / "config.json").exists()
                and any((p / name).exists() for name in weight_names)
            ),
            key=lambda p: p.stat().st_mtime,
            reverse=True
        )
        if snapshots:
            return str(snapshots[0])
        
        return self.model_name
    
    def warmup(self) -> int:
        """
        Warmup the model by running a dummy prediction.
        
        Returns:
            Load time in milliseconds
        """
        self._load_model()
        
        # Run dummy prediction for JIT compilation
        try:
            self._model.predict(
                [("test query", "test document")],
                batch_size=1,
                show_progress_bar=False,
            )
        except Exception:
            pass
        
        return self._load_time_ms
    
    def rerank(
        self,
        query: str,
        candidates: List[Candidate],
        top_k: int = 3
    ) -> List[RankedResult]:
        """
        Rerank candidates using cross-encoder.
        
        Args:
            query: User query string
            candidates: List of Candidate objects from vector search
            top_k: Number of top results to return
        
        Returns:
            List of RankedResult objects, sorted by rerank_score descending
        """
        if not candidates:
            return []
        
        # Ensure model is loaded
        self._load_model()
        
        # Prepare parent-aware evidence views and query-document pairs.
        model_name = self._resolve_model_name()
        evidence_views = [self._build_evidence_view(query, c) for c in candidates]
        cache_keys = [
            self._score_cache.key_for(query, candidate, model_name, evidence_view)
            for candidate, evidence_view in zip(candidates, evidence_views)
        ]
        cached_scores = self._score_cache.get_many(cache_keys)
        scores_by_key: dict[str, float] = dict(cached_scores)
        missing_indices = [index for index, key in enumerate(cache_keys) if key not in cached_scores]
        
        try:
            if missing_indices:
                pairs = [(query, evidence_views[index]) for index in missing_indices]
                # Get rerank scores for cache misses only.
                predicted_scores = self._model.predict(
                    pairs,
                    batch_size=self.batch_size,
                    show_progress_bar=False,
                )
                if hasattr(predicted_scores, 'tolist'):
                    predicted_scores = predicted_scores.tolist()
                to_cache = {}
                for index, score in zip(missing_indices, predicted_scores):
                    key = cache_keys[index]
                    value = float(score)
                    scores_by_key[key] = value
                    to_cache[key] = value
                self._score_cache.put_many(to_cache)
            
        except Exception as e:
            from utils.exceptions import RerankError
            raise RerankError(f"Reranking failed: {e}", original_error=e) from e
        scores = [scores_by_key[key] for key in cache_keys]
        self.last_diagnostics.update(
            {
                "candidate_count": len(candidates),
                "cache_hits": self._score_cache.last_hits,
                "cache_misses": self._score_cache.last_misses,
                "batch_size": self.batch_size,
                "device_resolved": self.device,
            }
        )
        
        # Create RankedResult objects with original ranks
        results = []
        for i, (candidate, score, evidence_view, cache_key) in enumerate(zip(candidates, scores, evidence_views, cache_keys)):
            results.append(RankedResult(
                sample_id=candidate.sample_id,
                original_rank=i + 1,
                rerank_score=float(score),
                final_rank=0,  # Will be set after sorting
                similarity=candidate.similarity,
                quality_score=0.0,  # Will be set by QualityScorer
                content=candidate.content,
                source_type=candidate.source_type,
                source_label=candidate.source_label,
                document_title=candidate.document_title,
                summary_path=candidate.summary_path,
                metadata=dict(candidate.metadata or {}),
                chunk_id=candidate.chunk_id,
                section_heading=candidate.section_heading,
                evidence_view=evidence_view,
                diagnostics={
                    "rerank_cache_hit": cache_key in cached_scores,
                    "rerank_model": self.model_name,
                    "rerank_device": self.device or "auto",
                },
            ))
        
        # Sort by rerank_score descending
        results.sort(key=lambda x: x.rerank_score, reverse=True)
        
        selected, self.last_constraint_diagnostics = select_constraint_aware_results(
            results, query, top_k
        )
        self.last_diagnostics["constraint_selection"] = self.last_constraint_diagnostics
        # Set final ranks after constraint-aware selection.
        for i, result in enumerate(selected):
            result.final_rank = i + 1
        
        return selected
    
    def rerank_with_quality(
        self,
        query: str,
        candidates: List[Candidate],
        quality_scores: dict,
        top_k: int = 3,
        quality_weight: float = 0.1
    ) -> List[RankedResult]:
        """
        Rerank candidates considering both relevance and quality.
        
        The final score is computed as:
        final_score = rerank_score + quality_weight * quality_score
        
        Args:
            query: User query string
            candidates: List of Candidate objects
            quality_scores: Dict mapping sample_id to QualityScore
            top_k: Number of top results to return
            quality_weight: Weight for quality score in final ranking
        
        Returns:
            List of RankedResult objects
        """
        if not candidates:
            return []
        
        # First, get basic rerank results
        results = self.rerank(query, candidates, top_k=len(candidates))
        
        # Add quality scores and compute combined scores
        for result in results:
            quality = quality_scores.get(result.sample_id)
            if quality:
                result.quality_score = quality.overall_score
            else:
                result.quality_score = 0.5  # Default for unknown
        
        # Sort by calibrated combined score.
        intent = classify_query_intent(query)
        def combined_score(r: RankedResult) -> float:
            boost = EXPLICIT_RESULT_BOOST if self._query_targets_result(query, r) else 0.0
            metadata = dict(r.metadata or {})
            source_match = 1.0 if query_targets_source(
                intent,
                str(metadata.get("source_type") or ""),
                str(metadata.get("knowledge_base") or ""),
            ) else 0.0
            lexical_bonus = 1.0 if metadata.get("exact_lexical_match") or "lexical" in metadata.get("retrieval_channels", []) else 0.0
            fused_score = float(metadata.get("fused_retrieval_score") or metadata.get("dense_score") or r.similarity or 0.0)
            components = {
                "rerank": RERANK_WEIGHT * r.rerank_score,
                "fused_retrieval": RERANK_FUSED_WEIGHT * fused_score,
                "source_intent": RERANK_SOURCE_INTENT_WEIGHT * source_match,
                "quality": quality_weight * r.quality_score,
                "lexical_exact": RERANK_LEXICAL_WEIGHT * lexical_bonus,
                "explicit_query": boost,
            }
            r.final_score_components = components
            r.final_score = sum(components.values())
            return r.final_score
        
        results.sort(key=combined_score, reverse=True)
        
        selected, self.last_constraint_diagnostics = select_constraint_aware_results(
            results, query, top_k
        )
        self.last_diagnostics["constraint_selection"] = self.last_constraint_diagnostics
        # Update final ranks after all candidates received calibrated scores.
        for i, result in enumerate(selected):
            result.final_rank = i + 1
        
        return selected

    def _build_evidence_view(self, query: str, candidate: Candidate) -> str:
        """Build a parent-aware evidence view for the cross-encoder."""

        metadata = dict(candidate.metadata or {})
        fields = [
            ("Source ID", candidate.sample_id),
            ("Source type", metadata.get("source_type") or metadata.get("knowledge_base") or "journal"),
            ("Document title", metadata.get("document_title") or metadata.get("paper_title") or metadata.get("title") or ""),
            ("Section", candidate.section_heading or metadata.get("section_heading") or ""),
            ("Functional group", metadata.get("functional_group") or ""),
            ("Reagent", metadata.get("reagent") or ""),
            ("Year", metadata.get("year") or ""),
            ("Knowledge-base status", metadata.get("kb_status") or ""),
            ("Retrieval channels", ", ".join(metadata.get("retrieval_channels", [])) if isinstance(metadata.get("retrieval_channels"), list) else metadata.get("retrieval_channels") or ""),
        ]
        header = "\n".join(f"{label}: {value}" for label, value in fields if value)
        evidence = candidate.evidence_view or candidate.content
        compact = self._compact_document(query, evidence)
        return f"{header}\n\nRetrieved evidence:\n{compact}".strip()

    def _compact_document(self, query: str, content: str) -> str:
        """Keep front matter and query-relevant sections within a stable CPU budget."""
        if len(content) <= self.max_document_chars:
            return content
        query_terms = {
            term for term in re.findall(r"[a-z0-9@δ']{3,}", query.lower())
            if term not in {"what", "which", "with", "from", "that", "this", "does", "have"}
        }
        parts = re.split(r"(?=^##+\s+)", content, flags=re.MULTILINE)
        scored = []
        for index, part in enumerate(parts):
            lowered = part.lower()
            heading_bonus = 3 if any(
                marker in lowered[:180]
                for marker in (
                    "one-sentence summary",
                    "functionalization information",
                    "core performance features",
                    "literature source",
                )
            ) else 0
            score = heading_bonus + sum(lowered.count(term) for term in query_terms)
            scored.append((score, -index, part))
        selected = []
        total = 0
        for _, _, part in sorted(scored, reverse=True):
            if total >= self.max_document_chars:
                break
            remaining = self.max_document_chars - total
            selected.append(part[:remaining])
            total += min(len(part), remaining)
        return "\n".join(selected)

    def _query_targets_result(self, query: str, result: RankedResult) -> bool:
        query_l = query.lower()
        compact_query = re.sub(r"\W+", "", query_l)
        compact_sample = re.sub(r"\W+", "", result.sample_id.lower())
        if compact_sample and compact_sample in compact_query:
            return True
        for doi in re.findall(r"10\.\d{4,9}/[^\s,;]+", query_l):
            if doi.strip().rstrip(".") in result.content.lower():
                return True
        return False
    
    def score_pairs(
        self,
        pairs: List[Tuple[str, str]]
    ) -> List[float]:
        """
        Score query-document pairs directly.
        
        Args:
            pairs: List of (query, document) tuples
        
        Returns:
            List of relevance scores
        """
        if not pairs:
            return []
        
        self._load_model()
        
        try:
            compact_pairs = [(q, self._compact_document(q, d)) for q, d in pairs]
            scores = self._model.predict(
                compact_pairs,
                batch_size=self.batch_size,
                show_progress_bar=False,
            )
            if hasattr(scores, 'tolist'):
                scores = scores.tolist()
            return [float(s) for s in scores]
        except Exception as e:
            from utils.exceptions import RerankError
            raise RerankError(f"Scoring failed: {e}", original_error=e) from e
    
    @property
    def is_loaded(self) -> bool:
        """Check if model is loaded."""
        return self._model is not None
    
    @property
    def load_time_ms(self) -> int:
        """Get model load time in milliseconds."""
        return self._load_time_ms


# =============================================================================
# Singleton instance for reuse
# =============================================================================

_reranker_instance: Optional[Reranker] = None


def get_reranker(lazy_load: bool = True) -> Reranker:
    """
    Get singleton Reranker instance.
    
    Args:
        lazy_load: Whether to defer model loading
    
    Returns:
        Reranker instance
    """
    global _reranker_instance
    
    if _reranker_instance is None:
        _reranker_instance = Reranker(lazy_load=lazy_load)
    
    return _reranker_instance


# =============================================================================
# CLI for testing
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Reranker Utility")
    parser.add_argument("--warmup", action="store_true",
                        help="Load and warmup the model")
    parser.add_argument("--test", action="store_true",
                        help="Run a simple test")
    
    args = parser.parse_args()
    
    if args.warmup:
        print("Loading reranker model...")
        reranker = Reranker(lazy_load=False)
        load_time = reranker.warmup()
        print(f"✅ Reranker ready! Load time: {load_time}ms")
    
    elif args.test:
        print("Running reranker test...")
        reranker = Reranker()
        
        # Create test candidates
        test_candidates = [
            Candidate(
                sample_id="TEST-001",
                similarity=0.8,
                content="This document is about rubber modification and silica dispersion.",
                summary_path="test/path1.md"
            ),
            Candidate(
                sample_id="TEST-002",
                similarity=0.7,
                content="This document discusses polymer chemistry fundamentals.",
                summary_path="test/path2.md"
            ),
            Candidate(
                sample_id="TEST-003",
                similarity=0.6,
                content="This document covers white carbon black dispersion in SSBR compounds.",
                summary_path="test/path3.md"
            ),
        ]
        
        query = "How to improve silica dispersion in rubber?"
        
        print(f"\nQuery: {query}")
        print("\nOriginal order (by vector similarity):")
        for c in test_candidates:
            print(f"  {c.sample_id}: {c.similarity:.2f}")
        
        results = reranker.rerank(query, test_candidates, top_k=3)
        
        print("\nReranked order:")
        for r in results:
            print(f"  {r.sample_id}: rerank={r.rerank_score:.4f}, "
                  f"orig_rank={r.original_rank} → final_rank={r.final_rank}")
        
        print("\n[OK] Test passed!")
    
    else:
        parser.print_help()
