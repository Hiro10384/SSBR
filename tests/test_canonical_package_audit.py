from scripts.canonical_package_audit import (
    _clean_doi,
    _title_similarity,
    _title_text_coverage,
    _valid_pdf_title,
)


def test_doi_cleanup_removes_reader_watermark_suffix() -> None:
    assert _clean_doi("10.1039/C4RA09492ADownloaded") == "10.1039/c4ra09492a"


def test_publisher_title_formatting_still_matches() -> None:
    left = "Interfacial interaction modes construction of various functional SSBR–silica"
    right = "Interfacial Interaction Modes Construction of Various Functional SSBR-Silica"
    assert _title_similarity(left, right) > 0.95


def test_unrelated_ssbr_titles_do_not_match_on_generic_words() -> None:
    record = "Regulation of mechanical properties of diene rubber cured by oxa-Michael Reaction"
    pdf = "Performance enhancement of silica reinforced functionalized SSBR/ENR nanocomposites"
    assert _title_similarity(record, pdf) < 0.45


def test_full_title_coverage_requires_distinguishing_terms() -> None:
    title = "Hydrosilylation of solution-polymerized styrene-butadiene rubber with triphenylsilane"
    text = f"Research article\n{title}\nAbstract"
    assert _title_text_coverage(title, text) == 1.0


def test_placeholder_pdf_titles_are_not_authoritative() -> None:
    assert not _valid_pdf_title("untitled")
    assert not _valid_pdf_title("Microsoft Word - materials-724313.docx")

