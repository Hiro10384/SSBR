"""System benchmark for the current journal + thesis + patent SSBR RAG system.

The historical filename is retained so existing commands continue to work.
New runs use the current bilingual three-library evaluation contract.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import statistics
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(SCRIPTS_DIR))

from utils.env import load_project_env

try:
    from .current_dataset import (
        DATASET_VERSION,
        CurrentEvaluationCase,
        get_system_cases,
        normalize_language,
        validate_current_corpus,
    )
except ImportError:
    from current_dataset import (  # type: ignore
        DATASET_VERSION,
        CurrentEvaluationCase,
        get_system_cases,
        normalize_language,
        validate_current_corpus,
    )


# Compatibility exports for code that imported the previous module constants.
SEARCH_CASES = get_system_cases("zh").search
ANSWER_CASES = get_system_cases("zh").answer
SYNTHESIS_CASES = get_system_cases("zh").synthesis


def working_set_mb() -> float:
    """Return this process's working set without adding a psutil dependency."""
    if os.name == "nt":
        try:
            output = subprocess.check_output(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    f"(Get-Process -Id {os.getpid()}).WorkingSet64",
                ],
                text=True,
                timeout=10,
            )
            return int(output.strip()) / (1024 * 1024)
        except Exception:
            return 0.0
    try:
        import resource

        value = float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        return value / (1024 if sys.platform != "darwin" else 1024 * 1024)
    except Exception:
        return 0.0


