# SSBR 当前三知识库系统性能报告

**生成时间**: 2026-08-06T18:24:01.329791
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
| 原始三库检索 | 10 | 1567 | 1350 | 3585 | 105 | 3744 |
| 检索 + rerank | 10 | 245399 | 237494 | 274386 | 231495 | 278722 |
| 普通问答 | 0 | 0 | 0 | 0 | 0 | 0 |
| 综合分析 | 0 | 0 | 0 | 0 | 0 | 0 |

- 初始化耗时：3 ms
- 预热耗时：17013 ms
- 工作集内存：启动前 72.3 MB，峰值 3027.7 MB，结束时 3027.7 MB
- 检索期望来源覆盖率：100.0%
- 普通问答期望来源覆盖率：0.0%
- 综合分析期望来源覆盖率：0.0%
- 检索期望文献召回率：100.0%
- 普通问答期望文献召回率：0.0%
- 综合分析期望文献召回率：0.0%

## 详细记录

| 阶段 | 题目 ID | 类别 | 查询 | 耗时 ms | 来源覆盖 | 文献召回 | 返回来源 | 状态 |
|---|---|---|---|---:|---:|---:|---|---|
| raw_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 682 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-001 | journal_pure | Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？ | 231495 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 105 | 100.0% | 100.0% | journal | PASS |
| reranked_search | CUR-002 | journal_pure | Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？ | 269087 | 100.0% | 100.0% | journal | PASS |
| raw_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 3744 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-003 | thesis_pure | Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？ | 278722 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 136 | 100.0% | 100.0% | thesis | PASS |
| reranked_search | CUR-004 | thesis_pure | Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？ | 234171 | 100.0% | 100.0% | thesis | PASS |
| raw_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 1315 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-005 | patent_pure | Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？ | 234692 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 1385 | 100.0% | 100.0% | patent | PASS |
| reranked_search | CUR-006 | patent_pure | Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？ | 245832 | 100.0% | 100.0% | patent | PASS |
| raw_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 3001 | 100.0% | 100.0% | journal, thesis | PASS |
| reranked_search | CUR-007 | journal_thesis | 请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。 | 249336 | 100.0% | 100.0% | journal, thesis | PASS |
| raw_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 1694 | 100.0% | 100.0% | journal, patent | PASS |
| reranked_search | CUR-008 | journal_patent | 请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？ | 235668 | 100.0% | 100.0% | journal, patent | PASS |
| raw_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 216 | 100.0% | 100.0% | patent, thesis | PASS |
| reranked_search | CUR-009 | thesis_patent | Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？ | 236238 | 100.0% | 100.0% | patent, thesis | PASS |
| raw_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 3391 | 100.0% | 100.0% | journal, patent, thesis | PASS |
| reranked_search | CUR-010 | three_library | 综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。 | 238750 | 100.0% | 100.0% | journal, patent, thesis | PASS |

## 说明

- 所有正式测试均调用当前活动三库索引、真实 reranker 和真实 LLM。
- 来源覆盖与期望文献召回是不同指标：前者检查库类型，后者检查人工标注的当前可见 ID。
- 延迟包含本地模型和外部 API 时间，不隐藏超时或失败。
