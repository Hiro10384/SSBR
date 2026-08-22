#!/usr/bin/env python3
"""Validate an uploaded journal-style SSBR summary."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


REQUIRED_FIELDS = {
    "sample_id",
    "knowledge_base",
    "language",
    "polymer_type",
    "functionalization",
    "data_completeness",
    "keywords",
    "created_at",
    "updated_at",
}

REQUIRED_SECTIONS = [
    "## 一句话总结",
    "## 研究亮点",
    "## 核心发现",
    "## 改性机理",
    "## 核心性能特点",
    "## 关键性能指标",
    "## 文献来源",
]


def _cjk_latin_counts(text: str) -> tuple[int, int]:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    return cjk, latin


def _narrative_for_language_check(body: str) -> str:
    narrative = re.split(r"^##\s*文献来源\s*$", body, maxsplit=1, flags=re.MULTILINE)[0]
    narrative = re.sub(r"`[^`]*`", " ", narrative)
    narrative = re.sub(r"https?://\S+", " ", narrative)
    narrative = re.sub(r"\b[0-9a-fA-F]{32,64}\b", " ", narrative)
    narrative = re.sub(r"\b10\.\d{4,9}/\S+\b", " ", narrative)
    return narrative


def _validate_chinese_language(metadata: dict[str, Any], body: str, errors: list[str]) -> None:
    language = str(metadata.get("language") or "").strip()
    if language not in {"zh", "zh-CN", "zh_Hans", "zh-Hans"}:
        errors.append("language must be 'zh-CN' for the Chinese SSBR journal database")
    narrative = _narrative_for_language_check(body)
    cjk, latin = _cjk_latin_counts(narrative)
    total = cjk + latin
    ratio = cjk / total if total else 0.0
    if cjk < 80 or (latin >= 300 and ratio < 0.18):
        errors.append(
            "journal narrative appears to be non-Chinese; Chinese SSBR upload summaries must use Simplified Chinese"
        )


@dataclass
class ValidationReport:
    ok: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        status = "PASS" if self.ok else "FAIL"
        lines = [status]
        lines.extend(f"- {item}" for item in self.errors)
        lines.extend(f"- WARNING: {item}" for item in self.warnings)
        return "\n".join(lines)


def parse_front_matter(content: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", content, flags=re.DOTALL)
    if not match:
        raise ValueError("missing YAML front matter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("YAML front matter must be a mapping")
    return data, content[match.end() :]


def validate_content(content: str) -> ValidationReport:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        metadata, body = parse_front_matter(content)
    except Exception as exc:
        return ValidationReport(ok=False, errors=[str(exc)])

    missing = sorted(REQUIRED_FIELDS - set(metadata))
    if missing:
        errors.append("missing YAML fields: " + ", ".join(missing))
    if metadata.get("knowledge_base") not in {"journal", "uploaded_journal"}:
        errors.append("knowledge_base must be 'journal'")
    _validate_chinese_language(metadata, body, errors)
    sample_id = metadata.get("sample_id")
    if not isinstance(sample_id, str) or not sample_id.strip():
        errors.append("sample_id must be a non-empty string")
    functionalization = metadata.get("functionalization")
    if not isinstance(functionalization, dict):
        errors.append("functionalization must be a mapping")
    data_completeness = metadata.get("data_completeness")
    if not isinstance(data_completeness, dict):
        errors.append("data_completeness must be a mapping")
    keywords = metadata.get("keywords")
    if not isinstance(keywords, list) or not keywords:
        errors.append("keywords must be a non-empty list")
    doi = metadata.get("doi")
    if doi in {"", "未可靠提取"}:
        warnings.append("doi is missing or unreliable")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing section: {section}")

    if "dataset/interpretations/TEMPLATE_summary.md" in content:
        errors.append("summary still contains template path text")
    if len(body.strip()) < 500:
        warnings.append("summary body is short; verify extraction quality")

    return ValidationReport(ok=not errors, errors=errors, warnings=warnings)


def validate_file(path: Path) -> ValidationReport:
    return validate_content(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    args = parser.parse_args()
    report = validate_file(args.summary)
    print(report.to_markdown())
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
