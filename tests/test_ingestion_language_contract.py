from __future__ import annotations

import json
import subprocess
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re

import pytest
import yaml

from scripts import literature_ingestion
from scripts.literature_ingestion import (
    _ensure_chinese_journal_facts,
    _journal_facts_need_chinese_repair,
    _render_journal_summary,
)
from scripts.validate_extended_summary import validate_content as validate_extended_content
from scripts.validate_journal_summary import validate_content as validate_journal_content


ENGLISH_ROOT = Path(__file__).resolve().parents[1].parent / "SSBR（英文版）"


def _load_module(path: Path, name: str):
    if not path.exists():
        pytest.skip(f"English SSBR project file not found: {path}")
    spec = spec_from_file_location(name, path)
    assert spec and spec.loader
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _journal_front_matter(language: str = "zh-CN") -> str:
    return f"""---
sample_id: SSBR-UP-LANG
knowledge_base: journal
language: {language}
polymer_type: SSBR
functionalization:
  type: unknown
data_completeness:
  mechanical: true
  dsc: false
  nmr: false
  tem: false
keywords:
  - SSBR
  - 白炭黑
created_at: 2026-07-10
updated_at: 2026-07-10
---
"""


def _journal_body(text: str) -> str:
    return f"""
# SSBR-UP-LANG 综合档案

## 一句话总结

{text}

## 研究亮点

- {text}

## 核心发现

### 1. 核心发现

{text}

## 改性机理

1. {text}

## 核心性能特点

{text}

## 关键性能指标

| 类别 | 指标 | 数值 | 单位 | 评价 |
|---|---|---|---|---|
| 力学 | 拉伸强度 | 18 | MPa | 待核验 |

## 文献来源

- **题名**: English source title may remain original
- **DOI**: 10.1000/example
"""


def test_chinese_journal_validator_rejects_english_upload_summary():
    english = (
        "This uploaded journal draft is written in English and explains silica dispersion, "
        "functionalized solution polymerized styrene butadiene rubber, Payne effect, DMA, "
        "mechanical reinforcement, and tread compound performance without translating the "
        "user-facing narrative into Simplified Chinese. "
    ) * 5

    report = validate_journal_content(_journal_front_matter("en") + _journal_body(english))

    assert not report.ok
    assert any("language must be 'zh-CN'" in error for error in report.errors)
    assert any("must use Simplified Chinese" in error for error in report.errors)


def test_chinese_journal_validator_accepts_chinese_summary_with_english_identifiers():
    chinese = (
        "该上传文献表明，官能化SSBR能够增强白炭黑界面作用，降低填料网络导致的Payne效应，"
        "并改善轮胎胎面相关的动态力学响应。DOI、SMILES、MPa和英文题名可保留原文，"
        "但面向用户的发现、机理和评价需要使用中文表达，便于中文用户复核和检索。"
    ) * 4

    report = validate_journal_content(_journal_front_matter("zh-CN") + _journal_body(chinese))

    assert report.ok, report.to_markdown()


def test_rendered_chinese_journal_summary_declares_zh_cn_language():
    source = {
        "source_pdf": "uploads/paper.pdf",
        "source_filename": "paper.pdf",
        "sha256": "a" * 64,
        "pdf_pages": 12,
        "quality_status": "good",
    }
    facts = {
        "title": "English Paper Title",
        "authors": "A. Author",
        "year": 2024,
        "doi": "10.1000/example",
        "one_sentence_summary": "该文献用于验证中文版上传归纳的语言契约。",
        "highlights": ["归纳叙述应为中文。"],
        "polymer_type": "SSBR",
        "functionalization": {"type": "unknown"},
        "filler_system": "白炭黑",
        "application": "绿色轮胎胎面",
        "key_findings": [{"title": "界面增强", "rating": "待核验", "description": "摘要叙述保持中文。"}],
        "mechanism": ["中文机理描述。"],
        "performance_rows": [{"category": "力学", "metric": "拉伸强度", "value": "18", "unit": "MPa", "rating": "待核验"}],
        "completeness": {"mechanical": True, "dsc": False, "nmr": False, "tem": False},
        "source_note": "自动抽取后需要人工复核。",
        "keywords": ["SSBR", "白炭黑"],
    }

    summary = _render_journal_summary(source, facts, "SSBR-UP-LANG")
    front_matter = re.match(r"\A---\s*\n(.*?)\n---", summary, flags=re.DOTALL)
    assert front_matter is not None
    metadata = yaml.safe_load(front_matter.group(1))

    assert metadata["language"] == "zh-CN"


