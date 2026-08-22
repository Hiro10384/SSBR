#!/usr/bin/env python3
"""Audit a complete Thesis knowledge base and generate its index."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml


def parse_front_matter(path: Path) -> dict:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
    if not match:
        raise ValueError("missing YAML front matter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("front matter is not a mapping")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("Thesis"))
    parser.add_argument("--expected-source-file-count", type=int)
    parser.add_argument("--expected-unique-thesis-count", type=int)
    parser.add_argument("--expected-duplicate-file-count", type=int)
    args = parser.parse_args()
    root = args.root.resolve()
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        parser.error(f"manifest missing: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    validator = Path(__file__).with_name("validate_summary.py")
    thesis_dirs = sorted(path for path in root.glob("THESIS-*") if path.is_dir())

    errors = []
    records = []
    quality_counts: Counter[str] = Counter()
    method_counts: Counter[str] = Counter()
    required_files = ["source.json", "extracted_text.md", "evidence.md", "summary.md"]
    for thesis_dir in thesis_dirs:
        missing = [name for name in required_files if not (thesis_dir / name).is_file()]
        if missing:
            errors.append(f"{thesis_dir.name}: missing {', '.join(missing)}")
            continue
        source = json.loads((thesis_dir / "source.json").read_text(encoding="utf-8"))
        try:
            summary = parse_front_matter(thesis_dir / "summary.md")
        except Exception as exc:
            errors.append(f"{thesis_dir.name}: {exc}")
            continue
        validation = subprocess.run(
            [sys.executable, str(validator), str(thesis_dir / "summary.md")],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if validation.returncode:
            errors.append(f"{thesis_dir.name}: validation failed: {validation.stdout[-500:]}")
            continue
        facts_path = thesis_dir / "facts.json"
        generation_method = "manual"
        if facts_path.is_file():
            facts = json.loads(facts_path.read_text(encoding="utf-8"))
            generation_method = facts.get("generation_method") or "llm_structured"
        quality = source.get("quality_status", "unknown")
        quality_counts[quality] += 1
        method_counts[generation_method] += 1
        records.append({
            "thesis_id": thesis_dir.name,
            "title": summary.get("title"),
            "author": summary.get("author"),
            "institution": summary.get("institution"),
            "degree": summary.get("degree"),
            "year": summary.get("year"),
            "ssbr_relevance": summary.get("ssbr_relevance"),
            "research_system_count": summary.get("research_system_count"),
            "text_quality": quality,
            "generation_method": generation_method,
            "source_filename": source.get("source_filename"),
            "summary": f"{thesis_dir.name}/summary.md",
        })

    manifest_ids = {item["thesis_id"] for item in manifest.get("records", [])}
    directory_ids = {path.name for path in thesis_dirs}
    if manifest_ids != directory_ids:
        missing_dirs = sorted(manifest_ids - directory_ids)
        extra_dirs = sorted(directory_ids - manifest_ids)
        if missing_dirs:
            errors.append(f"manifest entries without directories: {missing_dirs}")
        if extra_dirs:
            errors.append(f"directories absent from manifest: {extra_dirs}")
    source_file_count = manifest.get("source_file_count")
    unique_thesis_count = manifest.get("unique_thesis_count")
    duplicate_file_count = manifest.get("duplicate_file_count")
    manifest_record_count = len(manifest.get("records", []))
    if unique_thesis_count != manifest_record_count:
        errors.append(
            "unique_thesis_count expected to match manifest records "
            f"{manifest_record_count}, got {unique_thesis_count}"
        )
    if unique_thesis_count != len(directory_ids):
        errors.append(
            "unique_thesis_count expected to match THESIS-* directories "
            f"{len(directory_ids)}, got {unique_thesis_count}"
        )
    if isinstance(source_file_count, int) and isinstance(unique_thesis_count, int):
        expected_duplicates = source_file_count - unique_thesis_count
        if duplicate_file_count != expected_duplicates:
            errors.append(
                "duplicate_file_count expected source_file_count - "
                f"unique_thesis_count = {expected_duplicates}, got {duplicate_file_count}"
            )
    expected_counts = {
        "source_file_count": args.expected_source_file_count,
        "unique_thesis_count": args.expected_unique_thesis_count,
        "duplicate_file_count": args.expected_duplicate_file_count,
    }
    for key, expected in expected_counts.items():
        if expected is not None and manifest.get(key) != expected:
            errors.append(f"{key} expected {expected}, got {manifest.get(key)}")
    if manifest.get("failures"):
        errors.append(f"manifest has extraction failures: {len(manifest['failures'])}")

    catalog = {
        "knowledge_base": "Thesis",
        "source_file_count": manifest.get("source_file_count"),
        "unique_thesis_count": manifest.get("unique_thesis_count"),
        "duplicate_file_count": manifest.get("duplicate_file_count"),
        "validated_summary_count": len(records),
        "quality_counts": dict(quality_counts),
        "generation_method_counts": dict(method_counts),
        "records": records,
        "errors": errors,
    }
    (root / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Thesis 中文学位论文知识库",
        "",
        f"- 原始 PDF 文件：{manifest.get('source_file_count')}",
        f"- 唯一论文：{manifest.get('unique_thesis_count')}",
        f"- 重复副本：{manifest.get('duplicate_file_count')}",
        f"- 已验证摘要：{len(records)}",
        f"- 文本质量：{dict(quality_counts)}",
        f"- 生成方式：{dict(method_counts)}",
        "",
        "| 论文 | 作者 | 学校 | 学位 | 年份 | 相关性 | 体系数 | 质量 |",
        "|---|---|---|---|---:|---|---:|---|",
    ]
    for record in sorted(records, key=lambda item: (str(item["title"]), item["thesis_id"])):
        title = str(record["title"] or record["source_filename"]).replace("|", "/")
        author = str(record["author"] or "-").replace("|", "/")
        institution = str(record["institution"] or "-").replace("|", "/")
        lines.append(
            f"| [{title}]({record['summary']}) | {author} | {institution} | "
            f"{record['degree'] or '-'} | {record['year'] or '-'} | "
            f"{record['ssbr_relevance']} | {record['research_system_count']} | "
            f"{record['text_quality']} |"
        )
    (root / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "status": "PASS" if not errors else "FAIL",
        "source_file_count": manifest.get("source_file_count"),
        "unique_thesis_count": manifest.get("unique_thesis_count"),
        "validated_summary_count": len(records),
        "quality_counts": dict(quality_counts),
        "generation_method_counts": dict(method_counts),
        "errors": errors,
        "index": str((root / "INDEX.md").resolve()),
        "catalog": str((root / "catalog.json").resolve()),
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
