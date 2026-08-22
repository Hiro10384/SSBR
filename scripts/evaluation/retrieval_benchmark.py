"""Search-only benchmark for the dual knowledge-base golden set."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
import math
import statistics
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from dual_kb_dataset import DUAL_KB_TEST_SAMPLES
from rag_search import RAGSearchEngine
from utils.env import load_project_env


def source_coverage(actual_sources: set[str], expected_sources: set[str]) -> float:
    return len(actual_sources & expected_sources) / len(expected_sources) if expected_sources else 1.0


def sample_recall(actual_ids: set[str], expected_ids: set[str]) -> float:
    return len(actual_ids & expected_ids) / len(expected_ids) if expected_ids else 1.0


def precision_at(results: List[str], expected_ids: set[str], k: int) -> float:
    if k < 1:
        return 0.0
    return sum(1 for item in results[:k] if item in expected_ids) / k


def reciprocal_rank(results: List[str], expected_ids: set[str], k: int) -> float:
    for index, item in enumerate(results[:k], 1):
        if item in expected_ids:
            return 1.0 / index
    return 0.0


def average_precision(results: List[str], expected_ids: set[str], k: int) -> float:
    if not expected_ids:
        return 1.0
    hits = 0
    total = 0.0
    for index, item in enumerate(results[:k], 1):
        if item in expected_ids:
            hits += 1
            total += hits / index
    return total / min(len(expected_ids), k)


def ndcg_at(results: List[str], expected_ids: set[str], k: int) -> float:
    def gain(rank: int) -> float:
        return 1.0 / math.log2(rank + 1)

    dcg = sum(gain(index) for index, item in enumerate(results[:k], 1) if item in expected_ids)
    ideal_hits = min(len(expected_ids), k)
    if ideal_hits == 0:
        return 1.0
    idcg = sum(gain(index) for index in range(1, ideal_hits + 1))
    return dcg / idcg if idcg else 0.0


def latency_summary(values: List[float]) -> Dict[str, float]:
    if not values:
        return {"avg_ms": 0.0, "p50_ms": 0.0, "p95_ms": 0.0}
    ordered = sorted(values)
    p95_index = min(len(ordered) - 1, math.ceil(0.95 * len(ordered)) - 1)
    return {
        "avg_ms": round(statistics.fmean(values), 2),
        "p50_ms": round(statistics.median(values), 2),
        "p95_ms": round(ordered[p95_index], 2),
    }


def run(top_ks: List[int], fusion_mode: str | None = None) -> Dict[str, Any]:
    load_project_env(PROJECT_ROOT / ".env")
    engine = RAGSearchEngine(use_cache=True, fusion_mode=fusion_mode)
    rows = []
    for sample in DUAL_KB_TEST_SAMPLES:
        max_k = max(top_ks)
        started = time.perf_counter()
        results = engine.search(sample.question, k=max_k)
        elapsed_ms = (time.perf_counter() - started) * 1000
        ids_by_k = {
            top_k: {result.qualified_id for result in results[:top_k]}
            for top_k in top_ks
        }
        sources_by_k = {
            top_k: {result.source_type for result in results[:top_k]}
            for top_k in top_ks
        }
        expected_ids = set(sample.expected_samples)
        expected_sources = set(sample.expected_sources)
        top_result_ids = [result.qualified_id for result in results[:max_k]]
        target_ranks = {}
        for expected in expected_ids:
            target_ranks[expected] = next(
                (index for index, result in enumerate(results, 1) if result.qualified_id == expected),
                None,
            )
        rows.append({
            "category": sample.category,
            "difficulty": sample.difficulty,
            "question": sample.question,
            "elapsed_ms": round(elapsed_ms, 2),
            "top_results": top_result_ids,
            "target_ranks": target_ranks,
            "trace": engine.last_trace,
            "metrics": {
                str(top_k): {
                    "hit_rate": 1.0 if ids_by_k[top_k] & expected_ids else 0.0,
                    "precision": precision_at(top_result_ids, expected_ids, top_k),
                    "mrr": reciprocal_rank(top_result_ids, expected_ids, top_k),
                    "expected_sample_recall": sample_recall(ids_by_k[top_k], expected_ids),
                    "map": average_precision(top_result_ids, expected_ids, top_k),
                    "ndcg": ndcg_at(top_result_ids, expected_ids, top_k),
                    "source_coverage": source_coverage(sources_by_k[top_k], expected_sources),
                }
                for top_k in top_ks
            },
        })
    summary = {}
    for top_k in top_ks:
        metrics = [row["metrics"][str(top_k)] for row in rows]
        summary[str(top_k)] = {
            "hit_rate": sum(m["hit_rate"] for m in metrics) / len(metrics),
            "avg_precision": sum(m["precision"] for m in metrics) / len(metrics),
            "mrr": sum(m["mrr"] for m in metrics) / len(metrics),
            "expected_sample_recall": sum(m["expected_sample_recall"] for m in metrics) / len(metrics),
            "map": sum(m["map"] for m in metrics) / len(metrics),
            "ndcg": sum(m["ndcg"] for m in metrics) / len(metrics),
            "source_coverage": sum(m["source_coverage"] for m in metrics) / len(metrics),
        }
    by_category: Dict[str, Dict[str, Any]] = {}
    for top_k in top_ks:
        key = str(top_k)
        for row in rows:
            bucket = by_category.setdefault(
                row["category"],
                {"count": 0, "metrics": {str(k): [] for k in top_ks}},
            )
            if key == str(top_ks[0]):
                bucket["count"] += 1
            bucket["metrics"][key].append(row["metrics"][key])
    for bucket in by_category.values():
        for key, metric_rows in list(bucket["metrics"].items()):
            bucket["metrics"][key] = {
                "hit_rate": sum(m["hit_rate"] for m in metric_rows) / len(metric_rows),
                "avg_precision": sum(m["precision"] for m in metric_rows) / len(metric_rows),
                "mrr": sum(m["mrr"] for m in metric_rows) / len(metric_rows),
                "expected_sample_recall": sum(m["expected_sample_recall"] for m in metric_rows) / len(metric_rows),
                "map": sum(m["map"] for m in metric_rows) / len(metric_rows),
                "ndcg": sum(m["ndcg"] for m in metric_rows) / len(metric_rows),
                "source_coverage": sum(m["source_coverage"] for m in metric_rows) / len(metric_rows),
            }
    latencies = [row["elapsed_ms"] for row in rows]
    return {
        "top_ks": top_ks,
        "test_case_count": len(rows),
        "summary": summary,
        "latency": latency_summary(latencies),
        "cold_start_ms": round(latencies[0], 2) if latencies else 0.0,
        "warm_latency_excluding_first": latency_summary(latencies[1:]),
        "by_category": by_category,
        "rows": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--top-k", default="5,10")
    parser.add_argument("--fusion-mode", choices=["global", "source_balanced"], default=None)
    parser.add_argument("--output", default="")
    args = parser.parse_args()
    top_ks = [int(part.strip()) for part in args.top_k.split(",") if part.strip()]
    report = run(top_ks, fusion_mode=args.fusion_mode)
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
