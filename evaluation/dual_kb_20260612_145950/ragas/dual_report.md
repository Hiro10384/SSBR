# RAGAS 评测报告

**生成时间**: 2026-06-12T16:00:41.724861  
**评测模式**: dual  
**样本数量**: 10

---

## 1. 总体指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **Faithfulness（忠实度）** | 0.798 | 回答是否忠实于上下文 |
| **Answer Relevancy（相关性）** | 0.812 | 回答与问题的相关性 |
| **Context Precision（上下文精度）** | 0.533 | 检索结果排序质量 |
| **Context Recall（上下文召回）** | 0.617 | 检索覆盖度 |
| **Answer Correctness（答案正确性）** | 0.495 | 与参考答案的一致性 |
| **Citation Accuracy（引用准确性）** | 1.000 | 引用可追溯性 |
| **Recommendation Completeness** | 0.250 | 推荐卡片完整性 |
| **Expected Sample Recall** | 0.750 | 期望文献样本召回率 |
| **Source Coverage** | 0.900 | 期望知识库来源覆盖率 |
| **平均响应时间** | 116715 ms | 系统响应速度 |

---

## 2. 详细结果

### 样本 1: POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？...

- **模式**: single
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::THESIS-0C33BC6C19C3, thesis::THESIS-83B6E96163C9, thesis::THESIS-D9E9C6264743
- **响应时间**: 107916 ms
- **Faithfulness**: 0.720
- **Answer Relevancy**: 0.829
- **Context Precision**: 0.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.742
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: POSS 双端基官能化 SSBR 推荐使用 POSS-Cl 为封端剂及双锂引发剂，封端前需加入 DPE 或 PS 预处理以提升效率。最佳策略是在反应前打入 1,1-二苯基乙烯（DPE）或聚苯乙烯（PS），将大分子链末端转换为苯乙烯结构，以此避免副反应并提高封端效率。

关于封端条件，溶剂体系通常采用环己烷配合四氢呋喃（THF）作为结构调节剂。虽然检索样本未提供具体的反应温度和时间的数值，但研究指出...

---

### 样本 2: 硅氧烷官能化聚合物如何改善白炭黑补强 SSBR 的性能？...

- **模式**: single
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::THESIS-D07936FD17BA, thesis::THESIS-FD8D6F1D8835, thesis::THESIS-0F07BDCA094A
- **响应时间**: 162153 ms
- **Faithfulness**: 0.524
- **Answer Relevancy**: 0.766
- **Context Precision**: 0.500
- **Context Recall**: 0.750
- **Answer Correctness**: 0.331
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 硅氧烷官能化聚合物主要通过增强界面相互作用和改善白炭黑分散性来提升 SSBR 性能。硅氧烷基团（如甲氧基）能与白炭黑表面硅羟基反应，减少粒子聚集，形成化学交联网络。例如，采用硅氧烷化聚丁二烯（TMPB、VTPH、VTFS）作为添加剂，通过硅氢加成接枝，可显著改善胶料加工性能、物理机械性能及耐磨性能。端基官能化 SSBR 也能增强与白炭黑的界面作用，配合两段混炼工艺及促进剂 D，可降低约 20% 滚...

---

### 样本 3: 环氧化 SSBR 能否替代传统硅烷偶联剂并降低 VOC 排放？...

- **模式**: single
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis, journal
- **检索样本**: thesis::THESIS-71BBF4C6A6BB, thesis::THESIS-DE5203D77DE9, journal::SSBR-052
- **响应时间**: 106142 ms
- **Faithfulness**: 0.818
- **Answer Relevancy**: 0.861
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.766
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 环氧化 SSBR 能够替代传统硅烷偶联剂并显著降低甚至完全消除 VOC 排放。研究表明，将环氧化溶聚丁苯橡胶（ESSBR）作为大分子偶联剂使用时，可完全消除挥发性有机化合物排放，且改性效果不亚于传统硅烷改性剂。当环氧度为 8% 时，复合材料的 0℃损耗因子较高，抗湿滑性和低滚阻性能与硅烷改性样品相当，同时实现了无 VOC 排放。此外，端基官能化 SSBR（如烷氧基硅烷基团）也能通过与白炭黑表面直接...

---

### 样本 4: DPHL 引发的星形 SSBR 如何兼顾抗湿滑性和低滚动阻力？...

- **模式**: single
- **类别**: thesis_pure
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::THESIS-43A3804CCE02, thesis::THESIS-0F07BDCA094A, thesis::THESIS-290B22945CA3
- **响应时间**: 112974 ms
- **Faithfulness**: 0.450
- **Answer Relevancy**: 0.884
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.407
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.000
- **Source Coverage**: 1.000

**回答摘要**: DPHL 引发的星形 SSBR 通过链端苯环结构增强填料亲和力及两步偶联工艺，实现抗湿滑性与低滚动阻力的平衡。1,1-二苯基己基锂（DPHL）作为改性引发剂，使大分子链自由末端带有两个苯环，有效钝化末端活性并显著增强与炭黑的亲和力，从而改善动态力学性能。研究采用 SnCl4 作为偶联剂，通过两步偶联工艺合成杂臂星形橡胶，可使 PB 链的偶联效率达到 70%~80%，明显高于一步偶联工艺的 25%~...

---

### 样本 5: α,ω-双端氨基官能化 SSBR 的力学和动态性能如何？...

- **模式**: single
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-021, journal::SSBR-018, journal::SSBR-048
- **响应时间**: 66320 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.795
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.502
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: α,ω-双端氨基官能化 SSBR 展现出优异的力学强度与动态性能平衡，是制备高性能绿色轮胎胎面胶的理想选择。

