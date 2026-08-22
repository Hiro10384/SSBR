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
    from canonical_library import FORMAL_LIBRARIES
    from utils.embedding import get_embedding_service
    from utils.vector_store import get_vector_cache

    query_search = "改善白炭黑分散性"
    query_answer = "如何改善白炭黑分散性？"

    print_header("SSBR Smoke Test")
    print(f"Project: {PROJECT_ROOT}")

    caches = {
        source: get_vector_cache(source)
        for source in FORMAL_LIBRARIES
    }
    for source, cache in caches.items():
        summaries = cache.get_all_summaries()
        stats = cache.get_stats()
        print(
            f"{stats.get('source_label')} 文档={stats.get('source_documents', 0)}, "
            f"chunk={stats.get('chunk_count', len(summaries))}"
        )

    try:
        embedding_service = get_embedding_service()
        vector = embedding_service.embed(query_search)
        print(f"Embedding 状态: PASS backend={embedding_service.backend}, model={embedding_service.model}, dimension={len(vector)}")
    except Exception as exc:
        print(f"Embedding 状态: FAIL {exc}")
        print("最终结论: FAIL - embedding 不可用，无法完成真实 RAG 检索")
        return 1

    for source, cache in caches.items():
        cache.load()
        vector_count = cache.store.count()
        if vector_count <= 0:
            cache.build_cache(embedding_service, force_rebuild=False)
            vector_count = cache.store.count()
        print(f"{source} 向量数量: {vector_count}")
        if vector_count <= 0:
            print(f"最终结论: FAIL - {source} Collection 为空")
            return 1

    config = QAEngineConfig(enable_rerank=True)
    engine = QAEngine(config=config)

    print_header("检索 top-k")
    try:
        start = time.time()
        results = engine.search_only(query_search, top_k=3)
        elapsed = time.time() - start
        if not results:
            print("检索 top-k: FAIL - 无结果")
            print("最终结论: FAIL - 检索未返回结果")
            return 1
        print(f"检索耗时: {elapsed:.1f}s")
        for result in results:
            print(
                f"{result.final_rank}. [{result.source_label}] {result.sample_id} "
                f"similarity={result.similarity:.3f} "
                f"rerank={result.rerank_score:.4f} "
                f"quality={result.quality_score:.2%}"
            )
        print("reranker 状态: PASS - search-only 返回了 rerank_score")
        thesis_results = engine.search_only("POSS双端基官能化SSBR合成研究", top_k=3)
        if not any(result.source_type == "thesis" for result in thesis_results):
            print("最终结论: FAIL - Thesis 未进入问答检索范围")
            return 1
        print("Thesis 联合检索: PASS")
    except Exception as exc:
        print(f"检索 top-k: FAIL {exc}")
        print("最终结论: FAIL - search-only 链路失败")
        return 1

    print_header("LLM 问答")
    llm_ok = False
    try:
        response = engine.answer(query_answer, top_k=3)
        answer_text = response.answer.answer_text.strip()
        if not answer_text:
            print("LLM 状态: FAIL - 空回答")
        else:
            llm_ok = True
            print(f"LLM 状态: PASS model={response.answer.model_used}")
            print(f"回答摘要: {answer_text[:300].replace(chr(10), ' ')}")
            print(f"来源样本: {', '.join(response.answer.source_samples)}")
            print(f"总耗时: {response.total_time_ms}ms")
    except Exception as exc:
        print(f"LLM 状态: WARN - {exc}")

    if llm_ok:
        print("最终结论: PASS - embedding、向量库、检索、reranker、LLM 问答均通过")
        return 0

    print("最终结论: WARN - 检索通过，但 LLM 问答未通过，请检查 LLM API 配置或模型权限")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
