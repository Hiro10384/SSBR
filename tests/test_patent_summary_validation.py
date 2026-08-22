from copy import deepcopy

from scripts.patent_pipeline.models import PatentExtraction, PatentPage
from scripts.patent_pipeline.summary import (
    _normalize_localized_fact_terms,
    _pack_evidence,
    render_summary,
)
from scripts.patent_pipeline.validate import (
    _numeric_values,
    validate_fact_bundle,
    validate_summary_markdown,
)


def _facts():
    return {
        "publication_number": "US20230038987A1",
        "jurisdiction": "US",
        "kind_code": "A1",
        "source_language": "en",
        "title_original": "Modified conjugated diene-based polymer",
        "title_zh": "改性共轭二烯聚合物",
        "title_en": "Modified conjugated diene-based polymer",
        "application_number": "17/911854",
        "filing_date": "2021-11-03",
        "publication_date": "2023-02-09",
        "priority_claims": ["KR 10-2020-0153156 (2020-11-16)"],
        "applicants": ["LG Chem, Ltd."],
        "applicants_zh": ["LG 化学株式会社"],
        "applicants_en": ["LG Chem, Ltd."],
        "inventors": ["Jin Young Kim"],
        "inventors_zh": ["金振英"],
        "inventors_en": ["Jin Young Kim"],
        "classifications": ["C08F 236/10"],
        "technical_problem_zh": "改善湿抓地、滚动阻力与耐磨性的平衡。[PDF p.1]",
        "technical_problem_en": "Balance wet grip, rolling resistance, and abrasion resistance. [PDF p.1]",
        "technical_solution_zh": "控制聚合物微结构并引入改性剂衍生官能团。[PDF p.1]",
        "technical_solution_en": "Control polymer microstructure and introduce a modifier-derived functional group. [PDF p.1]",
        "independent_claims": [
            {
                "claim_number": "1",
                "subject_zh": "改性共轭二烯聚合物",
                "subject_en": "Modified conjugated diene-based polymer",
                "limitations_zh": "具有规定玻璃化转变温度差和官能团。[PDF p.18]",
                "limitations_en": "Has the specified glass-transition-temperature difference and functional group. [PDF p.18]",
                "evidence_pages": [18],
            }
        ],
        "examples": [
            {
                "name": "Example 1",
                "name_zh": "实施例 1",
                "name_en": "Example 1",
                "description_zh": "给出聚合与改性步骤。[PDF p.12]",
                "description_en": "Provides polymerization and modification steps. [PDF p.12]",
                "evidence_pages": [12],
            }
        ],
        "key_results": [
            {
                "metric": "Tg onset offset",
                "metric_zh": "玻璃化转变温度起始点差值",
                "metric_en": "Tg onset offset",
                "value": "10-30 °C",
                "finding_zh": "限定扫描量热法测得的温差范围。[PDF p.1]",
                "finding_en": "Defines the DSC temperature-difference range. [PDF p.1]",
                "evidence_pages": [1],
            }
        ],
        "industrial_applicability_zh": "可用于轮胎橡胶组合物。[PDF p.1]",
        "industrial_applicability_en": "Applicable to tire rubber compositions. [PDF p.1]",
        "limitations_zh": ["摘要不能替代权利要求解释。[PDF p.18]"],
        "limitations_en": ["The abstract does not replace claim construction. [PDF p.18]"],
        "keywords_zh": ["溶聚丁苯橡胶", "官能化"],
        "keywords_en": ["SSBR", "functionalization"],
    }


def test_fact_bundle_and_bilingual_renderers_preserve_page_evidence():
    facts = _facts()

    validation = validate_fact_bundle(facts, page_count=21)
    summary_zh = render_summary(facts, visible_id="Patent-001", locale="zh")
    summary_en = render_summary(facts, visible_id="Patent-001", locale="en")

    assert validation.ok, validation.errors
    assert "visible_id: Patent-001" in summary_zh
    assert "公开（公告）号" in summary_zh
    assert "Publication number" in summary_en
    assert "author: Jin Young Kim" in summary_en
    assert "applicants:" in summary_en and "LG Chem, Ltd." in summary_en
    assert "[PDF p.18]" in summary_zh
    assert "[PDF p.18]" in summary_en
    assert validate_summary_markdown(
        summary_zh, locale="zh", page_count=21, visible_id="Patent-001"
    ).ok
    assert validate_summary_markdown(
        summary_en, locale="en", page_count=21, visible_id="Patent-001"
    ).ok


