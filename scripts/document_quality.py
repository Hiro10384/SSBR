"""Deterministic document, language, and image quality checks for migration."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageStat

from scripts.library_contract import Library


_CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
_LATIN_RE = re.compile(r"[A-Za-z]")
_MOJIBAKE_MARKERS = ("Ã", "Â", "â€", "â€™", "â€œ", "â€", "锛", "銆", "鈥")


@dataclass(frozen=True)
class TextQualityResult:
    acceptable: bool
    char_count: int
    replacement_count: int
    suspected_mojibake_count: int
    cjk_count: int
    latin_count: int
    failures: tuple[str, ...] = field(default_factory=tuple)
    warnings: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class ImageQualityResult:
    acceptable: bool
    width: int
    height: int
    mean_luminance: float
    luminance_stddev: float
    failures: tuple[str, ...] = field(default_factory=tuple)
    warnings: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class DocumentCompletenessResult:
    acceptable: bool
    document_category: str
    page_count: int
    text_char_count: int
    failures: tuple[str, ...] = field(default_factory=tuple)
    warnings: tuple[str, ...] = field(default_factory=tuple)


def detect_primary_language(text: str) -> str:
    content = str(text or "")
    cjk_count = len(_CJK_RE.findall(content))
    latin_count = len(_LATIN_RE.findall(content))
    weighted_cjk = cjk_count * 2.0
    if weighted_cjk >= max(40, latin_count * 0.6):
        return "zh"
    if latin_count >= max(80, weighted_cjk * 1.5):
        return "en"
    return "unknown"


def classify_library(source_category: str, original_text: str) -> Library:
    category = str(source_category or "").strip().lower()
    if category in {"journal", "journal_article", "article", "periodical"}:
        return Library.JOURNAL
    if category in {"patent", "patent_application", "patent_grant"}:
        return Library.PATENT
    if category not in {"thesis", "dissertation", "degree_thesis", "master", "phd"}:
        raise ValueError(f"Unsupported formal document category: {source_category!r}")
    language = detect_primary_language(original_text)
    if language not in {"zh", "en"}:
        raise ValueError("Unable to determine thesis language from original text")
    return Library.THESIS


def audit_document_completeness(
    document_category: str,
    *,
    page_count: int,
    text_char_count: int,
) -> DocumentCompletenessResult:
    """Reject abstract booklets masquerading as formal thesis source files.

    A short journal article can legitimately contain only a few pages. A degree
    thesis cannot: cover-plus-abstract exports are useful bibliographic evidence,
    but are not a complete original suitable for a formal thesis database.
    """

    category = str(document_category or "").strip().lower()
    is_thesis = category in {
        "thesis",
        "dissertation",
        "degree_thesis",
        "master",
        "phd",
    }
    failures: list[str] = []
    warnings: list[str] = []
    if is_thesis and (int(page_count or 0) < 10 or int(text_char_count or 0) < 5_000):
        failures.append("incomplete_thesis_source")
    elif is_thesis and (int(page_count or 0) < 20 or int(text_char_count or 0) < 15_000):
        warnings.append("short_thesis_source_review_required")
    return DocumentCompletenessResult(
        acceptable=not failures,
        document_category=category,
        page_count=int(page_count or 0),
        text_char_count=int(text_char_count or 0),
        failures=tuple(failures),
        warnings=tuple(warnings),
    )


def audit_text(text: str, *, minimum_chars: int = 200) -> TextQualityResult:
    content = str(text or "").replace("\x00", "")
    failures: list[str] = []
    warnings: list[str] = []
    replacement_count = content.count("�")
    mojibake_count = sum(content.count(marker) for marker in _MOJIBAKE_MARKERS)
    char_count = len(content.strip())
    cjk_count = len(_CJK_RE.findall(content))
    latin_count = len(_LATIN_RE.findall(content))

    if char_count < minimum_chars:
        failures.append("text_too_short")
    replacement_limit = max(3, int(char_count * 0.0005))
    if replacement_count > replacement_limit:
        failures.append("replacement_characters")
    elif replacement_count:
        warnings.append("sparse_replacement_characters")
    mojibake_limit = max(10, int(char_count * 0.001))
    if mojibake_count > mojibake_limit:
        failures.append("suspected_mojibake")
    elif mojibake_count:
        warnings.append("sparse_mojibake_markers")
    if content.count("\x0c") > 0:
        warnings.append("form_feed_characters")
    if re.search(r"(?:\?\?\?\?|□{4,}|■{4,})", content):
        failures.append("unreadable_symbol_run")

    return TextQualityResult(
        acceptable=not failures,
        char_count=char_count,
        replacement_count=replacement_count,
        suspected_mojibake_count=mojibake_count,
        cjk_count=cjk_count,
        latin_count=latin_count,
        failures=tuple(dict.fromkeys(failures)),
        warnings=tuple(dict.fromkeys(warnings)),
    )


def audit_image(path: str | Path) -> ImageQualityResult:
    image_path = Path(path)
    failures: list[str] = []
    warnings: list[str] = []
    try:
        with Image.open(image_path) as source:
            source.verify()
        with Image.open(image_path) as source:
            gray = source.convert("L")
            width, height = gray.size
            stat = ImageStat.Stat(gray)
            mean = float(stat.mean[0])
            stddev = float(stat.stddev[0])
    except Exception:
        return ImageQualityResult(False, 0, 0, 0.0, 0.0, ("unreadable_image",), ())

    if width < 80 or height < 80:
        failures.append("image_too_small")
    ratio = max(width / max(height, 1), height / max(width, 1))
    if ratio > 12:
        failures.append("extreme_aspect_ratio")
    if mean >= 250 and stddev < 3:
        failures.append("blank_image")
    if mean <= 5 and stddev < 3:
        failures.append("black_image")
    if stddev < 8 and not failures:
        warnings.append("low_visual_information")
    megapixels = width * height / 1_000_000
    if megapixels < 0.08:
        warnings.append("low_resolution")
    if not math.isfinite(mean + stddev):
        failures.append("invalid_image_statistics")

    return ImageQualityResult(
        acceptable=not failures,
        width=width,
        height=height,
        mean_luminance=round(mean, 3),
        luminance_stddev=round(stddev, 3),
        failures=tuple(dict.fromkeys(failures)),
        warnings=tuple(dict.fromkeys(warnings)),
    )


__all__ = [
    "DocumentCompletenessResult",
    "ImageQualityResult",
    "TextQualityResult",
    "audit_document_completeness",
    "audit_image",
    "audit_text",
    "classify_library",
    "detect_primary_language",
]


