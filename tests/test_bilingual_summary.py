from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml


def _front_matter(markdown: str) -> dict:
    front = markdown.split("---", 2)[1]
    return yaml.safe_load(front) or {}


def _chinese_summary(extra: str = "") -> str:
    return f"""---
title: 白炭黑与SSBR界面相容性研究
language: zh-CN
doi: 10.1039/C8RA00572A
journal_name: RSC Advances
---

# SSBR-UP-ABC123 综合档案

## 一句话总结

该研究通过分子动力学和实验方法评价白炭黑填充SSBR的界面相容性，拉伸强度为 21.2 MPa。

## 关键性能指标

| 指标 | 数值 | 单位 |
|---|---:|---|
| 拉伸强度 | 21.2 | MPa |

- DOI: `10.1039/C8RA00572A`
{extra}
"""


def _fake_localizer(text: str, target_language: str, model: str) -> str:
    assert model == "test-model"
    if target_language == "zh":
        return text
    replacements = {
        "白炭黑与SSBR界面相容性研究": "Interfacial Compatibility between Silica and SSBR",
        "综合档案": "Comprehensive Record",
        "一句话总结": "One-sentence Summary",
        "该研究通过分子动力学和实验方法评价白炭黑填充SSBR的界面相容性，拉伸强度为": (
            "This study evaluates the interfacial compatibility of silica-filled SSBR using "
            "molecular dynamics and experiments; the tensile strength is"
        ),
        "关键性能指标": "Key Performance Metrics",
        "指标": "Metric",
        "数值": "Value",
        "单位": "Unit",
        "拉伸强度": "Tensile strength",
        "新增说明：该结果需要复核。": "Additional note: this result requires verification.",
    }
    output = text
    for source, target in replacements.items():
        output = output.replace(source, target)
    return output


def test_bilingual_projection_generates_distinct_valid_locale_assets() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    projection = build_bilingual_projection(
        _chinese_summary(),
        model="test-model",
        localizer=_fake_localizer,
    )

    assert projection.summary_zh != projection.summary_en
    assert _front_matter(projection.summary_zh)["language"] == "zh-CN"
    assert _front_matter(projection.summary_en)["language"] == "en"
    assert _front_matter(projection.summary_zh)["title"] == "白炭黑与SSBR界面相容性研究"
    assert _front_matter(projection.summary_en)["title"] == "Interfacial Compatibility between Silica and SSBR"
    assert _front_matter(projection.summary_zh)["journal_name"] == "RSC Advances"
    assert _front_matter(projection.summary_en)["journal_name"] == "RSC Advances"
    assert "白炭黑" not in projection.summary_en
    assert "10.1039/C8RA00572A" in projection.summary_en
    assert "21.2 MPa" in projection.summary_en
    assert projection.validation["stable_tokens_preserved"] is True
    assert projection.validation["markdown_structure_preserved"] is True


def test_stable_measurements_ignore_locale_only_unit_spacing() -> None:
    from scripts.bilingual_summary import _stable_tokens

    assert _stable_tokens("The dosage was 2phr.") == _stable_tokens(
        "The dosage was 2 phr."
    )


def test_stable_measurements_keep_sign_separated_by_line_wrap() -> None:
    from scripts.bilingual_summary import _stable_tokens

    assert _stable_tokens("AMR5+\n4%") == _stable_tokens("AMR5 +4%")


def test_english_projection_normalizes_cjk_only_punctuation() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    def localizer(text: str, target_language: str, model: str) -> str:
        localized = _fake_localizer(text, target_language, model)
        return re.sub(
            r"# (SSBR-UP-ABC123|SSBRKEEP\d{6}TOKEN) Comprehensive Record",
            r"# \1：Comprehensive Record",
            localized,
        )

    projection = build_bilingual_projection(
        _chinese_summary(),
        model="test-model",
        localizer=localizer,
    )

    assert "SSBR-UP-ABC123:Comprehensive Record" in projection.summary_en
    assert "：" not in projection.summary_en


def test_bilingual_projection_rejects_untranslated_english_output() -> None:
    from scripts.bilingual_summary import BilingualSummaryError, build_bilingual_projection

    def untranslated(text: str, target_language: str, model: str) -> str:
        return text

    with pytest.raises(BilingualSummaryError, match="English .*contains Chinese"):
        build_bilingual_projection(
            _chinese_summary(),
            model="test-model",
            localizer=untranslated,
        )


