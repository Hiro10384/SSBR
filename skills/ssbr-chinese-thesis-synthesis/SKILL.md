---
name: ssbr-chinese-thesis-synthesis
description: 从中文硕士或博士学位论文 PDF 中提取可溯源的 SSBR 研究信息，生成与期刊样本知识库分离的学位论文知识库档案。用于处理中文学位论文、长篇 PDF、论文级综述、章节级实验体系、多配方或多样品结果，以及需要页码证据、去重和质量检查的 SSBR 学位论文入库任务。
---

# SSBR 中文学位论文归纳

## 目标

将一篇中文学位论文整理为独立、可检索、可溯源的知识库档案。不要写入原期刊文献库 `dataset/interpretations/`；统一写入：

```text
Thesis/{thesis_id}/
├── source.json
├── extracted_text.md
└── summary.md
```

`source.json` 和 `extracted_text.md` 由脚本生成，`summary.md` 按本 skill 归纳。

## 与期刊样本库的边界

- 学位论文以“论文”为一级实体，以“实验体系/章节”为二级实体。
- 不要把一篇论文中的全部配方压缩成一个 SSBR 样本。
- 不要要求 DOI；学位论文优先记录作者、学校、学位类型、专业、导师和年份。
- 不要调用 `ssbr-summary-generator` 的 Excel A-W 列流程。
- 不要覆盖或复用 `dataset/interpretations/{sample_id}`。
- `Thesis` 位于项目根目录，与 `dataset` 同级。
- 后续建立向量索引时使用独立集合名 `ssbr_theses`。

## 工作流

### 1. 选择与去重

1. 接受单个 PDF 路径，或从用户指定目录选择 PDF。
2. 随机测试时使用程序随机选择，并记录候选数、选择方法和文件名。
3. 运行提取脚本：

```powershell
python skills/ssbr-chinese-thesis-synthesis/scripts/extract_thesis.py `
  --pdf "<论文.pdf>" `
  --output-root "Thesis"
```

4. 读取脚本 JSON 输出。若 `duplicate_of` 非空，默认复用已有档案，不重复入库。
5. 提取脚本会单独 OCR 封面/题名页，即使正文文本层可用也不会跳过封面日期。读取 `source.json.cover_year_candidates`，并对照原 PDF 页图确认年份后再写入摘要。
6. 若 `quality_status` 为 `needs_ocr`，停止归纳并报告需要 OCR；不要根据残缺文本猜测。
7. 人工抽查封面、摘要、一个数据表和结论页。若文本覆盖充分但化学式、数字或表格严重乱码，将 `source.json.quality_status` 改为 `partial`，并在 `quality_notes` 记录原因。

全量目录处理使用：

```powershell
python skills/ssbr-chinese-thesis-synthesis/scripts/batch_extract.py `
  --input-dir "<PDF目录>" --output-root "Thesis"
python skills/ssbr-chinese-thesis-synthesis/scripts/batch_summarize.py `
  --root "Thesis" --workers 3
python skills/ssbr-chinese-thesis-synthesis/scripts/audit_thesis_kb.py `
  --root "Thesis"
```

模型接口不可用、额度耗尽或证据 JSON 不完整时必须失败并报告原因。不要生成规则后备摘要，不要用默认页码补齐证据，也不要留下未经验证的 `summary.md`。

### 2. 定位论文结构

优先检索以下标题和关键词，不必从头逐字通读全部文本：

- 元数据：封面、题名页、原创性声明附近的作者、学校、专业、导师、年份。
- 摘要：`摘要`、`关键词`、`Abstract`。
- 结构：`目录`、`绪论`、`实验部分`、`结果与讨论`、`结论`、`创新点`。
- SSBR 信息：`溶聚丁苯橡胶`、`SSBR`、`官能化`、`白炭黑`、`炭黑`、`胎面`。
- 表征与性能：`NMR`、`FTIR`、`GPC`、`DSC`、`DMA`、`TEM`、`SEM`、`Payne`、`拉伸强度`、`断裂伸长率`、`tan`。

先读摘要、目录、结论，再按目录回到相关实验章节核对条件和数值。摘要只能用于发现线索，关键数据必须回到正文、表格或图注确认。

### 3. 划分实验体系

按论文章节和研究变量建立 `research_systems`：

- 每个体系应有稳定的 `system_id`，如 `SYS-01`。
- 同一体系下保留对照组、变量、配方范围和代表样品。
- 仅在论文明确支持时记录官能化类型、试剂、程度和机理。
- 对多个相互独立的合成路线、填料体系或应用章节分别建体系。

### 4. 提取证据

遵守以下来源优先级：

1. `L1`：正文表格中的明确数值。
2. `L2`：正文或图注明确陈述的数值和结论。
3. `L3`：图面可读标注或合理区间估读。
4. `L4`：作者定性讨论。

每个关键结论和关键数值必须带 PDF 页码，例如 `（PDF p.42，表3-2，L1）`。页码使用 `extracted_text.md` 的 `PDF_PAGE`，不要把论文印刷页码与 PDF 页序混用。

严格区分：

- `reported`：论文直接报告。
- `derived`：根据论文数值计算，必须写公式或计算方式。
- `inferred`：归纳者推断，必须使用克制措辞。

禁止把 `inferred` 写成作者结论，禁止为缺失数值补零或编造精度。

### 5. 生成摘要

读取 [schema.md](references/schema.md)，严格按其中 YAML 和 Markdown 结构写入：

```text
Thesis/{thesis_id}/summary.md
```

摘要应覆盖：

- 学位论文元数据与研究范围。
- 论文级核心问题、创新点和总体结论。
- 各实验体系的材料、方法、变量、关键结果和机理。
- 与 SSBR 推荐系统相关的结构-工艺-性能关联。
- 局限性、适用边界和缺失数据。
- 可检索关键词及同义词。

### 6. 校验

```powershell
python skills/ssbr-chinese-thesis-synthesis/scripts/validate_summary.py `
  "Thesis/{thesis_id}/summary.md"
```

只有校验通过才报告完成。校验通过不代表科学内容必然正确，仍需人工抽查至少三条页码证据。

## 长文处理策略

- 不把完整论文一次性塞入上下文。
- 用页码标记和关键词定位相关片段。
- 封面 OCR 只作为元数据候选；年份、学校、专业和导师必须再对照 PDF 页图。
- 每个实验体系至少检查方法段、结果段、结论段各一处。
- 表格跨页或文本顺序混乱时，记录为提取限制并降低证据等级。
- 化学式、上下标和 OCR 易错字符必须对照上下文，不确定时保留原始写法并标注。
- `good` 表示正文、关键符号和表格均基本可用；`partial` 表示可归纳定性结论但部分数值或符号不可靠；`needs_ocr` 表示文本覆盖不足以归纳。

## 完成标准

- 原期刊知识库无文件被覆盖。
- `source.json` 中有 SHA-256、PDF 页数、文本质量和原文件路径。
- `summary.md` YAML 可解析且 `knowledge_base` 为 `thesis`。
- 至少一个 `research_system`，或明确说明论文与 SSBR 关联不足。
- 所有关键数据有页码和证据等级。
- 验证脚本通过，并抽查页码内容一致。
