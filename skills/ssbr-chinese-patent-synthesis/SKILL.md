---
name: ssbr-chinese-patent-synthesis
description: 从中文或英文专利 PDF 生成 SSBR 专利的中文证据归纳。适用于专利上传、扫描件 OCR、公开（公告）号与申请人/发明人解析、权利要求/实施例/量化结果提取，以及生成带 PDF 页码证据的中文数据库摘要。
---

# SSBR 中文专利归纳

## 目标

把专利 PDF 转换为可检索、可核验的中文规范档案。每个技术限定、配方、工艺参数和量化结论都必须回到原 PDF 页码；不得把摘要宣传语当作实验结论，也不得扩大权利要求范围。

## 工作流

1. 执行逐页抽取：

   `python scripts/extract_patent.py <patent.pdf> --output <workdir> --language-hint zh --copy-source`

2. 检查命令输出与 `extraction.json`：

   - `quality_status` 必须为 `accepted`。
   - `unreadable_pages` 必须为空。
   - OCR 页面应保留原 PDF 页码。
   - 公开（公告）号必须与源文件和首页一致。

3. 生成双语事实包和中文规范摘要：

   `python scripts/summarize_patent.py <patent.pdf> --output <workdir> --visible-id Patent-001 --language-hint zh`

4. 阅读 `references/schema.md`，逐项复核 `facts.json`、`summary_zh.md` 和 `summary_en.md`。

5. 验证中文摘要：

   `python scripts/validate_summary.py <workdir>/summary_zh.md --locale zh --page-count <N> --visible-id Patent-001`

6. 只有提取、事实包、双语一致性和 Markdown 验证全部通过，才允许提交正式库。

## 证据规则

- 引用固定写作 `[PDF p.N]`，N 是 PDF 文件页码，不是印刷页码。
- 每个独立权利要求单独归纳主题与必要限定。
- 从属权利要求的附加限定不得写成最宽独立权利要求的必要条件。
- 实施例、对比例、表格结果必须标明来源页。
- 数值、范围、正负号、百分比、单位、样品名和配方代号原样保留。
- OCR 不确定字符不可猜测；保留“不可靠提取”并回到页图复核。
- 未给出的申请号、日期、申请人、分类号或实验结果用空值，不通过常识补齐。

## 中文写作规则

- 面向用户的叙述使用简体中文。
- 专利号、申请号、化学式、SMILES、样品名、单位和必要英文缩写保留原文。
- “发明声称”“权利要求限定”“实施例显示”必须明确区分。
- 不给出法律有效性、侵权或自由实施结论；本技能只做技术证据归纳。

## 输出

- `source.pdf`
- `extraction.json`
- `full_text.md`
- `facts.json`
- `summary.md`（与中文摘要一致）
- `summary_zh.md`
- `summary_en.md`
- `validation.json`

## 失败条件

出现以下任一情况时停止正式入库并报告：

- 页面 OCR 后仍不可读；
- 公开（公告）号或标题无法确定；
- 独立权利要求没有可定位证据；
- 量化结论没有页码；
- 中英文摘要的数字、单位、结论方向或保护范围不一致；
- 摘要中存在占位符、内部提示词或无来源推断。
