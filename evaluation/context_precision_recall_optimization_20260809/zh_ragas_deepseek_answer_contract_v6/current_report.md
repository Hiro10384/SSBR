# RAGAS 评测报告

**生成时间**: 2026-08-11T19:48:03.604858<br>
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
| **Faithfulness（忠实度）** | 0.867 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.743 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.900 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.833 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.557 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 62377 ms | 系统响应速度 |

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
- **响应时间**: 13823 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.908
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.514
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 氨基官能化对白炭黑分散和轮胎动态性能的影响（Journal-071）

### 机理
通过活性阴离子聚合将含氨基的1,1-二苯基乙烯（DPE）衍生物引入SSBR链中或链端，利用氨基与白炭黑表面羟基的氢键作用，显著改善白炭黑分散并提升轮胎胎面胶的综合性能。

### 分散
引入氨基后，白炭黑聚集体尺寸从约200 nm显著降低至90–125 nm，三维TXM和SEM均证实分散性大幅提升。

##...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 11504 ms
- **Faithfulness**: 0.952
- **Answer Relevancy**: 0.757
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.563
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### BEP 偶联剂相对 Si-69 的机理与动态性能优势（Journal-029）

#### 1. 界面改性机理
BEP 通过环氧基开环与 SiO₂ 硅羟基反应，同时利用多硫键（-Sx-）参与硫化交联，形成"填料-偶联剂-橡胶"共价网络，从而在界面层面建立更有效的化学连接。

#### 2. 动态性能优势（关键指标对比）

| 指标 | 对应性能 | Si-69 | BEP | 变化 |
|...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 18721 ms
- **Faithfulness**: 0.444
- **Answer Relevancy**: 0.694
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.787
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- [SYS-01:POSS 双端基官能化聚苯乙烯(POSS-PS-POSS)] - 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60 ℃,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- [SYS-01:POSS 双端基官能化聚苯乙烯(POSS-PS-POSS)] - 基体与填料:苯乙烯单体、...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 20464 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.889
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.446
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: #：ESSBR 作为无 VOC 大分子偶联剂的收益与局限

## 收益

- 无 VOC 排放：ESSBR 用作大分子偶联剂可完全消除挥发性有机化合物（VOC）排放。
- 拉伸强度：SiO₂/ESSBR/SSBR/BR 纳米复合材料拉伸强度最高达 22.8 MPa（样品 g），与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比性能更优。
- 抗湿滑性能：环氧化后 0°C 的 tanδ 值上升，抗...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 14906 ms
- **Faithfulness**: 0.818
- **Answer Relevancy**: 0.716
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.605
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-001
- [实施例1] 另取相同单体在50°C反应3小时后升温至65 ℃,加入γ-氯丙基三甲氧基硅烷(与引发剂摩尔比2:1)封端1小时,再加入基胶质量5%的纳米白炭黑(50g/L环己烷溶液),70°C回流5小时,脱溶剂后80°C反应3小时制得端基官能化复合材料,最后混炼额外25wt%白炭黑并硫化[PDF p.7][PDF p.8]。
- Payne效应...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 254214 ms
- **Faithfulness**: 0.952
- **Answer Relevancy**: 0.694
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.523
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-026
- [实施例W1] 该组合物的MA100@23°C为1.58 MPa,60°C下的剪切模量G*为0.87 MPa,23°C下的最大Tan Delta为0.385,Tg为-19.9 ℃ [PDF p.17]。
- 实施例W1的湿制动指数为100(归一化基准),优于对比例C1的88.1和对比例C3的90.0,表明使用链内胺官能化SBR和高Tg树脂改善...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 124999 ms
- **Faithfulness**: 0.706
- **Answer Relevancy**: 0.683
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.529
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: # 两种无 VOC 白炭黑界面改性路线综合：BEP（Journal-029）与 ESSBR

## 1. 直接回答

Journal-029 的 BEP 与 的 ESSBR 均为无 VOC 白炭黑界面改性路线，二者核心机理一致——均通过环氧基团与 SiO₂ 表面硅羟基的开环反应建立界面化学作用，但角色定位不同：BEP 是外加的小分子偶联剂，通过环氧-硅羟基反应与多硫键硫化交联构建"填料-偶联剂-橡...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 88269 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.725
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.724
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-071
- 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能 / [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升 / [5.] α-SSBR在0°C下tan δ较...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 46674 ms
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.710
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.529
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- [SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料] - 改性/官能化路线:用 ESSBR 部分取代 SSBR,利用环氧基团与硅羟基反应 / SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料 | 0 ℃ tanδ | 轮胎胎面应用条件 | 抗湿滑性能优秀 | 有利于绿色轮胎胎面用 SiO2/SSBR/BR 纳米复合材料获得更好的抗湿...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 30200 ms
- **Faithfulness**: 0.930
- **Answer Relevancy**: 0.652
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.347
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- [SYS-01:硅氧烷化聚丁二烯 (TMPB) 改性 SSBR 体系] - 变量与对照:TMPB 接枝率 (2.5%, 3.8%, 5.4%, 7.5%) / [SYS-01:硅氧烷化聚丁二烯 (TMPB) 改性 SSBR 体系] - 表征方法:FT-IR, 1H NMR 表征,门尼粘度,硫化特性,机械力学性能,Payne 效应,动态力学性能,阿克隆磨耗测试 / ...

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
