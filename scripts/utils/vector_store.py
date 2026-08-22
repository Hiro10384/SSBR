"""
ChromaDB vector store for SSBR RAG.

This module keeps the original VectorCache-compatible API, while adding
configurable Markdown chunking for better retrieval quality.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import chromadb
import yaml
from chromadb.config import Settings
from chromadb.errors import NotFoundError

from .env import get_int, load_project_env


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_project_env()

PROJECT_ROOT = Path(__file__).parent.parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"
INTERPRETATIONS_DIR = DATASET_DIR / "interpretations"
CANONICAL_ROOT_FALLBACK = PROJECT_ROOT / "knowledge_base" / ".inactive"
CACHE_DIR = PROJECT_ROOT / ".cache"
CHROMA_DB_DIR = CACHE_DIR / "chroma_db"
COLLECTION_NAME = "ssbr_summaries"
COLLECTION_NAME_V2 = "ssbr_journal_canonical_v1"
THESIS_COLLECTION_NAME_V2 = "ssbr_thesis_canonical_v1"
PATENT_COLLECTION_NAME_V2 = "ssbr_patent_canonical_v1"
INDEX_SCHEMA_VERSION = "2"
RAG_V2_MANIFEST = CACHE_DIR / "rag_ingestion_manifest_v2.json"


def _chroma_metadata_value(value: Any) -> str | int | float | bool:
    if isinstance(value, (str, int, float, bool)):
        return value
    if value is None:
        return ""
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def _chroma_client_path(path: Path) -> str:
    resolved = Path(path).resolve()
    try:
        # Chroma's bundled Windows HNSW reader can fail to reopen an otherwise
        # valid index when the client receives an absolute path containing CJK
        # characters.  A same-drive relative path is stable across both SSBR
        # language project roots and still resolves to the exact same store.
        relative = Path(os.path.relpath(resolved, Path.cwd().resolve()))
    except ValueError:
        return str(resolved)
    value = str(relative)
    return value if value else "."


@dataclass(frozen=True)
class KnowledgeSource:
    source_type: str
    source_label: str
    root_dir: Path
    collection_name: str
    knowledge_base: str


def _index_version(value: str | None = None) -> str:
    return "v2"


def get_knowledge_sources(index_version: str | None = None) -> Dict[str, KnowledgeSource]:
    def source_path(name: str, default: Path) -> Path:
        path = Path(os.environ.get(name, str(default)))
        return path if path.is_absolute() else PROJECT_ROOT / path

    try:
        from canonical_library import resolve_active_batch_root

        canonical_root = resolve_active_batch_root()
    except (ImportError, ValueError):
        canonical_root = CANONICAL_ROOT_FALLBACK
    journal_collection = os.environ.get("RAG_JOURNAL_COLLECTION_V2", COLLECTION_NAME_V2)
    thesis_collection = os.environ.get(
        "RAG_THESIS_COLLECTION_V2", THESIS_COLLECTION_NAME_V2
    )
    patent_collection = os.environ.get(
        "RAG_PATENT_COLLECTION_V2", PATENT_COLLECTION_NAME_V2
    )
    english = os.environ.get("SSBR_LOCALE", "zh").lower().startswith("en")

    return {
        "journal": KnowledgeSource(
            source_type="journal",
            source_label="Journal Literature Database" if english else "期刊文献库",
            root_dir=source_path("RAG_JOURNAL_DIR", canonical_root / "journal"),
            collection_name=journal_collection,
            knowledge_base="journal",
        ),
        "thesis": KnowledgeSource(
            source_type="thesis",
            source_label="Thesis Database" if english else "学位论文库",
            root_dir=source_path("RAG_THESIS_DIR", canonical_root / "thesis"),
            collection_name=thesis_collection,
            knowledge_base="thesis",
        ),
        "patent": KnowledgeSource(
            source_type="patent",
            source_label="Patent Database" if english else "专利数据库",
            root_dir=source_path("RAG_PATENT_DIR", canonical_root / "patent"),
            collection_name=patent_collection,
            knowledge_base="patent",
        ),
    }


class VectorStore:
    """Persistent ChromaDB wrapper."""

    def __init__(
        self,
        persist_dir: Path = CHROMA_DB_DIR,
        collection_name: str = COLLECTION_NAME,
        collection_metadata: Optional[Dict[str, Any]] = None,
        read_only: bool = False,
    ):
        self.persist_dir = Path(persist_dir)
        self.collection_name = collection_name
        self.collection_metadata = collection_metadata
        self.read_only = read_only
        self._client: Optional[chromadb.PersistentClient] = None
        self._collection = None

    def _ensure_dir(self) -> None:
        if self.read_only and not self.persist_dir.is_dir():
            raise FileNotFoundError(f"Canonical vector index does not exist: {self.persist_dir}")
        self.persist_dir.mkdir(parents=True, exist_ok=True)

    def _assert_writable(self) -> None:
        if self.read_only:
            raise RuntimeError("Canonical vector indexes are immutable at runtime")

    def _get_client(self) -> chromadb.PersistentClient:
        if self._client is None:
            self._ensure_dir()
            self._client = chromadb.PersistentClient(
                path=_chroma_client_path(self.persist_dir),
                settings=Settings(
                    anonymized_telemetry=False, allow_reset=not self.read_only
                ),
            )
            logger.info("ChromaDB client ready: %s", self.persist_dir)
        return self._client

    def _collection_metadata(self) -> Dict[str, Any]:
        if self.collection_metadata is not None:
            return self.collection_metadata
        sync_threshold = get_int("RAG_CHROMA_HNSW_SYNC_THRESHOLD", 5000, minimum=3)
        batch_size = get_int("RAG_CHROMA_HNSW_BATCH_SIZE", 500, minimum=3)
        if batch_size > sync_threshold:
            batch_size = sync_threshold
        return {
            "hnsw:space": "cosine",
            "hnsw:batch_size": batch_size,
            "hnsw:sync_threshold": sync_threshold,
        }

    def _get_collection(self):
        if self._collection is None:
            client = self._get_client()
            if self.read_only:
                try:
                    self._collection = client.get_collection(name=self.collection_name)
                except NotFoundError as exc:
                    raise RuntimeError(
                        f"Canonical collection is missing: {self.collection_name}"
                    ) from exc
            else:
                self._collection = client.get_or_create_collection(
                    name=self.collection_name,
                    metadata=self._collection_metadata(),
                )
            logger.info("Collection loaded: %s, vectors=%s", self.collection_name, self._collection.count())
        return self._collection

    def add_document(
        self,
        doc_id: str,
        content: str,
        embedding: List[float],
        metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        self._assert_writable()
        collection = self._get_collection()
        meta = metadata.copy() if metadata else {}
        meta["updated_at"] = datetime.now().isoformat()
        collection.upsert(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[content],
            metadatas=[meta],
        )

    def add_documents(
        self,
        doc_ids: List[str],
        contents: List[str],
        embeddings: List[List[float]],
        metadatas: Optional[List[Dict[str, Any]]] = None,
    ) -> None:
        self._assert_writable()
        if not doc_ids:
            return
        if not (len(doc_ids) == len(contents) == len(embeddings)):
            raise ValueError("doc_ids, contents, and embeddings must have the same length")

        now = datetime.now().isoformat()
        metas = []
        for i, _doc_id in enumerate(doc_ids):
            meta = metadatas[i].copy() if metadatas and i < len(metadatas) else {}
            meta["updated_at"] = now
            metas.append(meta)

        self._get_collection().upsert(
            ids=doc_ids,
            embeddings=embeddings,
            documents=contents,
            metadatas=metas,
        )
        logger.info("Upserted %s vectors", len(doc_ids))

    def search(
        self,
        query_embedding: List[float],
        top_k: int = 5,
        where: Optional[Dict] = None,
    ) -> List[Tuple[str, float, str, Dict]]:
        collection = self._get_collection()
        count = collection.count()
        if count == 0:
            return []

        n_results = max(1, min(top_k, count))
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=where,
            include=["documents", "metadatas", "distances"],
        )

        output: List[Tuple[str, float, str, Dict]] = []
        if results["ids"] and results["ids"][0]:
            for i, doc_id in enumerate(results["ids"][0]):
                distance = results["distances"][0][i] if results["distances"] else 0
                similarity = 1 - distance
                content = results["documents"][0][i] if results["documents"] else ""
                metadata = results["metadatas"][0][i] if results["metadatas"] else {}
                output.append((doc_id, similarity, content, metadata))
        return output

    def get_document(self, doc_id: str) -> Optional[Tuple[str, List[float], Dict]]:
        result = self._get_collection().get(
            ids=[doc_id],
            include=["documents", "embeddings", "metadatas"],
        )
        if result["ids"]:
            content = result["documents"][0] if result["documents"] else ""
            embedding = result["embeddings"][0] if result["embeddings"] else []
            metadata = result["metadatas"][0] if result["metadatas"] else {}
            return content, embedding, metadata
        return None

    def get_metadata(self, doc_id: str) -> Optional[Dict]:
        result = self._get_collection().get(ids=[doc_id], include=["metadatas"])
        if result["ids"] and result["metadatas"]:
            return result["metadatas"][0]
        return None

    def delete_document(self, doc_id: str) -> None:
        self._assert_writable()
        self._get_collection().delete(ids=[doc_id])

    def delete_documents(self, doc_ids: List[str]) -> None:
        self._assert_writable()
        if doc_ids:
            self._get_collection().delete(ids=doc_ids)
            logger.info("Deleted %s stale vectors", len(doc_ids))

    def get_all_ids(self) -> List[str]:
        result = self._get_collection().get(include=[])
        return result["ids"] if result["ids"] else []

    def get_all_metadatas(self) -> Dict[str, Dict]:
        result = self._get_collection().get(include=["metadatas"])
        if result["ids"] and result["metadatas"]:
            return {
                doc_id: metadata
                for doc_id, metadata in zip(result["ids"], result["metadatas"])
            }
        return {}

    def count(self) -> int:
        return self._get_collection().count()

    def clear(self) -> None:
        self._assert_writable()
        client = self._get_client()
        try:
            client.delete_collection(self.collection_name)
        except NotFoundError:
            logger.info("Collection did not exist before clear: %s", self.collection_name)
        except Exception as exc:
            logger.error("Failed to delete collection %s: %s", self.collection_name, exc)
            raise
        self._collection = client.get_or_create_collection(
            name=self.collection_name,
            metadata=self._collection_metadata(),
        )
        logger.info("Collection cleared and recreated")

    def close(self) -> None:
        if self._client is not None:
            self._client.close()
            self._client = None
            self._collection = None

    def get_stats(self) -> Dict[str, Any]:
        return {
            "total_documents": self.count(),
            "persist_dir": str(self.persist_dir),
            "collection_name": self.collection_name,
            "backend": "ChromaDB",
        }


class VectorStoreAdapter:
    """
    Compatibility adapter for the old VectorCache API.

    get_all_summaries() now returns indexable chunks. Metadata preserves the
    source summary.md file, so retrieval remains traceable to original samples.
    """

    def __init__(
        self,
        persist_dir: Path = CHROMA_DB_DIR,
        interpretations_dir: Path = INTERPRETATIONS_DIR,
        collection_name: str = COLLECTION_NAME,
        source_type: str = "journal",
        source_label: str = "期刊文献",
        knowledge_base: str = "journal",
        index_version: str = "v1",
        manifest_path: Optional[Path] = None,
        collection_metadata: Optional[Dict[str, Any]] = None,
        read_only: bool = False,
    ):
        self.store = VectorStore(
            persist_dir=persist_dir,
            collection_name=collection_name,
            collection_metadata=collection_metadata,
            read_only=read_only,
        )
        self.interpretations_dir = Path(interpretations_dir)
        self.manifest_path = Path(manifest_path) if manifest_path is not None else RAG_V2_MANIFEST
        if not self.manifest_path.is_absolute():
            self.manifest_path = PROJECT_ROOT / self.manifest_path
        self.source_type = source_type
        self.source_label = source_label
        self.knowledge_base = knowledge_base
        self.index_version = _index_version(index_version)
        self.chunk_mode = os.environ.get("RAG_CHUNK_MODE", "markdown").strip().lower()
        self.chunk_size = max(200, get_int("RAG_CHUNK_SIZE", 800, minimum=1))
        self.chunk_overlap = max(0, get_int("RAG_CHUNK_OVERLAP", 120, minimum=0))
        if self.chunk_overlap >= self.chunk_size:
            self.chunk_overlap = max(0, self.chunk_size // 5)
        self._loaded = False
        self._last_chunk_stats: Dict[str, Any] = {}
        self._last_ingestion_skipped: Any = {}
        self.read_only = read_only

    def _get_file_hash(self, file_path: Path) -> str:
        content = file_path.read_text(encoding="utf-8")
        return hashlib.md5(content.encode("utf-8")).hexdigest()

    def _get_file_mtime(self, file_path: Path) -> float:
        return file_path.stat().st_mtime

    def _extract_body(self, content: str) -> str:
        body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", content, flags=re.DOTALL)
        return body.strip()

    def _extract_front_matter(self, content: str) -> Dict[str, Any]:
        match = re.match(r"^---\s*\n(.*?)\n---", content, flags=re.DOTALL)
        if not match:
            return {}
        try:
            data = yaml.safe_load(match.group(1)) or {}
            return data if isinstance(data, dict) else {}
        except yaml.YAMLError as exc:
            logger.warning("Invalid YAML front matter: %s", exc)
            return {}

    def _extract_title(self, body: str, sample_id: str) -> str:
        match = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
        return match.group(1).strip() if match else sample_id

    def _split_markdown_sections(self, body: str, title: str) -> List[Tuple[str, str]]:
        sections: List[Tuple[str, str]] = []
        current_heading = title
        current_lines: List[str] = []

        for line in body.splitlines():
            match = re.match(r"^(#{2,3})\s+(.+?)\s*$", line)
            if match and current_lines:
                section_text = "\n".join(current_lines).strip()
                if section_text:
                    sections.append((current_heading, section_text))
                current_heading = match.group(2).strip()
                current_lines = [line]
            else:
                if match:
                    current_heading = match.group(2).strip()
                current_lines.append(line)

        section_text = "\n".join(current_lines).strip()
        if section_text:
            sections.append((current_heading, section_text))

        return sections or [(title, body)]

    def _split_long_text(self, text: str) -> List[str]:
        text = text.strip()
        if not text:
            return []
        if len(text) <= self.chunk_size:
            return [text]

        chunks: List[str] = []
        start = 0
        while start < len(text):
            end = min(start + self.chunk_size, len(text))
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            if end >= len(text):
                break
            next_start = end - self.chunk_overlap
            if next_start <= start:
                next_start = end
            start = next_start
        return chunks

    def _chunk_summary(self, summary: Dict[str, Any]) -> List[Dict[str, Any]]:
        if self.index_version == "v2":
            from .rag_ingestion import prepare_rag_document

            chunks, skipped = prepare_rag_document(
                summary,
                source_type=self.source_type,
                source_label=self.source_label,
                knowledge_base=self.knowledge_base,
                chunk_mode=self.chunk_mode,
                chunk_size=self.chunk_size,
                chunk_overlap=self.chunk_overlap,
            )
            if hasattr(self._last_ingestion_skipped, "update"):
                self._last_ingestion_skipped.update(skipped)
            return chunks

        body = summary["content"]
        sample_id = summary["sample_id"]
        title = self._extract_title(body, sample_id)
        source_metadata = summary.get("source_metadata", {})
        chunk_signature = (
            f"schema={INDEX_SCHEMA_VERSION}|{self.source_type}|"
            f"{self.chunk_mode}:{self.chunk_size}:{self.chunk_overlap}"
        )

        if self.chunk_mode in {"none", "document", "full"}:
            section_chunks = [(title, body)]
        else:
            section_chunks = []
            for heading, section_text in self._split_markdown_sections(body, title):
                for piece in self._split_long_text(section_text):
                    section_chunks.append((heading, piece))

        chunks: List[Dict[str, Any]] = []
        for index, (heading, chunk_content) in enumerate(section_chunks):
            if len(chunk_content.strip()) < 20:
                continue
            qualified_id = f"{self.source_type}::{sample_id}"
            chunk_id = (
                qualified_id
                if self.chunk_mode in {"none", "document", "full"}
                else f"{qualified_id}::chunk-{index:03d}"
            )
            chunk_hash = hashlib.md5(
                f"{summary['file_hash']}|{chunk_signature}|{chunk_id}|{chunk_content}".encode("utf-8")
            ).hexdigest()
            metadata = {
                "source_file": summary["path"],
                "sample_id": sample_id,
                "entity_id": sample_id,
                "molecule_id": sample_id,
                "source_type": self.source_type,
                "source_label": self.source_label,
                "knowledge_base": self.knowledge_base,
                "title": str(source_metadata.get("title") or title),
                "document_title": str(source_metadata.get("title") or title),
                "author": str(source_metadata.get("author") or ""),
                "institution": str(source_metadata.get("institution") or ""),
                "degree": str(source_metadata.get("degree") or ""),
                "year": str(source_metadata.get("year") or ""),
                "text_quality": str(source_metadata.get("text_quality") or ""),
                "research_system_count": int(source_metadata.get("research_system_count") or 0),
                "section_heading": heading,
                "chunk_index": index,
                "chunk_id": chunk_id,
                "hash": chunk_hash,
                "source_hash": summary["file_hash"],
                "mtime": summary["mtime"],
                "chunk_mode": self.chunk_mode,
                "chunk_size": self.chunk_size,
                "chunk_overlap": self.chunk_overlap,
                "index_schema_version": INDEX_SCHEMA_VERSION,
            }
            chunks.append(
                {
                    "id": chunk_id,
                    "sample_id": sample_id,
                    "path": summary["path"],
                    "content": chunk_content,
                    "hash": chunk_hash,
                    "mtime": summary["mtime"],
                    "metadata": metadata,
                }
            )
        return chunks

    def _source_summaries(self) -> List[Dict[str, Any]]:
        summaries: List[Dict[str, Any]] = []
        if not self.interpretations_dir.exists():
            logger.warning("Interpretations directory does not exist: %s", self.interpretations_dir)
            return summaries

        for sample_dir in sorted(self.interpretations_dir.iterdir()):
            if not sample_dir.is_dir() or sample_dir.name.startswith("TEMPLATE"):
                continue
            summary_path = sample_dir / "summary.md"
            if not summary_path.exists():
                continue
            try:
                content = summary_path.read_text(encoding="utf-8")
                body = self._extract_body(content)
                front_matter = self._extract_front_matter(content)
                if len(body) < 50:
                    continue
                summaries.append(
                    {
                        "sample_id": sample_dir.name,
                        "path": str(summary_path),
                        "content": body,
                        "file_hash": self._get_file_hash(summary_path),
                        "mtime": self._get_file_mtime(summary_path),
                        "source_metadata": front_matter,
                    }
                )
            except Exception as exc:
                logger.error("Failed to read %s: %s", summary_path, exc)
        return summaries

    def _update_chunk_stats(self, source_count: int, chunks: List[Dict[str, Any]]) -> None:
        lengths = [len(chunk["content"]) for chunk in chunks]
        self._last_chunk_stats = {
            "source_documents": source_count,
            "chunk_count": len(chunks),
            "avg_chunk_length": round(sum(lengths) / len(lengths), 1) if lengths else 0,
            "max_chunk_length": max(lengths) if lengths else 0,
            "min_chunk_length": min(lengths) if lengths else 0,
            "chunk_mode": self.chunk_mode,
            "chunk_size": self.chunk_size,
            "chunk_overlap": self.chunk_overlap,
            "source_type": self.source_type,
            "source_label": self.source_label,
            "knowledge_base": self.knowledge_base,
        }

    def load(self) -> bool:
        self._loaded = True
        count = self.store.count()
        logger.info("ChromaDB ready, vectors=%s", count)
        return count > 0

    def save(self) -> None:
        pass

    def get_all_summaries(self) -> List[Dict[str, Any]]:
        sources = self._source_summaries()
        chunks: List[Dict[str, Any]] = []
        if self.index_version == "v2":
            from collections import Counter

            self._last_ingestion_skipped = Counter()
        for summary in sources:
            chunks.extend(self._chunk_summary(summary))
        self._update_chunk_stats(len(sources), chunks)
        if self.index_version == "v2":
            from .rag_ingestion import write_source_manifest

            write_source_manifest(
                RAG_V2_MANIFEST,
                source_type=self.source_type,
                root_dir=self.interpretations_dir,
                document_count=len(sources),
                chunks=chunks,
                skipped=self._last_ingestion_skipped,
            )
        logger.info(
            "Prepared %s chunks from %s source documents (mode=%s)",
            len(chunks),
            len(sources),
            self.chunk_mode,
        )
        return chunks

    def check_updates(self, summaries: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[str]]:
        current_ids = {s["id"] for s in summaries}
        cached_ids = set(self.store.get_all_ids())
        to_delete = list(cached_ids - current_ids)
        all_metadatas = self.store.get_all_metadatas()

        to_update: List[Dict[str, Any]] = []
        for summary in summaries:
            doc_id = summary["id"]
            cached_meta = all_metadatas.get(doc_id)
            if cached_meta is None or cached_meta.get("hash") != summary["hash"]:
                to_update.append(summary)
        return to_update, to_delete

    def _embedding_signature_changed(self, embedding_signature: str) -> bool:
        if self.store.count() == 0:
            return False
        metadatas = self.store.get_all_metadatas()
        for metadata in metadatas.values():
            cached_signature = metadata.get("embedding_signature")
            if cached_signature != embedding_signature:
                return True
        return False

    def build_cache(self, embedding_service, force_rebuild: bool = False) -> int:
        if self.read_only:
            raise RuntimeError(
                "Canonical vector indexes are immutable; build a validated migration batch instead"
            )
        summaries = self.get_all_summaries()
        logger.info(
            "Found %s source documents and %s chunks",
            self._last_chunk_stats.get("source_documents", 0),
            len(summaries),
        )

        embedding_signature = (
            embedding_service.embedding_signature()
            if hasattr(embedding_service, "embedding_signature")
            else getattr(embedding_service, "model", "unknown")
        )

        if force_rebuild:
            self.store.clear()
            to_update = summaries
            to_delete: List[str] = []
        elif self._embedding_signature_changed(embedding_signature):
            logger.warning("Embedding configuration changed; clearing ChromaDB collection to avoid dimension conflicts")
            self.store.clear()
            to_update = summaries
            to_delete = []
        else:
            to_update, to_delete = self.check_updates(summaries)

        if to_delete:
            self.store.delete_documents(to_delete)

        if not to_update:
            logger.info("Vector cache is already up to date")
            return 0

        logger.info("Updating %s chunks", len(to_update))
        try:
            texts = [s["content"] for s in to_update]
            embeddings = embedding_service.embed_batch(texts)
            if len(embeddings) != len(texts):
                raise RuntimeError(f"Expected {len(texts)} embeddings, got {len(embeddings)}")

            metadatas = []
            model = getattr(embedding_service, "model", "")
            backend = getattr(embedding_service, "backend", "")
            for summary in to_update:
                metadata = summary["metadata"].copy()
                metadata["embedding_signature"] = embedding_signature
                metadata["embedding_backend"] = backend
                metadata["embedding_model"] = model
                metadatas.append(metadata)

            self.store.add_documents(
                [s["id"] for s in to_update],
                texts,
                embeddings,
                metadatas,
            )
            logger.info("Vector cache updated: %s chunks", len(to_update))
            return len(to_update)
        except Exception as exc:
            logger.error("Batch embedding failed: %s", exc)
            return self._build_cache_sequential(to_update, embedding_service, embedding_signature)

    def _build_cache_sequential(
        self,
        summaries: List[Dict[str, Any]],
        embedding_service,
        embedding_signature: str,
    ) -> int:
        updated = 0
        model = getattr(embedding_service, "model", "")
        backend = getattr(embedding_service, "backend", "")
        for summary in summaries:
            doc_id = summary["id"]
            try:
                embedding = embedding_service.embed(summary["content"])
                metadata = summary["metadata"].copy()
                metadata["embedding_signature"] = embedding_signature
                metadata["embedding_backend"] = backend
                metadata["embedding_model"] = model
                self.store.add_document(
                    doc_id=doc_id,
                    content=summary["content"],
                    embedding=embedding,
                    metadata=metadata,
                )
                updated += 1
            except Exception as exc:
                logger.warning("Embedding failed for %s: %s", doc_id, exc)
        return updated

    def get_embedding(self, sample_id: str) -> Optional[List[float]]:
        doc = self.store.get_document(sample_id)
        if doc:
            return doc[1]
        return None

    def get_all_embeddings(self) -> Dict[str, List[float]]:
        result = self.store._get_collection().get(include=["embeddings"])
        if result["ids"] and result["embeddings"]:
            return {
                doc_id: embedding
                for doc_id, embedding in zip(result["ids"], result["embeddings"])
            }
        return {}

    def get_stats(self, include_store_count: bool = True) -> Dict[str, Any]:
        if include_store_count:
            stats = self.store.get_stats()
        else:
            stats = {
                "total_documents": None,
                "persist_dir": str(self.store.persist_dir),
                "collection_name": self.store.collection_name,
                "backend": "ChromaDB",
            }
        chunks = self.get_all_summaries()
        stats["cache_exists"] = self.store.count() > 0 if include_store_count else None
        stats.update(self._last_chunk_stats)
        stats["chunk_count_current_config"] = len(chunks)
        return stats

    def close(self) -> None:
        self.store.close()


_vector_stores: Dict[str, VectorStoreAdapter] = {}


def get_vector_store(source_type: str = "journal", index_version: str | None = None) -> VectorStoreAdapter:
    version = _index_version(index_version)
    sources = get_knowledge_sources(version)
    if source_type not in sources:
        raise ValueError(f"Unknown knowledge source: {source_type}")
    source = sources[source_type]
    if version == "v2":
        batch_root = source.root_dir.parent
        try:
            from canonical_library import resolve_active_index_paths

            active_paths = resolve_active_index_paths()
            pointer_chroma = str(active_paths["vector"])
            pointer_manifest = str(active_paths["index_manifest"])
        except (ImportError, ValueError, FileNotFoundError):
            pointer_chroma = ""
            pointer_manifest = ""
        persist_dir = Path(
            os.environ.get(
                "RAG_CANONICAL_CHROMA_DB_DIR",
                pointer_chroma or batch_root / "indexes" / "chroma",
            )
        )
        manifest_path = Path(
            os.environ.get(
                "RAG_CANONICAL_INDEX_MANIFEST",
                pointer_manifest or batch_root / "indexes" / "index_manifest.json",
            )
        )
    else:
        persist_dir = CHROMA_DB_DIR
        manifest_path = RAG_V2_MANIFEST
    # Immutable runtime paths are cache identities.  A pointer switch creates
    # a new adapter while in-flight queries may finish on the previous one.
    key = (
        f"{version}:{source_type}:{source.root_dir.resolve()}:"
        f"{persist_dir.expanduser().resolve()}:{manifest_path.expanduser().resolve()}"
    )
    if key not in _vector_stores:
        _vector_stores[key] = VectorStoreAdapter(
            persist_dir=persist_dir,
            interpretations_dir=source.root_dir,
            collection_name=source.collection_name,
            source_type=source.source_type,
            source_label=source.source_label,
            knowledge_base=source.knowledge_base,
            index_version=version,
            manifest_path=manifest_path,
            read_only=version == "v2",
        )
    return _vector_stores[key]


def get_vector_cache(source_type: str = "journal", index_version: str | None = None) -> VectorStoreAdapter:
    return get_vector_store(source_type, index_version=index_version)


def get_vector_caches() -> Dict[str, VectorStoreAdapter]:
    return {
        source_type: get_vector_store(source_type)
        for source_type in get_knowledge_sources()
    }


def build_vector_cache(
    embedding_service,
    force: bool = False,
    source_type: str = "journal",
    index_version: str | None = None,
) -> int:
    return get_vector_store(source_type, index_version=index_version).build_cache(
        embedding_service,
        force_rebuild=force,
    )


if __name__ == "__main__":
    print("ChromaDB vector store")
    print("=" * 60)
    store = get_vector_store()
    store.load()
    stats = store.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    summaries = store.get_all_summaries()
    print(f"\nIndexable chunks: {len(summaries)}")
    to_update, to_delete = store.check_updates(summaries)
    print(f"Need update: {len(to_update)}")
    print(f"Need delete: {len(to_delete)}")
