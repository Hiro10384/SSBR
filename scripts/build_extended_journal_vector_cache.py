"""Build or inspect the extended English journal Chroma vector cache."""

from __future__ import annotations

import argparse
import io
import os
import sys
import time
from pathlib import Path


if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

from utils.embedding import get_embedding_service
from utils.vector_store import VectorStoreAdapter


def _load_dotenv() -> None:
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else PROJECT_ROOT / path


def get_extended_journal_cache() -> VectorStoreAdapter:
    _load_dotenv()
    root = _env_path("RAG_EXTENDED_JOURNAL_ROOT", PROJECT_ROOT / "english_literature_kb_extended")
    return VectorStoreAdapter(
        persist_dir=_env_path("RAG_EXTENDED_JOURNAL_CHROMA_DB_DIR", root / "chroma_db"),
        interpretations_dir=_env_path("RAG_EXTENDED_JOURNAL_INTERPRETATIONS_DIR", root / "interpretations"),
        collection_name=os.environ.get("RAG_EXTENDED_JOURNAL_COLLECTION_NAME", "ssbr_extended_journal_summaries"),
        manifest_path=_env_path("RAG_EXTENDED_JOURNAL_MANIFEST", root / "manifest" / "extended_journal_manifest.jsonl"),
        knowledge_base="journal_extended",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the extended English journal vector cache.")
    parser.add_argument("--force", action="store_true", help="Rebuild all cached vectors.")
    parser.add_argument("--stats", action="store_true", help="Show cache statistics only.")
    args = parser.parse_args()

    print("=" * 60)
    print("SSBR Extended English Journal Vector Cache Builder")
    print("=" * 60)
    print()

    cache = get_extended_journal_cache()

    if args.stats:
        cache.load()
        stats = cache.get_stats()
        print("Cache statistics:")
        for key, value in stats.items():
            print(f"  {key}: {value}")
        return

    try:
        embedding_service = get_embedding_service()
    except Exception as exc:
        print(f"[FAIL] Embedding configuration error: {exc}")
        raise SystemExit(1) from exc

    if hasattr(embedding_service, "config_summary"):
        print("Embedding configuration:")
        for key, value in embedding_service.config_summary().items():
            if value:
                print(f"  {key}: {value}")
        print()

    if not embedding_service.is_available():
        print("[FAIL] Embedding service is unavailable. Check API key and endpoint settings.")
        raise SystemExit(1)

    print("[PASS] Embedding service is available.")
    print()

    cache.load()
    summaries = cache.get_all_summaries()
    stats_before = cache.get_stats()
    print(f"Source extended summary.md files: {stats_before.get('source_documents', 0)}")
    print(f"Indexable chunks: {len(summaries)}")
    print(f"Average chunk length: {stats_before.get('avg_chunk_length', 0)}")
    print(f"Max chunk length: {stats_before.get('max_chunk_length', 0)}")
    print(f"Min chunk length: {stats_before.get('min_chunk_length', 0)}")
    print(f"Chroma path: {stats_before.get('persist_dir')}")
    print(f"Collection: {stats_before.get('collection_name')}")

    if not summaries:
        print("\n[FAIL] No extended journal summary.md files found to index.")
        raise SystemExit(1)

    if not args.force:
        to_update, to_delete = cache.check_updates(summaries)
        print(f"Chunks needing update: {len(to_update)}")
        print(f"Stale chunks needing delete: {len(to_delete)}")

        if not to_update and not to_delete:
            print("\n[PASS] Extended journal vector cache is already up to date.")
            stats = cache.get_stats()
            print(f"       Cached vectors: {stats.get('total_documents', 0)}")
            return
    else:
        print("Force rebuild mode: all extended journal summary chunks will be embedded again.")

    print()
    print("Building extended journal cache...")
    start_time = time.time()
    updated = cache.build_cache(embedding_service, force_rebuild=args.force)
    elapsed = time.time() - start_time

    print()
    print("=" * 60)
    print("[PASS] Extended journal cache build complete.")
    print(f"Updated chunks: {updated}")
    print(f"Elapsed: {elapsed:.1f}s")
    print()

    stats = cache.get_stats()
    print("Final status:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
