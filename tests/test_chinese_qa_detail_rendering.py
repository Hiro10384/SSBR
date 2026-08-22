from __future__ import annotations

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from demo.data_formatter import FriendlyResult, format_detail_as_markdown


def _result(raw_summary: str, *, source_type: str = "thesis") -> FriendlyResult:
    return FriendlyResult(
        index=1,
        functional_group="TESPT/Si69偶联策略",
        reagent="未知",
        degree="按文献实验体系",
        match_level="高",
        summary="研究白炭黑分散剂对 SSBR 的影响。",
        key_features=[],
        metrics={},
        application=[],
        source="未知来源",
        recommendation="",
        _internal_id="Thesis-029",
        source_type=source_type,
        source_label="中文学位论文库",
        document_title="白炭黑分散剂在溶聚丁苯橡胶中的应用研究",
        raw_summary=raw_summary,
    )


def test_chinese_detail_renders_complete_canonical_summary_without_fake_unknown_fields() -> None:
    summary = """---
internal_id: hidden
visible_id: Thesis-029
---
# 白炭黑分散剂在溶聚丁苯橡胶中的应用研究

## 一句话总结

研究 ZC、EBS、DS 三种分散剂对白炭黑填充 SSBR 的加工与分散性能影响。

## 论文信息

| 字段 | 内容 |
|---|---|
| 作者 | 白鹏翔 |
| 学校 | 青岛科技大学 |
| 年份 | 2020 |

## 实验体系

### SSBR/白炭黑/Si69 体系

| 性能或结构指标 | 样品/条件 | 数值或趋势 | 证据 |
|---|---|---|---|
| 填料分散性 | DS 2 份 | 提高白炭黑分散速率 | PDF p.54 |
"""

    detail = format_detail_as_markdown(_result(summary))

    assert "## 论文信息" in detail
    assert "| 作者 | 白鹏翔 |" in detail
    assert "## 实验体系" in detail
    assert "提高白炭黑分散速率" in detail
    assert "PDF p.54" in detail
    assert "未知来源" not in detail
    assert "官能化试剂" not in detail
    assert "按文献实验体系" not in detail


def test_chinese_detail_hides_migration_notes_but_keeps_page_evidence() -> None:
    summary = """# 白炭黑填充 SSBR 研究

## 扩展库定位

这是旧迁移过程说明，不属于文献证据。

## 文本质量与入库策略

这是内部解析质量说明。

## 文献信息

| 字段 | 内容 |
|---|---|
| 作者 | Aggarwal |

## 页面证据摘录

### PDF p.1

高分散性白炭黑用量为 0–108 phr，并讨论填料网络与粘弹性。
"""

    detail = format_detail_as_markdown(_result(summary, source_type="journal"))

    assert "扩展库定位" not in detail
    assert "文本质量与入库策略" not in detail
    assert "## 页面证据摘录" in detail
    assert "0–108 phr" in detail
