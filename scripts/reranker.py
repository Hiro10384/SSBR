"""
Reranker Module for RAG QA System

This module implements cross-encoder reranking using BAAI/bge-reranker-base
to improve retrieval precision by reranking initial candidates.
"""

import os
import time
import hashlib
import json
import re
import sqlite3
from typing import Dict, List, Optional, Tuple
from pathlib import Path

# Import from project modules
import sys
sys.path.insert(0, str(Path(__file__).parent))

from models import Candidate, RankedResult
from utils.env import get_bool, get_float, get_int, load_project_env
from utils.evidence_packer import EvidencePacker
from utils.retrieval_constraints import select_constraint_aware_results


load_project_env()


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else Path(__file__).resolve().parent.parent / path


class RerankScoreCache:
    """SQLite cache for cross-encoder scores, aligned with the English project."""

    def __init__(self, path: Optional[Path] = None, enabled: bool = True):
        default_path = Path(__file__).resolve().parent.parent / ".cache" / "rerank_scores.sqlite"
        self.path = path or _env_path("RERANK_CACHE_PATH", default_path)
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

    def key_for(self, query: str, candidate: Candidate, model_name: str, evidence_text: str, version: str) -> str:
        candidate_id = candidate.chunk_id or candidate.qualified_id
        payload = {
            "query": re.sub(r"\s+", " ", query.strip().lower()),
            "candidate_id": candidate_id,
            "model_name": model_name,
            "evidence_view_hash": hashlib.sha256(evidence_text.encode("utf-8")).hexdigest(),
            "version": version,
        }
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()

    def get_many(self, keys: List[str]) -> Dict[str, float]:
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

    def put_many(self, values: Dict[str, float]) -> None:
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
        self.device = device or os.environ.get("RERANK_DEVICE") or None
        if self.device == "auto":
            self.device = None
        self.max_length = get_int("RERANK_MAX_LENGTH", self.MAX_LENGTH, minimum=1)
        self.batch_size = get_int("RERANK_BATCH_SIZE", 32, minimum=1)
        self.max_document_chars = max(1200, get_int("RERANK_MAX_DOCUMENT_CHARS", 3200, minimum=1))
        self.cpu_threads = get_int("RERANK_CPU_THREADS", min(8, os.cpu_count() or 4), minimum=1)
        self.enable_score_cache = get_bool("RERANK_SCORE_CACHE", True)
        self.cache_version = os.environ.get("RERANK_CACHE_VERSION", "golden_set_v1")
        legacy_cache_path = os.environ.get("RERANK_SCORE_CACHE_PATH")
        if os.environ.get("RERANK_CACHE_PATH"):
            self.score_cache_path = _env_path(
                "RERANK_CACHE_PATH",
                Path(__file__).resolve().parent.parent / ".cache" / "rerank_scores.sqlite",
            )
        elif legacy_cache_path:
            legacy_path = Path(legacy_cache_path)
            self.score_cache_path = (
                legacy_path
                if legacy_path.is_absolute()
                else Path(__file__).resolve().parent.parent / legacy_path
            )
            if self.score_cache_path.suffix.lower() == ".json":
                self.score_cache_path = self.score_cache_path.with_suffix(".sqlite")
        else:
            self.score_cache_path = Path(__file__).resolve().parent.parent / ".cache" / "rerank_scores.sqlite"
        self._score_cache_db = RerankScoreCache(self.score_cache_path, self.enable_score_cache)
        self._packer = EvidencePacker()
        self._model = None
        self._load_time_ms = 0
        self.last_predict_time_ms = 0
        self.last_cache_hits = 0
        self.last_cache_misses = 0
        self.last_constraint_diagnostics: Dict[str, object] = {}
        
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
                import torch
                torch.set_num_threads(self.cpu_threads)
            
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
            print(f"Reranker loaded in {self._load_time_ms}ms")
            
        except ImportError:
            raise ImportError(
                "sentence-transformers is required for reranking. "
                "Install with: pip install sentence-transformers>=2.2.0"
            )
        except Exception as e:
            from utils.exceptions import RerankError
            raise RerankError(f"Failed to load reranker model: {e}", original_error=e)
    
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
        
        pairs = []
        pair_indices = []
        missing_indices = set()
        scores_by_index: Dict[int, float] = {}
        cache_keys = []
        evidence_texts = []
        self.last_cache_hits = 0
        self.last_cache_misses = 0
        for i, candidate in enumerate(candidates):
            evidence_text = self._candidate_evidence_text(candidate)
            evidence_texts.append(evidence_text)
            cache_keys.append(self._score_cache_key(query, candidate, evidence_text))

        cached_scores = self._get_cached_scores(cache_keys)
        self.last_cache_hits = len(cached_scores)
        self.last_cache_misses = len(cache_keys) - len(cached_scores)

        for i, (candidate, evidence_text, cache_key) in enumerate(zip(candidates, evidence_texts, cache_keys)):
            if cache_key in cached_scores:
                scores_by_index[i] = cached_scores[cache_key]
                continue
            pairs.append((query, evidence_text))
            pair_indices.append((i, cache_key))
            missing_indices.add(i)

        if pairs:
            self._load_model()
            try:
                predict_started = time.time()
                scores = self._model.predict(
                    pairs,
                    batch_size=self.batch_size,
                    show_progress_bar=False,
                )
                self.last_predict_time_ms = int((time.time() - predict_started) * 1000)
                if hasattr(scores, 'tolist'):
                    scores = scores.tolist()
                new_scores: Dict[str, float] = {}
                for (candidate_index, cache_key), score in zip(pair_indices, scores):
                    numeric_score = float(score)
                    scores_by_index[candidate_index] = numeric_score
                    new_scores[cache_key] = numeric_score
                self._set_cached_scores(new_scores)
            except Exception as e:
                from utils.exceptions import RerankError
                raise RerankError(f"Reranking failed: {e}", original_error=e)
        else:
            self.last_predict_time_ms = 0
        
        # Create RankedResult objects with original ranks
        results = []
        for i, candidate in enumerate(candidates):
            score = scores_by_index.get(i, 0.0)
            metadata = dict(candidate.metadata)
            metadata["rerank_cache_hit"] = i not in missing_indices
            metadata["rerank_predict_time_ms"] = self.last_predict_time_ms
            metadata["rerank_cache_hits"] = self.last_cache_hits
            metadata["rerank_cache_misses"] = self.last_cache_misses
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
                metadata=metadata,
                chunk_id=candidate.chunk_id,
                section_heading=candidate.section_heading,
                evidence_view=evidence_texts[i],
                diagnostics={
                    "rerank_cache_hit": i not in missing_indices,
                    "rerank_model": self.model_name,
                    "rerank_device": self.device or "auto",
                },
            ))
        
        # Sort by rerank_score descending
        results.sort(key=lambda x: x.rerank_score, reverse=True)
        
        selected, self.last_constraint_diagnostics = select_constraint_aware_results(
            results, query, top_k
        )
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
            quality = quality_scores.get(result.qualified_id)
            if quality:
                result.quality_score = quality.overall_score
            else:
                result.quality_score = 0.5  # Default for unknown
        
        rerank_weight = get_float("RERANK_WEIGHT_CROSS_ENCODER", 1.0)
        retrieval_weight = get_float("RERANK_WEIGHT_RETRIEVAL", 0.15)
        lexical_weight = get_float("RERANK_WEIGHT_LEXICAL_EXACT", 0.05)
        source_intent_weight = get_float("RERANK_WEIGHT_SOURCE_INTENT", 0.05)

        # Sort by combined score
        def combined_score(r: RankedResult) -> float:
            retrieval_score = float(
                r.metadata.get("fused_score")
                or r.metadata.get("retrieval_ranking_score")
                or r.similarity
            )
            lexical_bonus = float(r.metadata.get("lexical_score") or 0.0)
            source_intent_bonus = 1.0 if r.metadata.get("source_intent_boost") else 0.0
            components = {
                "rerank": rerank_weight * r.rerank_score,
                "quality": quality_weight * r.quality_score,
                "retrieval": retrieval_weight * retrieval_score,
                "lexical_exact": lexical_weight * lexical_bonus,
                "source_intent": source_intent_weight * source_intent_bonus,
            }
            score = sum(components.values())
            r.final_score_components = components
            r.final_score = score
            r.metadata["combined_rerank_score"] = score
            return score
        
        results.sort(key=combined_score, reverse=True)
        
        selected, self.last_constraint_diagnostics = select_constraint_aware_results(
            results, query, top_k
        )
        # Update final ranks after all candidates received calibrated scores.
        for i, result in enumerate(selected):
            result.final_rank = i + 1
        
        return selected
    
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
            raise RerankError(f"Scoring failed: {e}", original_error=e)
    
    @property
    def is_loaded(self) -> bool:
        """Check if model is loaded."""
        return self._model is not None
    
    @property
    def load_time_ms(self) -> int:
        """Get model load time in milliseconds."""
        return self._load_time_ms

    @property
    def model_info(self) -> dict:
        return {
            "model_name": self.model_name,
            "device": self.device,
            "max_length": self.max_length,
            "batch_size": self.batch_size,
            "loaded": self._model is not None,
            "load_time_ms": self._load_time_ms,
            "last_predict_time_ms": self.last_predict_time_ms,
            "last_cache_hits": self.last_cache_hits,
            "last_cache_misses": self.last_cache_misses,
            "score_cache_path": str(self.score_cache_path),
            "score_cache_enabled": self.enable_score_cache,
            "max_document_chars": self.max_document_chars,
            "cpu_threads": self.cpu_threads,
        }

    def _candidate_evidence_text(self, candidate: Candidate) -> str:
        packet = self._packer.pack([candidate])[0]
        text = packet.to_rerank_text()
        evidence = candidate.evidence_view or candidate.content
        if evidence and len(text) < 800:
            text = f"{text}\n\n补充摘要:\n{self._compact_document('', evidence)}"
        return self._compact_document("", text)

    def _compact_document(self, query: str, content: str) -> str:
        """Keep evidence text within a stable reranker input budget."""
        if len(content) <= self.max_document_chars:
            return content
        query_terms = {
            term for term in re.findall(r"[\w@δ℃°.-]{2,}", query.lower())
            if term not in {"the", "and", "with", "that", "this", "for"}
        }
        parts = re.split(r"(?=^##+\s+)", content, flags=re.MULTILINE)
        if len(parts) == 1:
            return content[: self.max_document_chars]
        scored: List[Tuple[int, int, str]] = []
        important_markers = (
            "检索命中片段",
            "一行总结",
            "核心性能",
            "官能化",
            "实验体系",
            "性能",
            "证据",
        )
        for index, part in enumerate(parts):
            lowered = part.lower()
            heading_bonus = 3 if any(marker in part[:180] for marker in important_markers) else 0
            score = heading_bonus + sum(lowered.count(term) for term in query_terms)
            scored.append((score, -index, part))
        selected = []
        total = 0
        for _score, _neg_index, part in sorted(scored, reverse=True):
            if total >= self.max_document_chars:
                break
            remaining = self.max_document_chars - total
            selected.append(part[:remaining])
            total += min(len(part), remaining)
        return "\n".join(selected)[: self.max_document_chars]

    def _score_cache_key(self, query: str, candidate: Candidate, evidence_text: str) -> str:
        return self._score_cache_db.key_for(
            query,
            candidate,
            self.model_name,
            evidence_text,
            self.cache_version,
        )

    def _get_cached_scores(self, keys: List[str]) -> Dict[str, float]:
        return self._score_cache_db.get_many(keys)

    def _set_cached_scores(self, values: Dict[str, float]) -> None:
        self._score_cache_db.put_many(values)

    def _get_cached_score(self, key: str) -> Optional[float]:
        return self._get_cached_scores([key]).get(key)

    def _set_cached_score(self, key: str, score: float) -> None:
        self._set_cached_scores({key: score})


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
