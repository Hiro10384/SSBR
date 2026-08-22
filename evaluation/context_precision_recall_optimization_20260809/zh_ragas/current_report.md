# RAGAS 评测报告

**生成时间**: 2026-08-09T13:15:59.146829<br>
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
| **Faithfulness（忠实度）** | 0.850 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.630 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.450 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.450 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.598 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 0.967 | 期望文献样本召回率 |
| **Source Coverage** | 0.967 | 期望知识库来源覆盖率 |
| **平均响应时间** | 74491 ms | 系统响应速度 |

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
- **响应时间**: 47763 ms
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.673
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.636
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: - 白炭黑分散：通过在溶聚丁苯橡胶（SSBR）分子末端引入氨基官能团（参考文献：《通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性》；作者：Chongzhi Sun、Shipeng Wen、Hongwei Ma、Yang Li、Liang Chen、Zhao Wang、Binbin Yuan、Li Liu；来源：期刊论文；年份：2018；证据位置：第10页），并利用氨基与白炭黑表面羟基之间的相互...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 51788 ms
- **Faithfulness**: 0.429
- **Answer Relevancy**: 0.399
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.553
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 关键特征值: - Tg (tan δ 峰值): -26 ℃ - tan δ (0 ℃): 0.4(湿地抓地力指标) - tan δ (60 ℃): ~0.08(滚动阻力指标)
- 力学性能 | 100%定伸应力 | - | MPa
- 界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 64550 ms
- **Faithfulness**: 0.941
- **Answer Relevancy**: 0.836
- **Context Precision**: 0.500
- **Context Recall**: 0.500
- **Answer Correctness**: 0.625
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 推荐封端条件
- 温度与时间：封端温度为60°C，反应时间为50 min；加入DPE后15分钟打入封端剂（参考文献：《POSS 双端基官能化 SSBR 合成研究》；作者：李双珑；来源：学位论文；年份：2017；证据位置：第62页）。
- 摩尔配比：POSS/Li摩尔比为1.1；THF/Li摩尔比大于5（实验优化取值为20）。
- 添加剂与加料方式：封端前加入DPE（DPE/Li=1.2）以抑制副反...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 96547 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.570
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.737
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 0 ℃ tanδ | 不同环氧度 | 环氧化后 0°C的 tanδ值上升 | 抗湿滑性能随着环氧化程度的提高而增强 | PDF p.73,中（经整理或换算）,reported
- 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能 | PDF p.98,高（直接报告）,re...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 59354 ms
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.735
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.691
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 另取相同单体在50°C反应3小时后升温至65 ℃,加入γ-氯丙基三甲氧基硅烷(与引发剂摩尔比2:1)封端1小时,再加入基胶质量5%的纳米白炭黑(50g/L环己烷溶液),70°C回流5小时,脱溶剂后80°C反应3小时制得端基官能化复合材料,最后混炼额外25wt%白炭黑并硫化[PDF p.7][PDF p.8]。
- Payne效应(ΔG'): 实施例4的G'-ε%曲线显示白...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 53883 ms
- **Faithfulness**: 0.929
- **Answer Relevancy**: 0.821
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.755
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: Patent-026低Tg官能化SBR胎面配方的边界条件如下：每100重量份橡胶(phr)包含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分，该组分在其聚合物链内具有带有胺官能团的烷氧基硅烷部分。配方包含0至20 phr的额外高不饱和二烯弹性体。配方包含有效量的增塑系统，该系统包括玻璃化转变温度(Tg)至少为25°C的增塑树脂和增塑液体（参考文献：《具有低Tg官能化SBR的轮胎胎面》；作者...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 84484 ms
- **Faithfulness**: 0.917
- **Answer Relevancy**: 0.577
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.431
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- Journal-029 来自 Ye 等人 (Composites Part B, 2020) 的研究,使用商业 SSBR (Buna VSL 5025-2HM) 与 SiO2 复合,研究新型无 VOC 界面偶联剂 BEP 的性能增强效果。
- 环氧化溶聚丁苯橡胶可以制作绿色轮胎胎面胶,环氧度为 8% 时,橡胶的 0°C损耗因子较高且低于硅烷改性剂样品,说明环氧化改性的样品...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 84779 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.410
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.553
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- α,ω-SSBR/白炭黑复合材料的紧密结合橡胶层厚度最大(25.6 nm),界面相互作用最强。
- 本发明提供了一种用于轮胎胎面的橡胶组合物,其基于每100重量份橡胶(phr)包含:大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分,该组分在其聚合物链内具有带有胺官能团的烷氧基硅烷部分
- F-SSBR中的氨基与白炭黑表面的羟基形成强氢键相互作用。...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 110382 ms
- **Faithfulness**: 0.625
- **Answer Relevancy**: 0.666
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.615
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 实施例3中,使用环戊烷溶剂、40°C反应2小时且甲酸与过氧化氢用量较低时,制得的环氧化溶聚丁苯橡胶干燥后测得环氧度为6.87% [PDF p.4]。
- 0 ℃ tanδ | 不同环氧度 | 环氧化后 0°C的 tanδ值上升 | 抗湿滑性能随着环氧化程度的提高而增强 | PDF p.73,中（经整理或换算）,reported
- [0009]实施例1: 将6.034gS...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, journal::Journal-071
- **响应时间**: 91384 ms
- **Faithfulness**: 0.850
- **Answer Relevancy**: 0.618
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.381
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 0.667
- **Source Coverage**: 0.667

**回答摘要**: ## 证据约束回答

- tanδ (0 ℃) | V4 组 | 0.877 | V4 > V5 (0.850) | PDF p.57,低（图表估读）,reported
- 动态力学 | 60°C下的tan δ | 降低 | - | 良好
- 将为基胶10wt%的纳米白炭黑粉体与环己烷溶剂混合成20g/L的溶液,并充分搅拌,加入到溶聚丁苯胶液中,在搅拌的作用下,90 ℃ 加热回流反应2.5个小时,...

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
