# RAGAS 评测报告

**生成时间**: 2026-08-11T14:50:33.165719<br>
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
| **Faithfulness（忠实度）** | 0.888 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.696 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.800 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.967 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.615 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 34370 ms | 系统响应速度 |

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
- **响应时间**: 12206 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.926
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.590
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据 Journal-071 的证据，氨基官能化通过活性阴离子聚合将含氨基的 1,1-二苯基乙烯（DPE）衍生物引入 SSBR 链中或链端，利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。引入氨基后，白炭黑聚集体尺寸从约 200 nm 显著降低至 90–125 nm，三维 TXM 和 SEM 均证实分散性大幅提升。在动态性能方面，F-SSBR 复合材料在 60°C ...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 19875 ms
- **Faithfulness**: 0.739
- **Answer Relevancy**: 0.706
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.550
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 机理优势

BEP 的界面改性机制与 Si-69 不同，主要体现在其环氧基团开环与 SiO₂ 硅羟基反应，同时多硫键（-Sx-）参与硫化交联，从而形成填料-偶联剂-橡胶共价网络。该机制赋予 BEP 对白炭黑界面的有效键合能力，使其可作为传统 Si-69 的直接替代物，且综合性能更优。

## 动态性能优势（DMA tan δ 对比）

| 指标 | Si-69 | BEP | 变化 |
|-...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 5636 ms
- **Faithfulness**: 0.778
- **Answer Relevancy**: 0.951
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.622
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据证据， 中 POSS 双端基官能化 SSBR（POSS-所引SSBR材料）的推荐封端条件为封端前打入 1,1-二苯基乙烯（DPE），其中 DPE/Li = 1.2，对应封端效率为 75.3%；证据同时提示未加 DPE 易发生副反应。

对比方案：封端前打入聚苯乙烯（PS）时封端效率为 63.8%，证据同样提示未加 PS 易发生副反应。

注意：证据中 THF/Li=5、POSS/Li=1.1、...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 15517 ms
- **Faithfulness**: 0.778
- **Answer Relevancy**: 0.610
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.571
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料] - 改性/官能化路线:用 ESSBR 部分取代 SSBR,利用环氧基团与硅羟基反应 / SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料 | 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 6123 ms
- **Faithfulness**: 0.947
- **Answer Relevancy**: 0.596
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.976
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## Patent-001 关键工艺窗口

本发明限定的主体工艺窗口为：在氮气保护下，苯乙烯和丁二烯混合物在双锂引发剂作用下于 50°C 聚合 3 小时，随后升温至 65~75°C 加入卤代硅烷偶联剂进行封端反应 0.5~2 小时，得到端基官能化 SSBR 胶液。

各实施例在此窗口内的具体参数（封端温度、偶联剂种类、与引发剂摩尔比、封端时间、纳米白炭黑用量及回流量等）均落在上述范围内，例如实施例...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 23180 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.616
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.755
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [实施例W1] 该组合物的MA100@23°C为1.58 MPa,60°C下的剪切模量G*为0.87 MPa,23°C下的最大Tan Delta为0.385,Tg为-19.9 ℃ [PDF p.17]。
- 实施例W1的湿制动指数为100(归一化基准),优于对比例C1的88.1和对比例C3的90.0,表明使用链内胺官能化SBR和高Tg树脂改善了湿抓地力 [PDF p.17...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 36775 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.590
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.474
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [2.] 界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络 / 3. | tan δ @ 60 ℃ | 0.12 | 0.08 | -33% | | | tan δ @ 0 ℃ | 0.35 | 0.40 | +14% / [DMA tan δ-温度曲线] - 关键特征值: - Tg (tan...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 76002 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.611
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.555
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能 / [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升 / [5.] α-SSBR在0°C下tan δ较高,抗湿滑性更好 / [5.] ...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 50923 ms
- **Faithfulness**: 0.778
- **Answer Relevancy**: 0.667
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.356
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料] - 改性/官能化路线:用 ESSBR 部分取代 SSBR,利用环氧基团与硅羟基反应 / SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料 | 0 ℃ tanδ | 轮胎胎面应用条件 | 抗湿滑性能优秀 | 有利于绿色轮胎胎面用 SiO2/SSBR/BR 纳米复合材料获得更好的抗湿滑性能 ...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 97459 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.686
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.697
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

三份文献分别证实了氨基官能化（通过氢键作用）、硅氧烷添加剂（通过与白炭黑表面硅羟基反应）和卤代硅烷端封（通过端基与填料键接）三种路线均可改善SSBR/白炭黑界面相互作用，并带来抗湿滑性提升、滚动阻力降低或力学性能增强等量化效果，但各路线在机理层面和量化指标上各有侧重。

## 逐来源证据

### Journal-071（氨基官能化路线）

核心机理为通过活性阴离子聚合将含氨基的...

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
