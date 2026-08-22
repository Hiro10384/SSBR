# RAGAS 评测报告

**生成时间**: 2026-08-11T17:21:43.956673<br>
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
| **Faithfulness（忠实度）** | 0.993 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.747 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.600 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.843 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.631 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 186584 ms | 系统响应速度 |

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
- **响应时间**: 55567 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.864
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.725
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 在 Journal-071 中，氨基官能化主要通过将含氨基的 1,1-二苯基乙烯（DPE）衍生物经活性阴离子聚合引入 SSBR 链中或链端，使氨基与白炭黑表面羟基产生氢键作用，从而改善白炭黑分散并提升轮胎胎面胶综合性能。

- 白炭黑分散改善：引入氨基后，白炭黑聚集体尺寸由约 200 nm 降低至 90–125 nm；三维 TXM 与 SEM 结果均证实分散性显著提升。

- 轮胎动态性能变化：
...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 88186 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.749
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.696
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Journal-029 中 BEP 相对 Si-69 的优势

- 环保与替代优势：BEP 为无 VOC 偶联剂，可满足欧盟 REACH 等环保法规，适用于绿色轮胎生产，并可直接替代传统 Si-69，且综合性能更优。

- 机理优势：BEP 通过环氧基开环与 SiO2 硅羟基反应，同时其多硫键（-Sx-）参与硫化交联，形成填料-偶联剂-橡胶共价网络。

- 动态性能优势：
- tan δ @ 0°...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 25073 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.933
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.583
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 针对 中 POSS 双端基官能化 SSBR（POSS-所引SSBR材料），证据给出的封端做法是：封端前先打入 DPE 或 PS，将大分子链末端转换为 St 结构，以避免副反应并提高封端效率。

- DPE 封端条件：封端前打入 DPE，DPE/Li = 1.2；对应 封端效率 75.3%。
- PS 封端条件：封端前打入 PS；对应 封端效率 63.8%。

证据未明确使用“推荐/最佳”表述；若按...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 23891 ms
- **Faithfulness**: 0.958
- **Answer Relevancy**: 0.704
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.659
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 收益

- ESSBR 可通过环氧基团与白炭黑表面硅羟基反应，用作部分取代 SSBR 的大分子偶联剂，从而实现“无 VOC/完全消除 VOC 排放”的偶联路线。
- 在绿色轮胎胎面用 SiO₂/SSBR/BR 纳米复合材料中，ESSBR 有利于获得更好的抗湿滑性能和更低的滚动阻力，并有望取代传统会产生 VOCs 的硅烷偶联剂 TESPD。
- 环氧化后 0°C tanδ 上升，说明抗湿滑性能随环氧...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 227685 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.806
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.859
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Patent-001 关键工艺窗口

- 聚合窗口：在氮气保护下，苯乙烯和丁二烯混合物在双锂引发剂作用下于 50°C 聚合 3 小时。
- 封端窗口：随后升温至 65~75°C，加入卤代硅烷偶联剂封端反应 0.5~2 小时，得到端基官能化 SSBR 胶液。
- 封端剂用量窗口：实施例中卤代硅烷偶联剂与引发剂摩尔比为 0.5:1~5:1。
- 白炭黑复合窗口：实施例中纳米白炭黑加入量为基胶质量 3%...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 133402 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.775
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.753
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Patent-026 的低 Tg 官能化 SBR 胎面配方边界

- Patent-026 的名称为“具有低Tg官能化SBR的轮胎胎面”。
- 实施例 W1 的 Tg 为 -19.9°C；对比例 C1 的 Tg 为 -20.0°C。
- 权利要求 1 的胎面配方边界包括：胎面包含基于可交联橡胶组合物的橡胶组合物。
- 每 100 重量份橡胶（phr）包含大于 80 phr 的改性苯乙烯-丁二烯橡胶...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 166604 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.747
- **Context Precision**: 0.000
- **Context Recall**: 0.600
- **Answer Correctness**: 0.470
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 1. 直接回答

Journal-029 的 BEP 路线在证据中明确为无 VOC 白炭黑/SiO₂ 界面偶联剂路线，其作用包括环氧基开环与 SiO₂ 硅羟基反应、多硫键参与硫化交联，并伴随 tan δ 指标改善。 的 ESSBR 路线通过环氧基团与白炭黑相互作用降低填料聚集，并在二氧化硅/ESSBR/SSBR/BR 体系中给出拉伸强度数据，但所给证据未直接报告 VOC 信息。

## 2....

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 301986 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.602
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.564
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
- **响应时间**: 538629 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.641
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.629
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
- **响应时间**: 304812 ms
- **Faithfulness**: 0.972
- **Answer Relevancy**: 0.652
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.376
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [SYS-01:硅氧烷化聚丁二烯 (TMPB) 改性 SSBR 体系] - 变量与对照:TMPB 接枝率 (2.5%, 3.8%, 5.4%, 7.5%) / [SYS-01:硅氧烷化聚丁二烯 (TMPB) 改性 SSBR 体系] - 表征方法:FT-IR, 1H NMR 表征,门尼粘度,硫化特性,机械力学性能,Payne 效应,动态力学性能,阿克隆磨耗测试 / SYS-...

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
