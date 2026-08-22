#!/usr/bin/env python3
"""
Compare the Chinese SSBR project against the English SSBR project.

The two projects are expected to share engineering structure while differing in
language, corpus data, vector stores, and language-specific ingestion assets.
"""

from __future__ import annotations

import argparse
import os
from datetime import datetime
from pathlib import Path
from typing import Iterable


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ENGLISH_ROOT = PROJECT_ROOT.parent / "SSBR（英文版）"

IGNORE_DIRS = {
    ".git",
    ".venv",
    ".cache",
    ".gradio",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    "logs",
}
IGNORE_SUFFIXES = {
    ".pyc",
    ".log",
    ".pid",
}
IGNORE_FILES = {
    ".env",
    ".last_ragas_run",
    "$null",
    "desktop.ini",
}
IGNORE_PREFIXES = {
    "dataset/interpretations/",
    "dataset/backups/",
    "dataset/backups_before_restore/",
    "dataset_zh_source/",
    "english_literature_kb/",
    "evaluation/",
    "literature/",
    "literature_SI/",
    "SSBR文献/",
    "Thesis/",
}

EXPECTED_EN_ONLY_PREFIXES = {
    "english_literature_kb/",
    "dataset_zh_source/",
    "skills/ssbr-english-",
}
EXPECTED_EN_ONLY_FILES = {
    ".env.before_direct_english_kb_switch",
    "dataset/translation_glossary.yml",
    "dataset/translation_manifest.jsonl",
    "pyproject.toml",
    "scripts/build_direct_english_literature_kb.py",
    "scripts/build_thesis_vector_cache.py",
    "scripts/evaluation/english_eval_samples.py",
    "scripts/report_quality_remediation.py",
    "scripts/translate_corpus.py",
    "scripts/verify_english_corpus.py",
    "tests/test_doctor_modes.py",
    "tests/test_project_text_config.py",
    "tests/test_quality_remediation.py",
    "tests/test_performance_plan_features.py",
    "tests/test_retrieval_tuning.py",
}
EXPECTED_ZH_ONLY_PREFIXES = {
    "skills/ssbr-chinese-thesis-synthesis/",
}
EXPECTED_ZH_ONLY_FILES = {
    "scripts/evaluation/dual_kb_dataset.py",
    "scripts/evaluation/dual_kb_performance.py",
    "scripts/evaluation/retrieval_benchmark.py",
    "scripts/utils/performance.py",
    "tests/test_model_performance_optimizations.py",
    "tests/test_multisource_rag.py",
}

CORE_SHARED_FILES = {
    ".env.example",
    ".gitignore",
    "CODEBUDDY.md",
    "README.md",
    "README_LOCAL_RUN.md",
    "requirements.txt",
    "requirements-dev.txt",
    "SSBR_sample_doi_list_multi.xlsx",
    "demo/app.py",
    "demo/check_dates.py",
    "demo/data_formatter.py",
    "demo/README.md",
    "demo/requirements.txt",
    "demo/test_formatter.py",
    "scripts/answer_generator.py",
    "scripts/build_quality_cache.py",
    "scripts/build_vector_cache.py",
    "scripts/compare_project_parity.py",
    "scripts/doctor.py",
    "scripts/evaluate_rag.py",
    "scripts/evaluation/benchmark_pipeline.py",
    "scripts/models.py",
    "scripts/qa_engine.py",
    "scripts/quality_scorer.py",
    "scripts/rag_search.py",
    "scripts/reranker.py",
    "scripts/smoke_test.py",
}


def normalized(path: Path) -> str:
    return path.as_posix()


def should_ignore(relative_path: Path) -> bool:
    normalized_path = normalized(relative_path)
    if any(normalized_path.startswith(prefix) for prefix in IGNORE_PREFIXES):
        return True
    parts = set(relative_path.parts)
    if parts & IGNORE_DIRS:
        return True
    if relative_path.name in IGNORE_FILES:
        return True
    if relative_path.suffix.lower() in IGNORE_SUFFIXES:
        return True
    return False


def should_prune_dir(relative_path: Path) -> bool:
    if relative_path.name in IGNORE_DIRS:
        return True
    normalized_path = normalized(relative_path)
    return any(
        normalized_path == prefix.rstrip("/") or normalized_path.startswith(prefix)
        for prefix in IGNORE_PREFIXES
    )


def collect_files(root: Path) -> set[str]:
    files: set[str] = set()
    for current, dirnames, filenames in os.walk(root):
        current_path = Path(current)
        relative_current = current_path.relative_to(root)
        dirnames[:] = [
            dirname
            for dirname in dirnames
            if not should_prune_dir(relative_current / dirname)
        ]
        for filename in filenames:
            path = current_path / filename
            relative = path.relative_to(root)
            if should_ignore(relative):
                continue
            files.add(normalized(relative))
    return files


