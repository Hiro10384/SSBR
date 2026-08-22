# RAGAS 评测报告

**生成时间**: 2026-08-07T01:05:14.771273<br>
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
| **Faithfulness（忠实度）** | 0.825 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.659 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.342 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.392 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.447 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 0.700 | 引用可追溯性 |
| **Recommendation Completeness** | 0.275 | 推荐卡片完整性 |
| **Expected Sample Recall** | 1.000 | 期望文献样本召回率 |
| **Source Coverage** | 1.000 | 期望知识库来源覆盖率 |
| **平均响应时间** | 68066 ms | 系统响应速度 |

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
- **响应时间**: 18314 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.737
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.449
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 氨基官能化通过强氢键作用显著细化白炭黑分散，并优化轮胎动态力学性能。具体机制与效果如下：

在分散性方面，F-SSBR链上的氨基与白炭黑表面羟基形成强氢键。该氢键在机械混炼过程中有效传递剪切力，促使白炭黑聚集体破碎至纳米级，其粒径由原始SSBR的约200 nm大幅缩减至90-125 nm。同时，强界面相互作用使填料周围紧密结合橡胶（TBR）层厚度从7.6 nm增至25.6 nm，极大提升了应力传递...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 23504 ms
- **Faithfulness**: 0.389
- **Answer Relevancy**: 0.804
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.743
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: BEP无VOC偶联剂相较于传统Si-69，在反应机理上实现了零挥发性副产物释放，并在动态力学性能上同步优化了低滚阻与高湿抓地力。具体优势如下：

**机理优势：** 传统Si-69在与白炭黑表面羟基发生缩合交联时，必然伴随乙醇等挥发性有机物（VOC）的生成与逸出。BEP作为新型界面偶联剂，其分子结构从源头规避了醇解/缩合副反应路径，彻底消除VOC排放。该机理不仅完全符合欧盟REACH等严苛环保法规...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **响应时间**: 52266 ms
- **Faithfulness**: 0.846
- **Answer Relevancy**: 0.727
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.344
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- POSS双端基官能化SSBR合成研究 3.3丄1封端前加入DPE 在保持反应条件一致条件下, 在聚合反应结束时先加入DPE与链端活性种反应, 15分钟后打入封端剂POSS对 SSBR进行封端, DPE与Li摩尔比为 1.2, 图 3.18为纯 S沈R及POSS -SSBR -POSS (封端前打入DPE)的GPC图谱, 由图可知, POSS封端后无副反应发生, 因此证明在...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **响应时间**: 23932 ms
- **Faithfulness**: 0.812
- **Answer Relevancy**: 0.723
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.672
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 环氧化溶聚丁苯橡胶（ESSBR）作为无VOC大分子偶联剂在绿色轮胎胎面胶体系中具备突出的环保与综合性能优势，但面临加工窗口收窄的工艺挑战。其核心收益在于：利用环氧基团与二氧化硅表面硅羟基发生化学反应，可彻底消除传统硅烷偶联剂（如TESPD）生产过程中的挥发性有机化合物排放；动态力学方面，0℃ tanδ表现优异，抗湿滑性与低滚阻性能不亚于甚至优于硅烷改性体系；静态力学上，优化配比后的复合材料拉伸强度...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **响应时间**: 104245 ms
- **Faithfulness**: 0.923
- **Answer Relevancy**: 0.711
- **Context Precision**: 0.167
- **Context Recall**: 1.000
- **Answer Correctness**: 0.303
- **Citation Accuracy**: 0.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 200810116804.2 说明书第10/11页在氮气保护下加入计量的1300ml溶剂环己烷、32g苯乙烯和128g丁二烯、、溶于四氢呋喃的双锂引发剂(由萘锂与丁二烯在 28.5°C下反应制备的双锂引（参考文献：《端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法》；作者：赵素合、刘晓、张兴英、李小林、白玉；来源：专利；年份：2008；证据位置：第12页）
- 从图4的...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: patent
- **检索样本**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **响应时间**: 45590 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.486
- **Context Precision**: 0.250
- **Context Recall**: 0.667
- **Answer Correctness**: 0.289
- **Citation Accuracy**: 0.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- WO2020/068128 PCT/US2018/053531 [00o5]Particular embodiments of such rubber compositions may further include an effective amount of a plasticizing system having a plasticizing resin with ...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: journal, thesis
- **检索样本**: journal::Journal-029, thesis::Thesis-035, thesis::Thesis-035, journal::Journal-029, thesis::Thesis-035
- **响应时间**: 105001 ms
- **Faithfulness**: 0.906
- **Answer Relevancy**: 0.731
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.372
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### 1. 直接回答
Journal-029 报道的小分子环氧基偶联剂（BEP）与 报道的大分子环氧化溶聚丁苯橡胶（ESSBR）均提供了消除挥发性有机化合物（VOC）排放的白炭黑界面改性方案，二者均通过引入环氧官能团提升填料与橡胶基体的相容性，但在作用尺度、合成路径及性能评价体系上存在差异 （参考文献：《采用无VOC界面白炭黑偶联剂提升橡胶复合材料性能》；作者：Ye N, Zheng J, Xi...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: journal, patent
- **检索样本**: journal::Journal-071, journal::Journal-071, patent::Patent-026, journal::Journal-071, journal::Journal-071
- **响应时间**: 154663 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.615
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.592
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ### 1. 直接回答
Journal-071 阐明了含氨基官能团（F-SSBR）通过氢键作用改善白炭黑分散的微观机理与界面结构特征（参考文献：《通过引入氨基官能团改善溶聚丁苯橡胶中白炭黑的分散性》；作者：Chongzhi Sun、Shipeng Wen、Hongwei Ma、Yang Li、Liang Chen、Zhao Wang、Binbin Yuan、Li Liu；来源：期刊论文；年份：20...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis, patent
- **检索样本**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002
- **响应时间**: 90574 ms
- **Faithfulness**: 0.636
- **Answer Relevancy**: 0.500
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.380
- **Citation Accuracy**: 0.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- [0007]本发明的有益之处为:要制备具有高弹性防水耐蚀材料,常用方法是橡胶与环氧树脂混拼,并添加大量表面活性剂、偶联剂来改善橡胶、环氧树脂与无机粒子之间的相容性,提高材...[证据片段已截断] 说明书 CN104448060A 1/3页环氧化溶聚丁苯橡胶的制备方法技术领域 [0001]该溶聚丁苯橡胶原位氧化环氧丁苯橡胶的制备方法是通过高分子化学反应的途径实现的,该发明属...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-038, journal::Journal-071, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **响应时间**: 62569 ms
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.554
- **Context Precision**: 0.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.329
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: ## 证据约束回答

- 说明了端基官能化胶料与白炭黑经过充分的缩合反应之后,能够很好地加强填料-聚合物间相互作用,提高填料在基体中的分散性,降低胶料的内摩擦损耗值,减少生热。 （参考文献：《端基官能化溶聚丁苯橡胶填充白炭黑复合材料的制备方法》；作者：赵素合、刘晓、张兴英、李小林、白玉；来源：专利；年份：2008；证据位置：第12页）
- 将为基胶3wt%的纳米白炭黑粉体与环己烷溶剂混合成30g/...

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
