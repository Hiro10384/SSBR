#!/usr/bin/env python3
"""
Build quality scores for the configured SSBR RAG knowledge base.

By default this project now scores the direct-English literature KB configured
through RAG_INTERPRETATIONS_DIR and writes RAG_QUALITY_CACHE.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from quality_scorer import QualityScorer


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


def configured_interpretations_dir() -> Path:
    return env_path(
        "RAG_INTERPRETATIONS_DIR",
        PROJECT_ROOT / "english_literature_kb" / "interpretations",
    )


def configured_cache_path() -> Path:
    return env_path(
        "RAG_QUALITY_CACHE",
        PROJECT_ROOT / ".cache" / "quality_scores_direct_english.json",
    )


def find_all_summaries(interpretations_dir: Path) -> list[tuple[str, Path]]:
    summaries: list[tuple[str, Path]] = []
    if not interpretations_dir.exists():
        print(f"[FAIL] Directory not found: {interpretations_dir}")
        return summaries

    for sample_dir in interpretations_dir.iterdir():
        if sample_dir.is_dir() and sample_dir.name.startswith("SSBR-"):
            summary_path = sample_dir / "summary.md"
            if summary_path.exists():
                summaries.append((sample_dir.name, summary_path))
    summaries.sort(key=lambda item: item[0])
    return summaries


def build_cache(force: bool = False, verbose: bool = True) -> dict:
    load_dotenv()
    interpretations_dir = configured_interpretations_dir()
    cache_path = configured_cache_path()
    scorer = QualityScorer(cache_path=cache_path)

    if force:
        scorer._cache = {}
        if verbose:
            print("Force rebuild mode - clearing existing quality cache")

    summaries = find_all_summaries(interpretations_dir)
    if not summaries:
        print("[FAIL] No summary.md files found")
        return {
            "total": 0,
            "updated": 0,
            "cached": 0,
            "cache_path": str(cache_path),
            "interpretations_dir": str(interpretations_dir),
        }

    if verbose:
        print(f"Interpretations directory: {interpretations_dir}")
        print(f"Quality cache: {cache_path}")
        print(f"Found {len(summaries)} summary.md files")

    updated = 0
    cached = 0
    rejected = 0
    low_quality = 0

    for sample_id, summary_path in summaries:
        content = summary_path.read_text(encoding="utf-8-sig")
        existing = scorer.get_cached_score(sample_id)
        content_hash = scorer.compute_sample_hash(sample_id, content)

        if existing and existing.content_hash == content_hash and not force:
            score = existing
            cached += 1
            action = "cached"
        else:
            score = scorer.score(sample_id, content)
            updated += 1
            action = "scored"

        is_rejected = any(field.startswith("kb_status: rejected") for field in score.missing_fields)
        if is_rejected:
            rejected += 1
        if score.overall_score < 0.5:
            low_quality += 1

        if verbose:
            status = " rejected" if is_rejected else ""
            print(f"  {sample_id}: {action} score={score.overall_score:.0%}{status}")

    scorer.save_scores()
    stats = scorer.get_stats()
    stats.update(
        {
            "total": len(summaries),
            "updated": updated,
            "cached": cached,
            "rejected": rejected,
            "low_quality": low_quality,
            "cache_path": str(cache_path),
            "interpretations_dir": str(interpretations_dir),
            "timestamp": datetime.now().isoformat(),
        }
    )

    if verbose:
        print()
        print("Summary:")
        print(f"  Total samples: {stats['total']}")
        print(f"  Updated: {stats['updated']}")
        print(f"  Cached: {stats['cached']}")
        print(f"  Average score: {stats.get('avg_score', 0):.1%}")
        print(f"  Score range: {stats.get('min_score', 0):.1%} - {stats.get('max_score', 0):.1%}")
        print(f"  Rejected samples: {stats['rejected']}")
        print(f"  Low quality samples: {stats['low_quality']}")
        print(f"  Cache saved to: {stats['cache_path']}")
    return stats


def show_stats() -> None:
    load_dotenv()
    cache_path = configured_cache_path()
    if not cache_path.exists():
        print(f"[FAIL] Cache file not found: {cache_path}")
        return
    scorer = QualityScorer(cache_path=cache_path)
    stats = scorer.get_stats()

    print("Quality Scores Cache Statistics")
    print("=" * 40)
    print(f"  Total samples: {stats.get('total', 0)}")
    if stats.get("total", 0) > 0:
        print(f"  Average score: {stats.get('avg_score', 0):.1%}")
        print(f"  Score range: {stats.get('min_score', 0):.1%} - {stats.get('max_score', 0):.1%}")
        print(f"  High quality: {stats.get('high_quality_count', 0)}")
        print(f"  Medium quality: {stats.get('medium_quality_count', 0)}")
        print(f"  Low quality: {stats.get('low_quality_count', 0)}")
        print(f"  Rejected: {stats.get('rejected_count', 0)}")
    print(f"  Cache file: {cache_path}")
    print(f"  File size: {cache_path.stat().st_size / 1024:.1f} KB")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build SSBR quality scores cache")
    parser.add_argument("--force", "-f", action="store_true", help="Force rebuild all scores")
    parser.add_argument("--stats", "-s", action="store_true", help="Show cache statistics only")
    parser.add_argument("--quiet", "-q", action="store_true", help="Quiet mode")
    args = parser.parse_args()

    if args.stats:
        show_stats()
        return 0

    print("Building Quality Scores Cache")
    print("-" * 40)
    stats = build_cache(force=args.force, verbose=not args.quiet)
    print("-" * 40)
    if stats.get("total") == 0:
        return 1
    print("[PASS] Done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
