from __future__ import annotations

from pathlib import Path

from scripts.qa_engine import clean_synthesis_placeholders, select_synthesis_answer
from scripts.models import SampleSummary
from scripts.synthesis.citation_validator import CitationValidator
from scripts.utils.prompt_templates import SYNTHESIS_SYSTEM_PROMPT


def test_supported_generated_synthesis_is_not_replaced_by_empty_fixed_report() -> None:
    generated = """## 直接回答

采用白炭黑官能化 SSBR，并配合 TESPT，可改善分散与湿抓性能。

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|---|---|---|
| 推荐官能团 | 白炭黑官能化 | 中 |

## 关键数据支持

- 文献证据表明该路线能够降低 Payne 效应。
"""
    sparse_pool = {
        "items": [
            {
                "evidence_id": "ev-filler",
                "evidence_categories": ["filler_coupling"],
                "evidence_text": "TESPT was used to improve silica dispersion.",
            }
        ]
    }

    selected = select_synthesis_answer(
        generated,
        {"status": "sufficient"},
        sparse_pool,
        locale="zh",
    )

    assert selected == generated.strip()
    assert "暂无可支持的官能团推荐" not in selected
    assert "直接回答" in selected
    assert "关键数据支持" in selected


def test_empty_generated_synthesis_uses_evidence_boundary_fallback() -> None:
    selected = select_synthesis_answer(
        "   ",
        {"status": "partial"},
        {"items": []},
        locale="zh",
    )

    assert "推荐方向与证据边界" in selected
    assert "当前证据不足以形成确定性结论" in selected


def test_english_supported_generated_synthesis_is_preserved() -> None:
    generated = """## Direct Answer

Functionalized SSBR with TESPT is the supported direction.

## Recommended Scheme

Use the evidence-backed modification route.

## Key Data Support

- The retrieved literature reports improved silica dispersion.
"""

    selected = select_synthesis_answer(
        generated,
        {"status": "sufficient"},
        {"items": []},
        locale="en",
    )

    assert selected == generated.strip()
    assert "Direct Answer" in selected
    assert "Key Data Support" in selected


def test_synthesis_engine_uses_selector_instead_of_unconditional_report_override() -> None:
    root = Path(__file__).resolve().parents[1]
    source = (root / "scripts" / "qa_engine.py").read_text(encoding="utf-8")
    synthesis = source.split("def _synthesize_v2", 1)[1].split(
        "def _design_formula_v2", 1
    )[0]

    assert "select_synthesis_answer(" in synthesis
    assert "answer_text = recommendation_evidence_report(" not in synthesis


def test_unknown_functional_group_is_not_exposed_as_a_user_citation_label() -> None:
    sample = SampleSummary(
        sample_id="sample-1",
        functional_group="未知官能团",
        functionalization_degree="-",
        reagent="-",
        method="-",
        first_author="Zhang X",
        document_title="SSBR/silica interface study",
    )

    label = CitationValidator()._generate_inline_ref(sample, 2)

    assert "未知官能团" not in label
    assert "SSBR/silica interface study" in label
    assert "Zhang X" in label


def test_synthesis_prompt_requires_complete_and_actionable_target_coverage() -> None:
    assert "逐项回应用户问题中的每个性能目标" in SYNTHESIS_SYSTEM_PROMPT
    assert "不得输出“未知官能团”" in SYNTHESIS_SYSTEM_PROMPT
    assert "至少列出 2 条" in SYNTHESIS_SYSTEM_PROMPT


def test_repeated_internal_material_placeholders_are_collapsed_and_made_readable() -> None:
    zh = clean_synthesis_placeholders(
        "例如所引SSBR材料、所引SSBR材料和所引SSBR材料可改善分散。",
        locale="zh",
    )
    en = clean_synthesis_placeholders(
        "The cited SSBR material, the cited SSBR material, and the cited SSBR material improve dispersion.",
        locale="en",
    )

    assert zh.count("相关文献所述官能化 SSBR") == 1
    assert "所引SSBR材料" not in zh
    assert en.lower().count("functionalized ssbr reported in the cited literature") == 1
    assert "the cited SSBR material" not in en.lower()
