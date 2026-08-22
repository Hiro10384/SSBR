"""Locale-aware Markdown presentation guards for user-facing document views."""

from __future__ import annotations

import re


_FRONT_MATTER = re.compile(r"\A\ufeff?---\s*\r?\n.*?\r?\n---\s*(?:\r?\n|\Z)", re.DOTALL)
_CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
_CJK_RUN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff，。；：！？、（）【】《》“”‘’]+")


def strip_front_matter(text: str) -> str:
    return _FRONT_MATTER.sub("", str(text or ""), count=1).strip()


def contains_cjk(text: str) -> bool:
    return bool(_CJK.search(str(text or "")))


def sanitize_english_markdown(text: str) -> str:
    """Remove source-language metadata and residual CJK from an English view."""
    body = strip_front_matter(text)
    output = []
    for line in body.splitlines():
        if not contains_cjk(line):
            output.append(line.rstrip())
            continue
        lowered = line.lower()
        if "source file" in lowered or "source_pdf" in lowered or "source pdf" in lowered:
            output.append("| Source File | Original source PDF (see source hash) |" if "|" in line else "Source PDF: Original source PDF (see source hash)")
            continue
        cleaned = _CJK_RUN.sub("", line)
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
        cleaned = re.sub(r"^[-:;,|\s]+$", "", cleaned)
        if cleaned and re.search(r"[A-Za-z0-9]", cleaned):
            output.append(cleaned)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(output)).strip()


def sanitize_display_markdown(text: str, locale: str) -> str:
    return sanitize_english_markdown(text) if locale.lower().startswith("en") else strip_front_matter(text)
