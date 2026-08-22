"""Lightweight document-level semantic ranking for ordinary SSBR questions.

The strict RAG v2 indexes remain the source of page/chunk evidence.  This
module only reorders the documents already retrieved by that pipeline, using
the accepted canonical summaries and a small local bilingual embedding model.
It is deliberately isolated from numeric, comparison and formula workflows.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import tempfile
import threading
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from canonical_library import FORMAL_LIBRARIES, resolve_active_batch_root


logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_VERSION = "ssbr-document-semantic-v1"
DEFAULT_MODEL_CACHE = (
    PROJECT_ROOT
    / ".cache"
    / "huggingface"
    / "hub"
    / "models--BAAI--bge-small-zh-v1.5"
    / "snapshots"
)
EXACT_DOCUMENT_ID_RE = re.compile(
    r"\b(?:Journal|Thesis|Patent|CN_Thesis|EN_Thesis)-\d{3}\b",
    flags=re.IGNORECASE,
)


def is_exact_document_query(query: str) -> bool:
    """Return True when a query explicitly names a canonical document ID."""

    return bool(EXACT_DOCUMENT_ID_RE.search(str(query or "")))


def _candidate_score(candidate: Any) -> float:
    value = getattr(candidate, "ranking_score", None)
    if value is None:
        value = getattr(candidate, "similarity", 0.0)
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def rerank_document_candidates(
    candidates: Iterable[Any],
    semantic_scores: Dict[str, float],
    *,
    limit: Optional[int] = None,
) -> List[Any]:
    """Select one best chunk per document and rank documents semantically.

    ``semantic_scores`` is injectable so the selection policy can be tested
    without loading the embedding model.
    """

    best_by_document: Dict[str, tuple[int, Any]] = {}
    for position, candidate in enumerate(candidates):
        qualified_id = str(getattr(candidate, "qualified_id", "") or "")
        if not qualified_id:
            source_type = str(getattr(candidate, "source_type", "journal"))
            sample_id = str(getattr(candidate, "sample_id", ""))
            qualified_id = f"{source_type}::{sample_id}"
        key = qualified_id.casefold()
        previous = best_by_document.get(key)
        if previous is None or _candidate_score(candidate) > _candidate_score(previous[1]):
            best_by_document[key] = (position, candidate)

    scored: List[tuple[float, int, Any]] = []
    for key, (position, candidate) in best_by_document.items():
        semantic = semantic_scores.get(key)
        if semantic is None:
            semantic = semantic_scores.get(str(getattr(candidate, "qualified_id", "")))
        semantic_value = float(semantic) if semantic is not None else -1.0
        scored.append((semantic_value, position, candidate))

    scored.sort(key=lambda item: (-item[0], item[1]))
    selected = scored if limit is None else scored[: max(0, int(limit))]
    output: List[Any] = []
    for semantic_score, original_position, candidate in selected:
        metadata = dict(getattr(candidate, "metadata", {}) or {})
        original_score = _candidate_score(candidate)
        metadata["document_semantic_score"] = (
            semantic_score if semantic_score >= 0.0 else None
        )
        metadata["pre_document_semantic_score"] = original_score
        metadata["pre_document_semantic_rank"] = original_position + 1
        breakdown = dict(metadata.get("score_breakdown", {}) or {})
        breakdown["document_semantic"] = (
            semantic_score if semantic_score >= 0.0 else None
        )
        breakdown["retrieval_before_document_semantic"] = original_score
        if semantic_score >= 0.0:
            # Ordinary-QA confidence and evidence presentation must evaluate
            # the same score that selected the document, not the superseded
            # hashing-vector fusion score.
            breakdown["final_score"] = semantic_score
            metadata["final_score"] = semantic_score
            metadata["ranking_score"] = semantic_score
        metadata["score_breakdown"] = breakdown
        candidate.metadata = metadata
        if semantic_score >= 0.0:
            if hasattr(candidate, "ranking_score"):
                candidate.ranking_score = semantic_score
            if hasattr(candidate, "similarity"):
                candidate.similarity = semantic_score
        output.append(candidate)
    return output


class DocumentSemanticIndex:
    """Persistent semantic vectors for localized canonical summaries."""

    def __init__(
        self,
        *,
        batch_root: Optional[Path] = None,
        cache_root: Optional[Path] = None,
        model_path: Optional[Path | str] = None,
    ) -> None:
        self.batch_root = Path(
            batch_root or resolve_active_batch_root(require_exists=True)
        ).resolve()
        self.cache_root = Path(
            cache_root or PROJECT_ROOT / ".cache" / "document_semantic"
        ).resolve()
        self.model_path = self._resolve_model_path(model_path)
        cache_key = re.sub(r"[^A-Za-z0-9_.-]+", "_", self.batch_root.name)
        self.cache_dir = self.cache_root / cache_key
        self.manifest_path = self.cache_dir / "manifest.json"
        self.vectors_path = self.cache_dir / "vectors.npy"
        self._model: Any = None
        self._vectors: Any = None
        self._records: List[Dict[str, Any]] = []
        self._lock = threading.RLock()
        self._ready = False

    @staticmethod
    def _resolve_model_path(value: Optional[Path | str]) -> Path:
        configured = str(value or os.environ.get("RAG_DOCUMENT_EMBEDDING_MODEL", "")).strip()
        if configured:
            path = Path(configured).expanduser().resolve()
            if not path.is_dir():
                raise FileNotFoundError(
                    f"Document semantic embedding model is not local: {path}"
                )
            return path
        snapshots = sorted(
            (path for path in DEFAULT_MODEL_CACHE.glob("*") if path.is_dir()),
            key=lambda path: path.stat().st_mtime_ns,
            reverse=True,
        )
        if not snapshots:
            raise FileNotFoundError(
                "Local BAAI/bge-small-zh-v1.5 snapshot was not found under "
                f"{DEFAULT_MODEL_CACHE}"
            )
        return snapshots[0].resolve()

    def _summary_records(self) -> List[Dict[str, Any]]:
        records: List[Dict[str, Any]] = []
        for source_type in FORMAL_LIBRARIES:
            library_root = self.batch_root / source_type
            for document_dir in sorted(path for path in library_root.iterdir() if path.is_dir()):
                record_path = document_dir / "record.json"
                if not record_path.is_file():
                    continue
                try:
                    record = json.loads(record_path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    continue
                if str(record.get("quality_status") or "accepted") != "accepted":
                    continue
                visible_id = str(record.get("visible_id") or document_dir.name)
                title = str(record.get("title") or record.get("title_en") or visible_id)
                localized = (("zh", "summary_zh.md"), ("en", "summary_en.md"))
                found_localized = False
                for locale, filename in localized:
                    summary_path = document_dir / filename
                    if not summary_path.is_file():
                        continue
                    found_localized = True
                    summary = summary_path.read_text(encoding="utf-8", errors="replace")
                    records.append(
                        {
                            "qualified_id": f"{source_type}::{visible_id}",
                            "source_type": source_type,
                            "visible_id": visible_id,
                            "locale": locale,
                            "title": title,
                            "summary_path": str(summary_path),
                            "embedding_text": self._embedding_text(title, summary),
                            "size": summary_path.stat().st_size,
                            "mtime_ns": summary_path.stat().st_mtime_ns,
                        }
                    )
                fallback_path = document_dir / "summary.md"
                if not found_localized and fallback_path.is_file():
                    summary = fallback_path.read_text(encoding="utf-8", errors="replace")
                    records.append(
                        {
                            "qualified_id": f"{source_type}::{visible_id}",
                            "source_type": source_type,
                            "visible_id": visible_id,
                            "locale": str(record.get("language") or "unknown"),
                            "title": title,
                            "summary_path": str(fallback_path),
                            "embedding_text": self._embedding_text(title, summary),
                            "size": fallback_path.stat().st_size,
                            "mtime_ns": fallback_path.stat().st_mtime_ns,
                        }
                    )
        return records

    @staticmethod
    def _embedding_text(title: str, summary: str, max_chars: int = 2200) -> str:
        body = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", summary, flags=re.DOTALL)
        body = re.sub(r"`([^`]+)`", r"\1", body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        text = f"文献标题 / Document title: {title}\n{body}"
        return text[:max_chars]

    def _source_signature(self, records: List[Dict[str, Any]]) -> str:
        digest = hashlib.sha256()
        digest.update(SCHEMA_VERSION.encode("utf-8"))
        digest.update(str(self.batch_root).encode("utf-8"))
        digest.update(str(self.model_path).encode("utf-8"))
        for record in records:
            value = "|".join(
                [
                    record["qualified_id"],
                    record["locale"],
                    record["summary_path"],
                    str(record["size"]),
                    str(record["mtime_ns"]),
                ]
            )
            digest.update(value.encode("utf-8"))
        return digest.hexdigest()

    def _load_model(self) -> Any:
        if self._model is None:
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(str(self.model_path), device="cpu")
        return self._model

    def ensure_ready(self, *, force: bool = False) -> int:
        with self._lock:
            if self._ready and not force and self._vectors is not None:
                return len(self._records)
            source_records = self._summary_records()
            signature = self._source_signature(source_records)
            if not force and self._load_cache(signature):
                return len(self._records)
            return self._build(source_records, signature)

    def _load_cache(self, expected_signature: str) -> bool:
        if not self.manifest_path.is_file() or not self.vectors_path.is_file():
            return False
        try:
            import numpy as np

            manifest = json.loads(self.manifest_path.read_text(encoding="utf-8"))
            if manifest.get("signature") != expected_signature:
                return False
            records = list(manifest.get("records") or [])
            vectors = np.load(self.vectors_path, allow_pickle=False)
            if len(records) != int(vectors.shape[0]):
                return False
            self._records = records
            self._vectors = vectors
            self._ready = True
            return True
        except (OSError, ValueError, json.JSONDecodeError):
            return False

    def _build(self, source_records: List[Dict[str, Any]], signature: str) -> int:
        if not source_records:
            raise RuntimeError(f"No accepted canonical summaries found under {self.batch_root}")
        import numpy as np

        model = self._load_model()
        texts = [record["embedding_text"] for record in source_records]
        vectors = model.encode(
            texts,
            batch_size=max(1, int(os.environ.get("RAG_DOCUMENT_EMBEDDING_BATCH_SIZE", "32"))),
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )
        vectors = np.asarray(vectors, dtype=np.float32)
        persisted_records = [
            {key: value for key, value in record.items() if key != "embedding_text"}
            for record in source_records
        ]
        manifest = {
            "schema_version": SCHEMA_VERSION,
            "signature": signature,
            "batch_root": str(self.batch_root),
            "model_path": str(self.model_path),
            "vector_count": len(persisted_records),
            "document_count": len({item["qualified_id"] for item in persisted_records}),
            "records": persisted_records,
        }
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        vector_handle, vector_temp = tempfile.mkstemp(
            prefix="vectors.", suffix=".npy.tmp", dir=self.cache_dir
        )
        manifest_handle, manifest_temp = tempfile.mkstemp(
            prefix="manifest.", suffix=".json.tmp", dir=self.cache_dir
        )
        try:
            with os.fdopen(vector_handle, "wb") as stream:
                np.save(stream, vectors, allow_pickle=False)
                stream.flush()
                os.fsync(stream.fileno())
            with os.fdopen(manifest_handle, "w", encoding="utf-8", newline="\n") as stream:
                json.dump(manifest, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(vector_temp, self.vectors_path)
            os.replace(manifest_temp, self.manifest_path)
        except Exception:
            Path(vector_temp).unlink(missing_ok=True)
            Path(manifest_temp).unlink(missing_ok=True)
            raise
        self._records = persisted_records
        self._vectors = vectors
        self._ready = True
        logger.info(
            "Built document semantic index: %s vectors / %s documents",
            len(persisted_records),
            manifest["document_count"],
        )
        return len(self._records)

    def rank(self, query: str) -> Dict[str, float]:
        """Return maximum localized-summary similarity per canonical document."""

        self.ensure_ready()
        import numpy as np

        query_vector = self._load_model().encode(
            [str(query or "").strip()],
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )[0]
        scores = np.asarray(self._vectors) @ np.asarray(query_vector, dtype=np.float32)
        by_document: Dict[str, float] = {}
        for record, score in zip(self._records, scores):
            key = str(record["qualified_id"]).casefold()
            by_document[key] = max(by_document.get(key, -1.0), float(score))
        return by_document

    def warmup(self) -> int:
        """Load the cache/model and run one tiny inference before serving."""

        self.rank("SSBR silica dispersion 白炭黑分散")
        return len({record["qualified_id"] for record in self._records})


__all__ = [
    "DocumentSemanticIndex",
    "is_exact_document_query",
    "rerank_document_candidates",
]
