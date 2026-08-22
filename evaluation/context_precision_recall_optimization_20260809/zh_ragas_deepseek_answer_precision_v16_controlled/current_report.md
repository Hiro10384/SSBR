# RAGAS 评测报告

**生成时间**: 2026-08-13T23:06:16.467185<br>
**评测模式**: current<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**样本数量**: 10<br>
**报告状态**: VALID<br>
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.964 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.708 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.900 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.892 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.737 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 91356 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？...

- **题目 ID**: CUR-001
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-071, journal::Journal-071, journal::Journal-071
- **响应时间**: 13284 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.719
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.614
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-071
- 机理 / 分散: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。
- 分散: [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升。
- 动态性能: [...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 13900 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.965
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.825
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据 Journal-029 的证据，BEP 无 VOC 偶联剂相对 Si-69 的机理、动态性能及收益如下：

- 机理：BEP 通过环氧基开环与 SiO₂ 硅羟基反应，同时其多硫键（-Sx-）参与硫化交联，从而形成填料-偶联剂-橡胶共价网络。
- 动态性能（相对 Si-69）：
- tan δ @ 0°C：Si-69 为 0.35，BEP 为 0.40，改善幅度 +14%。
- tan δ @...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 125157 ms
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.691
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.774
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 工艺条件: [SYS-01:POSS 双端基官能化聚苯乙烯(POSS-PS-POSS)] - 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60°C,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 工艺条件 / 效率: SYS-03:POSS 双端基官能化溶聚丁苯橡胶(POSS-SSBR-P...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 117039 ms
- **Faithfulness**: 0.909
- **Answer Relevancy**: 0.585
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.593
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 局限: 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能 | PDF p.98,高（直接报告）,reported | / - 潜在代价:高环氧度橡胶加工性变差,门尼粘度升高,混炼工艺难度增大 | [应用价值与限制] 高环氧度的橡胶加工性变差,所以作为大分子偶联剂使...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 5369 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.788
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.741
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## Patent-001 对端基官能化 SSBR/白炭黑复合材料的关键工艺窗口

- 聚合反应：氮气保护下，以环己烷为溶剂，苯乙烯和丁二烯质量比 1:3~4，加入双锂引发剂的四氢呋喃溶液，50°C 反应 3 小时。
- 封端反应：升温至 65~75°C，加入卤代硅烷偶联剂反应 0.5~2 小时；卤代硅烷偶联剂与双锂引发剂的摩尔比为 0.5~5:1。
- 白炭黑混合：纳米白炭黑用量为橡胶的 3~1...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 17929 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.762
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.729
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### Patent-026 低 Tg 官能化 SBR 胎面配方边界

权利要求 1 记载的轮胎胎面配方边界如下：

- 改性 SBR 组分：大于 80 phr，为聚合物链内带有胺官能团烷氧基硅烷部分的改性苯乙烯-丁二烯橡胶。
- 额外高不饱和二烯弹性体：0 至 20 phr。
- 增塑系统：有效量，包括玻璃化转变温度 Tg 至少为 25°C 的增塑树脂和增塑液体；其有效量使橡胶组合物在 60°C...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 111705 ms
- **Faithfulness**: 0.955
- **Answer Relevancy**: 0.524
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.654
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-029
- 机理 / 量化效果: [DMA tan δ-温度曲线] - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络 / 3. | 指标 | Si-69 | BEP | 改善幅度 | tan δ @ 60°C | 0.12 | 0.08 | -33% | | 指标 | Si-69 | B...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 293923 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.654
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.961
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-071
- 机理 / 收益: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能
- 量化效果 / 收益: [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升
- 量化...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 117799 ms
- **Faithfulness**: 0.947
- **Answer Relevancy**: 0.663
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.640
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 应用 / 量化效果: 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能 | PDF p.98,高（直接报告）,reported | [应用价值与限制] 高环氧度的橡胶加工性变差,所以作为大分子偶联剂使用,不能作为基体胶
- 制备 / 应用: SYS-01:环氧化溶...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 97457 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.727
- **Context Precision**: 1.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.837
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 机理 / 收益: 针对白炭黑在 SSBR 中分散困难、相容性差的问题,制备三种硅氧烷官能化聚合物(TMPB、VTPH、VTFS)作为添加剂,通过硅氢加成反应接枝甲氧基,改善白炭黑分散性,提升 SSBR 胶料的加工性能、物理机械性能、耐磨性能及动态力学性能。
- 量化效果: TMPB 在接枝率 3.8% 时综合性能最佳
- 量化效果: tanδ (0°C) | V4...

---


## 3. 评估说明

### 3.1 RAGAS 指标说明

- **Faithfulness**: 衡量回答是否基于检索到的上下文生成，值域 [0,1]
- **Answer Relevancy**: 衡量回答是否直接回答了用户问题，值域 [0,1]
- **Context Precision**: 衡量检索结果中相关文档的排序质量，值域 [0,1]
- **Context Recall**: 衡量检索到的上下文覆盖了多少真实答案所需信息，值域 [0,1]
- **Answer Correctness**: 衡量回答与参考答案在事实和语义上的一致性，值域 [0,1]

### 3.2 自定义指标说明

- **Citation Accuracy**: 检查答案中的引用（方案 X、SSBR-XXX）是否可追溯
- **Recommendation Completeness**: 检查推荐卡片是否包含官能团、试剂、程度、效果四个必填字段
- **Expected Sample Recall**: 检查人工标注的期望文献是否被检索命中
- **Source Coverage**: 检查期刊与 Thesis 等期望知识库是否均进入结果

---

*本报告由 RAGAS Evaluator 自动生成*
