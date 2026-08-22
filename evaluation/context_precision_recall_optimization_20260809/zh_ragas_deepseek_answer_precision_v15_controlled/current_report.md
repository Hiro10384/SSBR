# RAGAS 评测报告

**生成时间**: 2026-08-13T21:48:43.720998<br>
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
| **Faithfulness（忠实度）** | 0.975 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.665 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.808 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.950 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.730 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 52812 ms | 系统响应速度 |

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
- **响应时间**: 26181 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.798
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.655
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
- **响应时间**: 12860 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.699
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.809
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### 机理
BEP 的界面改性机制为：环氧基开环与 SiO₂ 硅羟基反应，多硫键（-Sx-）参与硫化交联，形成填料-偶联剂-橡胶共价网络。

### 动态性能
相对 Si-69，BEP 的 tan δ 变化如下：
- tan δ @ 0°C：Si-69 为 0.35，BEP 为 0.40，改善幅度 +14%
- tan δ @ 60°C：Si-69 为 0.12，BEP 为 0.08，改善幅度 ...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 26462 ms
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.717
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.691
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
- **响应时间**: 18490 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.641
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.718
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
- **响应时间**: 143018 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.667
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.818
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-001
- 工艺条件: 在氮气保护下加入溶剂环己烷、质量比为1:3~4的苯乙烯和丁二烯的混合物、双锂引发剂的四氢呋喃溶液,50°C反应3小时后,然后升温到65~75°C,加入卤代硅烷偶联剂进行封端反应,反应0.5~2小时后出料得到端基官能化溶聚丁苯橡胶液 - 所述的卤代硅烷偶联剂与双锂引发剂的摩尔比为0.5~5:1 - 将质量为上述端基官能化溶聚丁苯橡胶...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 96731 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.611
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.699
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-026
- 动态性能 / 配方边界: [权利要求 1: 轮胎胎面] - 胎面包含基于可交联橡胶组合物的橡胶组合物[PDF p.19] - 每100重量份橡胶(phr)包含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分,该组分在其聚合物链内具有带有胺官能团的烷氧基硅烷部分[PDF p.19] - 包含0至20 phr的额外高不饱和二烯弹性体[PDF...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 72059 ms
- **Faithfulness**: 0.957
- **Answer Relevancy**: 0.526
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.571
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
- **响应时间**: 35056 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.640
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.763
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
- **响应时间**: 57214 ms
- **Faithfulness**: 0.962
- **Answer Relevancy**: 0.655
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.703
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
- **响应时间**: 40047 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.696
- **Context Precision**: 0.583
- **Context Recall**: 1.000
- **Answer Correctness**: 0.878
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 机理 / 收益: 阐明了硅氧烷基团与白炭黑表面硅羟基反应改善分散性及动态力学性能的机理(PDF p.18,中（经整理或换算）,reported)
- 量化效果: TMPB 在接枝率 3.8% 时综合性能最佳
- 量化效果: tanδ (0°C) | V4 组 | 0.877 | V4 > V5 (0.850) | PDF p.57,低（图表估读）,reported...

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
