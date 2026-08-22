# SSBR 对比分析“指标结论入表”专项优化方案

日期：2026-07-18

## 1. 目标与边界

本轮只优化 `task_type="compare"` 的对比分析链路，使“证据分级对比”表格直接显示每个方案在每项指标上的文献结论、适用条件和引用，而不是只显示参考文献。

硬性边界：

- 不改变普通问答、search-only、综合分析、配方设计、数据库浏览、文献上传的调用路径和结果合同。
- 不修改数据库结构，不迁移文献包，不重建公共向量索引或公共字段索引。
- 中文版和英文版共用同一套规范方案 ID、候选证据、指标事实、claim ID、置信度、排序和引用，仅进行语言渲染。
- 保持 `QAEngine.compare(...) -> SynthesisResponse` 和前端回调接口不变。
- 保留现有 `RAG_COMPARISON_PIPELINE=enhanced|legacy` 回滚能力，并增加仅控制新表格的 `RAG_COMPARISON_RICH_MATRIX=on|off`。

## 2. 当前问题的确定性诊断

### 2.1 表格合同没有保存“实际内容”

当前 `scripts/rag_v2/comparison_analysis.py` 中的 `metric_rows` 仅保存：

- `metric`
- `category`
- `confidence`
- `evidence_by_scheme`（证据 ID 列表）

渲染器也只把证据 ID 写入单元格，再由引用转换器扩展成文献信息。因此，即使“机理解释与审慎外推”已经生成了有意义的结论，表格本身也没有字段可承载这些内容。这是结构化合同缺陷，不是前端 CSS 问题。

### 2.2 羟基指标证据在最终截断前后被丢失

真实索引审计显示，当前羟基侧最终合格指标证据只保留了 Tg；断裂伸长率、Payne 效应、tanδ@0℃、tanδ@60℃和拉伸强度均为 0 条。但知识库原文并非没有这些信息。

主要原因：

1. 同一文献每方案最多保留 2 个片段的全局限制，使 CN_Thesis-024 的 PDF p.94、p.117 先占用了名额，而真正包含指标内容的 p.120、p.122、p.125、p.128、p.129 未进入最终证据融合。
2. “由某个指标子查询命中”被合并为 `comparison_metrics`，即使实际匹配字段只有官能团和接枝度，也可能被当成该指标的候选；这降低了真正指标页的排序机会。
3. 当前公共字段别名不能稳定识别“扯断伸长率”、全角 `Ｐａｙｎｅ`、OCR 后的 `tan δ`/`tan S`、带空格的 `0 °C`/`60 °C`。
4. 公共字段抽取器偏向“指标附近必须有数值”，会漏掉“Payne 效应降低”这类没有明确数字但证据充分的定性趋势。
5. 部分指标页使用 `SSBR-g-MPL`、`SSBR-g-MHL` 样品别名，而不是每页重复“羟基官能化 SSBR”全称；当前局部归属规则过窄。

### 2.3 当前知识库的羟基证据覆盖

活动知识库中的 CN_Thesis-024《“点击化学”法改性丁二烯/苯乙烯聚合物及纳米复合材料的性能研究》（高伟，北京化工大学，2019）明确包含：

- PDF p.120：羟基官能化 `silica/SSBR-g-MPL`、`silica/SSBR-g-MHL` 的扯断伸长率和拉伸强度表格；正文说明高接枝密度下扯断伸长率和拉伸强度会下降。
- PDF p.122：同一体系的 Tg、tanδ@0℃、tanδ@60℃数值表。
- PDF p.125：羟基引入后 Payne 效应相对未官能化体系降低，但羟基含量继续增加时 Payne 效应可能回升。
- PDF p.128：Tg 升高、tanδ@0℃升高、tanδ@60℃随羟基接枝密度增加而降低的机理和趋势说明。
- PDF p.129：链中羟基官能化身份、小结、Payne/TEM 分散结论，以及过高接枝密度损害伸长率和拉伸强度的边界。

所以，对用户指定的六项指标，知识库实际覆盖是 6/6；当前页面覆盖是 1/6；而“羟基与环氧能否直接定量比较”仍可能是 0/6，因为两侧材料体系和测试条件并不一致。这三种覆盖概念必须在产品中分开显示。

## 3. 方案选择

### 方案 A：仅把现有模型 claim 复制进表格

改动最小，但无法恢复被检索截断的羟基指标，表格仍会出现大量空白。不采用。

### 方案 B：对比专用指标证据解析 + 丰富表格合同（推荐）

在当前公共索引之上增加只读的“对比指标补证”步骤，仅扫描已确认属于某一方案的候选文献，恢复被文档配额、OCR 和指标别名漏掉的证据；随后形成语言无关事实对象，再生成中英文结论和紧凑引用。该方案能恢复隐藏证据，同时不改变其他功能和公共索引。

### 方案 C：修改公共字段抽取器并重建全部索引

能从根部提升所有任务的字段识别，但会改变普通问答、综合分析和配方设计的候选结果，违反本轮严格的 compare-only 边界。不在本轮执行。

