# RAGAS 评测报告

**生成时间**: 2026-08-13T14:42:03.715832<br>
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
| **Faithfulness（忠实度）** | 0.911 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.706 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.833 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.850 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.638 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 76729 ms | 系统响应速度 |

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
- **响应时间**: 26207 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.791
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.735
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-071
- 机理 / 分散: 通过活性阴离子聚合将含氨基的1,1-二苯基乙烯(DPE)衍生物引入SSBR链中或链端,利用氨基与白炭黑表面羟基的氢键作用显著改善白炭黑分散并提升轮胎胎面胶的综合性能。
- 分散: [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-125 nm,三维TXM和SEM均证实分散性大幅提升。
- 动态性能: [...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 18153 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.731
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.492
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-029
- 机理: [2.] 界面改性机制 - 环氧基开环与 SiO2 硅羟基反应 - 多硫键 (-Sx-) 参与硫化交联 - 形成填料-偶联剂-橡胶共价网络
- 动态性能: [DMA tan δ-温度曲线] - tan δ 范围: 0.065-0.72 - Tg (tan δ 峰值): -26°C - tan δ (0°C): 0.4(湿地抓地力指标...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 21344 ms
- **Faithfulness**: 0.444
- **Answer Relevancy**: 0.687
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.774
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 工艺条件: [SYS-01:POSS 双端基官能化聚苯乙烯(POSS-PS-POSS)] - 关键工艺条件:最佳条件:THF/Li 摩尔比大于 5,POSS/Li 摩尔比等于 1.1,反应温度 60°C,反应时间 50 min,封端剂不用稀释直接以粉末加入聚合液中。
- 工艺条件 / 效率: SYS-03:POSS 双端基官能化溶聚丁苯橡胶(POSS-所引SSBR...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 21634 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.637
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.788
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 收益 / 局限: SYS-01:环氧化溶聚丁苯橡胶(ESSBR)制备 | 门尼粘度 | 不同环氧度 | SSBR2557 为 54.2,ESSBR 1% 为 54.7,3% 为 56.5,5% 为 58.8,7% 为 61.1,随环氧化程度增加明显提升 | 环氧化后门尼粘度升高 | PDF p.70,高（直接报告）,reported | | 0°C tanδ | ...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 41105 ms
- **Faithfulness**: 0.947
- **Answer Relevancy**: 0.764
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.598
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Patent-001
- 工艺条件: [实施例1] 另取相同单体在50°C反应3小时后升温至65°C,加入γ-氯丙基三甲氧基硅烷(与引发剂摩尔比2:1)封端1小时,再加入基胶质量5%的纳米白炭黑(50g/L环己烷溶液),70°C回流5小时,脱溶剂后80°C反应3小时制得端基官能化复合材料,最后混炼额外25wt%白炭黑并硫化[PDF p.7][PDF p.8]。
- 工...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 166082 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.837
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.327
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### Patent-026 低 Tg 官能化 SBR 胎面配方边界

基于权利要求 1，配方边界如下：

- 改性

## 必需证据补充

- [实施例F1] 在轮胎测试中(相对于对照C1归一化为100),湿制动指数为97.0,干制动指数为99.7,滚动阻力指数为107.9 [PDF p.17]。
- [对比例C1] 该组合物的MA100@23°C为1.4 MPa,60°C下的剪切模量G*为1....

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 205188 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.644
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.621
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

### Journal-029
- 机理 / 量化效果: [DMA tan δ-温度曲线] - 环氧基开环与 SiO2 硅羟基反应 - 形成填料-偶联剂-橡胶共价网络 / 3. | tan δ @ 0°C | 0.35 | 0.40 | +14% | | tan δ @ 60°C | 0.12 | 0.08 | -33%
- 量化效果: [DMA tan δ-温度曲线] BE...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 70389 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.632
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.669
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答

Journal-071 与 Patent-026 分别从“微观分散机理”和“宏观轮胎性能”两个层面支持含氨基/胺官能化路线改善白炭黑/SSBR 体系：前者给出氨基与白炭黑羟基氢键作用、聚集体尺寸下降及 60°C tan δ 降低的证据；后者给出含胺官能团烷氧基硅烷改性 SBR 的配方组成与轮胎测试指数
- [1.] 引入氨基后,白炭黑聚集体尺寸从约200 nm显著降低至90-12...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 127304 ms
- **Faithfulness**: 0.714
- **Answer Relevancy**: 0.676
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.853
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 应用 / 机理: [SYS-02:二氧化硅/ESSBR/SSBR/BR 纳米复合材料] - 改性/官能化路线:用 ESSBR 部分取代 SSBR,利用环氧基团与硅羟基反应 / | 拉伸强度 | 不同复合材料样品 | 最高达到 22.8 MPa (样品 g) | 与 TESPD 改性的二氧化硅/橡胶纳米复合材料相比,具有更好的性能 | PDF p.98,高（直接报告...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 69882 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.665
- **Context Precision**: 0.833
- **Context Recall**: 0.500
- **Answer Correctness**: 0.521
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

###
- 机理 / 收益: 阐明了硅氧烷基团与白炭黑表面硅羟基反应改善分散性及动态力学性能的机理(PDF p.18,中（经整理或换算）,reported)
- 量化效果: [SYS-01:硅氧烷化聚丁二烯 (TMPB) 改性 SSBR 体系] - 表征方法:FT-IR, 1H NMR 表征,门尼粘度,硫化特性,机械力学性能,Payne 效应,动态力学性能,阿克隆磨耗测试
-...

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
