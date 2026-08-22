from types import SimpleNamespace

from scripts.rag_v2.presentation import (
    build_confidence_profile,
    contains_internal_identifier,
    deduplicate_evidence,
    localize_term,
    readable_reference,
    render_user_report,
    render_user_citations,
    render_confidence_profile,
    render_evidence_status,
    relevance_level_label,
    safe_user_text,
    safe_user_markdown,
)


def _item(**overrides):
    base = {
        "evidence_id": "ev-4170adea33fbf7a8",
        "qualified_id": "EXT-5F2974759C9C",
        "citation_key": "EXT-5F2974759C9C",
        "source_type": "thesis",
        "metric_name": "payne_effect",
        "page": "63",
        "evidence_text": "ENR-51 reduced the Payne effect in the reported SSBR/silica system.",
        "metadata": {
            "document_title": "Epoxidized SSBR/silica interactions",
            "author": "Li Ming",
            "year": "2022",
            "institution": "Qingdao University of Science and Technology",
        },
    }
    base.update(overrides)
    return SimpleNamespace(**base)


def test_canonical_terms_are_localized_and_unknown_keys_do_not_leak():
    assert localize_term("payne_effect", "zh", kind="metric") == "Payne效应"
    assert localize_term("functionalization:hydroxyl", "zh", kind="entity") == "羟基官能化"
    assert localize_term("functionalization:epoxy", "en", kind="entity") == "Epoxy functionalization"
    assert localize_term("time", "zh", kind="metric", context="curing") == "硫化时间"
    assert localize_term("time", "en", kind="metric", context="testing") == "Test time"
    assert localize_term("unmapped_backend_enum", "zh", kind="metric") == "其他证据维度"
    assert localize_term("unmapped_backend_enum", "en", kind="metric") == "Other evidence dimension"


def test_readable_reference_uses_metadata_and_never_internal_ids():
    zh = readable_reference(_item(), locale="zh")
    en = readable_reference(_item(), locale="en")

    assert "Epoxidized SSBR/silica interactions" in zh
    assert "Li Ming" in zh and "2022" in zh and "第63页" in zh
    assert "Thesis" in en and "p. 63" in en
    assert not contains_internal_identifier(zh)
    assert not contains_internal_identifier(en)


def test_missing_metadata_has_localized_readable_fallback():
    item = _item(metadata={}, page="p. 9")
    zh = readable_reference(item, locale="zh")
    en = readable_reference(item, locale="en")

    assert "题名暂缺" in zh and "第9页" in zh
    assert "Title unavailable" in en and "p. 9" in en
    assert not contains_internal_identifier(zh + en)


def test_internal_citations_are_replaced_after_validation():
    item = _item()
    text = (
        "该结论由相关体系支持 [EXT-5F2974759C9C, ev-4170adea33fbf7a8]，"
        "且同一证据再次出现 [ev-4170adea33fbf7a8]。"
    )
    rendered = render_user_citations(text, [item], locale="zh")

    assert "Epoxidized SSBR/silica interactions" in rendered
    assert not contains_internal_identifier(rendered)
    assert "[" not in rendered


def test_duplicate_document_page_excerpt_is_shown_once():
    first = _item()
    second = _item(evidence_id="ev-other", qualified_id="EXT-OTHER")
    third = _item(
        evidence_id="ev-third",
        page="82",
        evidence_text="A different supported conclusion was reported.",
    )

    unique = deduplicate_evidence([first, second, third])

    assert len(unique) == 2


def test_safe_user_text_cleans_artifacts_and_internal_identifiers():
    raw = "&lt;b&gt;结论&lt;/b&gt; **直接证据** {'chunk_id': 'abc'} [ev-deadbeef] EXT-AABBCC"
    cleaned = safe_user_text(raw, locale="zh")

    assert "结论" in cleaned
    assert "&lt;" not in cleaned
    assert "chunk_id" not in cleaned
    assert "**" not in cleaned and "直接证据" in cleaned
    assert not contains_internal_identifier(cleaned)


def test_safe_user_markdown_preserves_structure_and_removes_database_ids():
    raw = "# SSBR-901 综合档案\n\n- Evidence [ev-deadbeef]\n- Source EXT-AABBCC"
    cleaned = safe_user_markdown(raw, locale="zh")

    assert cleaned.startswith("# 综合档案")
    assert "\n\n- Evidence" in cleaned
    assert not contains_internal_identifier(cleaned)


def test_safe_user_markdown_preserves_poss_ssbr_poss_chemical_name():
    raw = "POSS-SSBR-POSS improves the silica interface; SSBR-901 is an internal sample."

    cleaned = safe_user_markdown(raw, locale="en")

    assert "POSS-SSBR-POSS" in cleaned
    assert "SSBR-901" not in cleaned
    assert not contains_internal_identifier(cleaned)


