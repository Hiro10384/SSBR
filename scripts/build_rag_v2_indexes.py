"""Build all strict RAG v2 indexes for the English SSBR project."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from chromadb.api.client import SharedSystemClient

sys.path.insert(0, str(Path(__file__).parent))

from rag_search import _env_path, _thesis_manifest_path  # noqa: E402
from rag_v2.field_index import DEFAULT_FIELD_INDEX_PATH, SSBRFieldIndex  # noqa: E402
from rag_v2.ingestion import DEFAULT_MANIFEST_PATH, build_ingestion_manifest, load_prepared_chunks  # noqa: E402
from utils.embedding import get_embedding_service  # noqa: E402
from utils.env import PROJECT_ROOT, load_project_env  # noqa: E402
from utils.lexical_index import LexicalIndex  # noqa: E402
from utils.vector_store import VectorStoreAdapter, _chroma_metadata_value  # noqa: E402


def _lexical_summaries(chunks):
    summaries = []
    for chunk in chunks:
        metadata = dict(chunk.metadata)
        metadata.setdefault("sample_id", chunk.qualified_id)
        metadata.setdefault("chunk_id", chunk.chunk_id)
        metadata.setdefault("source_type", chunk.source_type)
        summaries.append(
            {
                "sample_id": chunk.qualified_id,
                "id": chunk.chunk_id,
                "content": chunk.content,
                "path": chunk.source_file,
                "hash": chunk.content_hash,
                "metadata": metadata,
            }
        )
    return summaries


def _v2_collection_metadata() -> dict[str, int | str]:
    metadata: dict[str, int | str] = {"hnsw:space": "cosine"}
    sync_threshold = int(os.environ.get("RAG_V2_HNSW_SYNC_THRESHOLD", "256"))
    if sync_threshold > 2:
        metadata["hnsw:sync_threshold"] = sync_threshold
    batch_size = int(os.environ.get("RAG_V2_HNSW_BATCH_SIZE", "100"))
    if batch_size > 2:
        metadata["hnsw:batch_size"] = batch_size
    return metadata


def _v2_vector_caches() -> list[VectorStoreAdapter]:
    collection_metadata = _v2_collection_metadata()
    journal_manifest = _env_path(
        "RAG_V2_JOURNAL_MANIFEST",
        PROJECT_ROOT / "english_literature_kb" / "manifest" / "english_literature_manifest.jsonl",
    )
    caches = [
        VectorStoreAdapter(
            persist_dir=_env_path("RAG_V2_JOURNAL_CHROMA_DB_DIR", PROJECT_ROOT / "english_literature_kb" / "chroma_db_en_v2"),
            interpretations_dir=_env_path(
                "RAG_V2_JOURNAL_INTERPRETATIONS_DIR",
                PROJECT_ROOT / "english_literature_kb" / "interpretations",
            ),
            collection_name=os.environ.get("RAG_V2_JOURNAL_COLLECTION_NAME", "ssbr_direct_english_summaries_v2"),
            manifest_path=journal_manifest,
            knowledge_base="journal",
            collection_metadata=collection_metadata,
        )
    ]
    thesis_root = _env_path("RAG_V2_THESIS_DIR", PROJECT_ROOT / "Thesis")
    if thesis_root.exists():
        caches.append(
            VectorStoreAdapter(
                persist_dir=_env_path("RAG_V2_THESIS_CHROMA_DB_DIR", thesis_root / "chroma_db_v2"),
                interpretations_dir=thesis_root,
                collection_name=os.environ.get("RAG_V2_THESIS_COLLECTION_NAME", "ssbr_theses_v2"),
                manifest_path=_env_path("RAG_V2_THESIS_MANIFEST", _thesis_manifest_path(thesis_root)),
                knowledge_base="thesis",
                collection_metadata=collection_metadata,
            )
        )
    extended_root = _env_path("RAG_V2_EXTENDED_JOURNAL_INTERPRETATIONS_DIR", PROJECT_ROOT / "english_literature_kb_extended" / "interpretations")
    if extended_root.exists():
        caches.append(
            VectorStoreAdapter(
                persist_dir=_env_path("RAG_V2_EXTENDED_JOURNAL_CHROMA_DB_DIR", PROJECT_ROOT / "english_literature_kb_extended" / "chroma_db_v2"),
                interpretations_dir=extended_root,
                collection_name=os.environ.get("RAG_V2_EXTENDED_JOURNAL_COLLECTION_NAME", "ssbr_extended_journal_summaries_v2"),
                manifest_path=_env_path(
                    "RAG_V2_EXTENDED_JOURNAL_MANIFEST",
                    PROJECT_ROOT / "english_literature_kb_extended" / "manifest" / "extended_journal_manifest.jsonl",
                ),
                knowledge_base="journal_extended",
                collection_metadata=collection_metadata,
            )
        )
    return caches


def _cache_source(cache: VectorStoreAdapter) -> str:
    if cache.knowledge_base == "thesis":
        return "thesis"
    if cache.knowledge_base == "journal_extended":
        return "extended_journal"
    return "journal"


def _source_chunks_for_cache(cache: VectorStoreAdapter, chunks):
    source = _cache_source(cache)
    return [chunk for chunk in chunks if chunk.source_type == source]


def _is_v2_target(cache: VectorStoreAdapter) -> bool:
    persist_dir = cache.store.persist_dir.resolve()
    return cache.store.collection_name.endswith("_v2") or persist_dir.name.endswith("_v2")


def _project_relative_path(path: Path) -> str:
    resolved = Path(path).resolve()
    try:
        relative = resolved.relative_to(PROJECT_ROOT.resolve())
    except ValueError:
        return str(resolved)
    value = str(relative)
    return value if value else "."


def _remove_dir_within(path: Path, allowed_parent: Path | None = None) -> None:
    resolved = path.resolve()
    if allowed_parent is not None:
        allowed = allowed_parent.resolve()
        try:
            resolved.relative_to(allowed)
        except ValueError as exc:
            raise RuntimeError(f"Refusing to remove directory outside {allowed}: {resolved}") from exc
    if resolved.exists():
        shutil.rmtree(resolved)


def _clear_v2_vector_store(cache: VectorStoreAdapter) -> None:
    persist_dir = cache.store.persist_dir.resolve()
    if not _is_v2_target(cache):
        raise RuntimeError(f"Refusing to force-clear non-v2 vector store: {persist_dir}")
    cache.store.close()
    _remove_dir_within(persist_dir)
    cache.store._client = None
    cache.store._collection = None


def _staging_cache_for(cache: VectorStoreAdapter) -> VectorStoreAdapter:
    staging_root = _env_path("RAG_V2_VECTOR_STAGING_DIR", PROJECT_ROOT / ".cache" / "rv2")
    staging_root.mkdir(parents=True, exist_ok=True)
    prefix = "t" if cache.knowledge_base == "thesis" else "j"
    staging_dir = staging_root / f"{prefix}_{os.getpid()}"
    _remove_dir_within(staging_dir, staging_root)
    return VectorStoreAdapter(
        persist_dir=staging_dir,
        interpretations_dir=cache.interpretations_dir,
        collection_name=cache.store.collection_name,
        manifest_path=cache.manifest_path,
        knowledge_base=cache.knowledge_base,
        collection_metadata=cache.store.collection_metadata,
    )


def _cache_for_source_at(source: str, persist_dir: Path) -> VectorStoreAdapter:
    for template in _v2_vector_caches():
        if _cache_source(template) == source:
            return VectorStoreAdapter(
                persist_dir=persist_dir,
                interpretations_dir=template.interpretations_dir,
                collection_name=template.store.collection_name,
                manifest_path=template.manifest_path,
                knowledge_base=template.knowledge_base,
                collection_metadata=template.store.collection_metadata,
            )
    raise RuntimeError(f"Unknown RAG v2 vector source: {source}")


def _replace_v2_vector_store(target: VectorStoreAdapter, staging: VectorStoreAdapter) -> None:
    if not _is_v2_target(target):
        raise RuntimeError(f"Refusing to replace non-v2 vector store: {target.store.persist_dir.resolve()}")
    target.store.close()
    staging.store.close()
    target_dir = target.store.persist_dir.resolve()
    staging_dir = staging.store.persist_dir.resolve()
    backup_dir = target_dir.with_name(target_dir.name + ".backup")
    if backup_dir.exists():
        _remove_dir_within(backup_dir)
    if target_dir.exists():
        shutil.move(str(target_dir), str(backup_dir))
    target_dir.parent.mkdir(parents=True, exist_ok=True)
    try:
        shutil.move(str(staging_dir), str(target_dir))
    except Exception:
        if backup_dir.exists() and not target_dir.exists():
            shutil.move(str(backup_dir), str(target_dir))
        raise
    target.store._client = None
    target.store._collection = None


def _verify_v2_vector_store(cache: VectorStoreAdapter, expected_count: int) -> int:
    timeout_seconds = max(1, int(os.environ.get("RAG_V2_VECTOR_VERIFY_TIMEOUT_SECONDS", "60")))
    deadline = time.time() + timeout_seconds
    last_error: Exception | None = None
    verify_code = (
        "import chromadb, sys\n"
        "client = chromadb.PersistentClient(path=sys.argv[1])\n"
        "collection = client.get_collection(sys.argv[2])\n"
        "print(collection.count())\n"
        "client.close()\n"
    )
    while True:
        cache.store.close()
        SharedSystemClient.clear_system_cache()
        try:
            completed = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    verify_code,
                    _project_relative_path(cache.store.persist_dir),
                    cache.store.collection_name,
                ],
                check=True,
                capture_output=True,
                text=True,
                cwd=str(PROJECT_ROOT),
            )
            count = int(completed.stdout.strip().splitlines()[-1])
            if count != expected_count:
                raise RuntimeError(
                    f"Expected {expected_count} vectors in {cache.store.collection_name}, found {count}"
                )
            return count
        except subprocess.CalledProcessError as exc:
            last_error = RuntimeError((exc.stderr or exc.stdout or str(exc)).strip())
        except Exception as exc:
            last_error = exc
        if time.time() >= deadline:
            raise RuntimeError(
                f"RAG v2 vector store did not reopen cleanly within {timeout_seconds}s: "
                f"{cache.store.collection_name}"
            ) from last_error
        time.sleep(2)


def _run_vector_only_build(source: str, persist_dir: Path) -> None:
    subprocess.run(
        [
            sys.executable,
            str(Path(__file__).resolve()),
            "--vector-only-source",
            source,
            "--vector-only-persist-dir",
            _project_relative_path(persist_dir),
        ],
        check=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )


def _rebuild_v2_vector_cache_with_staging(cache: VectorStoreAdapter, chunks) -> int:
    staging = _staging_cache_for(cache)
    expected_count = len(_source_chunks_for_cache(cache, chunks))
    completed = False
    try:
        _run_vector_only_build(_cache_source(cache), staging.store.persist_dir)
        _verify_v2_vector_store(staging, expected_count)
        _replace_v2_vector_store(cache, staging)
        _verify_v2_vector_store(cache, expected_count)
        completed = True
        return expected_count
    finally:
        staging.store.close()
        staging_root = _env_path("RAG_V2_VECTOR_STAGING_DIR", PROJECT_ROOT / ".cache" / "rv2")
        if staging.store.persist_dir.exists():
            keep_failed = os.environ.get("RAG_V2_KEEP_FAILED_STAGING", "").lower() in {"1", "true", "yes", "on"}
            if completed or not keep_failed:
                _remove_dir_within(staging.store.persist_dir, staging_root)
            else:
                print(f"[WARN] Preserving failed staging vector store: {staging.store.persist_dir}")


def _build_v2_vector_cache(cache: VectorStoreAdapter, chunks, embedding_service, *, force: bool) -> int:
    source = _cache_source(cache)
    source_chunks = _source_chunks_for_cache(cache, chunks)
    if force:
        _clear_v2_vector_store(cache)
    if not source_chunks:
        return 0
    embedding_signature = (
        embedding_service.embedding_signature()
        if hasattr(embedding_service, "embedding_signature")
        else "unknown"
    )
    existing = {} if force else cache.store.get_all_metadatas()
    source_ids = {chunk.chunk_id for chunk in source_chunks}
    stale_ids = [
        doc_id
        for doc_id, metadata in existing.items()
        if metadata.get("ingestion_schema_version") == "ssbr-rag-v2"
        and metadata.get("source_type") == source
        and doc_id not in source_ids
    ]
    if stale_ids:
        cache.store.delete_documents(stale_ids)
    if force:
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
    if not to_update:
        return 0
    model = getattr(embedding_service, "model", "")
    backend = getattr(embedding_service, "backend", "")
    batch_size = max(1, int(os.environ.get("RAG_V2_VECTOR_UPSERT_BATCH_SIZE", "256")))
    updated = 0
    for start in range(0, len(to_update), batch_size):
        end = start + batch_size
        batch_chunks = to_update[start:end]
        texts = [chunk.content for chunk in batch_chunks]
        try:
            embeddings = embedding_service.embed_batch(texts)
        except AttributeError:
            embeddings = [embedding_service.embed(text) for text in texts]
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


def _main_vector_only(args: argparse.Namespace) -> int:
    manifest_path = _env_path("RAG_V2_INGESTION_MANIFEST_PATH", DEFAULT_MANIFEST_PATH)
    chunks = load_prepared_chunks(manifest_path)
    cache = _cache_for_source_at(args.vector_only_source, Path(args.vector_only_persist_dir))
    updated = _build_v2_vector_cache(cache, chunks, get_embedding_service(), force=True)
    expected_count = len(_source_chunks_for_cache(cache, chunks))
    cache.store.close()
    SharedSystemClient.clear_system_cache()
    print(
        f"[PASS] vector-only {args.vector_only_source}: "
        f"updated chunks={updated}; expected={expected_count}; persist_dir={cache.store.persist_dir}"
    )
    return 0


def main() -> int:
    load_project_env()
    parser = argparse.ArgumentParser(description="Build strict RAG v2 indexes.")
    parser.add_argument("--force", action="store_true", help="Rebuild v2 vector caches and structured indexes.")
    parser.add_argument(
        "--skip-vector",
        action="store_true",
        help="Build manifest, field, and lexical indexes only; useful for offline unit verification.",
    )
    parser.add_argument("--vector-only-source", choices=["journal", "thesis", "extended_journal"], help=argparse.SUPPRESS)
    parser.add_argument("--vector-only-persist-dir", help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.vector_only_source or args.vector_only_persist_dir:
        if not args.vector_only_source or not args.vector_only_persist_dir:
            parser.error("--vector-only-source and --vector-only-persist-dir must be provided together")
        return _main_vector_only(args)

    manifest_path = _env_path("RAG_V2_INGESTION_MANIFEST_PATH", DEFAULT_MANIFEST_PATH)
    print(f"Building RAG v2 ingestion manifest: {manifest_path}")
    ingestion = build_ingestion_manifest(manifest_path)
    signature = str((ingestion.manifest.get("source_signature") or {}).get("hash") or "")
    print(f"Prepared chunks: {len(ingestion.chunks)}; skipped: {len(ingestion.skipped)}; signature: {signature}")

    field_path = _env_path("RAG_STRICT_FIELD_INDEX_PATH", DEFAULT_FIELD_INDEX_PATH)
    field_index = SSBRFieldIndex(field_path)
    field_count = field_index.build(ingestion.chunks, manifest_signature=signature, force=True)
    print(f"Field index: {field_path} ({field_count} records)")

    lexical_path = _env_path("RAG_V2_LEXICAL_INDEX_PATH", PROJECT_ROOT / ".cache" / "lexical_index_v2.sqlite")
    lexical = LexicalIndex(lexical_path)
    lexical.build_or_update(_lexical_summaries(ingestion.chunks))
    print(f"Lexical index: {lexical_path} (ready={lexical.has_index()})")

    if not args.skip_vector:
        embedding_service = get_embedding_service()
        for cache in _v2_vector_caches():
            force_this_cache = args.force
            if args.force:
                before = {
                    "collection_name": cache.store.collection_name,
                    "persist_dir": str(cache.store.persist_dir),
                    "total_documents": "force-rebuild",
                }
            else:
                try:
                    before = cache.get_stats()
                except Exception as exc:
                    force_this_cache = True
                    before = {
                        "collection_name": cache.store.collection_name,
                        "persist_dir": str(cache.store.persist_dir),
                        "total_documents": f"unreadable before rebuild: {exc}",
                    }
            print(f"Vector collection: {before.get('collection_name')} at {before.get('persist_dir')}")
            expected_count = len(_source_chunks_for_cache(cache, ingestion.chunks))
            if force_this_cache:
                updated = _rebuild_v2_vector_cache_with_staging(cache, ingestion.chunks)
            else:
                updated = _build_v2_vector_cache(cache, ingestion.chunks, embedding_service, force=False)
            total = _verify_v2_vector_store(cache, expected_count)
            print(f"  updated chunks={updated}; total={total}; reopened=ok")

    print("[PASS] RAG v2 index build complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