def test_english_journal_facts_trigger_one_chinese_repair(monkeypatch):
    english_facts = {
        "title": "English Paper Title",
        "one_sentence_summary": "This study improves wet grip and rolling resistance in silica-filled SSBR compounds.",
        "highlights": ["The resin improves tensile strength and wet skid resistance."],
        "application": "Tire tread",
        "key_findings": [
            {
                "title": "Mechanical reinforcement",
                "rating": "High",
                "description": "The formulation increases tensile strength while preserving processability.",
            }
        ],
        "mechanism": ["The resin changes polymer mobility and dynamic mechanical behavior."],
        "performance_rows": [
            {"category": "Mechanical", "metric": "Tensile strength", "value": "18.8", "unit": "MPa", "rating": "High"}
        ],
        "source_note": "Automatically summarized from PDF evidence.",
        "keywords": ["wet grip", "rolling resistance", "tire tread"],
    }
    repaired_facts = {
        **english_facts,
        "one_sentence_summary": "本研究通过低聚树脂改善白炭黑填充SSBR胶料的湿地抓地力和滚动阻力。",
        "highlights": ["该树脂能够提高拉伸强度和抗湿滑性能。"],
        "application": "轮胎胎面",
        "key_findings": [
            {"title": "力学增强", "rating": "高", "description": "该配方提高拉伸强度，同时保持良好的加工性能。"}
        ],
        "mechanism": ["树脂改变聚合物链段运动和动态力学行为，从而调节胎面综合性能。"],
        "performance_rows": [
            {"category": "力学性能", "metric": "拉伸强度", "value": "18.8", "unit": "MPa", "rating": "高"}
        ],
        "source_note": "根据PDF页码证据自动归纳，关键数据需回到原文复核。",
        "keywords": ["湿地抓地力", "滚动阻力", "轮胎胎面"],
    }
    calls = []

    def fake_chat(system_prompt, user_prompt, model=None):
        calls.append((system_prompt, user_prompt, model))
        return repaired_facts

    monkeypatch.setattr(literature_ingestion, "_chat_json", fake_chat)

    result = _ensure_chinese_journal_facts(english_facts, model="test-model")

    assert _journal_facts_need_chinese_repair(english_facts)
    assert not _journal_facts_need_chinese_repair(result)
    assert result["performance_rows"][0]["value"] == "18.8"
    assert result["performance_rows"][0]["unit"] == "MPa"
    assert len(calls) == 1


def test_chinese_journal_facts_skip_repair(monkeypatch):
    facts = {
        "one_sentence_summary": "该文献研究官能化SSBR与白炭黑界面作用对轮胎胎面综合性能的影响。",
        "highlights": ["研究结果表明填料分散得到改善，拉伸强度和湿地抓地力同步提高。"],
        "application": "绿色轮胎胎面配方",
        "key_findings": [{"title": "界面增强", "rating": "高", "description": "官能团增强橡胶与白炭黑之间的相互作用。"}],
        "mechanism": ["界面作用限制填料聚集，并改善聚合物链段的动态响应。"],
        "source_note": "根据上传PDF证据自动归纳，数值应回到原文复核。",
        "keywords": ["官能化SSBR", "白炭黑", "湿地抓地力"],
    }

    def unexpected_chat(*_args, **_kwargs):
        raise AssertionError("Chinese facts must not trigger a repair call")

    monkeypatch.setattr(literature_ingestion, "_chat_json", unexpected_chat)

    assert _ensure_chinese_journal_facts(facts) is facts


