# SSBR 双知识库系统性能报告

**生成时间**: 2026-06-29T10:25:18.905032
**LLM**: qwen3.5-flash-2026-02-23
**Embedding**: text-embedding-v4
**Reranker**: BAAI/bge-reranker-base
**向量规模**: journal=850, thesis=783

## 汇总

| 阶段 | 次数 | 平均 ms | P50 ms | P95 ms | 最小 ms | 最大 ms |
|---|---:|---:|---:|---:|---:|---:|
| 原始双库检索 | 9 | 3238 | 470 | 15419 | 80 | 23025 |
| 检索 + rerank | 9 | 11936 | 539 | 27778 | 141 | 27965 |
| 普通问答 | 3 | 49043 | 51417 | 54955 | 40365 | 55348 |
| 综合分析 | 3 | 38392 | 35724 | 44349 | 34145 | 45307 |

- 初始化耗时：2 ms
- 预热耗时：192535 ms
- 工作集内存：启动前 68.2 MB，峰值 2187.7 MB，结束时 2187.7 MB
- 检索期望来源覆盖率：100.0%
- 普通问答期望来源覆盖率：100.0%
- 综合分析期望来源覆盖率：100.0%

## 详细记录

| 阶段 | 类别 | 查询 | 耗时 ms | 来源覆盖率 | 返回来源 | 状态 |
|---|---|---|---:|---:|---|---|
| raw_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 4011 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 539 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 119 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 325 | 100.0% | journal, thesis | PASS |
| raw_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 132 | 100.0% | journal, thesis | PASS |
| reranked_search | thesis_pure | 硅氧烷官能化聚合物改善白炭黑补强 SSBR | 209 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 132 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 305 | 100.0% | journal | PASS |
| raw_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 80 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 141 | 100.0% | journal, thesis | PASS |
| raw_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 23025 | 100.0% | journal, thesis | PASS |
| reranked_search | journal_pure | 高乙烯基星形 SSBR 共凝聚纳米复合材料 | 27965 | 100.0% | journal | PASS |
| raw_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 544 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 27499 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 470 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 23838 | 100.0% | journal, thesis | PASS |
| raw_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 627 | 100.0% | journal, thesis | PASS |
| reranked_search | cross_kb | 星形或双端改性 SSBR 如何兼顾高湿抓和低滚阻 | 26601 | 100.0% | journal, thesis | PASS |
| answer | thesis_pure | POSS 双端基官能化 SSBR 的封端条件和效率 | 40365 | 100.0% | thesis | PASS |
| answer | journal_pure | α,ω-双端氨基官能化 SSBR 的力学与动态性能 | 55348 | 100.0% | journal | PASS |
| answer | cross_kb | 比较 BEP 与环氧化 SSBR 两种无 VOC 界面改性路线 | 51417 | 100.0% | journal, thesis | PASS |
| synthesis | thesis_pure | 环氧化 SSBR 如何替代硅烷偶联剂并降低 VOC | 45307 | 100.0% | journal, thesis | PASS |
| synthesis | journal_pure | BEP 无 VOC 偶联剂相对 Si-69 的优势 | 34145 | 100.0% | journal, thesis | PASS |
| synthesis | cross_kb | 综合硅氧烷和氨基官能化路线改善白炭黑分散 | 35724 | 100.0% | journal, thesis | PASS |

## 说明

- 所有测试均调用真实 DashScope embedding、ChromaDB、reranker 和 LLM。
- `cross_kb` 用例要求期刊库与 Thesis 库同时进入返回来源。
- 延迟包含外部 API 网络时间；8 秒 SLA 仅作为历史目标，不对超时结果做隐藏或规则修正。
