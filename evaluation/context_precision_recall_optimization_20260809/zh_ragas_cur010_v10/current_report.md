# RAGAS 评测报告

**生成时间**: 2026-08-09T16:56:55.757179<br>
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
| **Faithfulness（忠实度）** | 0.867 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.909 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 1.000 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 1.000 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.458 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 37383 ms | 系统响应速度 |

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
- **响应时间**: 37383 ms
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.909
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.458
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

氨基官能化通过氢键作用、硅氧烷添加剂通过硅羟基缩合反应、卤代硅烷端封通过末端定向缩合键接，均可改善 SSBR/白炭黑界面相互作用与填料分散性，但三者的作用位点、结合方式和量化效果存在差异。

---

## 逐来源证据

### Journal-071（氨基官能化）

氨基官能化通过活性阴离子聚合将含氨基的 DPE 衍生物引入 SSBR 链中或链端，利用氨基与白炭黑表面羟基的氢键...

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
