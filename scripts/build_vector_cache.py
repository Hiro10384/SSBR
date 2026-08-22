"""Build or inspect the English SSBR Chroma vector cache."""

from __future__ import annotations

import argparse
import io
import sys
import time
from pathlib import Path


if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))

from utils.embedding import get_embedding_service
from utils.vector_store import get_vector_cache


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the English SSBR vector cache.")
    parser.add_argument("--force", action="store_true", help="Rebuild all cached vectors.")
    parser.add_argument("--stats", action="store_true", help="Show cache statistics only.")
    args = parser.parse_args()

    print("=" * 60)
    print("SSBR English Vector Cache Builder")
    print("=" * 60)
    print()

    cache = get_vector_cache()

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
        print("       Required settings include EMBEDDING_BACKEND, EMBEDDING_MODEL, EMBEDDING_API_KEY, and EMBEDDING_BASE_URL.")
        raise SystemExit(1)

    print("[PASS] Embedding service is available.")
    print()

    cache.load()
    summaries = cache.get_all_summaries()
    stats_before = cache.get_stats()
    print(f"Source English summary.md files: {stats_before.get('source_documents', 0)}")
    print(f"Indexable chunks: {len(summaries)}")
    print(f"Average chunk length: {stats_before.get('avg_chunk_length', 0)}")
    print(f"Max chunk length: {stats_before.get('max_chunk_length', 0)}")
    print(f"Min chunk length: {stats_before.get('min_chunk_length', 0)}")
    print(f"Chroma path: {stats_before.get('persist_dir')}")
    print(f"Collection: {stats_before.get('collection_name')}")

    if not args.force:
        to_update, to_delete = cache.check_updates(summaries)
        print(f"Chunks needing update: {len(to_update)}")
        print(f"Stale chunks needing delete: {len(to_delete)}")

        if not to_update and not to_delete:
            print("\n[PASS] Vector cache is already up to date.")
            stats = cache.get_stats()
            print(f"       Cached vectors: {stats.get('total_documents', 0)}")
            return
    else:
        print("Force rebuild mode: all English summary chunks will be embedded again.")

    print()
    print("Building cache...")
    start_time = time.time()
    updated = cache.build_cache(embedding_service, force_rebuild=args.force)
    elapsed = time.time() - start_time

    print()
    print("=" * 60)
    print("[PASS] Cache build complete.")
    print(f"Updated chunks: {updated}")
    print(f"Elapsed: {elapsed:.1f}s")
    print()

    stats = cache.get_stats()
    print("Final status:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
