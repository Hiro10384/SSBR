# RAGAS 评测报告

**生成时间**: 2026-08-09T15:31:08.870217<br>
**评测模式**: current-subset<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**样本数量**: 3<br>
**报告状态**: VALID<br>
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 1.000 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.699 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.833 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.889 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.529 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 25797 ms | 系统响应速度 |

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
- **响应时间**: 13069 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.631
- **Context Precision**: 0.833
- **Context Recall**: 1.000
- **Answer Correctness**: 0.581
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60 ℃,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 基体与填料:苯乙烯单体、氯丙基七异丁基多面体低聚倍半硅氧烷(POSS-Cl)、双锂引发剂、环己烷溶剂、四氢呋喃(THF)结构调节剂。
- 封端效率 | 封端前打入 DPE(DPE/Li=1.2) ...

---

### 样本 2: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 31072 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.667
- **Context Precision**: 0.833
- **Context Recall**: 0.667
- **Answer Correctness**: 0.457
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- VOC-Free 技术优势 - BEP 不释放乙醇等挥发性副产物 - 符合日益严格的环保法规 - 混炼车间空气质量改善界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络
- 环氧基团与硅羟基硅醇基的开环反应不产生挥发性有机化合物(PDF p.70,L4,reported)...

---

### 样本 3: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 33249 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.798
- **Context Precision**: 0.833
- **Context Recall**: 1.000
- **Answer Correctness**: 0.547
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

氨基官能化、硅氧烷添加剂和卤代硅烷端封三条路线均通过化学键合或氢键作用增强SSBR与白炭黑间的界面相互作用，从而改善填料分散性并同步优化动态力学性能（降低滚动阻力、提升抗湿滑性），但作用位点和量化效果各有侧重：氨基官能化借助氢键作用将白炭黑聚集体尺寸从约200 nm降至90–125 nm；硅氧烷添加剂通过硅氧烷基团与白炭黑表面硅羟基反应，使拉伸强度从13.0 MPa提升至16.7...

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
