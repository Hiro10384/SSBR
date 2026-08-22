"""Validate English KB summary metadata used by the Gradio demo."""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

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


def iter_summary_files(base_dir: Path) -> Iterable[Path]:
    return sorted(
        path
        for path in base_dir.glob("SSBR-*/summary.md")
        if path.parent.is_dir()
    )


def validate_summary(summary_path: Path) -> Tuple[bool, List[str], Dict[str, Any]]:
    content = summary_path.read_text(encoding="utf-8-sig")
    data = parse_frontmatter(content)
    issues: List[str] = []
    sample_id = summary_path.parent.name

    required = ["sample_id", "language", "source_type", "paper_title", "doi", "functionalization"]
    for field in required:
        if not data.get(field):
            issues.append(f"missing {field}")

    if data.get("sample_id") != sample_id:
        issues.append(f"sample_id mismatch: frontmatter={data.get('sample_id')} path={sample_id}")
    if data.get("language") != "en":
        issues.append(f"language is not en: {data.get('language')}")
    if data.get("source_kb_root") and data.get("source_kb_root") != "english_literature_kb":
        issues.append(f"unexpected source_kb_root={data.get('source_kb_root')}")

    func = data.get("functionalization")
    if not isinstance(func, dict):
        issues.append("functionalization is not a mapping")
    elif str(data.get("source_type")) == "english_literature_pdf":
        for field in ["is_functionalized", "type", "reagent", "functional_group", "method"]:
            if field not in func or func.get(field) in (None, ""):
                issues.append(f"missing functionalization.{field}")

    if "# " not in content:
        issues.append("missing markdown title")

    return not issues, issues, data


def test_sample(sample_id: str) -> bool:
    load_dotenv()
    summary_path = configured_interpretations_dir() / sample_id / "summary.md"
    if not summary_path.exists():
        print(f"[FAIL] {sample_id}: summary not found at {summary_path}")
        return False
    ok, issues, data = validate_summary(summary_path)
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {sample_id}")
    print(f"  title: {data.get('paper_title', '-')}")
    print(f"  doi: {data.get('doi', '-')}")
    if issues:
        for issue in issues:
            print(f"  - {issue}")
    return ok


def test_all_samples() -> Tuple[int, int, List[Tuple[str, List[str]]]]:
    load_dotenv()
    base_dir = configured_interpretations_dir()
    if not base_dir.exists():
        raise FileNotFoundError(f"RAG interpretations directory not found: {base_dir}")

    success_count = 0
    fail_count = 0
    failed_samples: List[Tuple[str, List[str]]] = []

    for summary_path in iter_summary_files(base_dir):
        ok, issues, _ = validate_summary(summary_path)
        if ok:
            success_count += 1
        else:
            fail_count += 1
            failed_samples.append((summary_path.parent.name, issues))

    return success_count, fail_count, failed_samples


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate English demo summary metadata.")
    parser.add_argument("sample_id", nargs="?", help="Validate one sample, for example SSBR-001.")
    parser.add_argument("--all", action="store_true", help="Validate all English KB summaries.")
    args = parser.parse_args()

    if args.all or not args.sample_id:
        print("=" * 60)
        print("English KB summary metadata validation")
        print("=" * 60)
        success, fail, failed = test_all_samples()
        print()
        print(f"Total: {success + fail}")
        print(f"PASS: {success}")
        print(f"FAIL: {fail}")
        if failed:
            print()
            print("Failed samples:")
            for sample_id, issues in failed[:30]:
                print(f"  {sample_id}: {', '.join(issues)}")
            if len(failed) > 30:
                print(f"  ... {len(failed) - 30} more")
        return 1 if fail else 0

    return 0 if test_sample(args.sample_id) else 1


if __name__ == "__main__":
    raise SystemExit(main())
