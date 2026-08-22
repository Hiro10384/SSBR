"""Validation for English extended-literature `summary.md` drafts."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

import yaml


@dataclass(frozen=True)
class ValidationReport:
    ok: bool
    errors: list[str]
    warnings: list[str]

    def to_markdown(self) -> str:
        status = "PASS" if self.ok else "FAIL"
        lines = [f"**Validation status**: `{status}`"]
        if self.errors:
            lines.append("\n**Errors**")
            lines.extend(f"- {item}" for item in self.errors)
        if self.warnings:
            lines.append("\n**Warnings**")
            lines.extend(f"- {item}" for item in self.warnings)
        return "\n".join(lines)


def _front_matter(content: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", content or "", flags=re.DOTALL)
    if not match:
        return {}, content or ""
    data = yaml.safe_load(match.group(1)) or {}
    return data if isinstance(data, dict) else {}, content[match.end():]


def _text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return " ".join(_text(item) for item in value)
    if isinstance(value, dict):
        return " ".join(_text(item) for item in value.values())
    return str(value).strip()


def _cjk_ratio(text: str) -> float:
    chars = [ch for ch in text if not ch.isspace()]
    if not chars:
        return 0.0
    cjk = [ch for ch in chars if "\u4e00" <= ch <= "\u9fff"]
    return len(cjk) / len(chars)


def _narrative_for_language_check(body: str) -> str:
    narrative = re.split(
        r"^##\s*(?:Page Evidence|Evidence Excerpts|页面证据摘录)\s*$",
        body,
        maxsplit=1,
        flags=re.IGNORECASE | re.MULTILINE,
    )[0]
    narrative = re.sub(r"`[^`]*`", " ", narrative)
    narrative = re.sub(r"https?://\S+", " ", narrative)
    narrative = re.sub(r"\b[0-9a-fA-F]{32,64}\b", " ", narrative)
    return narrative


def validate_content(content: str) -> ValidationReport:
    metadata, body = _front_matter(content)
    errors: list[str] = []
    warnings: list[str] = []

    if not metadata:
        errors.append("YAML front matter is missing or invalid.")
    doc_id = _text(metadata.get("sample_id") or metadata.get("document_id"))
    if not doc_id:
        errors.append("`sample_id` or `document_id` is required.")
    if _text(metadata.get("language")).lower() != "en":
        errors.append("`language` must be `en`.")
    source_type = _text(metadata.get("source_type")).lower()
    if source_type not in {"english_literature_pdf_extended", "extended_journal", "extended"}:
        errors.append("`source_type` must identify an English extended-literature PDF.")
    source_sha256 = _text(metadata.get("source_sha256"))
    if not re.fullmatch(r"[0-9a-fA-F]{64}", source_sha256):
        errors.append("`source_sha256` must be a 64-character SHA-256 hex digest.")
    if not (_text(metadata.get("paper_title")) or _text(metadata.get("title"))):
        errors.append("`paper_title` or `title` is required.")
    if not isinstance(metadata.get("keywords"), list) or not metadata.get("keywords"):
        warnings.append("`keywords` should be a non-empty YAML list.")
    if not re.search(r"^#\s+\S+", body, flags=re.MULTILINE):
        errors.append("Markdown body must contain an H1 title.")
    if not re.search(r"^##\s+Literature Source\s*$", body, flags=re.IGNORECASE | re.MULTILINE):
        warnings.append("Expected section missing: `Literature Source`.")
    if len(body.strip()) < 240:
        warnings.append("Summary body is unusually short for an extended-literature record.")
    narrative = _narrative_for_language_check(body)
    if _cjk_ratio(narrative) > 0.03:
        errors.append("Narrative sections appear to contain substantial Chinese text; English database summaries must be English.")

    return ValidationReport(ok=not errors, errors=errors, warnings=warnings)
