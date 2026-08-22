"""
Embedding service for SSBR RAG.

Supported backends:
- openai: official OpenAI embeddings API
- openai_compatible: any OpenAI-compatible embeddings endpoint
- dashscope: Alibaba Cloud Bailian/DashScope compatible endpoint
- local: local sentence-transformers model
- local_hashing: deterministic bilingual word/character feature hashing

No fake, random, or hardcoded embeddings are used.
"""

from __future__ import annotations

import logging
import hashlib
import json
import os
import time
from pathlib import Path
from typing import Dict, List, Optional

try:
    from .env import load_project_env
except ImportError:
    from env import load_project_env


load_project_env()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _env_bool(primary: str, legacy: str, default: bool) -> bool:
    value = os.environ.get(primary)
    if value is None:
        value = os.environ.get(legacy)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{primary} must be a boolean value, got {value!r}")


def _env_path(primary: str, legacy: str, default: Path) -> Path:
    value = os.environ.get(primary) or os.environ.get(legacy)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else Path(__file__).resolve().parents[2] / path


def _active_canonical_embedding_config() -> Dict[str, str]:
    """Read the non-secret embedding contract stored with the active index."""

    project_root = Path(__file__).resolve().parents[2]
    pointer_path = project_root / "knowledge_base" / "active_batch.json"
    if not pointer_path.is_file():
        return {}
    try:
        pointer = json.loads(pointer_path.read_text(encoding="utf-8"))
        batch_root = Path(str(pointer.get("root") or ""))
        runtime_manifest = json.loads(
            (batch_root / "indexes" / "vector_runtime_manifest.json").read_text(
                encoding="utf-8"
            )
        )
        backend = str(runtime_manifest.get("embedding_backend") or "").strip()
        model = str(runtime_manifest.get("embedding_model") or "").strip()
        return {"backend": backend, "model": model} if backend else {}
    except (OSError, ValueError, json.JSONDecodeError):
        return {}


class EmbeddingError(Exception):
    """Embedding service error."""


