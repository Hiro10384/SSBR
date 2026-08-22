# RAGAS 评测报告

**生成时间**: 2026-08-11T20:38:18.760978<br>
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
| **Faithfulness（忠实度）** | 0.972 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.627 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.858 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.437 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.632 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 47487 ms | 系统响应速度 |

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
- **响应时间**: 141813 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.757
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.752
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: - 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯（DPE）衍生物引入SSBR链中或链端，利用氨基与白炭黑表面羟基的氢键作用。
- 该氢键作用显著改善白炭黑在橡胶中的分散性。
- α-SSBR在0°C下tan δ较高，抗湿滑性更好。
- F-SSBR复合材料在60°C下的tan δ降低，表明滚动阻力减小。
- α,ω-SSBR表现出最高的Payne效应，归因于强界面作用形成的更强填料网络，而非分散...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 75120 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.536
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.703
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-029
- [DMA tan δ-温度曲线] - 关键特征值: - Tg (tan δ 峰值): -26°C - tan δ (0°C): 0.4(湿地抓地力指标) - tan δ (60°C): ~0.08(滚动阻力指标)
- [2.] 界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 13451 ms
- **Faithfulness**: 0.929
- **Answer Relevancy**: 0.795
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.825
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ##：POSS 双端基官能化 SSBR（POSS-所引SSBR材料）的封端条件与封端效率

封端条件（封端前处理）
- 封端前打入二苯基乙烯（DPE），用量为 DPE/Li = 1.2，封端效率为 75.3%；未加 DPE 易发生副反应
- 封端前打入苯乙烯（PS），封端效率为 63.8%；未加 PS 易发生副反应

封端效率
- 封端前打入 DPE（DPE/Li=1.2）时，封端效率为 75.3...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 83296 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.595
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.469
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- SYS-01:环氧化溶聚丁苯橡胶(ESSBR)制备 | 0°C tanδ | 不同环氧度 | 环氧化后 0°C的 tanδ值上升 | 抗湿滑性能随着环氧化程度的提高而增强 | PDF p.73,中（经整理或换算）,reported | | 门尼粘度 | 不同环氧度 | SSBR2557 为 54.2,ESSBR 1% 为 54.7,3% 为 56.5,5% 为 5...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 10115 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.764
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.650
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-001
- [实施例1] 另取相同单体在50°C反应3小时后升温至65°C,加入γ-氯丙基三甲氧基硅烷(与引发剂摩尔比2:1)封端1小时,再加入基胶质量5%的纳米白炭黑(50g/L环己烷溶液),70°C回流5小时,脱溶剂后80°C反应3小时制得端基官能化复合材料,最后混炼额外25wt%白炭黑并硫化[PDF p.7][PDF p.8]。
- 实施例1中白炭...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 8552 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.000
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.552
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### Patent-026 低 Tg 官能化 SBR 胎面配方边界

根据该专利的权利要求 1，胎面配方的边界如下：

- 改性 SBR 组分：用量 大于 80 phr，为在其聚合物链内具有带有胺官能团的烷氧基硅烷部分的改性苯乙烯-丁二烯橡胶。
- 额外高不饱和二烯弹性体：0 至 20 phr。
- 增塑系统：包含 Tg 至少为 25°C 的增塑树脂和增塑液体，其有效量使橡胶组合物在 60°C ...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 16884 ms
- **Faithfulness**: 0.871
- **Answer Relevancy**: 0.705
- **Context Precision**: 1.000
- **Context Recall**: 0.200
- **Answer Correctness**: 0.711
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

Journal-029 的 BEP 路线通过外加偶联剂在填料—橡胶界面形成共价网络实现无 VOC 改性； 的 ESSBR 路线则通过将环氧基团引入橡胶主链，使环氧基团与白炭黑相互作用、降低填料聚集趋势。两条路线均以环氧基团—硅羟基反应为核心界面改性机制。

## 逐来源证据

### Journal-029（Ye 等，Composites Part B, 2020）

该研究使用...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 27758 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.863
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.543
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 1. 直接回答

Journal-071 与 Patent-026 均涉及氨基官能化 SSBR 改善白炭黑体系性能的路线，但证据层级不同：Journal-071 提供微观机理与分散性直接证据（氢键作用、聚集体细化、界面层增厚），Patent-026 提供宏观轮胎性能验证证据（湿抓地力提升）。两者在氨基官能化改善白炭黑体系这一方向存在互补性。

---

## 2. 逐来源证据

### Jo...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 63348 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.596
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.413
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料 | 0°C tanδ | 轮胎胎面应用条件 | 抗湿滑性能优秀 | 有利于绿色轮胎胎面用 SiO2/SSBR/BR 纳米复合材料获得更好的抗湿滑性能 | PDF p.110,中（经整理或换算）,reported | | 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) |...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 34534 ms
- **Faithfulness**: 0.921
- **Answer Relevancy**: 0.658
- **Context Precision**: 0.583
- **Context Recall**: 0.000
- **Answer Correctness**: 0.699
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- SYS-02:硅氧烷化聚硅氧烷 (VTPH) 改性 SSBR 体系 | tanδ (0°C) | V4 组 | 0.877 | V4 > V5 (0.850) | PDF p.57,低（图表估读）,reported | | tanδ (60°C) | V5 组 | 0.097 | V5 > V4 (0.079) | PDF p.57,低（图表估读）,reporte...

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
