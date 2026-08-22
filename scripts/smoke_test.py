"""
Smoke test for the SSBR RAG pipeline.

Checks real dataset loading, ChromaDB vectors, search-only retrieval, reranker,
and full LLM answer generation when the configured LLM is available.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.env import load_project_env


def print_header(title: str) -> None:
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


def main() -> int:
    load_project_env(PROJECT_ROOT / ".env")

    from qa_engine import QAEngine, QAEngineConfig
    from utils.embedding import get_embedding_service
    from utils.vector_store import get_vector_cache

    query_search = "improve silica dispersion"
    query_answer = "How can silica dispersion be improved in SSBR compounds?"

    print_header("SSBR Smoke Test")
    print(f"Project: {PROJECT_ROOT}")

    cache = get_vector_cache()
    summaries = cache.get_all_summaries()
    stats = cache.get_stats()
    print(f"Document count: {stats.get('source_documents', 0)}")
    print(f"Chunk count: {stats.get('chunk_count', len(summaries))}")

    try:
        embedding_service = get_embedding_service()
        vector = embedding_service.embed(query_search)
        print(f"Embedding status: PASS backend={embedding_service.backend}, model={embedding_service.model}, dimension={len(vector)}")
    except Exception as exc:
        print(f"Embedding status: FAIL {exc}")
        print("Final result: FAIL - embedding is unavailable, so real RAG retrieval cannot run")
        return 1

    cache.load()
    vector_count = cache.store.count()
    if vector_count <= 0:
        print("Vector count is 0; building the vector index")
        cache.build_cache(embedding_service, force_rebuild=False)
        vector_count = cache.store.count()
    print(f"Vector count: {vector_count}")
    if vector_count <= 0:
        print("Final result: FAIL - ChromaDB vector count is still 0")
        return 1

    config = QAEngineConfig(enable_rerank=True)
    engine = QAEngine(config=config)

    print_header("Search Top-K")
    try:
        start = time.time()
        results = engine.search_only(query_search, top_k=3)
        elapsed = time.time() - start
        if not results:
            print("Search Top-K: FAIL - no results")
            print("Final result: FAIL - retrieval returned no results")
            return 1
        print(f"Search latency: {elapsed:.1f}s")
        for result in results:
            print(
                f"{result.final_rank}. {result.sample_id} "
                f"similarity={result.similarity:.3f} "
                f"rerank={result.rerank_score:.4f} "
                f"quality={result.quality_score:.2%}"
            )
        print("Reranker status: PASS - search-only returned rerank_score")
    except Exception as exc:
        print(f"Search Top-K: FAIL {exc}")
        print("Final result: FAIL - search-only pipeline failed")
        return 1

    print_header("LLM QA")
    llm_ok = False
    try:
        response = engine.answer(query_answer, top_k=3)
        answer_text = response.answer.answer_text.strip()
        if not answer_text:
            print("LLM status: FAIL - empty answer")
        else:
            llm_ok = True
            print(f"LLM status: PASS model={response.answer.model_used}")
            print(f"Answer preview: {answer_text[:300].replace(chr(10), ' ')}")
            print(f"Source samples: {', '.join(response.answer.source_samples)}")
            print(f"Total latency: {response.total_time_ms}ms")
    except Exception as exc:
        print(f"LLM status: WARN - {exc}")

    if llm_ok:
        print("Final result: PASS - embedding, vector index, retrieval, reranker, and LLM QA all passed")
        return 0

    print("Final result: WARN - retrieval passed, but LLM QA did not; check LLM API configuration or model permission")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
