"""Benchmark runner for the strict SSBR RAG v2 golden query set."""

from __future__ import annotations

import argparse
import io
import json
import os
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Dict, Iterable, List

if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from rag_search import RAGSearchEngine
from utils.env import load_project_env
from utils.query_planner import SSBRQueryPlanner
from utils.question_rewriter import QuestionRewriter


DATASET_PATH = PROJECT_ROOT / "evaluation" / "rag_v2_golden_queries.jsonl"


def load_dataset(path: Path = DATASET_PATH) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        item = json.loads(line)
        required = {"id", "question", "task_type", "question_type", "expected_sources", "expected_samples", "expected_fields"}
        missing = sorted(required - set(item))
        if missing:
            raise ValueError(f"{path}:{line_number} missing required keys: {missing}")
        rows.append(item)
    return rows


def _recall(actual: Iterable[str], expected: Iterable[str]) -> float:
    expected_set = set(expected)
    if not expected_set:
        return 1.0
    return len(set(actual) & expected_set) / len(expected_set)


def _source_coverage(actual: Iterable[str], expected: Iterable[str]) -> float:
    expected_set = set(expected)
    if not expected_set:
        return 1.0
    return len(set(actual) & expected_set) / len(expected_set)


def _latency(values: List[float]) -> Dict[str, float]:
    if not values:
        return {"avg_ms": 0.0, "p50_ms": 0.0, "p95_ms": 0.0}
    ordered = sorted(values)
    p95_index = min(len(ordered) - 1, int(round((len(ordered) - 1) * 0.95)))
    return {
        "avg_ms": round(statistics.fmean(values), 2),
        "p50_ms": round(statistics.median(values), 2),
        "p95_ms": round(ordered[p95_index], 2),
    }


def validate_dataset(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    ids = [item["id"] for item in rows]
    duplicate_ids = sorted({item for item in ids if ids.count(item) > 1})
    by_type: Dict[str, int] = {}
    by_task: Dict[str, int] = {}
    for item in rows:
        by_type[item["question_type"]] = by_type.get(item["question_type"], 0) + 1
        by_task[item["task_type"]] = by_task.get(item["task_type"], 0) + 1
    if duplicate_ids:
        raise ValueError(f"duplicate golden ids: {duplicate_ids}")
    if len(rows) < 60:
        raise ValueError(f"strict RAG v2 golden set requires at least 60 cases, got {len(rows)}")
    return {"case_count": len(rows), "by_question_type": by_type, "by_task_type": by_task}


def run_benchmark(
    *,
    workflow_version: str,
    top_k: int,
    ablation: str,
    dataset_path: Path = DATASET_PATH,
    use_query_rewrite: bool = False,
    limit: int = 0,
) -> Dict[str, Any]:
    load_project_env(PROJECT_ROOT / ".env")
    workflow_version = "v2"
    os.environ["RAG_WORKFLOW_VERSION"] = "v2"
    os.environ["RAG_VECTOR_INDEX_VERSION"] = "v2"
    if ablation == "no_hybrid":
        os.environ["RAG_ENABLE_HYBRID"] = "false"
    if ablation == "global_fusion":
        os.environ["RAG_FUSION_MODE"] = "global"

    rows = load_dataset(dataset_path)
    validation = validate_dataset(rows)
    if limit < 0:
        raise ValueError("limit must be >= 0")
    rows_to_run = rows[:limit] if limit > 0 else rows
    planner = SSBRQueryPlanner()
    engine = RAGSearchEngine(use_cache=True, workflow_version=workflow_version)
    rewriter = QuestionRewriter() if use_query_rewrite else None
    results_payload: List[Dict[str, Any]] = []
    latencies: List[float] = []

    for item in rows_to_run:
        started = time.perf_counter()
        question = item["question"]
        query_rewrite: Dict[str, Any] = {}
        if rewriter is not None:
            rewrite_result = rewriter.rewrite(question)
            question = rewrite_result.retrieval_query
            query_rewrite = rewrite_result.to_dict()
        plan = planner.plan(question, task_type=item["task_type"])
        plan.original_query = item["question"]
        results = engine.search_with_plan(plan, k=top_k)
        elapsed_ms = (time.perf_counter() - started) * 1000
        latencies.append(elapsed_ms)
        actual_ids = [result.qualified_id for result in results]
        actual_sources = [result.source_type for result in results]
        results_payload.append(
            {
                "id": item["id"],
                "question_type": item["question_type"],
                "task_type": item["task_type"],
                "elapsed_ms": round(elapsed_ms, 2),
                "top_results": actual_ids,
                "source_coverage": _source_coverage(actual_sources, item["expected_sources"]),
                "expected_sample_recall": _recall(actual_ids, item["expected_samples"]),
                "query_rewrite": query_rewrite,
                "trace": engine.last_trace,
            }
        )

    return {
        "workflow_version": workflow_version,
        "ablation": ablation,
        "top_k": top_k,
        "use_query_rewrite": use_query_rewrite,
        "dataset": validation,
        "evaluated_case_count": len(rows_to_run),
        "summary": {
            "expected_sample_recall": statistics.fmean(row["expected_sample_recall"] for row in results_payload),
            "source_coverage": statistics.fmean(row["source_coverage"] for row in results_payload),
            "latency": _latency(latencies),
        },
        "rows": results_payload,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run or validate the strict SSBR RAG v2 golden benchmark.")
    parser.add_argument("--dataset", default=str(DATASET_PATH))
    parser.add_argument("--workflow-version", choices=["v2"], default="v2")
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--ablation", choices=["full", "no_hybrid", "global_fusion"], default="full")
    parser.add_argument("--output", default="")
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Evaluate only the first N rows after validating the full dataset; 0 means all rows.",
    )
    parser.add_argument(
        "--use-query-rewrite",
        action="store_true",
        help="Run each benchmark question through the same constrained query rewriter used by QAEngine.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validate dataset schema without retrieval.")
    args = parser.parse_args()

    dataset_path = Path(args.dataset)
    rows = load_dataset(dataset_path)
    if args.dry_run:
        report = validate_dataset(rows)
    else:
        report = run_benchmark(
            workflow_version=args.workflow_version,
            top_k=args.top_k,
            ablation=args.ablation,
            dataset_path=dataset_path,
            use_query_rewrite=args.use_query_rewrite,
            limit=args.limit,
        )
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
