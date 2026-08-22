# SSBR 当前三知识库系统性能报告

**生成时间**: 2026-08-06T17:08:07.179868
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
| 原始三库检索 | 30 | 1093 | 1067 | 2560 | 59 | 2571 |
| 检索 + rerank | 30 | 26708 | 1015 | 216882 | 548 | 307137 |
| 普通问答 | 3 | 73313 | 40656 | 148158 | 19180 | 160103 |
| 综合分析 | 3 | 43933 | 41018 | 49104 | 40778 | 50002 |

- 初始化耗时：2 ms
- 预热耗时：10477 ms
- 工作集内存：启动前 73.2 MB，峰值 3062.4 MB，结束时 3062.3 MB
- 检索期望来源覆盖率：90.0%
- 普通问答期望来源覆盖率：66.7%
- 综合分析期望来源覆盖率：66.7%
- 检索期望文献召回率：63.3%
- 普通问答期望文献召回率：33.3%
- 综合分析期望文献召回率：22.2%

## 详细记录

| 阶段 | 题目 ID | 类别 | 查询 | 耗时 ms | 来源覆盖 | 文献召回 | 返回来源 | 状态 |
|---|---|---|---|---:|---:|---:|---|---|
| raw_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 790 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 23811 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 59 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 117979 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 2092 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 297803 | 100.0% | 0.0% | thesis | DOCUMENT_MISS |
| raw_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 303 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 14218 | 100.0% | 0.0% | journal, thesis | DOCUMENT_MISS |
| raw_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 2546 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 2031 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| raw_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 1906 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 307137 | 0.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 2352 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 14852 | 50.0% | 0.0% | patent, thesis | SOURCE_MISS |
| raw_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 1185 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 878 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 160 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 763 | 50.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 2571 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 999 | 100.0% | 66.7% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 137 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 1078 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 74 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 793 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 1201 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 572 | 100.0% | 0.0% | thesis | DOCUMENT_MISS |
| raw_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 100 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 880 | 100.0% | 0.0% | journal, thesis | DOCUMENT_MISS |
| raw_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 696 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 995 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| raw_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 1026 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 2090 | 0.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 2054 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 1074 | 50.0% | 0.0% | patent, thesis | SOURCE_MISS |
| raw_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 1294 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 1034 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 187 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 826 | 50.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 2570 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 1002 | 100.0% | 66.7% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 134 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 1029 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 72 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 911 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 1378 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 548 | 100.0% | 0.0% | thesis | DOCUMENT_MISS |
| raw_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 99 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 831 | 100.0% | 0.0% | journal, thesis | DOCUMENT_MISS |
| raw_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 682 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 1173 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| raw_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 1109 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 2079 | 0.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 2042 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 1081 | 50.0% | 0.0% | patent, thesis | SOURCE_MISS |
| raw_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 1278 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 987 | 100.0% | 0.0% | journal, patent, thesis | DOCUMENT_MISS |
| raw_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 175 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 810 | 50.0% | 0.0% | journal, thesis | SOURCE_MISS |
| raw_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 2505 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 979 | 100.0% | 66.7% | journal, patent, thesis | DOCUMENT_MISS |
| answer | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 40656 | 100.0% | 0.0% | journal, thesis | DOCUMENT_MISS |
| answer | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 160103 | 100.0% | 100.0% | thesis | PASS |
| answer | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 19180 | 0.0% | 0.0% | journal, thesis | SOURCE_MISS |
| synthesis | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 50002 | 50.0% | 0.0% | patent, thesis | SOURCE_MISS |
| synthesis | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 40778 | 50.0% | 0.0% | thesis | SOURCE_MISS |
| synthesis | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 41018 | 100.0% | 66.7% | journal, patent, thesis | DOCUMENT_MISS |

## 说明

- 所有正式测试均调用当前活动三库索引、真实 reranker 和真实 LLM。
- 来源覆盖与期望文献召回是不同指标：前者检查库类型，后者检查人工标注的当前可见 ID。
- 延迟包含本地模型和外部 API 时间，不隐藏超时或失败。