class EmbeddingService:
    """
    Embedding backend wrapper.

    The default remains OpenAI-compatible remote embeddings so existing OpenAI
    usage is preserved, while DashScope and local models can be selected by env.
    """

    DEFAULT_MODEL = "text-embedding-3-small"
    DEFAULT_DASHSCOPE_MODEL = "text-embedding-v4"
    DEFAULT_DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    DEFAULT_LOCAL_MODEL = "BAAI/bge-small-zh-v1.5"
    DEFAULT_HASHING_MODEL = "ssbr-hashing-char-word-v1"
    DIMENSION = 1536
    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        backend: Optional[str] = None,
    ):
        canonical_config = _active_canonical_embedding_config() if backend is None else {}
        self.backend = (
            backend
            or canonical_config.get("backend")
            or os.environ.get("EMBEDDING_BACKEND")
            or "openai"
        ).strip().lower()
        self.model = (
            model
            or canonical_config.get("model")
            or self._default_model_for_backend(self.backend)
        )
        self.base_url = base_url or self._default_base_url_for_backend(self.backend)
        self.api_key = api_key or self._default_api_key_for_backend(self.backend)
        self.batch_size = max(1, int(os.environ.get("EMBEDDING_BATCH_SIZE", "10")))
        self.local_model_name = (
            self.model
            if self.backend == "local"
            else os.environ.get("LOCAL_EMBEDDING_MODEL", self.DEFAULT_LOCAL_MODEL)
        )
        self.local_device = os.environ.get("LOCAL_EMBEDDING_DEVICE", "cpu")
        self.dimension: Optional[int] = None
        self._client = None
        self._local_model = None
        self.enable_query_cache = _env_bool("RAG_QUERY_EMBEDDING_CACHE", "EMBEDDING_QUERY_CACHE", True)
        self.query_cache_path = _env_path(
            "RAG_QUERY_EMBEDDING_CACHE_PATH",
            "EMBEDDING_QUERY_CACHE_PATH",
            Path(__file__).resolve().parents[2] / ".cache" / "query_embeddings.json",
        )
        self._query_cache: Optional[Dict[str, List[float]]] = None

        self._validate_config()
        logger.info("Embedding backend: %s", self.backend)
        logger.info("Embedding model: %s", self.model if self.backend != "local" else self.local_model_name)
        if self.base_url and self.backend not in {"local", "local_hashing"}:
            logger.info("Embedding base URL: %s", self.base_url)

    def _default_model_for_backend(self, backend: str) -> str:
        if backend == "dashscope":
            return os.environ.get("EMBEDDING_MODEL", self.DEFAULT_DASHSCOPE_MODEL)
        if backend == "local":
            return os.environ.get("LOCAL_EMBEDDING_MODEL", self.DEFAULT_LOCAL_MODEL)
        if backend == "local_hashing":
            return os.environ.get("HASHING_EMBEDDING_MODEL", self.DEFAULT_HASHING_MODEL)
        return os.environ.get("EMBEDDING_MODEL", self.DEFAULT_MODEL)

    def _default_base_url_for_backend(self, backend: str) -> Optional[str]:
        if backend == "dashscope":
            return (
                os.environ.get("EMBEDDING_BASE_URL")
                or os.environ.get("OPENAI_BASE_URL")
                or self.DEFAULT_DASHSCOPE_BASE_URL
            )
        if backend == "openai_compatible":
            return os.environ.get("EMBEDDING_BASE_URL") or os.environ.get("OPENAI_BASE_URL")
        if backend == "openai":
            return os.environ.get("EMBEDDING_BASE_URL") or os.environ.get("OPENAI_BASE_URL")
        return None

    def _default_api_key_for_backend(self, backend: str) -> Optional[str]:
        if backend == "dashscope":
            return (
                os.environ.get("EMBEDDING_API_KEY")
                or os.environ.get("DASHSCOPE_API_KEY")
                or os.environ.get("OPENAI_API_KEY")
            )
        if backend in {"openai", "openai_compatible"}:
            return os.environ.get("EMBEDDING_API_KEY") or os.environ.get("OPENAI_API_KEY")
        return None

    def _validate_config(self) -> None:
        allowed = {"openai", "openai_compatible", "dashscope", "local", "local_hashing"}
        if self.backend not in allowed:
            raise EmbeddingError(
                f"Unsupported EMBEDDING_BACKEND='{self.backend}'. "
                f"Allowed values: {', '.join(sorted(allowed))}"
            )

        if self.backend == "openai_compatible" and not self.base_url:
            raise EmbeddingError("EMBEDDING_BASE_URL or OPENAI_BASE_URL is required for openai_compatible embeddings")

        if self.backend in {"openai", "openai_compatible", "dashscope"} and not self.api_key:
            required = "EMBEDDING_API_KEY"
            fallback = "DASHSCOPE_API_KEY/OPENAI_API_KEY" if self.backend == "dashscope" else "OPENAI_API_KEY"
            raise EmbeddingError(f"{required} or {fallback} is required for {self.backend} embeddings")

    @property
    def client(self):
        """Lazy OpenAI-compatible client."""
        if self._client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:
                raise EmbeddingError("openai package is required: pip install openai") from exc

            client_kwargs = {"api_key": self.api_key}
            if self.base_url:
                client_kwargs["base_url"] = self.base_url
            self._client = OpenAI(**client_kwargs)
        return self._client

    @property
    def local_model(self):
        """Lazy local sentence-transformers model."""
        if self._local_model is None:
            try:
                from sentence_transformers import SentenceTransformer
            except ImportError as exc:
                raise EmbeddingError(
                    "sentence-transformers is required for EMBEDDING_BACKEND=local"
                ) from exc
            self._local_model = SentenceTransformer(self.local_model_name, device=self.local_device)
        return self._local_model

    def config_summary(self) -> Dict[str, str]:
        """Return non-secret embedding configuration for diagnostics."""
        return {
            "backend": self.backend,
            "model": self.model if self.backend != "local" else self.local_model_name,
            "base_url": self.base_url or "",
            "batch_size": str(self.batch_size),
            "local_device": self.local_device if self.backend == "local" else "",
            "query_cache_enabled": str(self.enable_query_cache),
            "query_cache_path": str(self.query_cache_path),
        }

    def embedding_signature(self) -> str:
        """Non-secret signature used to invalidate incompatible vector caches."""
        model = self.model if self.backend != "local" else self.local_model_name
        base = self.base_url or ""
        return f"{self.backend}|{model}|{base}"

    def embed(self, text: str) -> List[float]:
        """Embed a single text into a real vector."""
        if not text or not text.strip():
            raise ValueError("Embedding text cannot be empty")
        if self.enable_query_cache:
            cached = self._get_cached_query_embedding(text)
            if cached is not None:
                return cached
        vectors = self.embed_batch([text])
        if not vectors:
            raise EmbeddingError("Embedding service returned no vectors")
        if self.enable_query_cache:
            self._set_cached_query_embedding(text, vectors[0])
        return vectors[0]

    def embed_batch_cached(self, texts: List[str]) -> List[List[float]]:
        """Embed query texts in batches while preserving the persistent query cache."""

        if not texts or any(not str(text or "").strip() for text in texts):
            raise ValueError("Embedding texts cannot be empty")
        if not self.enable_query_cache:
            return self.embed_batch(texts)

        cache = self._load_query_cache()
        vectors_by_text: Dict[str, List[float]] = {}
        missing: List[str] = []
        for text in texts:
            key = self._query_cache_key(text)
            cached = cache.get(key)
            if cached is not None:
                vectors_by_text[text] = cached
            elif text not in missing:
                missing.append(text)
        if missing:
            embedded = self.embed_batch(missing)
            if len(embedded) != len(missing):
                raise EmbeddingError(
                    f"Embedding service returned {len(embedded)} vectors for {len(missing)} query texts"
                )
            for text, vector in zip(missing, embedded):
                vectors_by_text[text] = vector
                cache[self._query_cache_key(text)] = vector
            self._save_query_cache()
        return [vectors_by_text[text] for text in texts]

    def _query_cache_key(self, text: str) -> str:
        normalized = " ".join(text.strip().split())
        payload = f"{self.embedding_signature()}|{normalized}"
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def _load_query_cache(self) -> Dict[str, List[float]]:
        if self._query_cache is not None:
            return self._query_cache
        if not self.query_cache_path.exists():
            self._query_cache = {}
            return self._query_cache
        try:
            data = json.loads(self.query_cache_path.read_text(encoding="utf-8"))
            if data.get("embedding_signature") != self.embedding_signature():
                self._query_cache = {}
            else:
                self._query_cache = data.get("vectors", {})
        except Exception as exc:
            logger.warning("Failed to load query embedding cache: %s", exc)
            self._query_cache = {}
        return self._query_cache

    def _save_query_cache(self) -> None:
        if self._query_cache is None:
            return
        try:
            self.query_cache_path.parent.mkdir(parents=True, exist_ok=True)
            self.query_cache_path.write_text(
                json.dumps(
                    {
                        "embedding_signature": self.embedding_signature(),
                        "vectors": self._query_cache,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
        except Exception as exc:
            logger.warning("Failed to save query embedding cache: %s", exc)

    def _get_cached_query_embedding(self, text: str) -> Optional[List[float]]:
        return self._load_query_cache().get(self._query_cache_key(text))

    def _set_cached_query_embedding(self, text: str, vector: List[float]) -> None:
        cache = self._load_query_cache()
        cache[self._query_cache_key(text)] = vector
        self._save_query_cache()

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Embed a batch of texts."""
        valid_texts = [t[:30000] for t in texts if t and t.strip()]
        if not valid_texts:
            return []

        if self.backend == "local":
            return self._embed_batch_local(valid_texts)
        if self.backend == "local_hashing":
            return self._embed_batch_hashing(valid_texts)
        return self._embed_batch_remote(valid_texts)

    def _embed_batch_remote(self, texts: List[str]) -> List[List[float]]:
        embeddings: List[List[float]] = []
        for i in range(0, len(texts), self.batch_size):
            batch = texts[i:i + self.batch_size]
            last_error: Optional[Exception] = None

            for attempt in range(self.MAX_RETRIES):
                try:
                    response = self.client.embeddings.create(model=self.model, input=batch)
                    batch_embeddings = [item.embedding for item in response.data]
                    if len(batch_embeddings) != len(batch):
                        raise EmbeddingError(
                            f"Embedding API returned {len(batch_embeddings)} vectors for {len(batch)} inputs"
                        )
                    embeddings.extend(batch_embeddings)
                    if batch_embeddings and self.dimension is None:
                        self.dimension = len(batch_embeddings[0])
                        self.DIMENSION = self.dimension
                    break
                except Exception as exc:
                    last_error = exc
                    message = str(exc).lower()
                    if "rate limit" in message or "timeout" in message or "connection" in message:
                        delay = self.RETRY_DELAY * (attempt + 1)
                        logger.warning("Embedding request failed, retrying in %ss: %s", delay, exc)
                        time.sleep(delay)
                        continue
                    raise EmbeddingError(f"Embedding API error: {exc}") from exc
            else:
                raise EmbeddingError(f"Embedding API failed after {self.MAX_RETRIES} retries: {last_error}")
        return embeddings

    def _embed_batch_local(self, texts: List[str]) -> List[List[float]]:
        try:
            vectors = self.local_model.encode(
                texts,
                batch_size=self.batch_size,
                convert_to_numpy=True,
                normalize_embeddings=True,
                show_progress_bar=False,
            )
            output = [vector.astype(float).tolist() for vector in vectors]
            if output and self.dimension is None:
                self.dimension = len(output[0])
                self.DIMENSION = self.dimension
            return output
        except Exception as exc:
            raise EmbeddingError(f"Local embedding error: {exc}") from exc

    def _embed_batch_hashing(self, texts: List[str]) -> List[List[float]]:
        """Create deterministic, normalized bilingual lexical vectors.

        This is a real stateless feature-hashing representation: word n-grams
        capture English terminology and character n-grams cover Chinese text,
        identifiers, formulas, and mixed-language scientific notation.
        """

        try:
            from scipy.sparse import hstack
            from sklearn.feature_extraction.text import HashingVectorizer
            from sklearn.preprocessing import normalize

            word = HashingVectorizer(
                n_features=512,
                analyzer="word",
                ngram_range=(1, 2),
                lowercase=True,
                alternate_sign=False,
                norm=None,
            ).transform(texts)
            characters = HashingVectorizer(
                n_features=512,
                analyzer="char_wb",
                ngram_range=(2, 5),
                lowercase=True,
                alternate_sign=False,
                norm=None,
            ).transform(texts)
            vectors = normalize(hstack([word, characters], format="csr"), norm="l2")
            output = vectors.toarray().astype(float).tolist()
            if output and self.dimension is None:
                self.dimension = len(output[0])
                self.DIMENSION = self.dimension
            return output
        except Exception as exc:
            raise EmbeddingError(f"Local hashing embedding error: {exc}") from exc

    def is_available(self) -> bool:
        """Check whether the configured embedding backend can return a real vector."""
        try:
            vector = self.embed("embedding health check")
            return bool(vector)
        except Exception as exc:
            logger.warning("Embedding service unavailable: %s", exc)
            return False


def get_embedding_service(api_key: Optional[str] = None) -> EmbeddingService:
    """Get an EmbeddingService instance."""
    return EmbeddingService(api_key=api_key)


def embed_text(text: str, api_key: Optional[str] = None) -> List[float]:
    """Convenience helper for embedding one text."""
    return get_embedding_service(api_key=api_key).embed(text)


if __name__ == "__main__":
    service = EmbeddingService()
    print("EmbeddingService")
    print("=" * 50)
    for key, value in service.config_summary().items():
        print(f"{key}: {value or '(empty)'}")
    try:
        vector = service.embed("测试 embedding")
        print(f"available: yes")
        print(f"dimension: {len(vector)}")
    except Exception as exc:
        print(f"available: no")
        print(f"error: {exc}")