def test_material_grade_metrics_do_not_trigger_chinese_repair(monkeypatch):
    facts = {
        "one_sentence_summary": "该研究比较不同橡胶牌号的玻璃化转变温度以及填料网络响应。",
        "highlights": ["实验结果为不同聚合物牌号的配方选择和性能比较提供依据。"],
        "application": "轮胎胎面",
        "key_findings": [
            {
                "title": "牌号差异",
                "rating": "高",
                "description": "不同聚合物牌号表现出清晰且可复核的玻璃化转变温度差异。",
            }
        ],
        "mechanism": ["聚合物微观结构差异会改变链段运动能力和动态力学响应。"],
        "performance_rows": [
            {"category": "玻璃化转变温度", "metric": "SSBR 3402", "value": "-62", "unit": "°C", "rating": "中"},
            {"category": "玻璃化转变温度", "metric": "BR CB24", "value": "-107", "unit": "°C", "rating": "中"},
            {"category": "水接触角", "metric": "SSBR@FA", "value": ">90", "unit": "°", "rating": "中"},
            {"category": "Payne效应", "metric": "ΔG' (kPa)", "value": "4340", "unit": "kPa", "rating": "高"},
            {"category": "Payne效应", "metric": "ΔG' (kPa) AMR5", "value": "4340", "unit": "kPa", "rating": "高"},
            {"category": "Payne效应", "metric": "ΔG' (kPa) AMR10", "value": "3700", "unit": "kPa", "rating": "高"},
            {"category": "Payne效应", "metric": "ΔG' (kPa) EPR5", "value": "未明确", "unit": "kPa", "rating": "中"},
            {
                "category": "Payne效应",
                "metric": "G' (kPa) S-ESSBR12/ENR18",
                "value": "1150",
                "unit": "kPa",
                "rating": "中",
            },
        ],
        "source_note": "结果根据上传PDF中的页码证据归纳，关键数据仍需回到原文复核。",
        "keywords": ["SSBR", "玻璃化转变温度", "材料牌号"],
    }

    def unexpected_chat(*_args, **_kwargs):
        raise AssertionError("Material grade identifiers must not trigger translation")

    monkeypatch.setattr(literature_ingestion, "_chat_json", unexpected_chat)

    assert literature_ingestion._journal_untranslated_paths(facts) == []
    assert _ensure_chinese_journal_facts(facts) is facts


def test_ordinary_english_metric_still_triggers_chinese_repair():
    facts = {
        "one_sentence_summary": "该研究比较不同橡胶牌号的力学性能和动态响应。",
        "highlights": ["实验结果为配方选择和性能比较提供依据。"],
        "application": "轮胎胎面",
        "mechanism": ["界面作用影响填料分散以及橡胶复合材料的宏观性能。"],
        "performance_rows": [
            {"category": "力学性能", "metric": "Tensile Strength (MPa)", "value": "18.8", "unit": "MPa", "rating": "高"},
            {
                "category": "力学性能",
                "metric": "Tensile Strength (MPa) Sample 5",
                "value": "19.1",
                "unit": "MPa",
                "rating": "高",
            },
        ],
        "source_note": "结果根据上传PDF中的页码证据归纳，关键数据仍需回到原文复核。",
        "keywords": ["SSBR", "力学性能", "填料分散"],
    }

    untranslated = literature_ingestion._journal_untranslated_paths(facts)

    assert "performance_rows[0].metric" in untranslated
    assert "performance_rows[1].metric" in untranslated


