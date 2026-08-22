#!/usr/bin/env python3
"""Benchmark the Chinese SSBR dual-knowledge-base retrieval pipeline."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from retrieval_benchmark import run  # noqa: E402


def _format_percent(value: float) -> str:
    return f"{value:.1%}"


def _markdown_report(report: Dict[str, Any]) -> str:
    lines = [
        "# SSBR Chinese Pipeline Benchmark",
        "",
        f"- Generated: {report['generated_at']}",
        f"- Test cases: {report['test_case_count']}",
        f"- Top-K passes: {', '.join(str(k) for k in report['top_ks'])}",
        f"- Cold start: {report.get('cold_start_ms', 0):.2f} ms",
        (
            "- Warm latency excluding first query: "
            f"avg {report['warm_latency_excluding_first']['avg_ms']:.2f} ms, "
            f"p50 {report['warm_latency_excluding_first']['p50_ms']:.2f} ms, "
            f"p95 {report['warm_latency_excluding_first']['p95_ms']:.2f} ms"
        ),
        "",
        "## Summary",
        "",
        "| Top-K | Hit | Expected Recall | Precision | MRR | MAP | nDCG | Source Coverage |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for top_k in report["top_ks"]:
        metrics = report["summary"][str(top_k)]
        lines.append(
            "| {top_k} | {hit} | {recall} | {precision} | {mrr:.3f} | {map_:.3f} | {ndcg:.3f} | {coverage} |".format(
                top_k=top_k,
                hit=_format_percent(metrics["hit_rate"]),
                recall=_format_percent(metrics["expected_sample_recall"]),
                precision=_format_percent(metrics["avg_precision"]),
                mrr=metrics["mrr"],
                map_=metrics["map"],
                ndcg=metrics["ndcg"],
                coverage=_format_percent(metrics["source_coverage"]),
            )
        )
    lines.extend(["", "## Category Breakdown", ""])
    for category, bucket in report["by_category"].items():
        lines.append(f"### {category} ({bucket['count']} cases)")
        for top_k in report["top_ks"]:
            metrics = bucket["metrics"][str(top_k)]
            lines.append(
                "- Top-{top_k}: hit={hit}, recall={recall}, precision={precision}, "
                "MRR={mrr:.3f}, MAP={map_:.3f}, nDCG={ndcg:.3f}, source_coverage={coverage}".format(
                    top_k=top_k,
                    hit=_format_percent(metrics["hit_rate"]),
                    recall=_format_percent(metrics["expected_sample_recall"]),
                    precision=_format_percent(metrics["avg_precision"]),
                    mrr=metrics["mrr"],
                    map_=metrics["map"],
                    ndcg=metrics["ndcg"],
                    coverage=_format_percent(metrics["source_coverage"]),
                )
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Benchmark the Chinese SSBR retrieval pipeline")
    parser.add_argument("--top-k", default="5,10")
    parser.add_argument("--fusion-mode", choices=["global", "source_balanced"], default=None)
    parser.add_argument("--output", default="evaluation/pipeline_benchmark.md")
    parser.add_argument("--json-output", default="")
    args = parser.parse_args()

    top_ks = [int(part.strip()) for part in args.top_k.split(",") if part.strip()]
    report = run(top_ks, fusion_mode=args.fusion_mode)
    report["generated_at"] = datetime.now().isoformat(timespec="seconds")

    output_path = PROJECT_ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_markdown_report(report), encoding="utf-8")
    if args.json_output:
        json_path = PROJECT_ROOT / args.json_output
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Benchmark report saved: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
