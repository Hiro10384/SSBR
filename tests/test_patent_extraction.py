from pathlib import Path

import fitz

from scripts.patent_pipeline.extract import extract_patent


def _text_pdf(path: Path, text: str) -> Path:
    document = fitz.open()
    for page_number in range(1, 3):
        page = document.new_page()
        page.insert_textbox(
            fitz.Rect(60, 60, 540, 760),
            (f"{text} Page {page_number}. " * 18),
            fontsize=10,
        )
    document.save(path)
    document.close()
    return path


def test_text_layer_patent_preserves_page_markers_and_skips_ocr(tmp_path):
    pdf = _text_pdf(
        tmp_path / "US20230038987A1.pdf",
        "United States Patent Application modified diene polymer claim example",
    )

    extraction = extract_patent(pdf)

    assert extraction.publication_number == "US20230038987A1"
    assert extraction.source_language == "en"
    assert extraction.page_count == 2
    assert extraction.ocr_page_count == 0
    assert "<!-- PDF_PAGE:1 -->" in extraction.full_text
    assert "<!-- PDF_PAGE:2 -->" in extraction.full_text
    assert all(page.method == "text_layer" for page in extraction.pages)


def test_missing_text_layer_uses_page_scoped_ocr_fallback(monkeypatch, tmp_path):
    pdf = tmp_path / "CN101319064A.pdf"
    document = fitz.open()
    document.new_page()
    document.save(pdf)
    document.close()

    monkeypatch.setattr(
        "scripts.patent_pipeline.extract._ocr_page",
        lambda _page, _language_hint: (
            "发明专利申请 权利要求 端基官能化溶聚丁苯橡胶及其制备方法 " * 8,
            0.94,
        ),
    )

    extraction = extract_patent(pdf, language_hint="zh")

    assert extraction.publication_number == "CN101319064A"
    assert extraction.source_language == "zh"
    assert extraction.ocr_page_count == 1
    assert extraction.pages[0].method == "ocr"
    assert extraction.pages[0].confidence == 0.94
    assert "PDF p.1" in extraction.full_text


def test_extraction_rejects_a_page_that_remains_empty_after_ocr(monkeypatch, tmp_path):
    pdf = tmp_path / "WO2009052148A1.pdf"
    document = fitz.open()
    document.new_page()
    document.save(pdf)
    document.close()

    monkeypatch.setattr(
        "scripts.patent_pipeline.extract._ocr_page",
        lambda _page, _language_hint: ("", 0.0),
    )

    extraction = extract_patent(pdf, language_hint="en")

    assert extraction.pages[0].method == "unreadable"
    assert extraction.quality_status == "needs_review"
    assert extraction.unreadable_pages == (1,)


def test_image_only_figure_page_is_preserved_without_failing_document(
    monkeypatch, tmp_path
):
    pdf = tmp_path / "EP2213687A1.pdf"
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "FIG. - 1")
    document.save(pdf)
    document.close()

    monkeypatch.setattr(
        "scripts.patent_pipeline.extract._ocr_page",
        lambda _page, _language_hint: ("FIG. - 1", 0.98),
    )
    monkeypatch.setattr(
        "scripts.patent_pipeline.extract._is_image_only_figure",
        lambda _page, _direct, _ocr_text: True,
    )

    extraction = extract_patent(pdf, language_hint="en")

    assert extraction.pages[0].method == "figure"
    assert extraction.unreadable_pages == ()
    assert "Image-only figure page" in extraction.full_text