def test_invalid_or_missing_page_evidence_fails_validation():
    facts = _facts()
    facts["key_results"][0]["evidence_pages"] = [99]
    facts["key_results"][0]["finding_en"] = "Improves abrasion by 12%."

    validation = validate_fact_bundle(facts, page_count=21)

    assert not validation.ok
    assert "evidence_page_out_of_range:key_results[0]:99" in validation.errors
    assert "missing_page_citation:key_results[0].finding_en" in validation.errors


def test_example_names_require_bilingual_localization():
    facts = _facts()
    facts["examples"][0]["name_en"] = "实施例 1"

    validation = validate_fact_bundle(facts, page_count=21)

    assert not validation.ok
    assert (
        "chinese_text_in_english_localization:examples[0].name"
        in validation.errors
    )


def test_claim_evidence_keeps_terminal_claim_page_under_budget():
    pages = tuple(
        PatentPage(
            page_number=number,
            text=(
                ("Front-page identity and abstract. " * 400)
                if number <= 2
                else (
                    "What is claimed is:\n1. A terminal functionalized polymer. "
                    + "TERMINAL_CLAIM_MARKER "
                    + ("claim limitation " * 500)
                    if number == 10
                    else "description " * 800
                )
            ),
            method="text_layer",
            confidence=1.0,
        )
        for number in range(1, 11)
    )
    extraction = PatentExtraction(
        source_path="US00000000000A1.pdf",
        source_sha256="0" * 64,
        publication_number="US00000000000A1",
        source_language="en",
        page_count=10,
        pages=pages,
        full_text="",
        quality_status="accepted",
        ocr_page_count=0,
        unreadable_pages=(),
    )

    evidence = _pack_evidence(extraction, mode="claims", max_chars=24_000)

    assert "PDF p.1" in evidence
    assert "PDF p.10" in evidence
    assert "TERMINAL_CLAIM_MARKER" in evidence
    assert len(evidence) <= 24_000


def test_numeric_parity_handles_ranges_metric_prefixes_and_word_zero():
    assert _numeric_values("15×10⁴-16×10⁴") == _numeric_values(
        "15×10⁴～16×10⁴"
    )
    assert _numeric_values("M300%") == _numeric_values("300% modulus")
    assert _numeric_values("zero to 40 phr") == _numeric_values("0 至 40 phr")
    assert _numeric_values("the difference is null") == _numeric_values(
        "差值为零"
    )

    facts = deepcopy(_facts())
    facts["technical_solution_zh"] = "含 0 至 40 phr 的附加弹性体。[PDF p.1]"
    facts["technical_solution_en"] = (
        "Contains zero to 40 phr of an additional elastomer. [PDF p.1]"
    )
    assert validate_fact_bundle(facts, page_count=21).ok


def test_language_neutral_tan_delta_metric_gets_chinese_label():
    facts = deepcopy(_facts())
    facts["key_results"][0]["metric"] = "0°C tan δ"
    facts["key_results"][0]["metric_zh"] = "0°C tan δ"
    facts["key_results"][0]["metric_en"] = "0°C tan δ"

    normalized = _normalize_localized_fact_terms(facts)

    assert normalized["key_results"][0]["metric_zh"] == "损耗因子（0°C tan δ）"
    assert validate_fact_bundle(normalized, page_count=21).ok


def test_english_summary_rejects_cjk_body_content():
    summary_en = render_summary(_facts(), visible_id="Patent-001", locale="en")
    contaminated = summary_en + "\n中文申请人\n"

    validation = validate_summary_markdown(
        contaminated,
        locale="en",
        page_count=21,
        visible_id="Patent-001",
    )

    assert not validation.ok
    assert "chinese_text_in_english_summary" in validation.errors
