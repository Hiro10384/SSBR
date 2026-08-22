# RAGAS 评测报告

**生成时间**: 2026-08-06T20:38:25.358026<br>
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
| **Faithfulness（忠实度）** | 0.427 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.651 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.333 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.433 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.479 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 0.500 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 26438 ms | 系统响应速度 |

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
- **响应时间**: 21139 ms
- **Faithfulness**: 0.810
- **Answer Relevancy**: 0.746
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.492
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 氨基官能化通过强氢键作用显著改善白炭黑分散并优化轮胎动态力学性能。具体机制与效果如下：

在分散性方面，氨基官能化SSBR中的氨基与白炭黑表面羟基形成强氢键，混炼过程中有效传递剪切力，促使填料聚集体破碎。白炭黑聚集体尺寸由原始样品的约200 nm缩减至90-125 nm，实现纳米级均匀分散。同时，强界面相互作用使填料周围紧密结合橡胶（TBR）层厚度由7.6 nm跃升至25.6 nm，极大增强了应力...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 19767 ms
- **Faithfulness**: 0.773
- **Answer Relevancy**: 0.794
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.683
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: BEP无VOC偶联剂在动态性能上全面超越传统Si-69，其核心机理在于通过无挥发副产物的界面交联路径实现更高效的白炭黑-橡胶协同作用。具体优势体现在以下两方面：

动态性能方面，BEP改性体系在60°C下的tanδ为0.08，较Si-69的0.12降低33%，有效抑制了高温滚动生热；同时0°C下的tanδ提升至0.40（较Si-69的0.35提高14%），显著强化了低温抗湿滑与抓地表现。该宽温域滞...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 13396 ms
- **Faithfulness**: 0.000
- **Answer Relevancy**: 0.206
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.076
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: RAG v2 数值校验已阻断原始生成答案，因为其中包含证据池未直接支持的数值。

- 被阻断数值数量: 3
- 证据充分性: sufficient
- 缺失要求: none
- 结论: 当前只能基于已检索证据做边界说明，不能输出上述未支持数值。...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 17478 ms
- **Faithfulness**: 0.846
- **Answer Relevancy**: 0.857
- **Context Precision**: 0.333
- **Context Recall**: 0.333
- **Answer Correctness**: 0.441
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据提供的文献证据，对 ESSBR 作为无 VOC 大分子偶联剂的收益与局限评价如下：

收益：
- 彻底消除 VOC 排放：采用 ESSBR 作为大分子偶联剂可完全消除传统工艺中的挥发性有机化合物（VOC）排放（参考文献：《环氧化溶聚丁苯橡胶/纳米填料复合材料的制备及性能研究》；作者：刘超豪；来源：学位论文；年份：2022）。
- 提升极性与填料相容性：环氧化处理首先提高了橡胶的极性，使其与极性...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 25341 ms
- **Faithfulness**: 0.600
- **Answer Relevancy**: 0.441
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.442
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据提供的证据，针对您的问题答复如下：

- 关键工艺参数/窗口：证据未直接以“工艺窗口”进行汇总，但明确了端基官能化SSBR/白炭黑复合材料的具体合成与加工条件。聚合反应通常在50℃下进行3小时，随后升温至70℃或75℃加入硅烷偶联剂进行封端反应1小时（参考文献：《端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法》；作者：赵素合、刘晓、张兴英、李小林、白玉；来源：专利；年份：2008）。填料缩...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 14070 ms
- **Faithfulness**: 0.909
- **Answer Relevancy**: 0.751
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 配方边界
根据专利文献，该低Tg官能化SBR胎面配方的关键参数边界如下：
- 增塑树脂的玻璃化转变温度（Tg）需至少为 25 °C （参考文献：《具有低Tg官能化SBR的轮胎胎面》；作者：Piffard, Olivier、Bernard, Abigail；来源：专利；年份：2020）（参考文献：《具有低Tg官能化SBR的轮胎胎面》；作者：Piffard, Olivier、Bernard, Abig...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029
- **响应时间**: 35471 ms
- **Faithfulness**: 0.000
- **Answer Relevancy**: 0.816
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.375
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

综合两种无VOC白炭黑界面改性路线，小分子双环氧丙基多硫化物（BEP）在降低VOC排放与混炼能耗方面优势明确；而大分子环氧化SSBR（ESSBR）在改善二氧化硅分散性、抑制Payne效应及降低滚动阻力方面表现更优。推荐根据核心目标选择：优先环保与加工节能选BEP，优先动态力学与分散性能选ESSBR。

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|------|-...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, patent::Patent-026
- **响应时间**: 37629 ms
- **Faithfulness**: 0.154
- **Answer Relevancy**: 0.608
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.524
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

含氨基官能化路线主要通过强极性基团增强SSBR与白炭黑的界面相互作用来改善填料分散。

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|------|--------|--------|
| 推荐官能团 | 氨基 / 氨基硅氧烷 | 高 |
| 推荐试剂 | 氨基硅烷类（链中引入） | 高 |
| 推荐官能化程度 | 数据不足 | 低 |

## 关键数据支撑

-...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: patent, thesis
- **检索样本**: patent::Patent-002, thesis::Thesis-035, patent::Patent-002, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 42260 ms
- **Faithfulness**: 0.154
- **Answer Relevancy**: 0.610
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.609
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

Patent-002 提供了环氧基团可控引入的合成路线， 验证了该改性橡胶在纳米填料复合体系中的界面增强效应，两者形成“分子结构调控-宏观性能验证”的完整闭环。推荐采用 H2O2/HCOOH 原位过酸体系制备环氧度 7%-25% 的 ESSBR，作为大分子偶联剂替代传统硅烷。

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|------|--------|----...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, thesis::Thesis-038, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 37829 ms
- **Faithfulness**: 0.029
- **Answer Relevancy**: 0.683
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.814
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

氨基官能化通过分子链官能团与白炭黑表面羟基的强相互作用改善填料分散；硅氧烷添加剂主要提供定性改性趋势；卤代硅烷（γ-氯丙基三甲氧基硅烷）端封路线在界面结合上效果最明确，可使0℃ tanδ从0.269提升至0.417，同时60℃ tanδ由0.076降至0.069。

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|------|--------|--------|
...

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
