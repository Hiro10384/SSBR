# 学位论文知识库 Schema

## YAML Front Matter

```yaml
---
thesis_id: "THESIS-0123456789AB"
knowledge_base: "thesis"
language: "zh-CN"
title: "论文题目"
author: "作者"
institution: "学校"
degree: "硕士"
discipline: "专业或学科"
advisor: "导师"
year: 2020
source_pdf: "E:/.../论文.pdf"
source_sha256: "64位哈希"
pdf_pages: 100
text_quality: "good"
ssbr_relevance: "high"
research_system_count: 2
keywords:
  - 溶聚丁苯橡胶
  - 白炭黑
created_at: "2026-06-11"
updated_at: "2026-06-11"
---
```

要求：

- 缺失元数据使用 `null`，不要猜测。
- `degree` 取 `硕士`、`博士` 或 `null`。
- `text_quality` 与 `source.json.quality_status` 一致。
- `ssbr_relevance` 取 `high`、`medium`、`low`。
- `source_sha256` 必须与 `source.json` 一致。

## Markdown 正文

```markdown
# {题目}

## 一句话总结

用 50-100 字说明研究对象、核心策略和主要价值。

## 论文信息

| 字段 | 内容 |
|---|---|
| 作者 | |
| 学校 | |
| 学位/专业 | |
| 导师 | |
| 年份 | |
| 原始文件 | |

## 研究范围与问题

说明论文解决的问题、研究边界，以及与 SSBR 的关系。附页码证据。

## 核心创新点

1. 创新点。`（PDF p.X，L2）`

## 实验体系

### SYS-01：体系名称

- **研究目的**：
- **基体与填料**：
- **改性/官能化路线**：
- **变量与对照**：
- **关键工艺条件**：
- **表征方法**：

#### 关键结果

| 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 |
|---|---|---|---|---|
| 拉伸强度 | | | | PDF p.X，表X-X，L1，reported |

#### 构效关系与机理

说明作者报告的机理；模型推断必须标记 `inferred`。

#### 应用价值与限制

说明适用场景、配方边界、可能代价和未验证事项。

## 跨体系结论

归纳不同章节之间一致或冲突的趋势，不抹平实验条件差异。

## 面向 SSBR 推荐的知识

- **可复用策略**：
- **适用条件**：
- **预期收益**：
- **潜在代价**：
- **不可外推范围**：

## 数据完整性与提取限制

| 项目 | 状态 | 说明 |
|---|---|---|
| 元数据 | 完整/部分/缺失 | |
| 配方与工艺 | 完整/部分/缺失 | |
| 力学性能 | 完整/部分/缺失 | |
| 动态性能 | 完整/部分/缺失 | |
| 结构表征 | 完整/部分/缺失 | |
| 形貌表征 | 完整/部分/缺失 | |

## 检索关键词

列出中文术语、英文缩写、材料名、官能团、性能指标和应用场景。

## 来源

- 原始 PDF：`绝对路径`
- SHA-256：`哈希`
- 页码口径：`PDF_PAGE`

---

*由 `ssbr-chinese-thesis-synthesis` 生成；格式版本 v1.0。*
```

## 证据书写规则

- 精确值：`23.4 MPa（PDF p.68，表4-5，L1，reported）`
- 区间估读：`约 0.10-0.12（PDF p.72，图4-9，L3，reported）`
- 派生值：`提升 18.2%（由 19.2 和 22.7 MPa 计算，PDF p.68，L1，derived）`
- 模型推断：`可能与界面作用增强有关（PDF p.70，L4，inferred）`

