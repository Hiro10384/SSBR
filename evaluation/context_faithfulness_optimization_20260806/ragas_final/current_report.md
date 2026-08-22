# RAGAS 评测报告

**生成时间**: 2026-08-07T01:35:51.505902<br>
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
| **Faithfulness（忠实度）** | 0.787 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.593 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.025 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.092 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.359 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 1.000 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 58508 ms | 系统响应速度 |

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
- **响应时间**: 44085 ms
- **Faithfulness**: 0.789
- **Answer Relevancy**: 0.678
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.372
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: - 白炭黑分散：引入氨基官能团可改善溶液聚合丁苯橡胶（SSBR）中的白炭黑分散性（参考文献：《通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性》；作者：Chongzhi Sun、Shipeng Wen、Hongwei Ma、Yang Li、Liang Chen、Zhao Wang、Binbin Yuan、Li Liu；来源：期刊论文；年份：2018；证据位置：第3页）。
- 轮胎动态性能：氨基官...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 41060 ms
- **Faithfulness**: 0.692
- **Answer Relevancy**: 0.580
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.318
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- N. Then, sodium polysulfide was poured into a 250-ml flask con­ polysulfide (BEP) was synthesized via a substitution reaction between taining a stirred mixture of epichlorohydrin (92.5 g,...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 31916 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.779
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.425
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 应, 15分钟后打入封端剂POSS对 SSBR进行封端, DPE与Li摩尔比为 1.2, 图 3.18为纯 S沈R及POSS -SSBR -POSS (封端前打入DPE)的GPC图谱, 由图可知, 经计算得POSS -SSBR -POSS封端效率为 75.3%。 （参考文献：《POSS 双端基官能化 SSBR 合成研究》；作者：李双珑；来源：学位论文；年份：2017；证据...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 39127 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.577
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.332
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 表4-6 不同silica/SSBR/BR 复合材料的0°CTanδ:不同环氧度ESSBR 用作大分子偶联剂 Table4-6 0°CTanδ values of different silica/ SSBr/Br composites: EssBr with different epoxies was used as macromolecular coupling ag...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 56910 ms
- **Faithfulness**: 0.846
- **Answer Relevancy**: 0.659
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.326
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 从表1~表4可见,在聚合末期加入硅烷偶联剂封端,可制得末端带硅氧烷基团的SSBR胶液,再加入白炭黑粉体经共凝聚、热处理可获得分子末端与填料牢固键接的复合胶料。 （参考文献：《端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法》；作者：赵素合、刘晓、张兴英、李小林、白玉；来源：专利；年份：2008；证据位置：第13页）
- 该纳米复合材料具有高抗湿滑性、低滚动阻力、 优异的...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 45185 ms
- **Faithfulness**: 0.929
- **Answer Relevancy**: 0.563
- **Context Precision**: 0.250
- **Context Recall**: 0.667
- **Answer Correctness**: 0.235
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- WO2020/068128 PCT/US2018/053531 DCPD-C9 resin available from Exxon-Mobil having a glass transition temperature of 54 ℃ and the resin for the remaining compositions was Wingtack STS, a mod...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 83272 ms
- **Faithfulness**: 0.722
- **Answer Relevancy**: 0.524
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.172
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- the health of workers. The main tasks are as follows: (1) Using formic acid and hydrogen peroxide as the oxidant to the epoxidation of soluble polystyrene butadiene rubber, through the ex...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 64532 ms
- **Faithfulness**: 0.750
- **Answer Relevancy**: 0.527
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.540
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- Industrial & Engineering Chemistry Research Page 10 of 28 1 2 3 the existence of strong Payne effect for α, ω-SSBR/silica compound can be explained 4 5 as follows: the high content of ami...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 97226 ms
- **Faithfulness**: 0.222
- **Answer Relevancy**: 0.500
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.579
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [0007]本发明的有益之处为:要制备具有高弹性防水耐蚀材料,常用方法是橡胶与环氧树脂混拼,并添加大量表面活性剂、偶联剂来改善橡胶、环氧树脂与无机粒子之间的相容性,提高材...[证据片段已截断] 背景技术 [0002]在溶聚丁苯橡胶(SSBR)中引入环氧基团,可以增加SSBR分子链的极性,增强与填料之间的相互作用力,提高SSBR橡胶基体与补强剂的相容性,是制备高性能轮胎的...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 81771 ms
- **Faithfulness**: 0.917
- **Answer Relevancy**: 0.548
- **Context Precision**: 0.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.294
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 因此说明端基官能化胶料的末端官能团与白炭黑缩合能够有效地提高聚合物-填料间相互作用,减少填料聚集与分子内摩擦。 （参考文献：《端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法》；作者：赵素合、刘晓、张兴英、李小林、白玉；来源：专利；年份：2008；证据位置：第12页）
- 将为基胶3wt%的纳米白炭黑粉体与环己烷溶剂混合成30g/L的溶液,并充分搅拌,加入到溶聚丁苯胶液...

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