def percentile(values: list[float], percent: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = (len(ordered) - 1) * percent
    lower = math.floor(index)
    upper = math.ceil(index)
    if lower == upper:
        return ordered[lower]
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (index - lower)


def summarize(values: list[float]) -> dict[str, float | int]:
    return {
        "count": len(values),
        "mean_ms": statistics.fmean(values) if values else 0.0,
        "median_ms": statistics.median(values) if values else 0.0,
        "p95_ms": percentile(values, 0.95),
        "min_ms": min(values) if values else 0.0,
        "max_ms": max(values) if values else 0.0,
    }


def _qualified_ids(results: Iterable[Any]) -> set[str]:
    return {
        str(getattr(item, "qualified_id", "")).strip()
        for item in results
        if str(getattr(item, "qualified_id", "")).strip()
    }


def source_coverage(results: Iterable[Any], expected: Iterable[str]) -> float:
    expected_set = set(expected)
    if not expected_set:
        return 1.0
    actual = {
        str(getattr(item, "source_type", "")).strip()
        for item in results
        if str(getattr(item, "source_type", "")).strip()
    }
    return len(actual & expected_set) / len(expected_set)


def expected_sample_recall(results: Iterable[Any], expected: Iterable[str]) -> float:
    expected_set = set(expected)
    if not expected_set:
        return 1.0
    actual = _qualified_ids(results)
    return len(actual & expected_set) / len(expected_set)


def load_env() -> None:
    load_project_env(PROJECT_ROOT / ".env")


def _empty_summaries() -> dict[str, dict[str, float | int]]:
    return {
        stage: summarize([])
        for stage in ("raw_search", "reranked_search", "answer", "synthesis")
    }


def build_empty_report(
    *,
    language: str,
    search_runs: int,
    answer_runs: int,
    synthesis_runs: int,
) -> dict[str, Any]:
    """Build the full report schema before live calls for testability and safety."""
    locale = normalize_language(language)
    snapshot = validate_current_corpus()
    return {
        "timestamp": datetime.now().isoformat(),
        "dataset": {
            "version": DATASET_VERSION,
            "case_count": len(get_system_cases(locale).search),
        },
        "corpus": snapshot.to_dict(),
        "config": {
            "language": locale,
            "llm_model": os.environ.get("OPENAI_MODEL", ""),
            "embedding_model": os.environ.get("EMBEDDING_MODEL", ""),
            "reranker": "",
            "search_runs": search_runs,
            "answer_runs": answer_runs,
            "synthesis_runs": synthesis_runs,
        },
        "vectors": dict(snapshot.chunk_counts),
        "startup": {
            "engine_init_ms": 0.0,
            "warmup_ms": 0.0,
            "warmup_detail": {},
        },
        "memory": {"before_mb": 0.0, "peak_mb": 0.0, "after_mb": 0.0},
        "summaries": _empty_summaries(),
        "coverage": {
            "source": {"search": 0.0, "answer": 0.0, "synthesis": 0.0},
            "expected_sample_recall": {
                "search": 0.0,
                "answer": 0.0,
                "synthesis": 0.0,
            },
        },
        "records": [],
    }


def _metric_row(name: str, data: dict[str, Any]) -> str:
    return (
        f"| {name} | {data['count']} | {data['mean_ms']:.0f} | "
        f"{data['median_ms']:.0f} | {data['p95_ms']:.0f} | "
        f"{data['min_ms']:.0f} | {data['max_ms']:.0f} |"
    )


def _corpus_count_text(report: dict[str, Any]) -> str:
    counts = report["corpus"]["document_counts"]
    return ", ".join(f"{key}={counts.get(key, 0)}" for key in ("journal", "thesis", "patent"))


def markdown_report(report: dict[str, Any]) -> str:
    language = report["config"]["language"]
    return _markdown_report_en(report) if language == "en" else _markdown_report_zh(report)


def _markdown_report_zh(report: dict[str, Any]) -> str:
    summaries = report["summaries"]
    coverage = report["coverage"]
    lines = [
        "# SSBR 当前三知识库系统性能报告",
        "",
        f"**生成时间**: {report['timestamp']}",
        f"**测评集版本**: {report['dataset']['version']}",
        f"**活动批次**: {report['corpus']['batch_id']}",
        f"**文档规模**: {_corpus_count_text(report)}",
        f"**索引块数**: {report['corpus']['chunk_count']}",
        f"**LLM**: {report['config']['llm_model']}",
        f"**Embedding**: {report['config']['embedding_model']}",
        f"**Reranker**: {report['config']['reranker']}",
        "",
        "## 汇总",
        "",
        "| 阶段 | 次数 | 平均 ms | P50 ms | P95 ms | 最小 ms | 最大 ms |",
        "|---|---:|---:|---:|---:|---:|---:|",
        _metric_row("原始三库检索", summaries["raw_search"]),
        _metric_row("检索 + rerank", summaries["reranked_search"]),
        _metric_row("普通问答", summaries["answer"]),
        _metric_row("综合分析", summaries["synthesis"]),
        "",
        f"- 初始化耗时：{report['startup']['engine_init_ms']:.0f} ms",
        f"- 预热耗时：{report['startup']['warmup_ms']:.0f} ms",
        f"- 工作集内存：启动前 {report['memory']['before_mb']:.1f} MB，峰值 {report['memory']['peak_mb']:.1f} MB，结束时 {report['memory']['after_mb']:.1f} MB",
        f"- 检索期望来源覆盖率：{coverage['source']['search']:.1%}",
        f"- 普通问答期望来源覆盖率：{coverage['source']['answer']:.1%}",
        f"- 综合分析期望来源覆盖率：{coverage['source']['synthesis']:.1%}",
        f"- 检索期望文献召回率：{coverage['expected_sample_recall']['search']:.1%}",
        f"- 普通问答期望文献召回率：{coverage['expected_sample_recall']['answer']:.1%}",
        f"- 综合分析期望文献召回率：{coverage['expected_sample_recall']['synthesis']:.1%}",
        "",
        "## 详细记录",
        "",
        "| 阶段 | 题目 ID | 类别 | 查询 | 耗时 ms | 来源覆盖 | 文献召回 | 返回来源 | 状态 |",
        "|---|---|---|---|---:|---:|---:|---|---|",
    ]
    for row in report["records"]:
        lines.append(
            f"| {row['stage']} | {row['case_id']} | {row['category']} | "
            f"{row['query']} | {row['elapsed_ms']:.0f} | "
            f"{row['source_coverage']:.1%} | {row['expected_sample_recall']:.1%} | "
            f"{', '.join(row['sources']) or '无'} | {row['status']} |"
        )
    lines.extend(
        [
            "",
            "## 说明",
            "",
            "- 所有正式测试均调用当前活动三库索引、真实 reranker 和真实 LLM。",
            "- 来源覆盖与期望文献召回是不同指标：前者检查库类型，后者检查人工标注的当前可见 ID。",
            "- 延迟包含本地模型和外部 API 时间，不隐藏超时或失败。",
            "",
        ]
    )
    return "\n".join(lines)


def _markdown_report_en(report: dict[str, Any]) -> str:
    summaries = report["summaries"]
    coverage = report["coverage"]
    lines = [
        "# SSBR Current Three-Library System Performance Report",
        "",
        f"**Generated at**: {report['timestamp']}",
        f"**Dataset version**: {report['dataset']['version']}",
        f"**Active batch**: {report['corpus']['batch_id']}",
        f"**Documents**: {_corpus_count_text(report)}",
        f"**Indexed chunks**: {report['corpus']['chunk_count']}",
        f"**LLM**: {report['config']['llm_model']}",
        f"**Embedding**: {report['config']['embedding_model']}",
        f"**Reranker**: {report['config']['reranker']}",
        "",
        "## Summary",
        "",
        "| Stage | Runs | Mean ms | P50 ms | P95 ms | Min ms | Max ms |",
        "|---|---:|---:|---:|---:|---:|---:|",
        _metric_row("Raw three-library retrieval", summaries["raw_search"]),
        _metric_row("Retrieval + rerank", summaries["reranked_search"]),
        _metric_row("Ordinary QA", summaries["answer"]),
        _metric_row("Synthesis", summaries["synthesis"]),
        "",
        f"- Engine initialization: {report['startup']['engine_init_ms']:.0f} ms",
        f"- Warm-up: {report['startup']['warmup_ms']:.0f} ms",
        f"- Working set: {report['memory']['before_mb']:.1f} MB before, {report['memory']['peak_mb']:.1f} MB peak, {report['memory']['after_mb']:.1f} MB after",
        f"- Retrieval source coverage: {coverage['source']['search']:.1%}",
        f"- Ordinary-QA source coverage: {coverage['source']['answer']:.1%}",
        f"- Synthesis source coverage: {coverage['source']['synthesis']:.1%}",
        f"- Retrieval expected-record recall: {coverage['expected_sample_recall']['search']:.1%}",
        f"- Ordinary-QA expected-record recall: {coverage['expected_sample_recall']['answer']:.1%}",
        f"- Synthesis expected-record recall: {coverage['expected_sample_recall']['synthesis']:.1%}",
        "",
        "## Detailed records",
        "",
        "| Stage | Case ID | Category | Query | Time ms | Source coverage | Record recall | Sources | Status |",
        "|---|---|---|---|---:|---:|---:|---|---|",
    ]
    for row in report["records"]:
        lines.append(
            f"| {row['stage']} | {row['case_id']} | {row['category']} | "
            f"{row['query']} | {row['elapsed_ms']:.0f} | "
            f"{row['source_coverage']:.1%} | {row['expected_sample_recall']:.1%} | "
            f"{', '.join(row['sources']) or 'None'} | {row['status']} |"
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Formal runs use the active three-library index, the real reranker, and the real LLM.",
            "- Source coverage checks library types; expected-record recall checks curated current visible IDs.",
            "- Latency includes local-model and external-API time. Timeouts and failures are not hidden.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Benchmark the current three-library SSBR RAG system"
    )
    parser.add_argument("--language", choices=["zh", "en"], default="zh")
    parser.add_argument("--search-runs", type=int, default=3)
    parser.add_argument("--answer-runs", type=int, default=1)
    parser.add_argument("--synthesis-runs", type=int, default=1)
    parser.add_argument(
        "--output-dir",
        default="evaluation/current_three_library",
    )
    args = parser.parse_args()
    if min(args.search_runs, args.answer_runs, args.synthesis_runs) < 0:
        parser.error("run counts must be non-negative")

    load_env()
    locale = normalize_language(args.language)
    cases = get_system_cases(locale)
    from qa_engine import QAEngine, QAEngineConfig
    from rag_search import RAGSearchEngine
    from utils.vector_store import get_vector_cache

    output_dir = PROJECT_ROOT / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    report = build_empty_report(
        language=locale,
        search_runs=args.search_runs,
        answer_runs=args.answer_runs,
        synthesis_runs=args.synthesis_runs,
    )
    memory_before = working_set_mb()
    peak_memory = memory_before

    init_start = time.perf_counter()
    raw_engine = RAGSearchEngine()
    qa_engine = QAEngine(QAEngineConfig(enable_rerank=True, locale=locale))
    engine_init_ms = (time.perf_counter() - init_start) * 1000

    warmup_start = time.perf_counter()
    warmup_detail = qa_engine.warmup()
    warmup_ms = (time.perf_counter() - warmup_start) * 1000
    peak_memory = max(peak_memory, working_set_mb())

    records: list[dict[str, Any]] = []
    stage_times: dict[str, list[float]] = {
        "raw_search": [],
        "reranked_search": [],
        "answer": [],
        "synthesis": [],
    }
    source_coverage_values: dict[str, list[float]] = {
        "search": [],
        "answer": [],
        "synthesis": [],
    }
    sample_recall_values: dict[str, list[float]] = {
        "search": [],
        "answer": [],
        "synthesis": [],
    }

    def record(
        stage: str,
        case: CurrentEvaluationCase,
        elapsed_ms: float,
        results: list[Any],
    ) -> None:
        nonlocal peak_memory
        coverage = source_coverage(results, case.expected_sources)
        recall = expected_sample_recall(results, case.expected_samples)
        sources = sorted(
            {
                str(getattr(item, "source_type", ""))
                for item in results
                if getattr(item, "source_type", "")
            }
        )
        if coverage < 1.0:
            status = "SOURCE_MISS"
        elif recall < 1.0:
            status = "DOCUMENT_MISS"
        else:
            status = "PASS"
        records.append(
            {
                "stage": stage,
                "case_id": case.case_id,
                "category": case.category,
                "query": case.question,
                "elapsed_ms": elapsed_ms,
                "source_coverage": coverage,
                "expected_sample_recall": recall,
                "sources": sources,
                "samples": sorted(_qualified_ids(results)),
                "status": status,
            }
        )
        peak_memory = max(peak_memory, working_set_mb())

    for _ in range(args.search_runs):
        for case in cases.search:
            start = time.perf_counter()
            raw_results = raw_engine.search(case.question, k=8)
            elapsed = (time.perf_counter() - start) * 1000
            stage_times["raw_search"].append(elapsed)
            source_coverage_values["search"].append(
                source_coverage(raw_results, case.expected_sources)
            )
            sample_recall_values["search"].append(
                expected_sample_recall(raw_results, case.expected_samples)
            )
            record("raw_search", case, elapsed, raw_results)

            start = time.perf_counter()
            reranked_results = qa_engine.search_only(case.question, top_k=8)
            elapsed = (time.perf_counter() - start) * 1000
            stage_times["reranked_search"].append(elapsed)
            source_coverage_values["search"].append(
                source_coverage(reranked_results, case.expected_sources)
            )
            sample_recall_values["search"].append(
                expected_sample_recall(reranked_results, case.expected_samples)
            )
            record("reranked_search", case, elapsed, reranked_results)

    for _ in range(args.answer_runs):
        for case in cases.answer:
            start = time.perf_counter()
            response = qa_engine.answer(case.question, top_k=5)
            elapsed = (time.perf_counter() - start) * 1000
            results = list(response.samples)
            stage_times["answer"].append(elapsed)
            source_coverage_values["answer"].append(
                source_coverage(results, case.expected_sources)
            )
            sample_recall_values["answer"].append(
                expected_sample_recall(results, case.expected_samples)
            )
            record("answer", case, elapsed, results)

    for _ in range(args.synthesis_runs):
        for case in cases.synthesis:
            start = time.perf_counter()
            response = qa_engine.synthesize(
                case.question,
                top_k=8,
                min_samples=3,
                enable_extrapolation=False,
            )
            elapsed = (time.perf_counter() - start) * 1000
            results = list(response.answer.source_samples)
            stage_times["synthesis"].append(elapsed)
            source_coverage_values["synthesis"].append(
                source_coverage(results, case.expected_sources)
            )
            sample_recall_values["synthesis"].append(
                expected_sample_recall(results, case.expected_samples)
            )
            record("synthesis", case, elapsed, results)

    vectors: dict[str, int] = {}
    for source in ("journal", "thesis", "patent"):
        cache = get_vector_cache(source, index_version="v2")
        cache.load()
        vectors[source] = cache.store.count()

    report["config"].update(
        {
            "llm_model": os.environ.get("OPENAI_MODEL", ""),
            "embedding_model": os.environ.get("EMBEDDING_MODEL", ""),
            "reranker": qa_engine.reranker.model_name,
        }
    )
    report["vectors"] = vectors
    report["startup"] = {
        "engine_init_ms": engine_init_ms,
        "warmup_ms": warmup_ms,
        "warmup_detail": warmup_detail,
    }
    report["memory"] = {
        "before_mb": memory_before,
        "peak_mb": peak_memory,
        "after_mb": working_set_mb(),
    }
    report["summaries"] = {
        stage: summarize(values) for stage, values in stage_times.items()
    }
    report["coverage"] = {
        "source": {
            stage: statistics.fmean(values) if values else 0.0
            for stage, values in source_coverage_values.items()
        },
        "expected_sample_recall": {
            stage: statistics.fmean(values) if values else 0.0
            for stage, values in sample_recall_values.items()
        },
    }
    report["records"] = records

    (output_dir / "performance.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (output_dir / "performance.md").write_text(
        markdown_report(report),
        encoding="utf-8",
    )
    print(json.dumps(report["summaries"], ensure_ascii=False, indent=2))
    print(json.dumps(report["coverage"], ensure_ascii=False, indent=2))
    print(f"Reports: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
