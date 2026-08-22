"""Create a compact metric table and before/after chart for two RAGAS CSV runs."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


METRICS = (
    ("faithfulness", "Faithfulness"),
    ("answer_relevancy", "Answer Relevancy"),
    ("context_precision", "Context Precision"),
    ("context_recall", "Context Recall"),
    ("answer_correctness", "Answer Correctness"),
)


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def _averages(rows: list[dict[str, str]]) -> dict[str, float]:
    return {
        key: sum(float(row[key]) for row in rows) / len(rows)
        for key, _label in METRICS
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", type=Path, required=True)
    parser.add_argument("--after", type=Path, required=True)
    parser.add_argument("--before-label", default="Before")
    parser.add_argument("--after-label", default="After")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    before = _averages(_rows(args.before))
    after = _averages(_rows(args.after))
    args.output_dir.mkdir(parents=True, exist_ok=True)

    csv_path = args.output_dir / "ragas_before_after_metrics.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("metric", args.before_label, args.after_label, "delta"))
        for key, label in METRICS:
            writer.writerow((label, f"{before[key]:.3f}", f"{after[key]:.3f}", f"{after[key] - before[key]:+.3f}"))

    labels = [label for _key, label in METRICS]
    x = np.arange(len(labels))
    width = 0.36
    fig, ax = plt.subplots(figsize=(11, 6.5))
    before_bars = ax.bar(x - width / 2, [before[key] for key, _ in METRICS], width, label=args.before_label, color="#93A4B8")
    after_bars = ax.bar(x + width / 2, [after[key] for key, _ in METRICS], width, label=args.after_label, color="#2F7ED8")
    for bars in (before_bars, after_bars):
        ax.bar_label(bars, fmt="%.3f", padding=3, fontsize=9)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Score")
    ax.set_title("Strict RAGAS Before/After Comparison")
    ax.set_xticks(x, labels, rotation=16, ha="right")
    ax.grid(axis="y", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.output_dir / "ragas_before_after.png", dpi=300)
    fig.savefig(args.output_dir / "ragas_before_after.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