def test_chinese_repair_retries_language_quality_and_preserves_measurements(monkeypatch):
    facts = {
        "one_sentence_summary": "This study improves silica dispersion and wet grip in SSBR.",
        "highlights": ["The compound improves tire performance."],
        "application": "Tire tread",
        "key_findings": [
            {"title": "Wet grip", "rating": "High", "description": "Wet grip increases by 12.5%."}
        ],
        "mechanism": ["The functional group strengthens the polymer-silica interface."],
        "performance_rows": [
            {"category": "Mechanical", "metric": "Tensile strength", "value": "18.8", "unit": "MPa", "rating": "High"}
        ],
        "source_note": "Automatically summarized from PDF evidence.",
        "keywords": ["wet grip", "silica dispersion"],
        "doi": "10.1000/unchanged",
    }
    still_english = literature_ingestion._journal_language_projection(facts)
    chinese = {
        **still_english,
        "one_sentence_summary": "本研究通过增强聚合物与白炭黑界面作用，改善SSBR的填料分散和湿地抓地性能。",
        "highlights": ["该胶料能够改善轮胎胎面综合性能。"],
        "application": "轮胎胎面",
        "key_findings": [
            {"title": "湿地抓地", "rating": "高", "description": "湿地抓地性能提高12.5%。"}
        ],
        "mechanism": ["官能团增强聚合物与白炭黑界面作用，从而改善填料分散。"],
        "performance_rows": [
            {"category": "力学性能", "metric": "拉伸强度", "rating": "高"}
        ],
        "source_note": "根据PDF页码证据自动归纳，关键数据需要回到原文复核。",
        "keywords": ["湿地抓地", "白炭黑分散"],
    }
    replies = iter((still_english, chinese))
    monkeypatch.setenv("JOURNAL_CHINESE_REPAIR_ATTEMPTS", "2")
    monkeypatch.setattr(literature_ingestion, "_chat_json", lambda *_args, **_kwargs: next(replies))

    result = _ensure_chinese_journal_facts(facts)

    assert not _journal_facts_need_chinese_repair(result)
    assert result["performance_rows"][0]["value"] == "18.8"
    assert result["performance_rows"][0]["unit"] == "MPa"
    assert result["doi"] == "10.1000/unchanged"


def test_chat_json_switches_to_fallback_after_empty_final_response(monkeypatch):
    calls = []

    class FakeResponse:
        def __init__(self, body):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return json.dumps(self.body, ensure_ascii=False).encode("utf-8")

    def fake_urlopen(request, timeout):
        payload = json.loads(request.data.decode("utf-8"))
        calls.append((payload["model"], timeout))
        if payload["model"] == "primary-model":
            return FakeResponse({"choices": [{"finish_reason": "length", "message": {"content": ""}}]})
        return FakeResponse(
            {"choices": [{"finish_reason": "stop", "message": {"content": '{"摘要":"中文结果"}'}}]}
        )

    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://example.invalid/v1")
    monkeypatch.setenv("JOURNAL_LLM_MODEL", "primary-model")
    monkeypatch.setenv("JOURNAL_LLM_FALLBACK_MODEL", "fallback-model")
    monkeypatch.setenv("JOURNAL_LLM_MAX_ATTEMPTS", "1")
    monkeypatch.setattr(literature_ingestion.urllib.request, "urlopen", fake_urlopen)

    result = literature_ingestion._chat_json("system", "user")

    assert result == {"摘要": "中文结果"}
    assert [model for model, _timeout in calls] == ["primary-model", "fallback-model"]


def test_parse_chat_json_repairs_only_deterministic_json_syntax():
    response = {
        "choices": [
            {
                "finish_reason": "stop",
                "message": {
                    "content": r'{"title":"SSBR","source_note":"SiO\q evidence","highlights":["中文发现",],}'
                },
            }
        ]
    }

    facts = literature_ingestion._parse_chat_json(response)

    assert facts["title"] == "SSBR"
    assert facts["source_note"] == r"SiO\q evidence"
    assert facts["highlights"] == ["中文发现"]


def test_chat_json_uses_compact_retry_prompt_after_invalid_json(monkeypatch):
    payloads = []

    class FakeResponse:
        def __init__(self, content):
            self.content = content

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            body = {"choices": [{"finish_reason": "stop", "message": {"content": self.content}}]}
            return json.dumps(body, ensure_ascii=False).encode("utf-8")

    def fake_urlopen(request, timeout):
        payloads.append(json.loads(request.data.decode("utf-8")))
        return FakeResponse('{invalid') if len(payloads) == 1 else FakeResponse('{"摘要":"中文结果"}')

    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://example.invalid/v1")
    monkeypatch.setenv("JOURNAL_LLM_MODEL", "primary-model")
    monkeypatch.setenv("JOURNAL_LLM_MAX_ATTEMPTS", "2")
    monkeypatch.setenv("JOURNAL_LLM_RETRY_BACKOFF_SECONDS", "0")
    monkeypatch.setattr(literature_ingestion.urllib.request, "urlopen", fake_urlopen)

    result = literature_ingestion._chat_json("system", "original evidence")

    assert result == {"摘要": "中文结果"}
    assert "上一次响应不是可解析的完整JSON" in payloads[1]["messages"][1]["content"]
    assert payloads[1]["max_tokens"] > payloads[0]["max_tokens"]


