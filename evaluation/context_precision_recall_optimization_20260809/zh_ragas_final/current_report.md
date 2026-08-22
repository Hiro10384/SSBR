# RAGAS 评测报告

**生成时间**: 2026-08-09T17:38:10.313334<br>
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
| **Faithfulness（忠实度）** | 0.865 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.660 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.850 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.833 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.557 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 38113 ms | 系统响应速度 |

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
- **响应时间**: 13181 ms
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.783
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.570
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: - 分散改善机制：通过活性阴离子聚合将含氨基的 1,1-二苯基乙烯(DPE)衍生物引入 SSBR 链中或链端，利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散，并提升轮胎胎面胶的综合性能。
- 动态性能（滚动阻力）：F-SSBR 复合材料在 60°C 下的 tan δ 降低，表明滚动阻力减小。
- Payne 效应的解释：α,ω-SSBR 表现出最高的 Payne 效应，其原因并非分散不良，而...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 34667 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.998
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.395
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 的机理与动态性能优势如下：

一、机理优势（界面反应活性）
1. 更高的硅羟基反应效率：BEP 中大部分环氧基可与二氧化硅发生开环反应，而传统 Si-69（TESPT）中仅有约 30% 的硅乙氧基能与二氧化硅反应，说明 BEP 的界面偶联效率显著更高 （参考文献：《采用无VOC界面白炭黑偶联剂提升橡胶复合材料性能》；作者：Ye...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 11877 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.537
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.803
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 推荐封端条件（ev-summary-5b65aa73ecbf）：THF/Li 摩尔比大于 5，POSS/Li 摩尔比等于 1.1，反应温度 60°C，反应时间 50 min；封端剂不用稀释，直接以粉末加入聚合液中。

封端效率（ev-summary-5b65aa73ecbf）：封端前打入 DPE（DPE/Li=1.2）时封端效率为 75.3%；封端前打入 PS 时封端效率为 63.8%。未加 DP...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 18079 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.731
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.509
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 收益
- 环保性：通过制备不同环氧度的 ESSBR 用作大分子偶联剂，可完全消除挥发性有机化合物（VOC）排放。
- 性能提升：环氧化后 0°C 的 tanδ 值上升，抗湿滑性能随环氧化程度提高而增强；同时 Payne 效应（G′）明显减小，表明填料聚集趋势明显减小。
- 综合性能与替代性：在 SiO2/ESSBR/SSBR/BR 纳米复合材料中，拉伸强度最高可达 22.8 MPa（样品 g），与...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 20949 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.581
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.857
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## Patent-001 关键工艺窗口与实施例 1 动态性能

### 关键工艺窗口（端基官能化 SSBR/白炭黑复合材料制备）

专利限定的核心工艺窗口为：将占橡胶质量 3~10 wt% 的纳米白炭黑粉体与环己烷混合后加入胶液中，在 70~100°C 加热回流反应 2~5 小时，脱除溶剂后于 60~120°C 再反应 0.5~6 小时并干燥，使分子末端与填料牢固键接。

### 实施例 1 动...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 24662 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.635
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 胎面包含基于可交联橡胶组合物的橡胶组合物[PDF p.19] - 每100重量份橡胶(phr)包含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分,该组分在其聚合物链内具有带有胺官能团的烷氧基硅烷部分[PDF p.19] - 包含0至20 phr的额外高不饱和二烯弹性体[PDF p.19] - 包含有效量的增塑系统,该系统包括玻璃化转变温度Tg至少为25°C的增塑树...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 55853 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.565
- **Context Precision**: 0.500
- **Context Recall**: 0.667
- **Answer Correctness**: 0.591
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料 | 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能 | PDF p.98,高（直接报告）,reported | | - 潜在代价:高环氧度橡胶加工性变差,门尼粘度升高,混炼工艺难度增大 | - 不可外推范...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 70576 ms
- **Faithfulness**: 0.071
- **Answer Relevancy**: 0.491
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.366
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 该组合物的MA100@23°C为1.4 MPa,60°C下的剪切模量G*为1.0 MPa,23°C下的最大Tan Delta为0.325,Tg为-20.0 ℃ [PDF p.17]。
- α,ω-SSBR/白炭黑复合材料的紧密结合橡胶层厚度最大(25.6 nm),界面相互作用最强。
- ## 保护范围边界与局限实施例W1的湿制动指数为100(归一化基准),优于对比例C1的...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 49726 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.654
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.461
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
- **响应时间**: 81561 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.627
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.515
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

三种路线均通过引入可与白炭黑表面羟基相互作用的官能基团来改善界面：氨基官能化利用氢键作用，硅氧烷添加剂利用硅氧烷基团与表面硅羟基的反应，端基官能化通过分子末端与填料键接；三者均报告了填料分散性改善、结合胶含量或界面层厚度增加，以及滚动阻力（60°C tanδ）降低等量化效果。

## 逐来源证据

### Journal-071（氨基官能化）

该文献通过活性阴离子聚合将含氨基的...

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
