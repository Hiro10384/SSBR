"""Extract patent PDFs page by page with ONNX OCR fallback."""

from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from functools import lru_cache
from pathlib import Path

import fitz
import numpy as np

from scripts.document_quality import detect_primary_language

from .models import PatentExtraction, PatentPage


_PUBLICATION_RE = re.compile(r"(?i)\b(?:CN|EP|US|WO)[A-Z0-9]+\b")
_MEANINGFUL_RE = re.compile(r"[A-Za-z0-9\u3400-\u9fff]")
_CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
_OCR_CACHE_VERSION = "rapidocr-220-v3"
_FIGURE_LABEL_RE = re.compile(
    r"(?i)(?:\bfig(?:ure)?\.?\s*[-:]?\s*\d+|\bdrawing\b|附图|图\s*\d+)"
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _publication_number(path: Path, text: str = "") -> str:
    stem = re.sub(r"[^A-Za-z0-9]", "", path.stem).upper()
    match = _PUBLICATION_RE.search(stem)
    if match:
        return match.group(0).upper()
    compact_text = re.sub(r"[\s/.-]+", "", str(text or "")).upper()
    match = _PUBLICATION_RE.search(compact_text)
    return match.group(0).upper() if match else stem


def _clean_text(value: str) -> str:
    text = str(value or "").replace("\x00", "")
    text = _CONTROL_RE.sub("", text)
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return text.strip()


def _usable_text(value: str, *, minimum_chars: int = 80) -> bool:
    text = _clean_text(value)
    meaningful = len(_MEANINGFUL_RE.findall(text))
    return len(text) >= minimum_chars and meaningful >= max(40, minimum_chars // 2)


def _normalize_ocr_artifacts(value: str) -> tuple[str, tuple[str, ...]]:
    """Repair narrow, context-verifiable OCR defects without inferring facts."""

    text = _clean_text(value)
    corrections: list[str] = []
    replacements = (
        ("双锂弓发剂", "双锂引发剂", "ocr_glyph:弓发剂->引发剂"),
        ("环已烷", "环己烷", "ocr_glyph:环已烷->环己烷"),
        ("°℃", "℃", "ocr_unit:degree_celsius"),
    )
    for source, target, label in replacements:
        if source in text:
            text = text.replace(source, target)
            corrections.append(label)
    updated = re.sub(r"(?i)\bt9[o]\b", "t90", text)
    if updated != text:
        text = updated
        corrections.append("ocr_metric:t9o->t90")
    updated = re.sub(
        r"(撕裂强度\s*\()[^)\n]*(\))",
        r"\1kN·m^-1\2",
        text,
    )
    if updated != text:
        text = updated
        corrections.append("ocr_unit:tear_strength")
    updated = re.sub(
        r"\bX-R[,，]-Si\(R2\)3\b",
        "X-R1-Si(R2)3",
        text,
    )
    if updated != text:
        text = updated
        corrections.append("ocr_formula:X-R1-Si(R2)3")
    return text, tuple(corrections)


def _cache_path(cache_dir: Path, page_number: int) -> Path:
    return cache_dir / f"page_{page_number:04d}.json"


def _read_cached_page(
    cache_dir: Path | None,
    *,
    page_number: int,
    source_sha256: str,
) -> PatentPage | None:
    if cache_dir is None:
        return None
    path = _cache_path(cache_dir, page_number)
    if not path.is_file():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if (
        value.get("cache_version") != _OCR_CACHE_VERSION
        or value.get("source_sha256") != source_sha256
    ):
        return None
    return PatentPage.from_dict(value["page"])


def _write_cached_page(
    cache_dir: Path | None,
    *,
    page: PatentPage,
    source_sha256: str,
) -> None:
    if cache_dir is None:
        return
    cache_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "cache_version": _OCR_CACHE_VERSION,
        "source_sha256": source_sha256,
        "page": page.to_dict(),
    }
    handle, temporary_name = tempfile.mkstemp(
        prefix=f"page_{page.page_number:04d}.",
        suffix=".tmp",
        dir=cache_dir,
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary_name, _cache_path(cache_dir, page.page_number))
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


@lru_cache(maxsize=1)
def _ocr_engine():
    from rapidocr_onnxruntime import RapidOCR

    return RapidOCR()


def _ocr_page(page: fitz.Page, language_hint: str) -> tuple[str, float]:
    """Return OCR text and a character-weighted mean confidence.

    RapidOCR's recognition model handles Latin and simplified-Chinese text in
    the same pass. ``language_hint`` remains part of the signature so a future
    model split can be introduced without changing callers.
    """

    del language_hint
    pixmap = page.get_pixmap(matrix=fitz.Matrix(220 / 72, 220 / 72), alpha=False)
    image = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(
        pixmap.height, pixmap.width, pixmap.n
    )
    if pixmap.n >= 3:
        image = image[:, :, :3][:, :, ::-1]
    result, _elapsed = _ocr_engine()(image)
    if not result:
        return "", 0.0
    lines: list[str] = []
    weighted_confidence = 0.0
    total_weight = 0
    for item in result:
        if len(item) < 3:
            continue
        text = _clean_text(str(item[1]))
        if not text:
            continue
        confidence = float(item[2] or 0.0)
        lines.append(text)
        weight = max(1, len(text))
        weighted_confidence += confidence * weight
        total_weight += weight
    return "\n".join(lines), round(weighted_confidence / max(1, total_weight), 4)


def _image_coverage(page: fitz.Page) -> float:
    page_area = max(1.0, float(page.rect.width * page.rect.height))
    rectangles: list[fitz.Rect] = []
    for image in page.get_images(full=True):
        try:
            rectangles.extend(page.get_image_rects(int(image[0])))
        except (RuntimeError, ValueError):
            continue
    covered = sum(
        max(0.0, float(rect.width * rect.height)) for rect in rectangles
    )
    return min(1.0, covered / page_area)


def _is_image_only_figure(page: fitz.Page, direct: str, ocr_text: str) -> bool:
    labels = f"{direct}\n{ocr_text}"
    return bool(
        _FIGURE_LABEL_RE.search(labels)
        and _image_coverage(page) >= 0.15
    )


def extract_patent(
    pdf_path: str | Path,
    *,
    language_hint: str = "",
    minimum_direct_chars: int = 80,
    cache_dir: str | Path | None = None,
) -> PatentExtraction:
    """Extract every patent page and OCR only pages with unusable text layers."""

    path = Path(pdf_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    source_sha256 = _sha256(path)
    cache_root = Path(cache_dir).resolve() if cache_dir is not None else None
    document = fitz.open(path)
    if document.needs_pass:
        document.close()
        raise ValueError(f"Encrypted patent PDF requires a password: {path}")
    pages: list[PatentPage] = []
    try:
        for page_index, page in enumerate(document):
            page_number = page_index + 1
            cached = _read_cached_page(
                cache_root,
                page_number=page_number,
                source_sha256=source_sha256,
            )
            if cached is not None:
                pages.append(cached)
                continue
            direct = _clean_text(page.get_text("text", sort=True))
            if _usable_text(direct, minimum_chars=minimum_direct_chars):
                extracted_page = PatentPage(
                    page_number=page_number,
                    text=direct,
                    method="text_layer",
                    confidence=1.0,
                )
                pages.append(extracted_page)
                _write_cached_page(
                    cache_root, page=extracted_page, source_sha256=source_sha256
                )
                continue
            if _is_image_only_figure(page, direct, ""):
                extracted_page = PatentPage(
                    page_number=page_number,
                    text=(
                        "[Image-only figure page; consult the source PDF for "
                        "visual evidence.]"
                        + (f"\n\n{direct}" if direct else "")
                    ),
                    method="figure",
                    confidence=1.0,
                )
                pages.append(extracted_page)
                _write_cached_page(
                    cache_root, page=extracted_page, source_sha256=source_sha256
                )
                continue
            ocr_text, confidence = _ocr_page(page, language_hint)
            if _usable_text(ocr_text, minimum_chars=40):
                normalized_text, corrections = _normalize_ocr_artifacts(ocr_text)
                extracted_page = PatentPage(
                    page_number=page_number,
                    text=normalized_text,
                    method="ocr",
                    confidence=confidence,
                    corrections=corrections,
                )
                pages.append(extracted_page)
            elif _is_image_only_figure(page, direct, ocr_text):
                labels = _clean_text(direct or ocr_text)
                extracted_page = PatentPage(
                    page_number=page_number,
                    text=(
                        "[Image-only figure page; consult the source PDF for "
                        f"visual evidence.]"
                        + (f"\n\n{labels}" if labels else "")
                    ),
                    method="figure",
                    confidence=confidence,
                )
                pages.append(extracted_page)
            else:
                extracted_page = PatentPage(
                    page_number=page_number,
                    text="[No reliable text could be extracted from this page.]",
                    method="unreadable",
                    confidence=confidence,
                )
                pages.append(extracted_page)
            _write_cached_page(
                cache_root, page=extracted_page, source_sha256=source_sha256
            )
    finally:
        document.close()

    combined = "\n".join(
        page.text for page in pages if page.method != "unreadable"
    )
    detected = detect_primary_language(combined)
    hint = str(language_hint or "").strip().lower()
    source_language = detected if detected in {"zh", "en"} else hint
    if source_language not in {"zh", "en"}:
        source_language = "unknown"
    full_text = "\n\n".join(
        f"<!-- PDF_PAGE:{page.page_number} -->\n\n"
        f"## PDF p.{page.page_number}\n\n{page.text}"
        for page in pages
    ).rstrip() + "\n"
    unreadable = tuple(
        page.page_number for page in pages if page.method == "unreadable"
    )
    ocr_count = sum(page.method == "ocr" for page in pages)
    quality_status = (
        "accepted"
        if pages and not unreadable and len(_MEANINGFUL_RE.findall(combined)) >= 120
        else "needs_review"
    )
    return PatentExtraction(
        source_path=str(path),
        source_sha256=source_sha256,
        publication_number=_publication_number(path, combined[:3000]),
        source_language=source_language,
        page_count=len(pages),
        pages=tuple(pages),
        full_text=full_text,
        quality_status=quality_status,
        ocr_page_count=ocr_count,
        unreadable_pages=unreadable,
    )


def normalize_extraction(extraction: PatentExtraction) -> PatentExtraction:
    """Apply the current narrow OCR normalizer to an existing extraction."""

    pages: list[PatentPage] = []
    changed = False
    for page in extraction.pages:
        if page.method != "ocr":
            pages.append(page)
            continue
        text, corrections = _normalize_ocr_artifacts(page.text)
        merged = tuple(dict.fromkeys((*page.corrections, *corrections)))
        normalized = PatentPage(
            page_number=page.page_number,
            text=text,
            method=page.method,
            confidence=page.confidence,
            corrections=merged,
        )
        changed = changed or normalized != page
        pages.append(normalized)
    if not changed:
        return extraction
    full_text = "\n\n".join(
        f"<!-- PDF_PAGE:{page.page_number} -->\n\n"
        f"## PDF p.{page.page_number}\n\n{page.text}"
        for page in pages
    ).rstrip() + "\n"
    return PatentExtraction(
        source_path=extraction.source_path,
        source_sha256=extraction.source_sha256,
        publication_number=extraction.publication_number,
        source_language=extraction.source_language,
        page_count=extraction.page_count,
        pages=tuple(pages),
        full_text=full_text,
        quality_status=extraction.quality_status,
        ocr_page_count=extraction.ocr_page_count,
        unreadable_pages=extraction.unreadable_pages,
    )


__all__ = ["extract_patent", "normalize_extraction"]


