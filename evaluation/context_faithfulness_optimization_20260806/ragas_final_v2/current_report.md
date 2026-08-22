# RAGAS 评测报告

**生成时间**: 2026-08-07T02:56:46.192818<br>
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
| **Faithfulness（忠实度）** | 0.956 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.623 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.400 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.517 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.552 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 56306 ms | 系统响应速度 |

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
- **响应时间**: 51318 ms
- **Faithfulness**: 0.882
- **Answer Relevancy**: 0.685
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.586
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 根据Journal-071文献，氨基官能化对体系的影响如下：
- 白炭黑分散：在溶聚丁苯橡胶（SSBR）中引入氨基官能团可改善白炭黑的分散性（参考文献：《通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性》；作者：Chongzhi Sun、Shipeng Wen、Hongwei Ma、Yang Li、Liang Chen、Zhao Wang、Binbin Yuan、Li Liu；来源：期刊论文；年...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 48952 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.469
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.474
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 关键特征值: - Tg (tan δ 峰值): -26 ℃ - tan δ (0 ℃): 0.4(湿地抓地力指标) - tan δ (60 ℃): ~0.08(滚动阻力指标)
- Payne effect study of uncured compounds In general, the silica-filled rubber compounds had a larg...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 55290 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.462
- **Context Precision**: 0.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.557
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60 ℃,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 基体与填料:苯乙烯单体、氯丙基七异丁基多面体低聚倍半硅氧烷(POSS-Cl)、双锂引发剂、环己烷溶剂、四氢呋喃(THF)结构调节剂。
- 封端效率 | 最佳反应条件下 | 封端效率达到 80% 以...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 39610 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.860
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.583
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 基于提供的证据，ESSBR 作为无 VOC 大分子偶联剂的收益与局限评价如下：

收益
- 环保替代潜力：ESSBR 无 VOCs 排放，有望取代传统含有 VOCs 排放的硅烷偶联剂 TESPD。
- 抗湿滑性能提升：环氧化后 0°C 的 tanδ 值上升，抗湿滑性能随环氧化程度提高而增强，有利于绿色轮胎胎面用 SiO₂/SSBR/BR 纳米复合材料获得更好的抗湿滑性能。
- 优化填料分散与抑制 ...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 54464 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.730
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.658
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
- **响应时间**: 21135 ms
- **Faithfulness**: 0.944
- **Answer Relevancy**: 0.805
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.693
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### 低Tg官能化SBR胎面配方边界
- 橡胶基体：每100重量份橡胶(phr)含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)，其聚合物链内带有含胺官能团的烷氧基硅烷部分。
- 辅助弹性体：含0至20 phr的额外高不饱和二烯弹性体。
- 增塑系统与流变指标：含有效量的增塑树脂（Tg至少为25°C，可通过DSC按ASTM D3418测定，可选区间如25~95°C、40~85°C或60~80...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 65821 ms
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.603
- **Context Precision**: 0.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.585
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 0 ℃ tanδ | 不同 GO 含量及改性 | 样品在 0°C的 tanδ值提高且均高于 ESSBR/GO 样品 | 加入 D400 改性的样品抗湿滑性能要优于未改性样品 | PDF p.107,中（经整理或换算）,reported
- VOC-Free 技术优势 - BEP 不释放乙醇等挥发性副产物 - 符合日益严格的环保法规 - 混炼车间空气质量改善
- the h...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 70027 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.394
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.462
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 白炭黑分散改善评价:优引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升。
- 胎面包含基于可交联橡胶组合物的橡胶组合物[PDF p.19] - 每100重量份橡胶(phr)包含大于80 phr的改性苯乙烯-丁二烯橡胶(SBR)组分,该组分在其聚合物链内具有带有胺官能团的烷氧基硅烷部分[PDF p.19] - ...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 88854 ms
- **Faithfulness**: 0.905
- **Answer Relevancy**: 0.654
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.525
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 实施例3中,使用环戊烷溶剂、40°C反应2小时且甲酸与过氧化氢用量较低时,制得的环氧化溶聚丁苯橡胶干燥后测得环氧度为6.87% [PDF p.4]。
- 0 ℃ tanδ | 不同环氧度 | 环氧化后 0°C的 tanδ值上升 | 抗湿滑性能随着环氧化程度的提高而增强 | PDF p.73,中（经整理或换算）,reported
- [0006]本发明是环氧化溶聚丁苯橡胶的...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 67585 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.570
- **Context Precision**: 0.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.392
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 在氮气保护下加入溶剂环己烷、质量比为1:3~4的苯乙烯和丁二烯的混合物、双锂引发剂的四氢呋喃溶液,50°C反应3小时后,然后升温到65~75 ℃,加入卤代硅烷偶联剂进行封端反应,反应0.5~2小时后出料得到端基官能化溶聚丁苯橡胶液 - 所述的卤代硅烷偶联剂与双锂引发剂的摩尔比为0.5~5:1 - 将质量为上述端基官能化溶聚丁苯橡胶液中的端基官能化溶聚丁苯橡胶的3~10wt...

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
