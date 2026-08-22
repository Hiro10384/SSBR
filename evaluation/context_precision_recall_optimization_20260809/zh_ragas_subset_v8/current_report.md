# RAGAS 评测报告

**生成时间**: 2026-08-09T16:44:25.533098<br>
**评测模式**: current<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**样本数量**: 3<br>
**报告状态**: VALID<br>
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.930 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.714 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.935 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 1.000 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.593 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 52292 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 48636 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.561
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.813
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: - 推荐封端条件：THF/Li 摩尔比大于 5，POSS/Li 摩尔比等于 1.1，反应温度 60°C，反应时间 50 min，封端剂不用稀释直接以粉末加入聚合液中。
- 封端前打入 DPE（DPE/Li=1.2）时，封端效率为 75.3%。
- 封端前打入 PS 时，封端效率为 63.8%。
- SSBR 体系中加 PS 改性的封端效率低于加 DPE。未加 DPE 或 PS 时易发生副反应，封端...

---

### 样本 2: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 63761 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.866
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.547
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

Journal-029 的 BEP 偶联剂与 的 ESSBR 环氧化改性分别通过小分子偶联剂和环氧化橡胶本体两条无 VOC 路线实现白炭黑界面改性，二者均以环氧基与 SiO₂ 硅羟基的开环反应为核心机理，但适用体系与性能侧重点存在差异。

---

## 逐来源证据

### Journal-029（Ye 等，2020，Composites Part B）：BEP 界面偶联剂

...

---

### 样本 3: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 44479 ms
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.714
- **Context Precision**: 0.804
- **Context Recall**: 1.000
- **Answer Correctness**: 0.420
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

三种官能化路线均通过不同的化学作用强化 SSBR 与白炭黑界面：氨基官能团靠氢键作用改善分散，硅氧烷基团通过与硅羟基反应增强界面结合，卤代硅烷端封则通过分子末端与填料的牢固键接提升界面强度；三者均能显著降低 Payne 效应和滚动阻力（60°C tanδ），提升拉伸强度。

---

## 逐来源证据

### Journal-071 — 氨基官能化路线

氨基官能化的机理是通过...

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
