# RAGAS 评测报告

**生成时间**: 2026-06-14T14:23:47.625126  
**评测模式**: single  
**样本数量**: 12

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.679 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.771 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.292 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.292 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.531 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 0.312 | 推荐卡片完整性 |
| **Expected Sample Recall** | 0.306 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 7733 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: 硅烷官能化 SSBR 的拉伸强度是多少？...

- **模式**: single
- **类别**: 力学性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-004, journal::SSBR-003, journal::SSBR-002
- **响应时间**: 11444 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.876
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.713
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.667
- **Source Coverage**: 1.000

**回答摘要**: 根据检索到的样本数据，硅烷官能化SSBR（使用3-巯基丙基三乙氧基硅烷，MPTES）的拉伸强度在**12.8 MPa至18.2 MPa**之间。具体数值取决于MPTES的接枝量。

具体数据如下：
1...

---

### 样本 2: 哪种官能化方案的 tan δ(0°C) 最高，适合高湿地抓地力应用？...

- **模式**: single
- **类别**: 动态性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-021, journal::SSBR-040, journal::SSBR-041
- **响应时间**: 7630 ms
- **Faithfulness**: 0.500
- **Answer Relevancy**: 0.852
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.644
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 氨基官能化（DPE-NMe₂, 4.8 wt%）方案的 tan δ(0°C) 最高，达到 **0.42**，最适合高湿地抓地力应用。

具体比较如下：
- **氨基官能化（DPE-NMe₂, 4.8 ...

---

### 样本 3: 羟基官能化 SSBR 的断裂伸长率是多少？延展性如何？...

- **模式**: single
- **类别**: 力学性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-058, journal::SSBR-038, journal::SSBR-002
- **响应时间**: 6935 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.855
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.271
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.500
- **Source Coverage**: 1.000

**回答摘要**: 羟基官能化 SSBR（采用 2-巯基乙醇通过巯基-烯点击化学官能化，官能化程度 7.8 mol%）的断裂伸长率为 **530.0%**，展现出**优秀的延展性**。

这个高断裂伸长率表明材料在断裂前...

---

### 样本 4: 如何提高 SSBR 与白炭黑的相容性？...

- **模式**: single
- **类别**: 相容性
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-069, journal::SSBR-116, journal::SSBR-018
- **响应时间**: 10321 ms
- **Faithfulness**: 0.640
- **Answer Relevancy**: 0.996
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.261
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 提高 SSBR 与白炭黑的相容性，核心在于通过官能化改性引入能与白炭黑表面硅羟基（Si-OH）产生强相互作用的极性基团。检索到的样本提供了三条有效路径：**链端氨基官能化、环氧基官能化（作为界面相容剂...

---

### 样本 5: 氨基官能化 SSBR 的主要优势是什么？...

- **模式**: single
- **类别**: 动态性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-018, journal::SSBR-048, journal::SSBR-002
- **响应时间**: 6127 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.928
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.395
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 氨基官能化 SSBR 的主要优势在于**显著改善白炭黑的分散性，并实现轮胎“魔三角”（高抓地力、低滚阻、高力学强度）性能的最佳平衡**。

* **白炭黑分散性最优**：根据数据，链端氨基官能化 SS...

---

### 样本 6: 环氧基官能化 SSBR 的官能化程度一般是多少？...

- **模式**: single
- **类别**: 官能化程度
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-084, journal::SSBR-095, journal::SSBR-002
- **响应时间**: 6504 ms
- **Faithfulness**: 0.733
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.363
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 知识库中暂无直接的环氧基官能化 SSBR 官能化程度数据。但根据相近官能化类型的样本可推断，其官能化程度通常具有可调范围。

根据检索到的样本，不同类型的 SSBR 官能化程度范围如下：
- **离子...

---

### 样本 7: 羧基官能化 SSBR 的 Payne 效应相关数据是多少？...

- **模式**: single
- **类别**: Payne效应
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-018, journal::SSBR-031, journal::SSBR-084
- **响应时间**: 6066 ms
- **Faithfulness**: 0.643
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.801
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 根据检索到的样本信息，**知识库中未直接给出羧基官能化 SSBR 的 Payne 效应（ΔG'）具体数值**。但可以基于相近官能化类型的数据进行推断：

### 1. 直接相关但无具体数值的样本
- ...

---

### 样本 8: 星型支化 SSBR 使用什么偶联剂合成？...

- **模式**: single
- **类别**: 合成方法
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-052, journal::SSBR-071, journal::SSBR-048
- **响应时间**: 9796 ms
- **Faithfulness**: 0.474
- **Answer Relevancy**: 0.984
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.872
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 根据检索到的样本信息，星型支化 SSBR 使用的偶联剂是 **[[3-(2-氨基乙基)氨基丙基]三甲氧基硅烷**。

具体说明如下：

1. **核心方案**：该方案 是一种 **星形、氨基官能化 S...

---

### 样本 9: 低滚动阻力轮胎需要 tan δ(60°C) 达到什么水平？...

- **模式**: single
- **类别**: 动态性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-025, journal::SSBR-040, journal::SSBR-046
- **响应时间**: 5733 ms
- **Faithfulness**: 0.308
- **Answer Relevancy**: 0.981
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.425
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 低滚动阻力轮胎通常要求 tan δ(60°C) **低于 0.10**，**较好水平在 0.08 以下**。根据检索到的官能化 SSBR 样本数据：

* **硅烷/氨基官能化 SSBR**（DMPA...

---

### 样本 10: 活性阴离子聚合法合成的 SSBR 分子量分布如何？...

- **模式**: single
- **类别**: 合成方法
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-052, journal::SSBR-104, journal::SSBR-042
- **响应时间**: 7407 ms
- **Faithfulness**: 0.471
- **Answer Relevancy**: 0.962
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.694
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 活性阴离子聚合法合成的 SSBR 分子量分布较窄，其 PDI 通常在 1.5 左右。根据检索到的星形 SSBR（YK-1，由多官能锂引发剂合成）的结构参数，其数均分子量 Mn 为 25.8×10⁴ g...

---

### 样本 11: 羧基官能化 SSBR 的拉伸强度一般是多少？...

- **模式**: single
- **类别**: 力学性能
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-002, journal::SSBR-038, journal::SSBR-001
- **响应时间**: 4450 ms
- **Faithfulness**: 0.800
- **Answer Relevancy**: 0.899
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.531
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 羧基官能化 SSBR 的拉伸强度可达 **26.0 MPa**。此数据来源于采用 **11-巯基十一烷酸（MUA）** 进行官能化的样本（官能化程度为 **8.7 wt%**），相比空白 SSBR 的...

---

### 样本 12: SSBR 的乙烯基含量对性能有什么影响？...

- **模式**: single
- **类别**: 微观结构
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-044, journal::SSBR-043, journal::SSBR-042
- **响应时间**: 10378 ms
- **Faithfulness**: 0.824
- **Answer Relevancy**: 0.916
- **Context Precision**: 0.500
- **Context Recall**: 0.333
- **Answer Correctness**: 0.404
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500
- **Expected Sample Recall**: 0.500
- **Source Coverage**: 1.000

**回答摘要**: 基于检索到的样本信息，SSBR 的乙烯基含量对性能有显著影响。**高乙烯基含量（46.0 mol%）的星形 SSBR 兼具最优的综合力学性能和最佳的湿地抓地力，而低乙烯基含量（34.7 mol%）的 ...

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