def test_mixed_journal_facts_repair_english_table_and_metadata_fields():
    facts = {
        "one_sentence_summary": "该文献研究低聚树脂对白炭黑填充F-SSBR轮胎胎面性能的影响。",
        "highlights": ["低聚树脂能够提高湿地抓地力和耐磨性。"],
        "application": "Tire Treads",
        "functionalization": {"type": "Terminal Groups"},
        "key_findings": [{"title": "力学增强", "rating": "High", "description": "拉伸强度得到明显提升。"}],
        "mechanism": ["树脂改变链段运动，从而调节动态力学响应。"],
        "performance_rows": [
            {"category": "Static Mechanical", "metric": "Tensile Strength", "value": "18.8", "unit": "MPa", "rating": "High"}
        ],
        "source_note": "Automatically summarized from PDF evidence.",
        "keywords": ["F-SSBR", "Wet Skid Resistance", "滚动阻力"],
    }

    assert _journal_facts_need_chinese_repair(facts)


def test_known_journal_labels_are_localized_without_changing_evidence_values():
    facts = {
        "one_sentence_summary": "该研究比较不同官能化模式对白炭黑分散和轮胎胎面性能的影响。",
        "highlights": ["界面相互作用增强后，填料网络得到调节。"],
        "application": "Tire Treads",
        "mechanism": ["官能团与白炭黑表面形成相互作用。"],
        "source_note": "结论仅依据上传PDF中的页码证据。",
        "functionalization": {"type": "In-chain functionalization", "method": "Thiol-ene click reaction"},
        "key_findings": [{"title": "分散改善", "rating": "High", "description": "白炭黑分散得到改善。"}],
        "performance_rows": [
            {"category": "Wet Grip", "metric": "Rolling Resistance", "value": "21.2", "unit": "%", "rating": "Good"}
        ],
        "keywords": ["Silica", "SSBR"],
    }

    localized = literature_ingestion._normalize_journal_chinese_labels(facts)

    assert localized["application"] == "轮胎胎面"
    assert localized["functionalization"]["method"] == "巯基-烯点击反应"
    assert localized["performance_rows"][0]["value"] == "21.2"
    assert localized["performance_rows"][0]["unit"] == "%"


def _extended_front_matter(language: str = "zh-CN") -> str:
    return f"""---
document_id: EXT-LANG
knowledge_base: extended
source_type: extended
language: {language}
source_category: journal
title: English source title
source_pdf: uploads/paper.pdf
source_sha256: {"b" * 64}
pdf_pages: 8
text_quality: good
keywords:
  - SSBR
  - 扩展文献
created_at: 2026-07-10
updated_at: 2026-07-10
---
"""


def test_chinese_extended_validator_rejects_english_metadata_and_narrative():
    english = (
        "This extended-library summary is written for English readers and does not translate "
        "the user-facing positioning, source information, or ingestion strategy into Chinese. "
    ) * 5
    body = f"""
# English source title

## 扩展库定位

{english}

## 文献信息

{english}

## 文本质量与入库策略

{english}

## 页面证据摘录

### PDF p.1

Original evidence may be English.

## 检索关键词

- SSBR

## 来源

- 文件: uploads/paper.pdf
"""

    report = validate_extended_content(_extended_front_matter("en") + body)

    assert not report.ok
    assert any("language must be 'zh-CN'" in error for error in report.errors)
    assert any("must use Simplified Chinese" in error for error in report.errors)


