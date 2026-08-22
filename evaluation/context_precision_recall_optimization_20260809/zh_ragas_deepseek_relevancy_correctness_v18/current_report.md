# RAGAS 评测报告

**生成时间**: 2026-08-14T15:41:07.014726<br>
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
| **Faithfulness（忠实度）** | 0.941 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.656 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.850 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.867 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.690 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 0.900 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 69204 ms | 系统响应速度 |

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
- **响应时间**: 81802 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.782
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.655
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性
- 机理: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。
- 分散: 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升。
- 动态性能: F-SSBR复合材...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 31816 ms
- **Faithfulness**: 0.733
- **Answer Relevancy**: 0.664
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.565
- **Citation Accuracy**: 0.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 采用无VOC界面白炭黑偶联剂提升橡胶复合材料性能
- 机理: 界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络。
- 动态性能: tan δ 范围: 0.065-0.72 - Tg (tan δ 峰值): -26°C - tan δ (0°C): 0.4(湿地抓地力指标) - tan δ (60°C): ~0.0...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 27982 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.820
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.818
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## POSS 双端基官能化 SSBR 合成研究
- 工艺条件: 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60°C,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 效率: 封端效率：封端前打入 DPE(DPE/Li=1.2)，封端效率为 75.3%；未加 DPE 易发生副反应。 封端效率：封端前打入 PS，封端效率为 ...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 10410 ms
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.459
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.519
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 环氧化溶聚丁苯橡胶/纳米填料复合材料的制备及性能研究
- 收益: 环氧基团与硅羟基硅醇基的开环反应不产生挥发性有机化合物; 制备具有不同环氧度的环氧化溶聚丁苯橡胶(ESSBR),将其用作大分子偶联剂以完全消除挥发性有机化合物(VOC)排放。
- 局限: 门尼粘度：不同环氧度，SSBR2557 为 54.2,ESSBR 1% 为 54.7,3% 为 56.5,5% 为 58.8,7% 为 61...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 89851 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.698
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.908
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法
- 工艺条件: 在氮气保护下加入溶剂环己烷、质量比为1:3~4的苯乙烯和丁二烯的混合物、双锂引发剂的四氢呋喃溶液,50°C反应3小时后,然后升温到65~75°C,加入卤代硅烷偶联剂进行封端反应,反应0.5~2小时后出料得到端基官能化溶聚丁苯橡胶液 - 所述的卤代硅烷偶联剂与双锂引发剂的摩尔比为0.5~5:1 - 将质量为上述端基官能化溶聚丁...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 27210 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.767
- **Context Precision**: 1.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.589
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 具有低Tg官能化SBR的轮胎胎面
- 动态性能: 在轮胎测试中作为基准(归一化为100),湿制动指数为88.1,干制动指数为96.4,滚动阻力指数为107.7。
- 配方边界: 0至20 phr的额外高不饱和二烯弹性体; 80 phr至150 phr的无机增强填料; 有效量的增塑系统,该系统包括玻璃化转变温度Tg至少为25°C的增塑树脂和增塑液体,其中该增塑系统的有效量使橡胶组合物在60°C...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 52389 ms
- **Faithfulness**: 0.958
- **Answer Relevancy**: 0.565
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.617
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答：共同点、差异与证据角色
- 跨文献证据关系：Journal-029提供机理与微观分散证据；Thesis-035覆盖机理证据。

## 各文献关键证据
### 采用无VOC界面白炭黑偶联剂提升橡胶复合材料性能
- 机理: 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络。
- tan δ @ 60°C：Si-69 0.12...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 117447 ms
- **Faithfulness**: 0.929
- **Answer Relevancy**: 0.574
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.822
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答：共同点、差异与证据角色
- 跨文献证据关系：Journal-071提供机理与微观分散证据；Patent-026提供权利要求边界与实施例性能证据。

## 各文献关键证据
### 通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性
- 机理: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 146643 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.573
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.535
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答：共同点、差异与证据角色
- 跨文献证据关系：Thesis-035回答材料如何应用及其性能边界；Patent-002回答材料如何制备。

## 各文献关键证据
### 环氧化溶聚丁苯橡胶/纳米填料复合材料的制备及性能研究
- 应用: 拉伸强度；不同复合材料样品；最高达到 22.8 MPa (样品 g)；与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能；- 预期收益...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 106486 ms
- **Faithfulness**: 0.957
- **Answer Relevancy**: 0.661
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.868
- **Citation Accuracy**: 1.000
- **Recommendation**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答：共同点、差异与证据角色
- 跨文献证据关系：Thesis-038覆盖机理, 量化效果证据；Journal-071提供机理与微观分散证据；Patent-001提供权利要求边界与实施例性能证据。

## 各文献关键证据
### 硅氧烷官能化聚合物的制备及其改性白炭黑补强 SSBR 性能的研究
- 机理: 针对白炭黑在 SSBR 中分散困难、相容性差的问题,制备三种硅氧烷官能化聚合物(T...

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
