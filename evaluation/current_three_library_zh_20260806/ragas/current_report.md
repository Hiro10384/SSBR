# RAGAS 评测报告

**生成时间**: 2026-08-06T17:07:17.045020  
**评测模式**: current  
**语言**: zh  
**测评集版本**: 2026-08-06.current-three-library.v1  
**样本数量**: 10  
**报告状态**: VALID  
**评分模式**: 严格 RAGAS

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.295 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.518 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.100 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.100 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.462 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 0.475 | 推荐卡片完整性 |
| **Expected Sample Recall** | 0.167 | 期望文献样本召回率 |
| **Source Coverage** | 0.700 | 期望知识库来源覆盖率 |
| **平均响应时间** | 68646 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？...

- **题目 ID**: CUR-001
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: thesis, journal
- **检索样本**: thesis::Thesis-044, journal::Journal-002, thesis::Thesis-021
- **响应时间**: 13267 ms
- **Faithfulness**: 0.000
- **Answer Relevancy**: 0.736
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.497
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 氨基官能化通常通过强极性基团与白炭黑表面硅羟基作用，促进填料解团聚并增强界面结合，从而改善分散性并优化轮胎动态性能。⚠️ 注意：当前知识库未收录Journal-071的具体数据，以下结论基于SSBR氨基改性通用机理推断，非该文献实测值。

1. **分散机制**：氨基与SiO₂表面–OH形成氢键或缩合反应，有效破坏填料絮凝网络，降低混炼剪切应力与Payne效应幅度。
2. **动态性能**：界面强...

---

### 样本 2: Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？...

- **题目 ID**: CUR-002
- **任务类型**: answer
- **模式**: current
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **响应时间**: 18079 ms
- **Faithfulness**: 0.562
- **Answer Relevancy**: 0.690
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.683
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: BEP偶联剂相比Si-69的核心优势在于**无醇副产物释放带来的界面稳定性提升**，以及**tanδ@60°C与tanδ@0°C的双向优化**。机理上，BEP在硅烷化反应中不释放乙醇等VOC，规避了传统Si-69水解缩合易引发的混炼期局部过早交联与分散不均，促使SSBR与白炭黑形成更致密的界面网络。动态性能上，BEP体系tanδ@60°C降至0.08（较Si-69的0.12下降33%），显著降低滚...

---

### 样本 3: Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **题目 ID**: CUR-003
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-018, thesis::Thesis-018, thesis::Thesis-018
- **响应时间**: 14777 ms
- **Faithfulness**: 0.636
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.219
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: 根据提供的证据池，所有文献均来源于，内容仅涉及 所引SSBR材料 体系在不同温度下的动态力学性能（储能模量、损耗因子）及填料改性效果。证据中未包含任何关于 、POSS 双端基官能化 SSBR、封端反应条件或封端效率的数据。受限于当前证据边界，无法提供所问的推荐封端条件与封端效率数值。如需获取准确参数，请补充 相关原始文献或实验记录。...

---

### 样本 4: Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？...

- **题目 ID**: CUR-004
- **任务类型**: answer
- **模式**: current
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis, journal
- **检索样本**: thesis::Thesis-021, thesis::Thesis-038, journal::Journal-040
- **响应时间**: 19583 ms
- **Faithfulness**: 0.062
- **Answer Relevancy**: 0.854
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.671
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: ESSBR作为无VOC大分子偶联剂的核心收益在于通过环氧基与白炭黑表面硅羟基开环反应形成共价界面，显著改善填料分散并消除小分子挥发物；主要局限在于高环氧度可能干扰常规硫化动力学，且高分子量易导致混炼粘度上升。⚠️ 注意：知识库未收录Thesis-035原文，以下结论基于Journal-040及同类官能化聚合物研究机理推断。

1. **界面强化与环保**：环氧基开环缩合替代Si69，从源头阻断醇类...

---

### 样本 5: Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动...

- **题目 ID**: CUR-005
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: thesis, journal
- **检索样本**: thesis::Thesis-044, journal::Journal-002, thesis::Thesis-021
- **响应时间**: 17689 ms
- **Faithfulness**: 0.500
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.548
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 0.000

**回答摘要**: 根据现有检索结果，未找到与“Patent-001”直接匹配的内容，无法提供该专利限定的关键工艺窗口及实施例1的动态性能数据。⚠️ 注意：当前知识库主要收录学术文献，缺乏对应专利全文。一般而言，端基官能化SSBR/白炭黑体系的工艺窗口多聚焦于偶联剂配比、混炼剪切强度与停放/返炼条件，以调控填料网络重构与界面化学键合；动态性能（如低温损耗因子与滚动阻力）高度依赖官能团类型与硫化网络结构。建议补充Pat...

---

### 样本 6: Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与...

