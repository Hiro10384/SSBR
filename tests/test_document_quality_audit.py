from pathlib import Path

from PIL import Image

from scripts.document_quality import (
    audit_document_completeness,
    audit_image,
    audit_text,
    classify_library,
    detect_primary_language,
)
from scripts.library_contract import Library


def test_primary_language_uses_body_not_translated_title_or_abstract():
    english_body = "中文题名\n中文摘要。\n" + ("This thesis studies silica rubber mixing and properties. " * 100)
    chinese_body = "English title\nEnglish abstract.\n" + ("本文研究溶聚丁苯橡胶与白炭黑的混炼性能。" * 100)

    assert detect_primary_language(english_body) == "en"
    assert detect_primary_language(chinese_body) == "zh"
    assert classify_library("thesis", english_body) == Library.THESIS
    assert classify_library("thesis", chinese_body) == Library.THESIS
    assert classify_library("journal", chinese_body) == Library.JOURNAL


def test_text_quality_rejects_replacement_characters_and_large_gibberish_blocks():
    good = audit_text("摘要\n" + "可正常阅读的中文论文正文。" * 100)
    replacement = audit_text("摘要\n" + ("正常文本�异常字符" * 80))
    gibberish = audit_text("Ã¦Âµâ€¹è¯•" * 200)

    assert good.acceptable
    assert not replacement.acceptable
    assert "replacement_characters" in replacement.failures
    assert not gibberish.acceptable
    assert "suspected_mojibake" in gibberish.failures


def test_sparse_pdf_font_replacement_is_a_warning_not_whole_document_rejection():
    report = audit_text(("This thesis contains readable original text. " * 500) + "one glyph �")

    assert report.acceptable
    assert "sparse_replacement_characters" in report.warnings


def test_formal_thesis_requires_more_than_an_abstract_booklet():
    incomplete = audit_document_completeness(
        "thesis", page_count=3, text_char_count=8_754
    )
    complete = audit_document_completeness(
        "thesis", page_count=78, text_char_count=95_973
    )
    short_journal = audit_document_completeness(
        "journal", page_count=3, text_char_count=8_754
    )

    assert not incomplete.acceptable
    assert "incomplete_thesis_source" in incomplete.failures
    assert complete.acceptable
    assert short_journal.acceptable


def test_image_quality_detects_blank_black_and_extreme_aspect_ratio(tmp_path: Path):
    valid_path = tmp_path / "valid.png"
    blank_path = tmp_path / "blank.png"
    black_path = tmp_path / "black.png"
    stretched_path = tmp_path / "stretched.png"
    Image.new("RGB", (800, 600), "white").save(blank_path)
    Image.new("RGB", (800, 600), "black").save(black_path)
    Image.new("RGB", (2400, 40), "gray").save(stretched_path)
    valid = Image.new("RGB", (800, 600), "white")
    for x in range(100, 700):
        valid.putpixel((x, 300), (0, 0, 0))
    for y in range(100, 500):
        valid.putpixel((400, y), (0, 0, 0))
    valid.save(valid_path)

    assert audit_image(valid_path).acceptable
    assert "blank_image" in audit_image(blank_path).failures
    assert "black_image" in audit_image(black_path).failures
    assert "extreme_aspect_ratio" in audit_image(stretched_path).failures