def test_safe_user_markdown_preserves_public_thesis_id_and_hides_internal_one():
    raw = "### THESIS-035\n### THESIS-FDB583170EF8"

    cleaned = safe_user_markdown(raw, locale="en")

    assert "### THESIS-035" in cleaned
    assert "THESIS-FDB583170EF8" not in cleaned
    assert cleaned.endswith("###")


def test_safe_user_markdown_removes_source_paths_orphan_markup_and_raw_evidence_levels():
    raw = "**SSBR-MUA** candidate\nPath: main/sample.md\nSample ID: SSBR-901\nConfidence: L1 (0.95)"
    cleaned = safe_user_markdown(raw, locale="zh")

    assert "****" not in cleaned
    assert "Path:" not in cleaned and "Sample ID:" not in cleaned
    assert "L1" not in cleaned and "高（直接报告）" in cleaned
    assert not contains_internal_identifier(cleaned)


def test_confidence_requires_relevance_strength_and_coverage_for_high_level():
    evidence = [
        _item(
            score_breakdown={"final_score": 0.88},
            numeric_evidence_eligible=True,
            value="0.10",
            unit="dimensionless",
            condition="60°C, 7% strain",
            material_system="SSBR/silica",
            condition_signature="temperature=60c|strain=7%",
            evidence_categories=["performance_metrics"],
        )
    ]
    report = {
        "status": "sufficient",
        "output_mode": "evidence_formula",
        "coverage": {"ratio": 1.0},
    }

    profile = build_confidence_profile({"items": evidence}, report)

    assert profile["literature_relevance"]["level"] == "high"
    assert profile["evidence_strength"]["level"] == "high"
    assert profile["conclusion_confidence"]["level"] == "high"


def test_low_direct_relevance_with_mechanism_consensus_is_explained_not_high():
    evidence = [
        _item(
            evidence_id=f"ev-mechanism-{index}",
            page=str(60 + index),
            evidence_text=f"Mechanism evidence {index} supports polymer-filler interaction.",
            score_breakdown={"final_score": 0.38},
            numeric_evidence_eligible=False,
            evidence_categories=["mechanism"],
            material_system="SSBR/silica",
        )
        for index in range(3)
    ]
    report = {"status": "sufficient", "coverage": {"ratio": 0.75}}

    profile = build_confidence_profile({"items": evidence}, report)
    rendered = render_confidence_profile(profile, locale="zh")

    assert profile["literature_relevance"]["level"] == "low"
    assert profile["mechanism_consistency"]["level"] == "high"
    assert profile["conclusion_confidence"]["level"] != "high"
    assert "文献直接相关度" in rendered and "机理一致性" in rendered


def test_one_sided_comparison_caps_conclusion_confidence():
    evidence = [
        _item(
            score_breakdown={"final_score": 0.95},
            numeric_evidence_eligible=True,
            value="18",
            unit="MPa",
            condition="25°C",
            condition_signature="temperature=25c",
            material_system="SSBR/silica",
            evidence_categories=["performance_metrics"],
        )
    ]
    report = {
        "status": "partial",
        "output_mode": "one_sided_comparison",
        "coverage": {"ratio": 0.5},
    }

    profile = build_confidence_profile({"items": evidence}, report)

    assert profile["conclusion_confidence"]["level"] != "high"
    assert profile["conclusion_confidence"]["score"] <= 0.59
    assert "one_sided_evidence" in profile["caps_applied"]


def test_evidence_status_localizes_modes_missing_requirements_and_warnings():
    report = {
        "status": "partial",
        "output_mode": "one_sided_comparison",
        "coverage": {
            "covered_count": 1,
            "required_count": 2,
            "missing": ["functionalization:hydroxyl", "structure_modification"],
        },
        "warnings": ["Conflicting values are limited to metric/context scope: payne_effect."],
    }

    zh = render_evidence_status(report, locale="zh")
    en = render_evidence_status(report, locale="en")

    assert "单侧证据对比" in zh and "羟基官能化" in zh and "结构改性" in zh
    assert "局部指标存在冲突" in zh
    assert "one_sided_comparison" not in zh and "payne_effect" not in zh
    assert "One-sided evidence comparison" in en
    assert not any("\u4e00" <= char <= "\u9fff" for char in en)


def test_relevance_level_is_distinct_from_answer_confidence():
    assert relevance_level_label(0.82, "zh") == "高相关"
    assert relevance_level_label(0.61, "en") == "Moderately relevant"
    assert relevance_level_label(0.31, "en") == "Low relevance"


def test_export_report_language_matches_selected_frontend_and_hides_ids():
    raw = "### Evidence Status\n\nPayne effect [EXT-AABBCC] ev-deadbeef"
    zh = render_user_report(raw, locale="zh", report_kind="comparison")
    en = render_user_report(raw, locale="en", report_kind="comparison")

    assert zh.startswith("# SSBR 官能化方案对比报告")
    assert en.startswith("# SSBR Functionalization Comparison Report")
    assert not any("\u4e00" <= char <= "\u9fff" for char in en)
    assert not contains_internal_identifier(zh + en)
