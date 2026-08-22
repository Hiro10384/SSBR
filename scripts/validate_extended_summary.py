#!/usr/bin/env python3
"""Validate an SSBR extended-library summary."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


REQUIRED_FIELDS = {
    "document_id",
    "knowledge_base",
    "source_type",
    "language",
    "source_category",
    "title",
    "source_pdf",
    "source_sha256",
    "pdf_pages",
    "text_quality",
    "keywords",
    "created_at",
    "updated_at",
}

REQUIRED_SECTIONS = [
    "## 扩展库定位",
    "## 文献信息",
    "## 文本质量与入库策略",
    "## 页面证据摘录",
    "## 检索关键词",
    "## 来源",
]


def _cjk_latin_counts(text: str) -> tuple[int, int]:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    return cjk, latin


def _narrative_for_language_check(body: str) -> str:
    narrative = re.split(r"^##\s*页面证据摘录\s*$", body, maxsplit=1, flags=re.MULTILINE)[0]
    narrative = re.sub(r"`[^`]*`", " ", narrative)
    narrative = re.sub(r"https?://\S+", " ", narrative)
    narrative = re.sub(r"\b[0-9a-fA-F]{32,64}\b", " ", narrative)
    return narrative


def _validate_chinese_language(metadata: dict[str, Any], body: str, errors: list[str]) -> None:
    language = str(metadata.get("language") or "").strip()
    if language not in {"zh", "zh-CN", "zh_Hans", "zh-Hans"}:
        errors.append("language must be 'zh-CN' for the Chinese SSBR extended database")
    narrative = _narrative_for_language_check(body)
    cjk, latin = _cjk_latin_counts(narrative)
    total = cjk + latin
    ratio = cjk / total if total else 0.0
    if cjk < 60 or (latin >= 250 and ratio < 0.18):
        errors.append(
            "extended-library narrative appears to be non-Chinese; Chinese SSBR upload summaries must use Simplified Chinese"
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
    if metadata.get("knowledge_base") != "extended":
        errors.append("knowledge_base must be 'extended'")
    if metadata.get("source_type") != "extended":
        errors.append("source_type must be 'extended'")
    _validate_chinese_language(metadata, body, errors)
    if metadata.get("source_category") not in {"journal", "thesis", "other"}:
        errors.append("source_category must be journal, thesis, or other")
    source_hash = metadata.get("source_sha256")
    if not isinstance(source_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", source_hash):
        errors.append("source_sha256 must be a 64-character hexadecimal SHA-256")
    if metadata.get("text_quality") not in {"good", "partial", "needs_ocr"}:
        errors.append("text_quality must be good, partial, or needs_ocr")
    if not isinstance(metadata.get("keywords"), list) or not metadata.get("keywords"):
        errors.append("keywords must be a non-empty list")
    if not isinstance(metadata.get("pdf_pages"), int):
        errors.append("pdf_pages must be an integer")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing section: {section}")
    page_citations = re.findall(r"PDF\s*p\.\s*\d+", body, flags=re.IGNORECASE)
    if len(page_citations) < 1:
        warnings.append("no PDF page citation found in extended summary")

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