## 4. 推荐方案的内部合同

在 `ComparisonAnalysis.metric_rows` 中把单纯的证据 ID 列表升级为每个“方案 × 指标”的事实对象：

```text
ComparisonMetricFinding
  scheme_id
  metric_id
  evidence_status       numeric | qualitative | mechanism | unknown
  direction             increase | decrease | mixed | unchanged | unknown
  baseline
  conditions
  values[]
  evidence_ids[]
  source_refs[]
  confidence
  finding_zh
  finding_en
  applicability_zh
  applicability_en
```

每个 `ComparisonMetricRow` 保存：

```text
metric_id
findings_by_scheme
comparability           direct | mismatched | one_sided | unknown
comparison_claim_id
comparison_zh
comparison_en
limitations
```

规则：

- `finding_zh/en` 是该方案在该指标上的文献事实，不要求两侧可直接比较。
- `comparison_zh/en` 只有在两侧都存在同一指标证据时才允许出现；条件不一致时只能给方向性权衡，不得宣布优胜方。
- 缺少数字时允许显示有来源的定性趋势，不得为了填表而生成数字。
- 所有数字、方向、基准、条件、证据 ID 和页码先进入语言无关事实对象，中文和英文只选择对应文本。

## 5. 对比专用指标补证

新增 `scripts/rag_v2/comparison_metric_evidence.py`，只由增强版 `QAEngine.compare()` 延迟导入和调用。

处理流程：

1. 以已经通过方案归属检查的候选证据为起点，得到每侧候选文献集合，不做全知识库扫描。
2. 优先读取现有结构化字段证据；当某个“方案 × 指标”为空时，才在该方案已确认文献的 `full_text.md` 中执行定向补证。
3. 使用 compare-only 的 Unicode NFKC/OCR 归一化和指标别名，不修改公共 `scripts/utils/field_index.py`：
   - 断裂伸长率、扯断伸长率、elongation at break
   - Payne、Ｐａｙｎｅ、Payne effect、ΔG′
   - tanδ、tan δ、OCR 后的 tan S，并结合 0℃/60℃温度上下文消歧
4. 指标子查询来源不能证明指标命中；必须满足以下至少一项：
   - 结构化 `metric_name` 与目标指标一致；
   - 局部证据句明确出现目标指标别名；
   - 表格标题/表头明确给出目标指标，且样品行在同一表中。
5. 方案归属必须由文献元数据、证据句或同一实验章节内的样品别名确认。允许 `SSBR-g-MPL`、`SSBR-g-MHL` 作为羟基体系样品别名；不允许仅凭“silica-OH/硅醇基”归为羟基官能化 SSBR。
6. 文档配额由“每方案全局最多 2 个片段”改为“每篇文献、每个指标最多 2 个片段”。同一论文可以支持多个不同指标，但同一指标不能被同一论文的重复句灌满。
7. 定性趋势可作为 `qualitative` 证据；数字只有在值、单位、样品、基准和页码能够组成闭合记录时才进入 `values`。
8. 结果以 `source_sha256 + schema_version` 做 comparison-only 缓存；缓存不参与普通任务，不改变公共索引。

## 6. 结论生成与验证

1. 先由确定性代码形成每个单元格的事实包，包括指标、方向、基准、条件、数值和引用。
2. 模型一次生成同一事实的 `finding_zh`、`finding_en`，以及允许时的行级 `comparison_zh/en`。
3. 验证器逐条检查：
   - 引用证据和页码存在，且属于正确方案和指标；
   - 数字和单位能在事实包中找到；
   - “升高/降低/改善/恶化”的方向与证据一致；
   - 相对结论注明基准；例如“随接枝密度降低”不能改写成“低于未官能化 SSBR”；
   - 条件不一致时不得生成直接排名或总体优胜方。
4. 某条模型文本不合格时，仅删除该文本并使用确定性模板回退；不能把整行清空。
5. “机理解释与审慎外推”只保留跨指标机理和整体权衡，不再重复表格已有的单指标结论。

## 7. 用户可见输出

表格单元格固定为三层，直接满足“内容 + 来源”：

```text
结论：在 silica/SSBR-g-MPL/MHL 体系中，羟基引入降低 Payne 效应；接枝密度继续升高时可能回升。
条件：相对未官能化 silica/SSBR；同一论文内的接枝密度系列。
来源：[1，PDF p.125、p.129]
```

引用改为表内紧凑标记，完整书目信息放在表格后的“参考文献”列表中：

```text
[1] 高伟. “点击化学”法改性丁二烯/苯乙烯聚合物及纳米复合材料的性能研究. 北京化工大学, 2019.
```

最终结构：

1. 结论摘要与主要权衡
2. 含实际结论的证据分级对比表
3. 跨指标机理解释与审慎外推
4. 证据边界和下一步实验建议
5. 参考文献

## 8. 中英文同步

