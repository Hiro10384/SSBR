# RAGAS 评测报告

**生成时间**: 2026-08-14T23:03:06.451692<br>
**评测模式**: current<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**自定义指标口径**: continuous-v2（不适用项按 N/A 排除）<br>
**样本数量**: 10<br>
**报告状态**: VALID<br>
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.933 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.980 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.850 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.967 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.779 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 57977 ms | 系统响应速度 |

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
- **响应时间**: 35167 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.999
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.958
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？”，基于证据的结论如下：
- Journal-071：机理: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。
- 分散: 引入氨基后，白炭黑聚集体尺寸由约 200 nm 降至 90-125...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 12040 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.999
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.829
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？”，基于证据的结论如下：
- Journal-029：机理: 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络。
- 动态性能: tan δ @ 0°C：Si-69 0.35，BEP 0.40，改善幅度 +14%。 t...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 20131 ms
- **Faithfulness**: 0.444
- **Answer Relevancy**: 0.844
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.792
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？”，基于证据的结论如下：
- Thesis-014：工艺条件: 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60°C,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 效率: 封端效率：封端前打入 DPE(DPE...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 7994 ms
- **Faithfulness**: 0.889
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.675
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？”，基于证据的结论如下：
- Thesis-035：收益: 环氧基团与硅羟基硅醇基的开环反应不产生挥发性有机化合物; 制备具有不同环氧度的环氧化溶聚丁苯橡胶(ESSBR),将其用作大分子偶联剂以完全消除挥发性有机化合物(VOC)排放。
- 局限: 门尼黏度随环氧度由 54.2 升至 61.1...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 69758 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.678
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？”，基于证据的结论如下：
- Patent-001：工艺条件: 在氮气保护下加入溶剂环己烷、质量比为1:3~4的苯乙烯和丁二烯的混合物、双锂引发剂的四氢呋喃溶液,50°C反应3小时后,然后升温到65~75°C,加入卤代硅烷偶联剂进行封端反应,反应0.5~2小时后出料...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 29753 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.966
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.873
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？”，基于证据的结论如下：
- Patent-026：动态性能: 实施例W1表现出0.87 MPa的剪切模量G*(60°C下测量),落在0.7 MPa至1.1 MPa的目标范围内,同时保持了相对于对照C1的湿制动(100)和干制动(100)性能; 实施例W1的滚动阻力指...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 117687 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.996
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.665
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。”，基于证据的结论如下：
- 共同点：两条路线都通过界面反应改善白炭黑体系，并避免 VOC 释放。
- 差异与证据角色（跨文献证据关系）：Journal-029提供机理与动态性能证据；Thesis-035提供应用与性能证据。
- 适用边界：门尼黏度随环氧度...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 125986 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.712
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？”，基于证据的结论如下：
- 共同点：这些文献共同回答了增强 SSBR/白炭黑界面的不同路线。
- 差异与证据角色（跨文献证据关系）：Journal-071提供机理与微观分散证据；Patent-026提供权利要求边界与实施例性能证据。

## 各文献关...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 126871 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.910
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？”，基于证据的结论如下：
- 共同点：两篇文献共同围绕 ESSBR，将可控制备与复合材料应用衔接起来。
- 差异与证据角色（跨文献证据关系）：Thesis-035提供应用与性能证据；Patent-002回答材料如何制备。
- 适用边界：门尼黏度随环氧度由 54.2 升至 61....

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 34380 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.996
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.693
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
针对“综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。”，基于证据的结论如下：
- 共同点：这些文献共同回答了增强 SSBR/白炭黑界面的不同路线。
- 差异与证据角色（跨文献证据关系）：Thesis-038覆盖机理, 量化效果, 制备, 分散证据；Jou...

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