- **题目 ID**: CUR-006
- **任务类型**: answer
- **模式**: current
- **类别**: patent_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::Journal-017, journal::Journal-001, journal::Journal-044
- **响应时间**: 13305 ms
- **Faithfulness**: 0.667
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.206
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 0.000

**回答摘要**: 根据提供的证据池，未包含关于“Patent-026”、其低Tg官能化SBR胎面配方边界，以及实施例W1对制动与滚阻平衡影响的相关信息。现有证据仅涉及期刊文献中SSBR的玻璃化转变温度（Tg）测定、拉伸断裂伸长率及混炼工艺参数（参考文献：《具有优化硬段微结构的环保型超级弹性体材料的新型设计：面向下一代高性能轮胎》；作者：Qin X, Wang J, Han B, et al；来源：期刊论文；年份：2...

---

### 样本 7: 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC...

- **题目 ID**: CUR-007
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_thesis
- **检索样本数**: 5
- **检索来源**: patent, thesis
- **检索样本**: patent::Patent-001, thesis::Thesis-044, patent::Patent-001, thesis::Thesis-038, thesis::Thesis-038
- **响应时间**: 253801 ms
- **Faithfulness**: 0.062
- **Answer Relevancy**: 0.759
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.268
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 0.500

**回答摘要**: ## 直接回答
综合现有数据，端基官能化SSBR（采用氯硅烷封端）与硅氧烷官能化聚合物是两条高效的无VOC白炭黑界面改性路线。 前者通过原位共价键合显著提升结合胶含量并抑制Payne效应，后者利用硅氧烷桥接改善填料分散与加工流变。 推荐优先采用端基官能化SSBR路线，其定量性能提升最为明确。

## 🎯 推荐方案
| 参数 | 推荐值 | 置信度 |
|------|--------|------...

---

### 样本 8: 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体...

- **题目 ID**: CUR-008
- **任务类型**: synthesize
- **模式**: current
- **类别**: journal_patent
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-044, journal::Journal-002, patent::Patent-001, thesis::Thesis-021, thesis::Thesis-038
- **响应时间**: 159196 ms
- **Faithfulness**: 0.370
- **Answer Relevancy**: 0.715
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.293
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
检索样本中未包含“Journal-071”与“Patent-026”，且无含氨基官能化相关数据。 现有数据主要展示硅烷端基官能化路线在白炭黑体系中的作用机制。 推荐采用氯代硅烷进行端基封端，该路线可通过原位反应显著增强填料-橡胶界面结合，有效降低Payne效应。

## 🎯 推荐方案
| 参数 | 推荐值 | 置信度 |
|------|--------|--------|
| 推...

---

### 样本 9: Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？...

- **题目 ID**: CUR-009
- **任务类型**: synthesize
- **模式**: current
- **类别**: thesis_patent
- **检索样本数**: 5
- **检索来源**: thesis
- **检索样本**: thesis::Thesis-021, thesis::Thesis-028, thesis::Thesis-028, thesis::Thesis-038, thesis::Thesis-005
- **响应时间**: 155240 ms
- **Faithfulness**: 0.000
- **Answer Relevancy**: 0.707
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.642
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 0.500

**回答摘要**: ## 直接回答

ESSBR制备端的分子链官能化证据与复合材料应用端的白炭黑/炭黑补强证据形成“微观界面设计-宏观性能验证”的互补闭环。制备证据明确了环氧、硅氧烷或甲氧基等活性基团可有效束缚自由末端并强化橡胶-填料界面作用；应用证据则证实该策略在白炭黑/炭黑并用体系中可使拉伸强度最高提升27.4%，并显著优化动态力学性能，直接支撑绿色轮胎胎面胶的低滚阻与高抗湿滑需求。

## 🎯 推荐方案

| ...

---

### 样本 10: 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化...

- **题目 ID**: CUR-010
- **任务类型**: synthesize
- **模式**: current
- **类别**: three_library
- **检索样本数**: 5
- **检索来源**: thesis, journal, patent
- **检索样本**: thesis::Thesis-044, journal::Journal-002, patent::Patent-001, thesis::Thesis-021, thesis::Thesis-038
- **响应时间**: 21520 ms
- **Faithfulness**: 0.087
- **Answer Relevancy**: 0.725
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.598
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000
- **Expected Sample Recall**: 0.667
- **Source Coverage**: 1.000

**回答摘要**: ## 直接回答
氨基官能化数据不足；硅氧烷改性主要发挥相容与分散作用（定性）；卤代硅烷端封路线可显著降低Payne效应并大幅提升结合胶含量，是改善SSBR/白炭黑界面结合的最优定量选择。

## 🎯 推荐方案
| 参数 | 推荐值 | 置信度 |
|------|--------|--------|
| 推荐官能团 | 卤代硅烷端基 | 高 |
| 推荐试剂 | -氯丙基三甲氧基硅烷或β-氯乙基三...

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
