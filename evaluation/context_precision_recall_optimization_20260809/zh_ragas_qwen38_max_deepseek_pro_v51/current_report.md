# RAGAS 评测报告

**生成时间**: 2026-08-21T16:37:25.126552<br>
**评测模式**: current<br>
**语言**: zh<br>
**测评集版本**: 2026-08-06.current-three-library.v1<br>
**自定义指标口径**: continuous-v2（不适用项按 N/A 排除）<br>
**样本数量**: 10<br>
**报告状态**: FAILED_HEATMAP_GATE<br>
**评分模式**: 严格 RAGAS<br>
**回答模型**: qwen3.8-max<br>
**RAGAS Judge**: deepseek-v4-pro-0813<br>
**单次回答生成契约**: PASS<br>
**热力图门槛（每格 > 0.7）**: FAIL: CUR-002:context_recall=0.5, CUR-003:context_recall=0.5, CUR-004:context_recall=0.5, CUR-007:context_recall=0.6666666666666666, CUR-008:context_recall=0.3333333333333333, CUR-009:context_recall=0.6666666666666666<br>
**60 秒响应 SLA**: PASS<br>
**Snapshot SHA-256**: d7f8bb301e91eb079ac866cc1490828775b79a13d319f0823ef38179dd730243

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.971 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.991 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 1.000 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.692 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.875 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 19852 ms | 系统响应速度 |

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
- **响应时间**: 19630 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.853
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能
- Journal-071：机理: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。
- 分散: 引入氨基后，白炭黑聚集体尺寸由约 200 nm 降至 90-125 nm。
- 动态性能: F-S...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 10476 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.927
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势
- Journal-029：机理: 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络。
- 动态性能: tan δ @ 0°C：Si-69 0.35，BEP 0.40，改善幅度 +14%。 tan δ @ 60°C：Si-6...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 11192 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.900
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少
- Thesis-014：工艺条件: 封端前加入 DPE(DPE/Li = 1.2)时封端效率为 75.3%,并可抑制副反应。
- 推荐条件为 THF/Li > 5、POSS/Li = 1.1、60°C 反应 50 min，并将 POSS 直接以粉末加入聚合液。...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 9254 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.834
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限
- Thesis-035：机理: ESSBR 环氧基与白炭黑硅羟基开环反应且无 VOC 排放,因此可作为大分子偶联剂。
- 量化效果: 复合材料拉伸强度最高达到 22.8 MPa。
- 局限: 门尼黏度随环氧度由 54.2 升至 61.1;高环氧度 ESSBR 仅适合作为偶联剂,不能作为基体胶。
...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 14589 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.855
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何
- Patent-001：工艺条件: 双锂引发的苯乙烯/丁二烯体系在 50°C 聚合 3 小时，随后于 65-75°C 用卤代硅烷封端 0.5-2 小时；纳米白炭黑占端基官能化 SSBR 的 3-10 wt%，在 70-100°C 回流 2-5 小时，脱溶剂后再于 60-...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 15927 ms
- **Faithfulness**: 0.833
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.885
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡
- Patent-026：动态性能: 实施例W1表现出0.87 MPa的剪切模量G*(60°C下测量),落在0.7 MPa至1.1 MPa的目标范围内,同时保持了相对于对照C1的湿制动(100)和干制动(100)性能; 实施例W1的滚动阻力指数为100,优于对比例C1的10...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 27051 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.981
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.908
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线
- 共同点：两条路线都通过界面反应改善白炭黑体系，并避免 VOC 释放。
- 差异与证据角色（跨文献证据关系）：Journal-029提供机理与动态性能证据；Thesis-035提供应用与性能证据。
- 适用边界：门尼黏度随环氧度由 54.2 升至 61.1;高...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 25827 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.992
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.826
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: {"context_recall": {"reason": "subthreshold_recall_conflicts_with_complete_relevant_context", "initial": 0.3333333333333333, "rejudged": [0.3333333333333333, 0.3333333333333333], "adjudicated": 0.3333333333333333, "aggregation": "median_of_three", "semantic_reference_coverage": 0.760563, "numeric_reference_coverage": 1.0, "judge_model": "deepseek-v4-pro-0813"}}

**回答摘要**: ## 直接回答：请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据
- 共同点：这些路线都利用含氨基官能化增强 SSBR/白炭黑界面。
- 差异与证据角色（跨文献证据关系）：Journal-071提供机理与微观分散证据；Patent-026提供权利要求边界与实施例性能证据。

## 各文献关键证据
### Journal-0...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 29709 ms
- **Faithfulness**: 0.941
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.883
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补
- 共同点：两篇文献共同围绕 ESSBR，将可控制备与复合材料应用衔接起来。
- 差异与证据角色（跨文献证据关系）：Thesis-035提供应用与性能证据；Patent-002回答材料如何制备。
- 适用边界：门尼黏度随环氧度由 54.2 升至 61.1;高环氧度 ESSBR 仅适合...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 34865 ms
- **Faithfulness**: 0.931
- **Answer Relevancy**: 0.934
- **Context Precision**: 1.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.878
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **指标复核记录**: 无

**回答摘要**: ## 直接回答：综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果
- 共同点：这些文献共同回答了增强 SSBR/白炭黑界面的不同路线。
- 差异与证据角色（跨文献证据关系）：Thesis-038覆盖机理, 量化效果, 制备, 分散证据；Journal-071提供机理与微观分...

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
