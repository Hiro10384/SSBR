# RAGAS 评测报告

**生成时间**: 2026-08-09T16:50:22.648888<br>
**评测模式**: current<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**样本数量**: 1<br>
**报告状态**: VALID<br>
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.923 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.630 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.750 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.500 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.553 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 69772 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 69772 ms
- **Faithfulness**: 0.923
- **Answer Relevancy**: 0.630
- **Context Precision**: 0.750
- **Context Recall**: 0.500
- **Answer Correctness**: 0.553
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

氨基官能化通过氨基与白炭黑表面羟基的氢键作用改善分散并提升胎面胶综合性能，可降低60°C tanδ（滚动阻力）；硅氧烷添加剂通过硅氧烷基团与白炭黑表面硅羟基的化学反应改善分散性及动态力学性能，并可降低门尼粘度、提升拉伸强度；端基官能化路线通过分子末端与填料牢固键接增强填料-聚合物相互作用，提升结合胶含量与拉伸强度并降低滚动阻力。三者均能改善白炭黑分散性，但高官能化程度可能带来力学...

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
