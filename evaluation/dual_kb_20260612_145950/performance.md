# SSBR 双知识库系统性能报告

**生成时间**: 2026-06-12T15:19:37.700180
**LLM**: qwen3.5-397b-a17b
**Embedding**: text-embedding-v4
**Reranker**: BAAI/bge-reranker-base
**向量规模**: journal=850, thesis=783

## 汇总

| 阶段 | 次数 | 平均 ms | P50 ms | P95 ms | 最小 ms | 最大 ms |
|---|---:|---:|---:|---:|---:|---:|
| 原始双库检索 | 27 | 2053 | 1496 | 1919 | 1281 | 15660 |
| 检索 + rerank | 27 | 19064 | 18990 | 21006 | 16607 | 23400 |
| 普通问答 | 3 | 103361 | 99813 | 131674 | 75055 | 135214 |
| 综合分析 | 3 | 90392 | 93638 | 101944 | 74673 | 102867 |

- 初始化耗时：1 ms
- 预热耗时：30617 ms
- 工作集内存：启动前 68.1 MB，峰值 1,674.4 MB，结束时 1,709.8 MB
- 检索期望来源覆盖率：94.4%
- 普通问答期望来源覆盖率：83.3%
- 综合分析期望来源覆盖率：100.0%

## 详细记录

| 阶段 | 类别 | 查询 | 耗时 ms | 来源覆盖率 | 返回来源 | 状态 |
|---|---|---|---:|---:|---|---|
| raw_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 15660 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 20615 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 1371 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 19890 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 1914 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 18438 | 100.0% | thesis | PASS |
| raw_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 1407 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 19587 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 1594 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 19766 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 1678 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 18130 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 1386 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 17700 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 1588 | 50.0% | journal | SOURCE_MISS |
| reranked_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 17266 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 1537 | 50.0% | thesis | SOURCE_MISS |
| reranked_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 18270 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 1281 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 16607 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 1397 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 18146 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 1688 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 17361 | 100.0% | thesis | PASS |
| raw_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 1456 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 17873 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 1329 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 20123 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 1440 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 18319 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 1496 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 21088 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 1330 | 50.0% | journal | SOURCE_MISS |
| reranked_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 23400 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 1922 | 50.0% | thesis | SOURCE_MISS |
| reranked_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 19970 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 1827 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 20814 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 1369 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 17035 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 1619 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 19061 | 100.0% | thesis | PASS |
| raw_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 1365 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 18506 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 1473 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 18990 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 1546 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 19802 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 1655 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 19784 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 1382 | 50.0% | journal | SOURCE_MISS |
| reranked_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 18384 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 1724 | 50.0% | thesis | SOURCE_MISS |
| reranked_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 19804 | 100.0% | journal, thesis | PASS |
| answer | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 75055 | 100.0% | thesis | PASS |
| answer | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 135214 | 100.0% | journal, thesis | PASS |
| answer | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 99813 | 50.0% | journal | SOURCE_MISS |
| synthesis | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 102867 | 100.0% | journal, thesis | PASS |
| synthesis | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 93638 | 100.0% | journal, thesis | PASS |
| synthesis | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 74673 | 100.0% | journal, thesis | PASS |

## 说明

- 所有测试均调用真实 DashScope embedding、ChromaDB、reranker 和 LLM。
- `cross_kb` 用例要求期刊库与 Thesis 库同时进入返回来源。
- 延迟包含外部 API 网络时间；8 秒 SLA 仅作为历史目标，不对超时结果做隐藏或规则修正。

