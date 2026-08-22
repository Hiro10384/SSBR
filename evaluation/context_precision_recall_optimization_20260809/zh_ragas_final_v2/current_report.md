# RAGAS 评测报告

**生成时间**: 2026-08-09T19:10:00.682612<br>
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
| **Faithfulness（忠实度）** | 0.957 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.743 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.833 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.942 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.597 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 32209 ms | 系统响应速度 |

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
- **响应时间**: 12373 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.944
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.730
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Journal-071 中，氨基官能化通过活性阴离子聚合将含氨基的1,1-二苯基乙烯（DPE）衍生物引入SSBR链中或链端，利用氨基与白炭黑表面羟基的氢键作用，显著改善白炭黑分散并提升轮胎胎面胶的综合性能。

分散性方面：引入氨基后，白炭黑聚集体尺寸从约200 nm显著降低至90–125 nm，三维TXM和SEM均证实分散性大幅提升。

动态性能方面：F-SSBR复合材料在60°C下的tan δ降...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 28912 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.741
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.595
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Journal-029 中 BEP 作为无 VOC 硅烷偶联剂，可直接替代传统 Si-69，并满足欧盟 REACH 等环保法规，适用于绿色轮胎生产。

机理方面：BEP 通过环氧基开环与 SiO₂ 表面的硅羟基反应，同时利用多硫键（-Sx-）参与硫化交联，从而形成“填料-偶联剂-橡胶”共价网络，实现界面增强。

动态性能方面（相对 Si-69）：
- 湿地抓地力指标 tan δ @ 0°C：从 0...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 10458 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.940
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.779
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据证据， 中 POSS 双端基官能化 SSBR（POSS-所引SSBR材料）的推荐封端条件为：

- 封端前打入 1,1-二苯基乙烯（DPE），用量为 DPE/Li = 1.2，封端效率为 75.3%。
- 替代方案：封端前打入聚苯乙烯（PS），封端效率为 63.8%。

两种方法均用于避免未加 DPE 或 PS 时易发生的副反应。推荐采用 DPE 方案（DPE/Li = 1.2），封端效率更高...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 20187 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.876
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.516
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## ESSBR 作为无 VOC 大分子偶联剂的收益与局限

### 收益（Benefit）

1. 完全消除 VOC 排放：将 ESSBR 用作大分子偶联剂可完全消除挥发性有机化合物（VOC）排放，有望取代传统含 VOC 排放的硅烷偶联剂 TESPD。

2. 改善抗湿滑性能：环氧化后 0°C 的 tanδ 值上升，抗湿滑性能随着环氧化程度的提高而增强。

3. 改善填料分散：环氧化后 Payn...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 36728 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.612
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.771
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据证据，实施例1的制备工艺为：在50°C反应3小时后升温至65°C，加入γ-氯丙基三甲氧基硅烷（与引发剂摩尔比2:1）封端1小时，再加入基胶质量5%的纳米白炭黑（50g/L环己烷溶液），70°C回流5小时，脱溶剂后80°C反应3小时制得端基官能化复合材料，最后混炼额外25wt%白炭黑并硫化。该硫化胶的60°C tanδ为0.069，低于非官能化对照样的0.076，表明滚动阻力降低；0°C tan...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 18254 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.608
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.591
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
- **响应时间**: 53136 ms
- **Faithfulness**: 0.930
- **Answer Relevancy**: 0.640
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.644
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

Journal-029 的 BEP 与 的 ESSBR 是两种均以环氧基团—白炭黑硅羟基反应为核心的无 VOC 界面改性路线，分别以专用偶联剂和环氧化橡胶为载体实现界面增强，在动态力学性能与拉伸强度上各有数据支撑，但定量证据完整度差异明显。

## 逐来源证据

### Journal-029（Ye 等，Composites Part B, 2020）— BEP 路线

该研究以...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 39713 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.895
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.546
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 综合含氨基官能化路线对白炭黑体系的作用：Journal-071 与 Patent-026 证据综述

### 1. 直接回答

Journal-071 与 Patent-026 均涉及含氨基官能化路线在白炭黑体系中的应用，但两者的技术路线与证据类型不同：Journal-071 通过活性阴离子聚合将含氨基 DPE 衍生物引入 SSBR 链中/链端，基于氢键作用改善白炭黑分散；Patent-02...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 50700 ms
- **Faithfulness**: 0.786
- **Answer Relevancy**: 0.507
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.496
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- SYS-01:环氧化溶聚丁苯橡胶(ESSBR)制备 | 0 ℃ tanδ | 不同环氧度 | 环氧化后 0°C的 tanδ值上升 | 抗湿滑性能随着环氧化程度的提高而增强 | PDF p.73,中（经整理或换算）,reported | | | 门尼粘度 | 不同环氧度 | SSBR2557 为 54.2,ESSBR 1% 为 54.7,3% 为 56.5,5% 为 58....

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 51630 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.670
- **Context Precision**: 0.833
- **Context Recall**: 0.750
- **Answer Correctness**: 0.302
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- SYS-02:硅氧烷化聚硅氧烷 (VTPH) 改性 SSBR 体系 | tanδ (0 ℃) | V4 组 | 0.877 | V4 > V5 (0.850) | PDF p.57,低（图表估读）,reported | | | tanδ (60 ℃) | V5 组 | 0.097 | V5 > V4 (0.079) | PDF p.57,低（图表估读）,reported ...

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
