#!/usr/bin/env python3
"""Extract page-tagged text and source metadata from a thesis PDF."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path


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
        "quality_notes": [],
        "duplicate_of": duplicate_of,
        "pdf_metadata": pdf_metadata,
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
