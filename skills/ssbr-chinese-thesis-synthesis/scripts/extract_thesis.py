#!/usr/bin/env python3
"""Extract page-tagged text and source metadata from a thesis PDF."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any


YEAR_RE = re.compile(r"(?<!\d)((?:19|20)\d{2})(?!\d)")
DATE_CONTEXT_RE = re.compile(r"(答辩|完成|提交|授予|日期|学位)")
COPYRIGHT_CONTEXT_RE = re.compile(
    r"(copyright|academic journal|中国知网|知网|cnki|\(c\)|©)",
    re.IGNORECASE,
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_with_pymupdf(path: Path):
    import fitz

    document = fitz.open(path)
    metadata = dict(document.metadata or {})
    pages = []
    for index, page in enumerate(document):
        pages.append((index + 1, page.get_text("text", sort=True).strip()))
    document.close()
    return pages, metadata, "pymupdf"


def extract_with_pypdf(path: Path):
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    metadata = {}
    if reader.metadata:
        metadata = {str(key).lstrip("/"): str(value) for key, value in reader.metadata.items()}
    pages = []
    for index, page in enumerate(reader.pages):
        pages.append((index + 1, (page.extract_text() or "").strip()))
    return pages, metadata, "pypdf"


def extract_pdf(path: Path):
    errors = []
    for extractor in (extract_with_pymupdf, extract_with_pypdf):
        try:
            return extractor(path)
        except Exception as exc:
            errors.append(f"{extractor.__name__}: {exc}")
    raise RuntimeError("No PDF extractor succeeded. " + " | ".join(errors))


def rank_year_candidates(text: str) -> list[int]:
    """Return likely thesis years in descending evidence order.

    CNKI cover pages often expose the headings through the PDF text layer while
    keeping the filled date as pixels. OCR can also merge the date with the
    CNKI copyright footer, so proximity to ``年`` and thesis-date labels is
    weighted above copyright-range years.
    """

    value = str(text or "")
    scores: dict[int, int] = {}
    for match in YEAR_RE.finditer(value):
        year = int(match.group(1))
        before = value[max(0, match.start() - 32) : match.start()]
        after = value[match.end() : match.end() + 32]
        context = before + match.group(1) + after
        score = 1
        if "年" in after[:3]:
            score += 10
        if DATE_CONTEXT_RE.search(context):
            score += 5
        if COPYRIGHT_CONTEXT_RE.search(context):
            score -= 6
        if re.search(rf"{year}\s*[-–—]\s*(?:19|20)\d{{2}}", context):
            score -= 6
        scores[year] = max(scores.get(year, -100), score)
    return [
        year
        for year, _score in sorted(
            scores.items(), key=lambda item: (-item[1], -item[0])
        )
    ]


def merge_cover_ocr_text(direct_text: str, ocr_text: str, primary_year: int | None) -> str:
    """Append only OCR-only cover lines while retaining the original text layer."""

    direct = str(direct_text or "").strip()
    if "[封面 OCR 补充文本，仅用于元数据复核]" in direct:
        return direct
    ocr_lines = [re.sub(r"\s+", " ", line).strip() for line in str(ocr_text or "").splitlines()]
    ocr_lines = [line for line in ocr_lines if line]
    if not ocr_lines:
        return direct

    direct_compact = re.sub(r"\s+", "", direct).casefold()
    unique_lines: list[str] = []
    seen: set[str] = set()
    for line in ocr_lines:
        compact = re.sub(r"\s+", "", line).casefold()
        if not compact or compact in seen or compact in direct_compact:
            continue
        seen.add(compact)
        unique_lines.append(line)
    if not unique_lines and primary_year is None:
        return direct

    supplement = ["[封面 OCR 补充文本，仅用于元数据复核]"]
    if primary_year is not None:
        supplement.append(f"[封面 OCR 年份候选：{primary_year}；请以 PDF 页图复核]")
    supplement.extend(unique_lines)
    return (direct + "\n\n" + "\n".join(supplement)).strip()


def _rapidocr_lines(engine: Any, image: Any) -> tuple[str, float]:
    result, _elapsed = engine(image)
    if not result:
        return "", 0.0
    lines: list[str] = []
    weighted = 0.0
    weight_total = 0
    for item in result:
        if len(item) < 3:
            continue
        text = re.sub(r"\s+", " ", str(item[1] or "")).strip()
        if not text:
            continue
        confidence = float(item[2] or 0.0)
        lines.append(text)
        weight = max(1, len(text))
        weighted += confidence * weight
        weight_total += weight
    return "\n".join(lines), round(weighted / max(1, weight_total), 4)


def extract_cover_ocr(path: Path, *, max_pages: int = 3) -> dict[str, Any]:
    """OCR cover pages even when the thesis body has a usable text layer."""

    try:
        import fitz
        import numpy as np
        from rapidocr_onnxruntime import RapidOCR
    except Exception as exc:
        return {
            "status": "unavailable",
            "error": f"{type(exc).__name__}: {exc}",
            "pages": [],
            "year_candidates": [],
        }

    engine = RapidOCR()
    document = fitz.open(path)
    page_reports: list[dict[str, Any]] = []
    all_years: list[int] = []
    try:
        for page_index in range(min(max_pages, document.page_count)):
            page = document[page_index]
            pixmap = page.get_pixmap(
                matrix=fitz.Matrix(220 / 72, 220 / 72), alpha=False
            )
            image = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(
                pixmap.height, pixmap.width, pixmap.n
            )
            color = image[:, :, :3][:, :, ::-1]
            text, confidence = _rapidocr_lines(engine, color)
            years = rank_year_candidates(text)

            # Watermarked CNKI dates can be missed in a full-page color pass.
            # A high-resolution grayscale crop of the lower cover recovers the
            # date without OCRing the entire thesis.
            if not years and page_index == 0:
                rect = page.rect
                clip = fitz.Rect(
                    rect.x0, rect.y0 + rect.height * 0.68, rect.x1, rect.y1
                )
                bottom_pixmap = page.get_pixmap(
                    matrix=fitz.Matrix(400 / 72, 400 / 72),
                    clip=clip,
                    alpha=False,
                )
                bottom = np.frombuffer(
                    bottom_pixmap.samples, dtype=np.uint8
                ).reshape(
                    bottom_pixmap.height,
                    bottom_pixmap.width,
                    bottom_pixmap.n,
                )
                grayscale = bottom[:, :, :3].mean(axis=2).astype(np.uint8)
                bottom_text, bottom_confidence = _rapidocr_lines(engine, grayscale)
                if bottom_text:
                    text = (text + "\n" + bottom_text).strip()
                    confidence = round((confidence + bottom_confidence) / 2, 4)
                    years = rank_year_candidates(text)

            report = {
                "page_number": page_index + 1,
                "confidence": confidence,
                "text": text,
                "year_candidates": years,
            }
            page_reports.append(report)
            all_years.extend(year for year in years if year not in all_years)
            if years:
                break
    finally:
        document.close()

    return {
        "status": "completed",
        "pages": page_reports,
        "year_candidates": all_years,
        "primary_year": all_years[0] if all_years else None,
    }


def find_duplicate(output_root: Path, source_hash: str, current_dir: Path) -> str | None:
    if not output_root.exists():
        return None
    for source_path in output_root.glob("*/source.json"):
        if source_path.parent == current_dir:
            continue
        try:
            data = json.loads(source_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if data.get("sha256") == source_hash:
            return str(source_path.parent.resolve())
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", required=True, type=Path)
    parser.add_argument("--output-root", type=Path, default=Path("Thesis"))
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    pdf_path = args.pdf.expanduser().resolve()
    output_root = args.output_root.expanduser().resolve()
    if not pdf_path.is_file() or pdf_path.suffix.lower() != ".pdf":
        parser.error(f"PDF not found: {pdf_path}")

    source_hash = sha256_file(pdf_path)
    thesis_id = f"THESIS-{source_hash[:12].upper()}"
    output_dir = output_root / thesis_id
    duplicate_of = find_duplicate(output_root, source_hash, output_dir)
    pages, pdf_metadata, extractor = extract_pdf(pdf_path)
    cover_ocr = extract_cover_ocr(pdf_path)
    cover_by_page = {
        int(item["page_number"]): item
        for item in cover_ocr.get("pages") or []
        if item.get("text")
    }
    pages = [
        (
            page_no,
            merge_cover_ocr_text(
                text,
                str(cover_by_page.get(page_no, {}).get("text") or ""),
                (
                    int(cover_ocr["primary_year"])
                    if page_no == 1 and cover_ocr.get("primary_year")
                    else None
                ),
            ),
        )
        for page_no, text in pages
    ]

    page_char_counts = [len(text) for _, text in pages]
    total_chars = sum(page_char_counts)
    low_text_pages = [page_no for page_no, text in pages if len(text) < 40]
    average_chars = round(total_chars / len(pages), 1) if pages else 0
    low_ratio = len(low_text_pages) / len(pages) if pages else 1.0
    if total_chars < 2000 or average_chars < 40 or low_ratio > 0.8:
        quality_status = "needs_ocr"
    elif low_ratio > 0.35:
        quality_status = "partial"
    else:
        quality_status = "good"

    output_dir.mkdir(parents=True, exist_ok=True)
    source_path = output_dir / "source.json"
    text_path = output_dir / "extracted_text.md"
    if not args.overwrite and source_path.exists() and text_path.exists():
        print(json.dumps({
            "status": "exists",
            "thesis_id": thesis_id,
            "output_dir": str(output_dir),
            "duplicate_of": duplicate_of,
        }, ensure_ascii=False, indent=2))
        return 0

    source_data = {
        "thesis_id": thesis_id,
        "source_pdf": str(pdf_path),
        "source_filename": pdf_path.name,
        "sha256": source_hash,
        "file_size_bytes": pdf_path.stat().st_size,
        "pdf_pages": len(pages),
        "extractor": extractor,
        "total_text_chars": total_chars,
        "average_chars_per_page": average_chars,
        "low_text_pages": low_text_pages,
        "quality_status": quality_status,
        "quality_notes": (
            [f"cover_ocr_unavailable: {cover_ocr.get('error')}"]
            if cover_ocr.get("status") == "unavailable"
            else []
        ),
        "duplicate_of": duplicate_of,
        "pdf_metadata": pdf_metadata,
        "cover_ocr": cover_ocr,
        "cover_year_candidates": cover_ocr.get("year_candidates") or [],
        "extracted_at": date.today().isoformat(),
    }
    source_path.write_text(
        json.dumps(source_data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    blocks = [
        f"# Extracted text: {pdf_path.name}",
        "",
        f"- thesis_id: `{thesis_id}`",
        f"- sha256: `{source_hash}`",
        f"- extractor: `{extractor}`",
        f"- quality_status: `{quality_status}`",
        "",
        "Page references below use PDF page order, not printed thesis page numbers.",
        "",
    ]
    for page_no, text in pages:
        blocks.extend([
            f"<!-- PDF_PAGE:{page_no} -->",
            f"## PDF Page {page_no}",
            "",
            text if text else "[NO_EXTRACTABLE_TEXT]",
            "",
        ])
    text_path.write_text("\n".join(blocks), encoding="utf-8")

    print(json.dumps({
        "status": "extracted",
        "thesis_id": thesis_id,
        "output_dir": str(output_dir),
        "source_json": str(source_path),
        "extracted_text": str(text_path),
        "quality_status": quality_status,
        "pdf_pages": len(pages),
        "total_text_chars": total_chars,
        "duplicate_of": duplicate_of,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)
