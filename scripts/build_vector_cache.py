"""Build or inspect the journal and thesis ChromaDB collections."""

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
from utils.field_index import get_field_index
from utils.lexical_index import get_lexical_index
from utils.vector_store import get_knowledge_sources, get_vector_cache


def selected_sources(value: str, index_version: str = "v2") -> list[str]:
    if value == "all":
        return list(get_knowledge_sources(index_version))
    return [value]


def print_stats(source_type: str, index_version: str = "v1") -> None:
    cache = get_vector_cache(source_type, index_version=index_version)
    try:
        cache.load()
        stats = cache.get_stats()
        print(f"\n[{stats['source_label']}]")
        for key, value in stats.items():
            print(f"  {key}: {value}")
    finally:
        cache.close()


def main() -> int:
    source_choices = ["all", *get_knowledge_sources("v2").keys()]
    parser = argparse.ArgumentParser(description="构建 SSBR 期刊、Thesis 与扩展文献向量知识库")
    parser.add_argument(
        "--source",
        choices=source_choices,
        default="all",
        help="构建来源；默认同时构建全部知识库",
    )
    parser.add_argument("--force", action="store_true", help="强制重建选中的 Collection")
    parser.add_argument("--stats", action="store_true", help="仅显示统计信息")
    parser.add_argument(
        "--index-version",
        choices=["v2"],
        default="v2",
        help="Build the strict RAG v2 indexes used by the runtime",
    )
    args = parser.parse_args()

    sources = selected_sources(args.source, args.index_version)
    print("=" * 72)
    print("SSBR 多知识库向量索引")
    print("=" * 72)

    if args.stats:
        for source_type in sources:
            print_stats(source_type, args.index_version)
        return 0

    try:
        embedding_service = get_embedding_service()
    except Exception as exc:
        print(f"Embedding 配置错误: {exc}")
        return 1

    if hasattr(embedding_service, "config_summary"):
        print("\nEmbedding 配置:")
        for key, value in embedding_service.config_summary().items():
            if value:
                print(f"  {key}: {value}")

    if not embedding_service.is_available():
        print("Embedding 服务不可用；索引未构建。")
        return 1

    total_updated = 0
    started = time.time()
    for source_type in sources:
        cache = get_vector_cache(source_type, index_version=args.index_version)
        chunks = cache.get_all_summaries()
        stats = cache.get_stats(include_store_count=not args.force)
        print(f"\n[{stats['source_label']}] {stats['collection_name']}")
        print(f"  源文档: {stats.get('source_documents', 0)}")
        print(f"  待索引 chunk: {len(chunks)}")
        print(f"  平均 chunk 长度: {stats.get('avg_chunk_length', 0)}")
        if not args.force:
            to_update, to_delete = cache.check_updates(chunks)
            print(f"  待更新: {len(to_update)}")
            print(f"  待删除: {len(to_delete)}")
        updated = cache.build_cache(
            embedding_service,
            force_rebuild=args.force,
        )
        total_updated += updated
        final_stats = cache.get_stats()
        expected = final_stats.get("chunk_count_current_config", 0)
        actual = final_stats.get("total_documents", 0)
        print(f"  已更新: {updated}")
        print(f"  Collection 向量数: {actual}")
        if actual != expected:
            print(f"  校验失败: Collection={actual}, 当前切分={expected}")
            cache.close()
            return 2
        if args.index_version == "v2":
            lexical = get_lexical_index("v2")
            if args.force or lexical.needs_rebuild(source_type, chunks):
                lexical.rebuild_source(source_type, chunks)
            field_index = get_field_index()
            if args.force or field_index.needs_rebuild(source_type, chunks):
                field_records = field_index.rebuild_source(source_type, chunks)
            else:
                field_records = field_index.source_count(source_type)
            print(f"  v2 lexical rows: {lexical.source_count(source_type)}")
            print(f"  v2 field records: {field_records}")
        cache.close()

    print(f"\n完成：共更新 {total_updated} 个 chunk，耗时 {time.time() - started:.1f} 秒")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
