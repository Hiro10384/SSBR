#!/usr/bin/env python3
"""Validate an SSBR Chinese thesis knowledge-base summary."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


REQUIRED_FIELDS = {
    "thesis_id",
    "knowledge_base",
    "language",
    "title",
    "author",
    "institution",
    "degree",
    "year",
    "source_pdf",
    "source_sha256",
    "pdf_pages",
    "text_quality",
    "ssbr_relevance",
    "research_system_count",
    "keywords",
    "created_at",
    "updated_at",
}

REQUIRED_SECTIONS = [
    "## 一句话总结",
    "## 论文信息",
    "## 研究范围与问题",
    "## 核心创新点",
    "## 实验体系",
    "## 跨体系结论",
    "## 面向 SSBR 推荐的知识",
    "## 数据完整性与提取限制",
    "## 检索关键词",
    "## 来源",
]


def parse_front_matter(content: str):
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
    if not match:
        raise ValueError("missing YAML front matter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("YAML front matter must be a mapping")
    return data, content[match.end():]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    args = parser.parse_args()
    path = args.summary.resolve()
    if not path.is_file():
        parser.error(f"summary not found: {path}")

    errors = []
    warnings = []
    content = path.read_text(encoding="utf-8")
    try:
        metadata, body = parse_front_matter(content)
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 1

    missing = sorted(REQUIRED_FIELDS - set(metadata))
    if missing:
        errors.append("missing YAML fields: " + ", ".join(missing))
    if metadata.get("knowledge_base") != "thesis":
        errors.append("knowledge_base must be 'thesis'")
    if metadata.get("language") != "zh-CN":
        errors.append("language must be 'zh-CN'")
    if metadata.get("degree") not in {"硕士", "博士", None}:
        errors.append("degree must be 硕士, 博士, or null")
    if metadata.get("text_quality") not in {"good", "partial", "needs_ocr"}:
        errors.append("text_quality must be good, partial, or needs_ocr")
    if metadata.get("ssbr_relevance") not in {"high", "medium", "low"}:
        errors.append("ssbr_relevance must be high, medium, or low")
    source_hash = metadata.get("source_sha256")
    if not isinstance(source_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", source_hash):
        errors.append("source_sha256 must be a 64-character hexadecimal SHA-256")
    if not isinstance(metadata.get("keywords"), list) or not metadata.get("keywords"):
        errors.append("keywords must be a non-empty list")
    if not isinstance(metadata.get("research_system_count"), int):
        errors.append("research_system_count must be an integer")

    source_path = path.parent / "source.json"
    if not source_path.is_file():
        errors.append("source.json is missing beside summary.md")
    else:
        try:
            source = json.loads(source_path.read_text(encoding="utf-8"))
            comparisons = {
                "thesis_id": "thesis_id",
                "source_sha256": "sha256",
                "pdf_pages": "pdf_pages",
                "text_quality": "quality_status",
            }
            for summary_key, source_key in comparisons.items():
                if metadata.get(summary_key) != source.get(source_key):
                    errors.append(
                        f"{summary_key} does not match source.json.{source_key}"
                    )
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"cannot parse source.json: {exc}")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing section: {section}")

    system_headings = re.findall(r"^###\s+SYS-\d{2}\s*[：:]", body, flags=re.MULTILINE)
    expected_systems = metadata.get("research_system_count")
    if isinstance(expected_systems, int) and len(system_headings) != expected_systems:
        errors.append(
            f"research_system_count={expected_systems}, but found {len(system_headings)} SYS headings"
        )

    page_citations = re.findall(r"PDF\s*p\.\s*\d+", body, flags=re.IGNORECASE)
    page_numbers = [
        int(value)
        for value in re.findall(r"PDF\s*p\.\s*(\d+)", body, flags=re.IGNORECASE)
    ]
    pdf_pages = metadata.get("pdf_pages")
    if isinstance(pdf_pages, int):
        invalid_pages = sorted({
            page for page in page_numbers
            if page < 1 or page > pdf_pages
        })
        if invalid_pages:
            errors.append(
                "page citations outside PDF range: "
                + ", ".join(map(str, invalid_pages))
            )
    if len(page_citations) < 3:
        warnings.append("fewer than 3 PDF page citations found")
    evidence_labels = re.findall(r"\bL[1-4]\b", body)
    if len(evidence_labels) < 3:
        warnings.append("fewer than 3 evidence-level labels found")
    if "dataset/interpretations" in content.replace("\\", "/"):
        errors.append("summary references the original journal interpretations directory")
    suspicious_default_pages = len(re.findall(r"PDF\s*p\.\s*1\b", body))
    if suspicious_default_pages >= 3:
        errors.append("three or more citations point to PDF p.1; verify default pages were not fabricated")

    if errors:
        print("FAIL")
        for item in errors:
            print(f"- {item}")
        for item in warnings:
            print(f"- WARNING: {item}")
        return 1

    print("PASS")
    print(f"- file: {path}")
    print(f"- thesis_id: {metadata.get('thesis_id')}")
    print(f"- research systems: {len(system_headings)}")
    print(f"- page citations: {len(page_citations)}")
    print(f"- evidence labels: {len(evidence_labels)}")
    for item in warnings:
        print(f"- WARNING: {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