- 中文和英文输入先标准化为相同方案 ID，再执行一次语言无关检索与补证计划。
- 两种语言必须具有相同的 `metric_id`、方向、数值、条件、evidence ID、页码、置信度、可比性和排序。
- `locale` 只能选择列标题、状态标签、`finding_zh/en`、`comparison_zh/en` 和完整书目的本地化字段。
- 英文界面继续使用 canonical runtime；不复制另一套检索器、Prompt 或结论规则。
- 中文源文献在英文界面显示英文事实摘要，但引用同一文献、同一 PDF 页；英文事实验证依赖语言无关字段，不依赖逐字匹配英文译文。
- 任一语言生成失败时，使用该语言的确定性模板回退，不能泄漏另一种语言正文。

## 9. 代码范围

计划修改：

- `scripts/rag_v2/comparison_analysis.py`
- `scripts/rag_v2/comparison_metric_evidence.py`（新增）
- `scripts/rag_v2/query_planner.py`（仅 comparison 条件下补充规范指标别名）
- `scripts/rag_v2/workflow.py`（仅 comparison 的候选/每指标配额）
- `scripts/qa_engine.py`（仅 `compare()` 接入和开关）
- `demo/app.py`（仅在必要时增加对比表格 scoped CSS；回调仍展示 `answer_text`）
- `E:/桌面/SSBR（英文版）/demo/app.py`（仅同等 scoped CSS/语言安全测试；业务逻辑继续来自 canonical runtime）
- 对比专项和双语一致性测试

明确不修改：

- 公共数据库结构和文献包
- 公共向量索引、公共字段索引
- `answer`、`search_only`、`synthesize`、`design_formula` 业务路径
- 数据库浏览、上传和入库流程

## 10. 测试顺序

先添加失败测试，再改实现。

### 单元测试

- 表格行必须包含结论文本、条件和紧凑引用，不能只含 evidence ID。
- 查询 provenance 不能单独证明指标命中。
- `扯断伸长率`、全角 Payne、OCR tanδ、0℃/60℃能够被 compare-only 归一化识别。
- 纯 silica-OH/硅醇文本不能归为羟基官能化 SSBR。
- `SSBR-g-MPL/MHL` 在同一实验章节中可归属羟基方案，跨章节或参考文献命中必须拒绝。
- 文档上限按每指标执行，不再由两个非指标页挤掉同文献的其他指标页。
- 定性 Payne 趋势可以显示，但不生成伪数值。
- 数字、方向、基准、引用、总体排名验证失败时删除模型文本并回退确定性 finding。

### 固定回归样本

对 CN_Thesis-024 的最小本地夹具断言：

- PDF p.120 -> 断裂伸长率、拉伸强度
- PDF p.122/p.128 -> Tg、tanδ@0℃、tanδ@60℃
- PDF p.125/p.129 -> Payne 效应

### 双语合同

以下两组输入的结构化指纹必须一致：

```text
羟基官能化 / 环氧官能化
Hydroxyl functionalization / Epoxy functionalization
```

指纹包括方案 ID、文献 ID、证据 ID、指标、方向、值、单位、基准、条件、页码、claim 类型、置信度、排序、排除原因和局限性代码。

### 非对比零回归

对普通问答、search-only、综合分析、配方设计保存修改前指纹；使用 spy 确认这些任务未导入或调用 `comparison_metric_evidence`。固定数据下查询规划、候选排序、证据集合和结构化输出必须不变。

## 11. 验收标准

对真实活动索引运行中英文固定问题后：

- 羟基侧六项指标均显示实际证据内容；若某项因验证失败不能显示，必须给出明确诊断码，不能静默显示横线。
- 表格中每个非空单元格至少包含结论、适用条件/基准和一条页码引用。
- 断裂伸长率、拉伸强度引用 PDF p.120；Tg 和 tanδ 引用 p.122 或 p.128；Payne 引用 p.125 或 p.129。
- 不把“随羟基接枝密度变化”误写成无条件的“羟基一定优于/劣于环氧”。
- 没有成对同条件证据时不宣布总体优胜方。
- 中文和英文结构化指纹完全一致，一种语言不能多出另一种语言没有的结论。
- 预热后连续 3 次单次耗时不超过 45 秒。
- `/zh`、`/en`、数据库页、普通问答、综合分析、配方设计均正常完成。

执行：

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_comparison_metric_evidence.py tests\test_comparison_pipeline.py tests\test_graded_evidence_policy.py -q
.\.venv\Scripts\python.exe -m pytest tests\test_bilingual_semantic_parity.py tests\test_bilingual_result_contract.py tests\test_bilingual_ui_contract.py tests\test_ui_language_safety.py -q
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_test.py
```

## 12. 发布与回滚

1. 保存非对比任务基线和当前 enhanced 对比结果。
2. 在 `RAG_COMPARISON_RICH_MATRIX=off` 下接入新合同，确认零回归。
3. 打开 rich matrix，完成单元、双语、全量和真实索引验收。
4. 验收通过后将 rich matrix 设为默认。
5. 若仅新表格异常，设置 `RAG_COMPARISON_RICH_MATRIX=off`；若增强对比链路整体异常，设置 `RAG_COMPARISON_PIPELINE=legacy`。两种回滚均不影响其他功能。
