# SSBR 当前三知识库系统性能报告

**生成时间**: 2026-08-06T19:22:53.236755
**测评集版本**: 2026-08-06.current-three-library.v1
**活动批次**: 20260723_unified_three_library_v1
**文档规模**: journal=76, thesis=77, patent=26
**索引块数**: 12664
**LLM**: qwen3.7-flash-2026-07-15
**Embedding**: text-embedding-v4
**Reranker**: BAAI/bge-reranker-base

## 汇总

| 阶段 | 次数 | 平均 ms | P50 ms | P95 ms | 最小 ms | 最大 ms |
|---|---:|---:|---:|---:|---:|---:|
| 原始三库检索 | 10 | 1672 | 1066 | 4281 | 64 | 4554 |
| 检索 + rerank | 10 | 76994 | 23677 | 301122 | 18398 | 352822 |
| 普通问答 | 3 | 105244 | 87543 | 178106 | 40019 | 188169 |
| 综合分析 | 3 | 45908 | 46254 | 49757 | 41323 | 50147 |

- 初始化耗时：3 ms
- 预热耗时：12119 ms
- 工作集内存：启动前 72.2 MB，峰值 3044.4 MB，结束时 3039.1 MB
- 检索期望来源覆盖率：100.0%
- 普通问答期望来源覆盖率：100.0%
- 综合分析期望来源覆盖率：88.9%
- 检索期望文献召回率：100.0%
- 普通问答期望文献召回率：100.0%
- 综合分析期望文献召回率：88.9%

## 详细记录

| 阶段 | 题目 ID | 类别 | 查询 | 耗时 ms | 来源覆盖 | 文献召回 | 返回来源 | 状态 |
|---|---|---|---|---:|---:|---:|---|---|
| raw_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 672 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 20369 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 64 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 18398 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 1311 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 237932 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 122 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 19244 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 822 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 352822 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 2379 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 25080 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 3947 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 23865 | 100.0% | 100.0% | journal, thesis | PASS |
| raw_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 2575 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 27883 | 100.0% | 100.0% | journal, patent | PASS |
| raw_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 270 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 20854 | 100.0% | 100.0% | patent, thesis | PASS |
| raw_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 4554 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 23489 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| answer | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 87543 | 100.0% | 100.0% | journal | PASS |
| answer | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 40019 | 100.0% | 100.0% | thesis | PASS |
| answer | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 188169 | 100.0% | 100.0% | patent | PASS |
| synthesis | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 50147 | 100.0% | 100.0% | journal, thesis | PASS |
| synthesis | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 41323 | 100.0% | 100.0% | patent, thesis | PASS |
| synthesis | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 46254 | 66.7% | 66.7% | journal, thesis | SOURCE_MISS |

## 说明

- 所有正式测试均调用当前活动三库索引、真实 reranker 和真实 LLM。
- 来源覆盖与期望文献召回是不同指标：前者检查库类型，后者检查人工标注的当前可见 ID。
- 延迟包含本地模型和外部 API 时间，不隐藏超时或失败。
