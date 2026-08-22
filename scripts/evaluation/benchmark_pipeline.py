#!/usr/bin/env python
"""Benchmark SSBR English retrieval pipeline with stage diagnostics."""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from evaluate_rag import calculate_metrics, evaluate_single_query, load_test_cases  # noqa: E402
from rag_search import RAGSearchEngine  # noqa: E402


def _percentile(values: List[int], percentile: float) -> int:
    if not values:
        return 0
    if len(values) == 1:
        return values[0]
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, round((percentile / 100.0) * (len(ordered) - 1))))
    return ordered[index]


def _run_pass(test_cases: List[dict], top_k: int, label: str) -> Dict[str, Any]:
    engine = RAGSearchEngine()
    started = time.time()
    results = []
    for case in test_cases:
        results.append(evaluate_single_query(engine, case, top_k))
    elapsed_ms = int((time.time() - started) * 1000)
    totals = [result.stage_timings_ms.get("search_total", 0) for result in results]
    cache_hits = sum(1 for result in results if result.retrieval_diagnostics.get("embedding_cache_hit"))
    metrics = calculate_metrics(results)
    return {
        "label": label,
        "top_k": top_k,
        "metrics": metrics,
        "elapsed_ms": elapsed_ms,
        "latency": {
            "avg_ms": round(statistics.mean(totals), 1) if totals else 0,
            "p50_ms": _percentile(totals, 50),
            "p95_ms": _percentile(totals, 95),
        },
        "embedding_cache_hits": cache_hits,
        "embedding_cache_misses": len(results) - cache_hits,
        "queries": [
            {
                "id": result.query_id,
                "hit": result.hit,
                "expected_sample_recall": result.expected_sample_recall,
                "source_coverage": result.source_coverage,
                "stage_timings_ms": result.stage_timings_ms,
                "retrieval_diagnostics": result.retrieval_diagnostics,
            }
            for result in results
        ],
    }


def _markdown_report(report: Dict[str, Any]) -> str:
    lines = [
        "# SSBR English Pipeline Benchmark",
        "",
        f"- Generated: {report['generated_at']}",
        f"- Test cases: {report['test_case_count']}",
        "",
        "## Summary",
        "",
        "| Pass | Top-K | Hit | Expected Recall | Precision | MRR | Source Coverage | Avg ms | P50 ms | P95 ms | Embedding Cache |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for item in report["passes"]:
        metrics = item["metrics"]
        latency = item["latency"]
        lines.append(
            "| {label} | {top_k} | {hit:.1%} | {recall:.1%} | {precision:.1%} | {mrr:.3f} | "
            "{coverage:.1%} | {avg} | {p50} | {p95} | {hits}/{total} hits |".format(
                label=item["label"],
                top_k=item["top_k"],
                hit=metrics["hit_rate"],
                recall=metrics["expected_sample_recall"],
                precision=metrics["avg_precision"],
                mrr=metrics["mrr"],
                coverage=metrics["source_coverage"],
                avg=latency["avg_ms"],
                p50=latency["p50_ms"],
                p95=latency["p95_ms"],
                hits=item["embedding_cache_hits"],
                total=item["embedding_cache_hits"] + item["embedding_cache_misses"],
            )
        )
    lines.extend(["", "## Per-Query Diagnostics", ""])
    for item in report["passes"]:
        lines.append(f"### {item['label']} Top-{item['top_k']}")
        for query in item["queries"]:
            diagnostics = query["retrieval_diagnostics"]
            lines.append(
                "- {id}: hit={hit}, recall={recall:.1%}, source_coverage={coverage:.1%}, "
                "intent={intent}, dense={dense}, lexical={lexical}, fused={fused}, timings={timings}".format(
                    id=query["id"],
                    hit=query["hit"],
                    recall=query["expected_sample_recall"],
                    coverage=query["source_coverage"],
                    intent=diagnostics.get("intent"),
                    dense=diagnostics.get("dense_result_count"),
                    lexical=diagnostics.get("lexical_result_count"),
                    fused=diagnostics.get("fused_result_count"),
                    timings=query["stage_timings_ms"],
                )
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark the English SSBR retrieval pipeline")
    parser.add_argument("--test-file", default="evaluation/test_queries.yaml")
    parser.add_argument("--output", default="evaluation/pipeline_benchmark.md")
    parser.add_argument("--json-output", default="")
    args = parser.parse_args()

    test_file = PROJECT_ROOT / args.test_file
    test_cases = load_test_cases(test_file)
    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "test_case_count": len(test_cases),
        "passes": [
            _run_pass(test_cases, 5, "cold"),
            _run_pass(test_cases, 5, "warm"),
            _run_pass(test_cases, 10, "warm"),
        ],
    }
    output_path = PROJECT_ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_markdown_report(report), encoding="utf-8")
    if args.json_output:
        json_path = PROJECT_ROOT / args.json_output
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Benchmark report saved: {output_path}")


if __name__ == "__main__":
    main()