def collect_dirs(root: Path) -> set[str]:
    dirs: set[str] = set()
    for current, dirnames, _filenames in os.walk(root):
        current_path = Path(current)
        relative_current = current_path.relative_to(root)
        dirnames[:] = [
            dirname
            for dirname in dirnames
            if not should_prune_dir(relative_current / dirname)
        ]
        for dirname in dirnames:
            relative = relative_current / dirname
            if should_ignore(relative):
                continue
            dirs.add(normalized(relative) + "/")
    return dirs


def filter_expected_en_only(paths: Iterable[str]) -> list[str]:
    return sorted(
        path
        for path in paths
        if path in EXPECTED_EN_ONLY_FILES
        or any(path.startswith(prefix) for prefix in EXPECTED_EN_ONLY_PREFIXES)
    )


def filter_expected_zh_only(paths: Iterable[str]) -> list[str]:
    return sorted(
        path
        for path in paths
        if path in EXPECTED_ZH_ONLY_FILES
        or any(path.startswith(prefix) for prefix in EXPECTED_ZH_ONLY_PREFIXES)
    )


def markdown_list(paths: Iterable[str], empty: str = "None") -> list[str]:
    values = sorted(paths)
    if not values:
        return [empty]
    return [f"- `{path}`" for path in values]


def build_report(chinese_root: Path, english_root: Path) -> str:
    chinese_files = collect_files(chinese_root)
    english_files = collect_files(english_root)
    chinese_dirs = collect_dirs(chinese_root)
    english_dirs = collect_dirs(english_root)

    english_only = english_files - chinese_files
    chinese_only = chinese_files - english_files
    expected_en_only = set(filter_expected_en_only(english_only))
    expected_zh_only = set(filter_expected_zh_only(chinese_only))
    unexpected_en_only = sorted(english_only - expected_en_only)
    unexpected_zh_only = sorted(chinese_only - expected_zh_only)
    missing_core_in_zh = sorted(path for path in CORE_SHARED_FILES if path not in chinese_files)
    missing_core_in_en = sorted(path for path in CORE_SHARED_FILES if path not in english_files)

    lines = [
        "# SSBR Chinese/English Project Parity Report",
        "",
        f"- Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"- Chinese root: `{chinese_root}`",
        f"- English root: `{english_root}`",
        f"- Chinese files compared: {len(chinese_files)}",
        f"- English files compared: {len(english_files)}",
        f"- Chinese directories compared: {len(chinese_dirs)}",
        f"- English directories compared: {len(english_dirs)}",
        "",
        "## Core Shared File Gaps",
        "",
        "### Missing In Chinese",
        "",
        *markdown_list(missing_core_in_zh),
        "",
        "### Missing In English",
        "",
        *markdown_list(missing_core_in_en),
        "",
        "## Expected English-Only Differences",
        "",
        *markdown_list(sorted(expected_en_only)),
        "",
        "## Expected Chinese-Only Differences",
        "",
        *markdown_list(sorted(expected_zh_only)),
        "",
        "## Unexpected English-Only Files",
        "",
        *markdown_list(unexpected_en_only[:80]),
        "",
        "## Unexpected Chinese-Only Files",
        "",
        *markdown_list(unexpected_zh_only[:80]),
        "",
        "## Interpretation",
        "",
        "- Corpus directories, vector stores, caches, logs, virtual environments, and generated bytecode are ignored.",
        "- English-only ingestion and translation assets are expected to remain only in the English project.",
        "- Chinese-only dual-knowledge-base evaluation assets are expected to remain only in the Chinese project.",
        "- Remaining unexpected items should be reviewed before claiming complete engineering parity.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare Chinese and English SSBR project parity")
    parser.add_argument("--chinese-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--english-root", type=Path, default=DEFAULT_ENGLISH_ROOT)
    parser.add_argument(
        "--output",
        type=Path,
        default=PROJECT_ROOT / "evaluation" / "project_parity_report.md",
    )
    args = parser.parse_args()

    chinese_root = args.chinese_root.resolve()
    english_root = args.english_root.resolve()
    if not chinese_root.exists():
        print(f"[FAIL] Chinese root not found: {chinese_root}")
        return 1
    if not english_root.exists():
        print(f"[FAIL] English root not found: {english_root}")
        return 1

    output = args.output
    if not output.is_absolute():
        output = PROJECT_ROOT / output

    report = build_report(chinese_root, english_root)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(f"[PASS] Parity report written to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
