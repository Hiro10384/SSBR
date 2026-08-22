"""Verify the English SSBR parallel corpus and manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Dict, Tuple


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = PROJECT_ROOT / "dataset_zh_source" / "interpretations"
TARGET_ROOT = PROJECT_ROOT / "dataset" / "interpretations"
MANIFEST_PATH = PROJECT_ROOT / "dataset" / "translation_manifest.jsonl"
TARGET_FILES = ("summary.md", "mechanical.md", "dsc.md", "nmr.md", "tem.md")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cjk_ratio(text: str) -> float:
    body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.DOTALL)
    chars = [ch for ch in body if not ch.isspace()]
    if not chars:
        return 0.0
    cjk = [ch for ch in chars if "\u4e00" <= ch <= "\u9fff"]
    return len(cjk) / len(chars)


def latest_manifest() -> Dict[Tuple[str, str], dict]:
    latest: Dict[Tuple[str, str], dict] = {}
    if not MANIFEST_PATH.exists():
        return latest
    for raw in MANIFEST_PATH.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        record = json.loads(raw)
        latest[(record.get("sample_id", ""), record.get("target_file", ""))] = record
    return latest


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the English SSBR corpus.")
    parser.add_argument("--max-cjk-ratio", type=float, default=0.25)
    args = parser.parse_args()

    source_samples = sorted(p for p in SOURCE_ROOT.glob("SSBR-*") if p.is_dir())
    target_samples = sorted(p for p in TARGET_ROOT.glob("SSBR-*") if p.is_dir())
    source_summaries = list(SOURCE_ROOT.glob("SSBR-*/summary.md"))
    target_summaries = list(TARGET_ROOT.glob("SSBR-*/summary.md"))
    manifest = latest_manifest()

    errors = []
    if len(source_samples) != len(target_samples):
        errors.append(f"sample directory count differs: source={len(source_samples)}, target={len(target_samples)}")
    if len(source_summaries) != len(target_summaries):
        errors.append(f"summary.md count differs: source={len(source_summaries)}, target={len(target_summaries)}")

    checked_files = 0
    for source_dir in source_samples:
        sample_id = source_dir.name
        for file_name in TARGET_FILES:
            source_path = source_dir / file_name
            target_path = TARGET_ROOT / sample_id / file_name
            if not source_path.exists():
                continue
            checked_files += 1
            if not target_path.exists():
                errors.append(f"missing target: {target_path.relative_to(PROJECT_ROOT)}")
                continue

            source_text = source_path.read_text(encoding="utf-8")
            target_text = target_path.read_text(encoding="utf-8")
            rel_target = str(target_path.relative_to(PROJECT_ROOT)).replace("\\", "/")
            record = manifest.get((sample_id, rel_target))
            if not record:
                errors.append(f"missing manifest entry: {rel_target}")
                continue
            if record.get("translation_status") != "success":
                errors.append(f"manifest status not success: {rel_target}")
            if record.get("source_hash") != sha256_text(source_text):
                errors.append(f"source hash mismatch: {rel_target}")
            if record.get("target_hash") != sha256_text(target_text):
                errors.append(f"target hash mismatch: {rel_target}")
            if not target_text.strip():
                errors.append(f"empty target: {rel_target}")
            if file_name == "summary.md" and cjk_ratio(target_text) > args.max_cjk_ratio:
                errors.append(f"summary still appears mostly Chinese: {rel_target}")

    print("=" * 60)
    print("SSBR English Corpus Verification")
    print("=" * 60)
    print(f"Source samples: {len(source_samples)}")
    print(f"Target samples: {len(target_samples)}")
    print(f"Source summary.md: {len(source_summaries)}")
    print(f"Target summary.md: {len(target_summaries)}")
    print(f"Checked files: {checked_files}")
    print(f"Manifest entries: {len(manifest)}")

    if errors:
        print()
        print("[FAIL] Corpus verification failed:")
        for error in errors[:50]:
            print(f"- {error}")
        if len(errors) > 50:
            print(f"... {len(errors) - 50} more")
        return 1

    print()
    print("[PASS] English corpus and manifest are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