在力学性能方面，双端氨基官能化（如 DPE-NMe₂ 修饰）显著提升了复合材料强度。数据显示，其拉伸强度可达 22.1 MPa，较单端改性提升 12%；300% 定伸应力达到 11.9 MPa，提升幅度达 29%；同时断裂伸长率保持在 498%，确保良好的韧性。这种提升源于分子链两端的氨...

---

### 样本 6: BEP 无 VOC 偶联剂相对 Si-69 的动态性能优势是什么？...

- **模式**: single
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal, thesis
- **检索样本**: journal::SSBR-036, thesis::THESIS-DE5203D77DE9, thesis::THESIS-EFE1CD53EC50
- **响应时间**: 112423 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.803
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.560
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: BEP 无 VOC 偶联剂相比 Si-69 在动态性能上具有显著优势，主要表现为滚动阻力大幅降低且抗湿滑性能同步提升。具体数据表明，BEP 体系的 60°C tan δ 值为 0.08，较 Si-69 的 0.12 降低了 33%，意味着滚动阻力显著下降；同时 0°C tan δ 值从 0.35 提升至 0.40，增幅达 14%，表明抗湿滑性能优化，有效平衡了绿色轮胎的关键性能指标。

这种性能源...

---

### 样本 7: 高乙烯基星形 SSBR 共凝聚纳米复合材料的主要性能是什么？...

- **模式**: single
- **类别**: journal_pure
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-042, journal::SSBR-043, journal::SSBR-044
- **响应时间**: 138903 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.829
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.227
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**回答摘要**: 高乙烯基星形 SSBR 共凝聚纳米复合材料具有该系列最优的综合力学性能和最佳的湿地抓地力。该材料基体为 4 支链星形结构，数均分子量 33.6×10⁴ g/mol，乙烯基含量高达 46.0 mol%，苯乙烯含量为 24.2 wt%，采用氨基/三甲氧基硅烷基（AMMO）进行官能化改性，硅烷用量为白炭黑质量的 7%。在性能表现上，共凝聚工艺实现了优异的 20 phr 纳米白炭黑分散，力学性能和动态性能...

---

### 样本 8: 比较 BEP 与环氧化 SSBR 两种无 VOC 白炭黑界面改性路线。...

- **模式**: single
- **类别**: cross_kb
- **检索样本数**: 3
- **检索来源**: journal
- **检索样本**: journal::SSBR-036, journal::SSBR-109, journal::SSBR-116
- **响应时间**: 148720 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.795
- **Context Precision**: 1.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.683
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250
- **Expected Sample Recall**: 0.500
- **Source Coverage**: 0.500

**回答摘要**: 两种路线均利用环氧基实现无 VOC 界面改性，BEP 作为添加剂在降低滚动阻力方面数据更明确，而环氧化 SSBR 在分散性上表现优异。

BEP 路线（双环氧丙基多硫化物）：添加量 3 phr，环氧基开环与白炭黑硅羟基反应，多硫键参与硫化交联，形成共价网络。相比传统 Si-69，tan δ @ 60°C 从 0.12 降至 0.08（降低 33%），显著降低滚动阻力；tan δ @ 0°C 提升至...

---

### 样本 9: 综合期刊和学位论文，哪些硅氧烷或氨基路线可以改善白炭黑分散？...

- **模式**: single
- **类别**: cross_kb
- **检索样本数**: 3
- **检索来源**: thesis, journal
- **检索样本**: thesis::THESIS-FD8D6F1D8835, thesis::THESIS-14DB06735D51, journal::SSBR-095
- **响应时间**: 102118 ms
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.721
- **Context Precision**: 0.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.341
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500
- **Expected Sample Recall**: 0.500
- **Source Coverage**: 1.000

**回答摘要**: 基于检索到的期刊和学位论文，硅氧烷官能化路线被证实能显著改善白炭黑在 SSBR 中的分散性，而本次检索样本中暂无氨基路线的具体数据支持。

在硅氧烷改性方面，主要有两种有效策略。首先是添加硅氧烷官能化聚合物助剂。学位论文研究表明，制备 TMPB、VTPH、VTFS 三种不同结构的硅氧烷化聚合物作为添加剂，通过硅氢加成反应将甲氧基接枝到聚合物链上，可利用硅氧烷基团与白炭黑表面硅羟基反应，显著改善分散...

---

### 样本 10: 综合两类文献，星形或双端改性 SSBR 如何实现低滚阻和高湿抓平衡？...

- **模式**: single
- **类别**: cross_kb
- **检索样本数**: 3
- **检索来源**: thesis
- **检索样本**: thesis::THESIS-C107A0CD13D8, thesis::THESIS-4E2F187BD02E, thesis::THESIS-65508BF7C110
- **响应时间**: 109480 ms
- **Faithfulness**: 0.885
- **Answer Relevancy**: 0.838
- **Context Precision**: 0.333
- **Context Recall**: 0.000
- **Answer Correctness**: 0.389
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500
- **Expected Sample Recall**: 0.500
- **Source Coverage**: 0.500

**回答摘要**: 星形或双端改性 SSBR 通过链端引入极性官能团增强填料相互作用，实现低滚阻与高湿抓平衡。双端改性方面，采用含胺有机锂引发剂（如 4,4'-对二甲氨基二苯基甲烷锂）结合硅氧烷封端剂，可有效改善白炭黑分散，降低滚动阻力并提高抗湿滑性。星形改性方面，利用 1,1-二苯基己基锂引发并结合 SnCl4 偶联，或在使用异丙醇氧锂解缔后以一氯丙基三甲氧基硅烷封端，封端率最高可达 90%。

具体而言，含碳 -...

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
