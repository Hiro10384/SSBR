from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

from scripts.evaluation.current_dataset import DATASET_VERSION, get_current_cases
from scripts.evaluation import visualize_ragas


EXPECTED_PNGS = {
    "ragas_radar.png",
    "ragas_bar.png",
    "ragas_comparison.png",
    "ragas_response_time.png",
    "ragas_heatmap.png",
    "ragas_category_comparison.png",
    "dual_kb_performance.png",
    "ragas_dashboard.png",
    "ragas_summary_table.png",
}


def _write_csv(path: Path, language: str) -> None:
    fieldnames = [
        "case_id",
        "language",
        "dataset_version",
        "task_type",
        "question",
        "mode",
        "category",
        "difficulty",
        "sample_count",
        "response_time_ms",
        "faithfulness",
        "answer_relevancy",
        "context_precision",
        "context_recall",
        "answer_correctness",
        "citation_accuracy",
        "recommendation_completeness",
        "expected_sample_recall",
        "source_coverage",
        "retrieved_sources",
        "retrieved_samples",
        "answer_preview",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for index, case in enumerate(get_current_cases(language), start=1):
            writer.writerow(
                {
                    "case_id": case.case_id,
                    "language": language,
                    "dataset_version": DATASET_VERSION,
                    "task_type": case.task_type,
                    "question": case.question,
                    "mode": "current",
                    "category": case.category,
                    "difficulty": case.difficulty,
                    "sample_count": len(case.expected_samples),
                    "response_time_ms": 1000 + index * 100,
                    "faithfulness": 0.70 + index / 100,
                    "answer_relevancy": 0.72 + index / 100,
                    "context_precision": 0.60 + index / 100,
                    "context_recall": 0.65 + index / 100,
                    "answer_correctness": 0.58 + index / 100,
                    "citation_accuracy": 1.0,
                    "recommendation_completeness": 0.75,
                    "expected_sample_recall": 0.8,
                    "source_coverage": 1.0,
                    "retrieved_sources": "|".join(case.expected_sources),
                    "retrieved_samples": "|".join(case.expected_samples),
                    "answer_preview": "fixture",
                }
            )


def _write_performance(path: Path, language: str) -> None:
    summary = {
        "count": 3,
        "mean_ms": 1200.0,
        "median_ms": 1100.0,
        "p95_ms": 1500.0,
        "min_ms": 900.0,
        "max_ms": 1600.0,
    }
    path.write_text(
        json.dumps(
            {
                "config": {"language": language},
                "summaries": {
                    "raw_search": summary,
                    "reranked_search": summary,
                    "answer": summary,
                    "synthesis": summary,
                },
            }
        ),
        encoding="utf-8",
    )


@pytest.mark.parametrize("language", ["zh", "en"])
def test_load_csv_keeps_locale_and_current_dataset_metadata(
    tmp_path: Path, language: str
) -> None:
    csv_path = tmp_path / f"{language}.csv"
    _write_csv(csv_path, language)

    report = visualize_ragas.load_csv_report(str(csv_path))

    assert report.language == language
    assert report.dataset_version == DATASET_VERSION
    assert report.mode == "current"
    assert [result.case_id for result in report.results] == [
        case.case_id for case in get_current_cases(language)
    ]


def test_chinese_and_english_generate_the_same_complete_figure_set(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    generated_sets: list[set[str]] = []
    for language in ("zh", "en"):
        csv_path = tmp_path / f"{language}.csv"
        performance_path = tmp_path / f"{language}_performance.json"
        output_dir = tmp_path / language
        _write_csv(csv_path, language)
        _write_performance(performance_path, language)
        monkeypatch.setattr(
            sys,
            "argv",
            [
                "visualize_ragas.py",
                "--input",
                str(csv_path),
                "--output-dir",
                str(output_dir),
                "--performance-json",
                str(performance_path),
                "--format",
                "png",
                "--dpi",
                "72",
                "--language",
                language,
            ],
        )
        visualize_ragas.main()
        generated = {item.name for item in output_dir.glob("*.png")}
        generated_sets.append(generated)
        assert generated == EXPECTED_PNGS
        assert all((output_dir / name).stat().st_size > 0 for name in generated)

    assert generated_sets[0] == generated_sets[1]


def test_dashboard_copy_is_fully_localized_for_english() -> None:
    report = visualize_ragas.EvaluationReport(
        results=[],
        timestamp="2026-08-20T00:00:00",
        mode="current",
        language="en",
    )

    copy = visualize_ragas._dashboard_copy(
        report,
        n_queries=10,
        avg_time=17.9,
        metric_mean=0.95,
        correctness_text="0.85",
        sla_seconds=30.0,
    )

    assert copy["title"] == "RAGAS Evaluation Dashboard"
    assert copy["radar_title"] == "(a) Performance Radar"
    assert copy["latency_average"] == "Average: 17.9s"
    assert copy["latency_target"] == "SLA: 30s"
    assert "Evaluation mode: CURRENT" in copy["summary"]
    assert all(
        not any("\u4e00" <= char <= "\u9fff" for char in value)
        for value in copy.values()
    )
