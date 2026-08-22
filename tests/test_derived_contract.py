from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from scripts.derived_contract import (
    AVAILABILITY_STATES,
    INTERPRETATION_TYPES,
    PIPELINE_VERSION,
    DerivedContractError,
    derived_filenames,
    evidence_sha256,
    parse_derived_document,
    validate_derived_bundle,
)


def _document(
    *,
    visible_id: str = "Journal-001",
    internal_id: str = "internal-1",
    interpretation_type: str = "mechanical",
    locale: str = "zh",
    availability: str = "available",
    evidence: str = "Tensile strength was 12.4 MPa.",
) -> str:
    digest = evidence_sha256(evidence)
    return f"""---
schema_version: 1
visible_id: {visible_id}
internal_id: {internal_id}
library: journal
document_type: journal_article
interpretation_type: {interpretation_type}
locale: {locale}
availability: {availability}
evidence_status: direct_text
source_sha256: {"a" * 64}
full_text_sha256: {"b" * 64}
skill_name: ssbr-canonical-{interpretation_type}
skill_version: 1.0.0
pipeline_version: {PIPELINE_VERSION}
evidence_count: {1 if evidence else 0}
---
# Mechanical interpretation

## Evidence

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | {evidence or "No reliable evidence located."} | {digest if evidence else "-"} |
"""


def test_contract_defines_exact_domains_states_and_bilingual_filenames() -> None:
    assert INTERPRETATION_TYPES == ("mechanical", "dsc", "nmr", "tem")
    assert AVAILABILITY_STATES == (
        "available",
        "not_reported",
        "insufficient_evidence",
    )
    assert derived_filenames("nmr") == ("nmr.md", "nmr_zh.md", "nmr_en.md")


def test_parser_requires_valid_domain_locale_and_availability() -> None:
    parsed = parse_derived_document(_document())
    assert parsed.metadata["visible_id"] == "Journal-001"
    assert parsed.metadata["availability"] == "available"
    assert parsed.page_locators == (3,)

    with pytest.raises(DerivedContractError, match="interpretation_type"):
        parse_derived_document(_document(interpretation_type="ftir"))
    with pytest.raises(DerivedContractError, match="availability"):
        parse_derived_document(_document(availability="unknown"))
    with pytest.raises(DerivedContractError, match="locale"):
        parse_derived_document(_document(locale="fr"))


def test_evidence_hash_is_normalized_and_stable() -> None:
    assert evidence_sha256(" A  value\r\n") == evidence_sha256("A value")
    assert evidence_sha256("A value") == hashlib.sha256(b"A value").hexdigest()


def test_bundle_requires_twelve_files_and_identical_base_zh_aliases(
    tmp_path: Path,
) -> None:
    for domain in INTERPRETATION_TYPES:
        base, zh, en = derived_filenames(domain)
        zh_text = _document(interpretation_type=domain, locale="zh")
        en_text = _document(
            interpretation_type=domain,
            locale="en",
            evidence="Tensile strength was 12.4 MPa.",
        )
        (tmp_path / base).write_text(zh_text, encoding="utf-8")
        (tmp_path / zh).write_text(zh_text, encoding="utf-8")
        (tmp_path / en).write_text(en_text, encoding="utf-8")

    result = validate_derived_bundle(
        tmp_path,
        visible_id="Journal-001",
        internal_id="internal-1",
        valid_pages={1, 2, 3},
    )
    assert result.ok is True
    assert result.file_count == 12
    assert result.available_documents == 12

    (tmp_path / "nmr.md").write_text("changed", encoding="utf-8")
    with pytest.raises(DerivedContractError, match="byte-identical"):
        validate_derived_bundle(
            tmp_path,
            visible_id="Journal-001",
            internal_id="internal-1",
            valid_pages={1, 2, 3},
        )


def test_bundle_rejects_cjk_in_english_and_unknown_pages(tmp_path: Path) -> None:
    for domain in INTERPRETATION_TYPES:
        base, zh, en = derived_filenames(domain)
        zh_text = _document(interpretation_type=domain, locale="zh")
        en_text = _document(interpretation_type=domain, locale="en")
        (tmp_path / base).write_text(zh_text, encoding="utf-8")
        (tmp_path / zh).write_text(zh_text, encoding="utf-8")
        (tmp_path / en).write_text(en_text, encoding="utf-8")

    (tmp_path / "tem_en.md").write_text(
        _document(interpretation_type="tem", locale="en") + "\n中文",
        encoding="utf-8",
    )
    with pytest.raises(DerivedContractError, match="CJK"):
        validate_derived_bundle(
            tmp_path,
            visible_id="Journal-001",
            internal_id="internal-1",
            valid_pages={1, 2, 3},
        )

    (tmp_path / "tem_en.md").write_text(
        _document(interpretation_type="tem", locale="en").replace(
            "PDF_PAGE:3", "PDF_PAGE:99"
        ),
        encoding="utf-8",
    )
    with pytest.raises(DerivedContractError, match="unknown page"):
        validate_derived_bundle(
            tmp_path,
            visible_id="Journal-001",
            internal_id="internal-1",
            valid_pages={1, 2, 3},
        )
