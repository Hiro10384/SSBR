"""Summarize created/updated dates and metadata shapes in the English KB."""

from __future__ import annotations

import os
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict

import yaml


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


def configured_interpretations_dir() -> Path:
    configured = os.environ.get("RAG_INTERPRETATIONS_DIR")
    path = Path(configured) if configured else Path("english_literature_kb/interpretations")
    return path if path.is_absolute() else PROJECT_ROOT / path


def parse_frontmatter(content: str) -> Dict[str, Any]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
    if not match:
        return {}
    data = yaml.safe_load(match.group(1)) or {}
    return data if isinstance(data, dict) else {}


def metadata_shape(data: Dict[str, Any]) -> str:
    if data.get("source_type") == "english_literature_pdf" and isinstance(data.get("functionalization"), dict):
        return "direct_english_v3"
    if data.get("source_type") == "english_literature_pdf":
        return "direct_english_legacy"
    if data.get("source_type"):
        return f"other_source:{data.get('source_type')}"
    return "missing_source_type"


def main() -> int:
    load_dotenv()
    base_dir = configured_interpretations_dir()
    if not base_dir.exists():
        print(f"[FAIL] RAG interpretations directory not found: {base_dir}")
        return 1

    shape_counts: Counter[str] = Counter()
    created_counts: Counter[str] = Counter()
    updated_counts: Counter[str] = Counter()
    missing_frontmatter = []

    for summary_path in sorted(base_dir.glob("SSBR-*/summary.md")):
        content = summary_path.read_text(encoding="utf-8-sig")
        data = parse_frontmatter(content)
        if not data:
            missing_frontmatter.append(summary_path.parent.name)
            continue
        shape_counts[metadata_shape(data)] += 1
        created_counts[str(data.get("created_at", "missing"))] += 1
        updated_counts[str(data.get("updated_at", "missing"))] += 1

    print("=" * 60)
    print("English KB summary metadata distribution")
    print("=" * 60)
    print(f"Directory: {base_dir}")
    print()
    print("Metadata shapes:")
    for name, count in shape_counts.most_common():
        print(f"  {name:28s} {count:3d}")

    print()
    print("Created dates:")
    for name, count in created_counts.most_common():
        print(f"  {name:28s} {count:3d}")

    print()
    print("Updated dates:")
    for name, count in updated_counts.most_common():
        print(f"  {name:28s} {count:3d}")

    if missing_frontmatter:
        print()
        print("Missing frontmatter:")
        for sample_id in missing_frontmatter:
            print(f"  {sample_id}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