def test_draft_projection_is_reused_until_source_markdown_changes(tmp_path: Path) -> None:
    from scripts.bilingual_summary import ensure_bilingual_draft

    calls: list[tuple[str, str]] = []

    def counting_localizer(text: str, target_language: str, model: str) -> str:
        calls.append((target_language, text))
        return _fake_localizer(text, target_language, model)

    source_dir = tmp_path / "draft"
    source_dir.mkdir()
    markdown = _chinese_summary()

    first = ensure_bilingual_draft(
        markdown,
        source_dir=source_dir,
        model="test-model",
        localizer=counting_localizer,
    )
    first_call_count = len(calls)
    assert first.reused is False
    assert first_call_count > 0

    second = ensure_bilingual_draft(
        markdown,
        source_dir=source_dir,
        model="test-model",
        localizer=counting_localizer,
    )
    assert second.reused is True
    assert len(calls) == first_call_count

    changed = ensure_bilingual_draft(
        _chinese_summary("\n新增说明：该结果需要复核。"),
        source_dir=source_dir,
        model="test-model",
        localizer=counting_localizer,
    )
    assert changed.reused is False
    assert len(calls) > first_call_count
    manifest = json.loads((source_dir / "bilingual_projection.json").read_text(encoding="utf-8"))
    assert manifest["source_summary_sha256"] == changed.source_summary_sha256
    assert (source_dir / "summary_zh.md").read_text(encoding="utf-8") == changed.summary_zh
    assert (source_dir / "summary_en.md").read_text(encoding="utf-8") == changed.summary_en


def test_bilingual_projection_prevents_localizer_from_losing_evidence_token() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    def loses_measurement(text: str, target_language: str, model: str) -> str:
        return _fake_localizer(text, target_language, model).replace("21.2 MPa", "MPa")

    projection = build_bilingual_projection(
        _chinese_summary(),
        model="test-model",
        localizer=loses_measurement,
    )

    assert projection.summary_zh.count("21.2 MPa") == 1
    assert projection.summary_en.count("21.2 MPa") == 1
    assert projection.validation["stable_tokens_preserved"] is True


def test_bilingual_projection_protects_repeated_signed_measurements() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    source = _chinese_summary("\n该指标分别提高 +5% 和 +5%。")

    def tries_to_drop_plus_sign(text: str, target_language: str, model: str) -> str:
        if target_language == "en":
            text = text.replace("该指标分别提高 ", "The metric increased by ")
            text = text.replace(" 和 ", " and ")
        output = _fake_localizer(text, target_language, model)
        return output.replace("+5%", "5%")

    projection = build_bilingual_projection(
        source,
        model="test-model",
        localizer=tries_to_drop_plus_sign,
    )

    assert projection.summary_zh.count("+5%") == 2
    assert projection.summary_en.count("+5%") == 2
    assert projection.validation["stable_tokens_preserved"] is True


def test_bilingual_projection_rejects_missing_protected_marker() -> None:
    from scripts.bilingual_summary import BilingualSummaryError, build_bilingual_projection

    def drops_marker(text: str, target_language: str, model: str) -> str:
        localized = _fake_localizer(text, target_language, model)
        return re.sub(
            r"SSBR(?:KEEP\d{6}TOKEN|SAFE\d{6}EVIDENCE|LOCK\d{6}VALUE)",
            "",
            localized,
            count=1,
        )

    with pytest.raises(BilingualSummaryError, match="protected evidence token"):
        build_bilingual_projection(
            _chinese_summary(),
            model="test-model",
            localizer=drops_marker,
        )


def test_bilingual_projection_retries_with_a_new_marker_namespace() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    marker_namespaces: list[str] = []

    def drops_only_first_namespace(text: str, target_language: str, model: str) -> str:
        localized = _fake_localizer(text, target_language, model)
        if "SSBRKEEP" in text:
            marker_namespaces.append("keep")
            return re.sub(r"SSBRKEEP\d{6}TOKEN", "", localized, count=1)
        if "SSBRSAFE" in text:
            marker_namespaces.append("safe")
        return localized

    projection = build_bilingual_projection(
        _chinese_summary(),
        model="test-model",
        localizer=drops_only_first_namespace,
    )

    assert marker_namespaces == ["keep", "safe"]
    assert projection.validation["stable_tokens_preserved"] is True