def test_chinese_extended_validator_allows_english_raw_evidence_after_chinese_narrative():
    chinese = (
        "本文献作为扩展库资料，用于补充SSBR、白炭黑、填料分散和轮胎胎面配方相关检索覆盖面。"
        "叙述区保持中文，便于中文用户理解入库目的、文本质量和复核策略。"
    ) * 4
    body = f"""
# English source title

## 扩展库定位

{chinese}

## 文献信息

{chinese}

## 文本质量与入库策略

{chinese}

## 页面证据摘录

### PDF p.1

This is raw extracted evidence from the original English PDF. It can remain English because it is source evidence.

## 检索关键词

- SSBR
- 白炭黑

## 来源

- 文件: uploads/paper.pdf
"""

    report = validate_extended_content(_extended_front_matter("zh-CN") + body)

    assert report.ok, report.to_markdown()


def test_english_extended_validator_checks_narrative_before_raw_evidence():
    validator = _load_module(
        ENGLISH_ROOT / "scripts" / "validate_extended_summary.py",
        "english_validate_extended_summary_for_language_test",
    )
    chinese = (
        "本文献属于扩展库，叙述区仍然是中文，因此英文版系统不应允许该摘要进入英文知识库。"
        "即使后续页面证据摘录保留大量英文原文，也不能掩盖前面面向用户的中文摘要。"
    ) * 3
    markdown = f"""---
document_id: EXT-EN-LANG
knowledge_base: extended
source_type: extended
language: en
title: English source title
source_sha256: {"c" * 64}
keywords:
  - SSBR
---

# English source title

## 扩展库定位

{chinese}

## 文献信息

{chinese}

## 文本质量与入库策略

{chinese}

## 页面证据摘录

### PDF p.1

This raw English evidence is intentionally long enough to prove that evidence text must not dilute the narrative-language check.
""" + (" English evidence sentence." * 200)

    report = validator.validate_content(markdown)

    assert not report.ok
    assert any("Narrative sections" in error for error in report.errors)


def test_english_thesis_validator_rejects_chinese_body(tmp_path):
    script = ENGLISH_ROOT / "skills" / "ssbr-english-thesis-synthesis" / "scripts" / "validate_summary.py"
    if not script.exists():
        pytest.skip(f"English thesis validator not found: {script}")
    thesis_dir = tmp_path / "THESIS-EN-LANG"
    thesis_dir.mkdir()
    source = {
        "thesis_id": "THESIS-EN-LANG",
        "sha256": "d" * 64,
        "pdf_pages": 10,
        "quality_status": "good",
    }
    (thesis_dir / "source.json").write_text(json.dumps(source), encoding="utf-8")
    chinese = (
        "这一段中文正文用于验证英文版学位论文知识库不能接受中文摘要，"
        "即使YAML元数据声明language为en，也必须由正文语言校验拦截。"
    ) * 8
    summary = f"""---
thesis_id: THESIS-EN-LANG
knowledge_base: thesis
language: en
title: English Thesis Title
author: Test Author
institution: Test University
degree: Master
year: 2026
source_pdf: uploads/thesis.pdf
source_sha256: {"d" * 64}
pdf_pages: 10
text_quality: good
ssbr_relevance: low
research_system_count: 0
keywords:
  - SSBR
created_at: 2026-07-10
updated_at: 2026-07-10
---

# English Thesis Title

## One-Sentence Summary

{chinese}

## Thesis Information

{chinese}

## Research Scope And Problem

{chinese}

## Core Novelty

{chinese}

## Research Systems

{chinese}

## Cross-System Conclusions

{chinese}

## Knowledge For SSBR Recommendation

{chinese}

## Data Completeness And Extraction Limits

{chinese}

## Search Keywords

- SSBR

## Sources

- PDF p.1, L1
- PDF p.2, L2
- PDF p.3, L3
"""
    (thesis_dir / "summary.md").write_text(summary, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(script), str(thesis_dir / "summary.md")],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )

    assert result.returncode == 1
    assert "English thesis summaries must be English" in result.stdout
