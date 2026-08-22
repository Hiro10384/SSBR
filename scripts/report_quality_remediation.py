#!/usr/bin/env python3
"""
Generate a remediation report from the SSBR English quality cache.

The report is intentionally conservative: it does not rewrite corpus content,
but converts quality-score evidence into an ordered action list that can be
reviewed before any literature-level edits are made.
"""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load_dotenv() -> None:
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else PROJECT_ROOT / path


def configured_manifest_path() -> Path:
    interpretations_dir = env_path(
        "RAG_INTERPRETATIONS_DIR",
        PROJECT_ROOT / "english_literature_kb" / "interpretations",
    )
    return env_path(
        "RAG_KB_MANIFEST",
        interpretations_dir.parent / "manifest" / "english_literature_manifest.jsonl",
    )


def configured_cache_path() -> Path:
    return env_path(
        "RAG_QUALITY_CACHE",
        PROJECT_ROOT / ".cache" / "quality_scores_direct_english.json",
    )


def load_manifest(path: Path) -> Dict[str, Dict[str, Any]]:
    records: Dict[str, Dict[str, Any]] = {}
    if not path.exists():
        return records
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        sample_id = str(record.get("sample_id") or "").strip()
        if sample_id:
            records[sample_id] = record
    return records


def load_quality_cache(path: Path) -> Dict[str, Dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"Quality cache not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    scores = data.get("scores", {})
    if not isinstance(scores, dict):
        raise ValueError(f"Quality cache has no scores object: {path}")
    return {str(sample_id): dict(score) for sample_id, score in scores.items()}


def choose_action(score: Dict[str, Any], manifest: Dict[str, Any]) -> str:
    missing = [str(item) for item in score.get("missing_fields", [])]
    status = str(manifest.get("status") or "").strip().lower()
    overall = float(score.get("overall_score") or 0.0)

    if status == "rejected" or any(item.startswith("kb_status: rejected") for item in missing):
        return "keep rejected; exclude by default; only surface for explicit validity queries"

    metadata_fields = {"doi", "paper_title", "source_type=english_literature_pdf", "manifest_record"}
    functionalization_missing = any(item.startswith("functionalization.") for item in missing)
    source_missing = any(item in metadata_fields for item in missing)
    evidence_missing = any(item.startswith("data_completeness.") for item in missing)

    actions: List[str] = []
    if source_missing:
        actions.append("fix source metadata")
    if functionalization_missing:
        actions.append("normalize functionalization fields")
    if evidence_missing:
        actions.append("add or verify evidence flags")
    if status == "partial":
        actions.append("review partial manifest status")
    if overall < 0.50 and not actions:
        actions.append("manual evidence review")
    if not actions:
        actions.append("monitor only")
    return "; ".join(actions)


def short_missing(missing_fields: Iterable[Any], max_items: int = 4) -> str:
    items = [str(item) for item in missing_fields]
    if len(items) <= max_items:
        return ", ".join(items)
    return ", ".join(items[:max_items]) + f", +{len(items) - max_items} more"


def build_report(scores: Dict[str, Dict[str, Any]], manifest: Dict[str, Dict[str, Any]], top_n: int) -> str:
    rows = []
    for sample_id, score in scores.items():
        record = manifest.get(sample_id, {})
        rows.append(
            {
                "sample_id": sample_id,
                "overall": float(score.get("overall_score") or 0.0),
                "status": str(record.get("status") or "unknown"),
                "action": choose_action(score, record),
                "missing": short_missing(score.get("missing_fields", [])),
            }
        )
    rows.sort(key=lambda row: (row["overall"], row["sample_id"]))

    total = len(rows)
    avg_score = sum(row["overall"] for row in rows) / total if total else 0.0
    low_quality = sum(1 for row in rows if row["overall"] < 0.50)
    medium_quality = sum(1 for row in rows if 0.50 <= row["overall"] < 0.75)
    high_quality = sum(1 for row in rows if row["overall"] >= 0.75)
    statuses = Counter(row["status"] for row in rows)
    actions = Counter(row["action"] for row in rows)

    lines = [
        "# SSBR English Quality Remediation Report",
        "",
        f"- Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"- Total scored samples: {total}",
        f"- Average score: {avg_score:.1%}",
        f"- High / medium / low quality: {high_quality} / {medium_quality} / {low_quality}",
        f"- Manifest statuses: {', '.join(f'{key}={value}' for key, value in sorted(statuses.items())) or 'n/a'}",
        "",
        "## Action Summary",
        "",
        "| Action | Count |",
        "| --- | ---: |",
    ]
    for action, count in actions.most_common():
        lines.append(f"| {action} | {count} |")

    lines.extend(
        [
            "",
            f"## Lowest {min(top_n, total)} Samples",
            "",
            "| Rank | Sample | Score | Status | Recommended action | Missing / flags |",
            "| ---: | --- | ---: | --- | --- | --- |",
        ]
    )
    for index, row in enumerate(rows[:top_n], start=1):
        missing = row["missing"].replace("|", "\\|")
        action = row["action"].replace("|", "\\|")
        lines.append(
            f"| {index} | {row['sample_id']} | {row['overall']:.1%} | {row['status']} | {action} | {missing} |"
        )

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Rejected records are intentionally retained for provenance but should not influence default recommendations.",
            "- Low-score records should be repaired only against the source PDF or manifest, not by inventing missing measurements.",
            "- Re-run `scripts/build_quality_cache.py --force` before regenerating this report after corpus edits.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate SSBR English quality remediation report")
    parser.add_argument(
        "--cache",
        type=Path,
        default=None,
        help="Quality cache path. Defaults to RAG_QUALITY_CACHE.",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=None,
        help="Manifest JSONL path. Defaults to RAG_KB_MANIFEST.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=PROJECT_ROOT / "evaluation" / "quality_remediation_report.md",
        help="Markdown report path.",
    )
    parser.add_argument("--top-n", type=int, default=15, help="Number of lowest-scoring samples to list")
    args = parser.parse_args()

    load_dotenv()
    cache_path = args.cache or configured_cache_path()
    manifest_path = args.manifest or configured_manifest_path()
    output_path = args.output
    if not output_path.is_absolute():
        output_path = PROJECT_ROOT / output_path

    scores = load_quality_cache(cache_path)
    manifest = load_manifest(manifest_path)
    report = build_report(scores, manifest, max(1, args.top_n))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    print(f"[PASS] Report written to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