def test_bilingual_projection_retries_when_restored_candidate_changes_unit() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    source = _chinese_summary("\n玻璃态橡胶层厚度为1纳米。")
    marker_namespaces: list[str] = []

    def changes_unit_only_on_first_namespace(text: str, target_language: str, model: str) -> str:
        if target_language == "en":
            text = text.replace("玻璃态橡胶层厚度为", "The glassy rubber layer is ")
            if "SSBRKEEP" in text:
                marker_namespaces.append("keep")
                text = text.replace("纳米。", " μm thick.")
            elif "SSBRSAFE" in text:
                marker_namespaces.append("safe")
                text = text.replace("纳米。", " nm thick.")
        return _fake_localizer(text, target_language, model)

    projection = build_bilingual_projection(
        source,
        model="test-model",
        localizer=changes_unit_only_on_first_namespace,
    )

    assert marker_namespaces == ["keep", "safe"]
    assert "1 nm" in projection.summary_en
    assert "1 μm" not in projection.summary_en
    assert projection.validation["stable_tokens_preserved"] is True


def test_english_projection_uses_embedded_full_english_title() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    title_zh = (
        "溶液机械化学法制备低表面能SSBR@FA杂化填料及其对改性FA/SBR复合材料力学强度的增强"
        "（Preparation of Low-Surface-Energy SSBR@FA Hybrid Fillers via Solution "
        "Mechanochemical Approach and Its Enhancement in Mechanical Strength on the Modified "
        "FA/SBR Composites）"
    )
    title_en = (
        "Preparation of Low-Surface-Energy SSBR@FA Hybrid Fillers via Solution Mechanochemical "
        "Approach and Its Enhancement in Mechanical Strength on the Modified FA/SBR Composites"
    )
    source = _chinese_summary().replace("title: 白炭黑与SSBR界面相容性研究", f"title: {title_zh}", 1)

    def body_only_localizer(text: str, target_language: str, model: str) -> str:
        if text.startswith(f"# {title_zh}"):
            raise AssertionError("A complete embedded English title must not be translated again")
        return _fake_localizer(text, target_language, model)

    projection = build_bilingual_projection(
        source,
        model="test-model",
        localizer=body_only_localizer,
    )

    assert projection.title_en == title_en
    assert _front_matter(projection.summary_en)["title"] == title_en


def test_short_parenthetical_acronym_is_not_treated_as_full_english_title() -> None:
    from scripts.bilingual_summary import BilingualSummaryError, build_bilingual_projection

    source = _chinese_summary().replace(
        "title: 白炭黑与SSBR界面相容性研究",
        "title: 白炭黑界面相容性研究（SSBR）",
        1,
    )

    def leaves_title_untranslated(text: str, target_language: str, model: str) -> str:
        if text.startswith("# 白炭黑界面相容性研究（SSBR）"):
            return text
        return _fake_localizer(text, target_language, model)

    with pytest.raises(BilingualSummaryError, match="English title or author still contains Chinese text"):
        build_bilingual_projection(
            source,
            model="test-model",
            localizer=leaves_title_untranslated,
        )


def test_evidence_gate_handles_units_adjacent_to_chinese_text() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    source = _chinese_summary(
        "\n5 phr含量在60°C下测试，100%定伸应力保持稳定。"
    )

    def localized(text: str, target_language: str, model: str) -> str:
        if target_language == "en":
            text = text.replace("含量在", " content was tested at ")
            text = text.replace("下测试，", ", and the ")
            text = text.replace("定伸应力保持稳定。", " modulus remained stable.")
        output = _fake_localizer(text, target_language, model)
        return output

    projection = build_bilingual_projection(
        source,
        model="test-model",
        localizer=localized,
    )
    assert projection.validation["stable_tokens_preserved"] is True


def test_evidence_gate_canonicalizes_chinese_and_english_length_units() -> None:
    from scripts.bilingual_summary import build_bilingual_projection

    source = _chinese_summary("\n玻璃态橡胶层厚度为1纳米，粒子间距为1-2纳米。")

    def localized(text: str, target_language: str, model: str) -> str:
        if target_language == "en":
            text = text.replace("玻璃态橡胶层厚度为", "The glassy rubber layer is ")
            text = text.replace("纳米，粒子间距为", " nm thick, and the particle spacing is ")
            text = text.replace("纳米。", " nm.")
        return _fake_localizer(text, target_language, model)

    projection = build_bilingual_projection(
        source,
        model="test-model",
        localizer=localized,
    )

    assert "1纳米" in projection.summary_zh
    assert "1 nm" in projection.summary_en
    assert "1-2纳米" in projection.summary_zh
    assert "1-2 nm" in projection.summary_en
    assert projection.validation["stable_tokens_preserved"] is True
