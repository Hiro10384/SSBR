from pathlib import Path

import fitz

from scripts.migration_audit import (
    PDFAudit,
    _document_quality_status,
    audit_pdf,
    extract_dois,
    parse_journal_citation,
)


def test_extract_dois_normalizes_urls_and_trailing_punctuation():
    text = "DOI: https://doi.org/10.1039/C9RA02783A. Related 10.1002/app.46653)."

    assert extract_dois(text) == ["10.1002/app.46653", "10.1039/c9ra02783a"]


def test_parse_project_journal_citation():
    citation = (
        "Gao W, Lu J, Song W, et al. Interfacial interaction modes construction of various "
        "functional SSBR–silica towards high filler dispersion and excellent composites "
        "performances[J]. RSC Advances, 2019, 9(31): 18888-18897."
    )

    parsed = parse_journal_citation(citation)

    assert parsed["author"] == "Gao W, Lu J, Song W, et al"
    assert parsed["title"].startswith("Interfacial interaction modes")
    assert parsed["journal_name"] == "RSC Advances"
    assert parsed["year"] == 2019


def test_pdf_audit_reads_hash_pages_doi_and_original_language(tmp_path: Path):
    pdf_path = tmp_path / "english-thesis.pdf"
    document = fitz.open()
    page = document.new_page()
    page.insert_textbox(
        fitz.Rect(72, 72, 520, 760),
        "A thesis about silica rubber mixing. DOI 10.1000/ABC.123\n" + "English body text.\n" * 30,
        fontsize=9,
    )
    document.save(pdf_path)
    document.close()

    report = audit_pdf(pdf_path)

    assert report.readable
    assert report.page_count == 1
    assert report.source_sha256 and len(report.source_sha256) == 64
    assert report.language == "en"
    assert report.dois == ("10.1000/abc.123",)
    assert report.text_char_count > 200


def test_quality_gate_quarantines_three_page_thesis_but_not_three_page_article():
    report = PDFAudit(
        path="official-abstract.pdf",
        readable=True,
        source_sha256="a" * 64,
        size_bytes=476_694,
        page_count=3,
        text_char_count=8_754,
        average_chars_per_page=2_918,
        language="en",
    )
    text = "This is readable source text about tire tread compounds. " * 200

    thesis = _document_quality_status(
        pdf=report,
        original_text=text,
        title="A study of tire tread compounds",
        author="Puchong Thaptong",
        year=2016,
        document_category="thesis",
    )
    article = _document_quality_status(
        pdf=report,
        original_text=text,
        title="A study of tire tread compounds",
        author="Puchong Thaptong",
        year=2016,
        document_category="journal",
    )

    assert thesis[0] == "quarantined"
    assert "incomplete_thesis_source" in thesis[1]
    assert article[0] == "pending_review"
