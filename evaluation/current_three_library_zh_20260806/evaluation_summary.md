# SSBR 当前三知识库中文版评测摘要

## 评测结论

本次结果来自真实中文版正式运行：10 道代表性题目、reranker 开启、真实 LLM/Embedding、严格 RAGAS，未启用规则评分兜底。50/50 个 RAGAS 核心指标任务均返回有效数值。

当前系统的主要问题不是原始向量检索，而是交叉编码重排后丢失了大量人工标注的目标文献。原始检索在 30 次运行中期望来源覆盖率和期望文献召回率均为 100%；重排后分别降至 80.0% 和 26.7%。这直接拉低了上下文精度/召回、忠实度和答案正确性，并造成显著冷启动长尾。

## 固定语料快照

| 项目 | 数值 |
|---|---:|
| 测评集版本 | `2026-08-06.current-three-library.v1` |
| 活动批次 | `20260723_unified_three_library_v1` |
| 索引 generation | `gen-20260726111150-90f3bc92` |
| Journal | 76 篇 / 1,562 chunks |
| Thesis | 77 篇 / 10,614 chunks |
| Patent | 26 篇 / 488 chunks |
| 合计 | 179 篇 / 12,664 chunks |

## RAGAS 总体结果

| 指标 | 得分 |
|---|---:|
| Faithfulness | 0.295 |
| Answer Relevancy | 0.518 |
| Context Precision | 0.100 |
| Context Recall | 0.100 |
| Answer Correctness | 0.462 |
| Citation Accuracy | 1.000 |
| Recommendation Completeness | 0.475 |
| Expected Sample Recall | 0.167 |
| Source Coverage | 0.700 |
| 平均响应时间 | 68,646 ms |

单库回答 6 题平均响应 16.1 秒；跨库综合 4 题平均响应 147.4 秒。跨库综合的 Answer Relevancy 为 0.727，但 Expected Sample Recall 只有 0.167，说明回答表面相关性尚可，证据命中仍不足。

## 系统性能结果

| 阶段 | 次数 | 平均 | P50 | P95 | 最小 | 最大 |
|---|---:|---:|---:|---:|---:|---:|
| 原始三库检索 | 30 | 1.09 s | 1.07 s | 2.56 s | 0.06 s | 2.57 s |
| 检索 + rerank | 30 | 26.71 s | 1.02 s | 216.88 s | 0.55 s | 307.14 s |
| 普通问答 | 3 | 73.31 s | 40.66 s | 148.16 s | 19.18 s | 160.10 s |
| 综合分析 | 3 | 43.93 s | 41.02 s | 49.10 s | 40.78 s | 50.00 s |

- 初始化：2 ms；预热：10,477 ms，其中 reranker 10,472 ms。
- 工作集内存：启动前 73.2 MB，峰值 3,062.4 MB，结束 3,062.3 MB。
- 原始检索：来源覆盖 100%，期望文献召回 100%。
- 重排检索：来源覆盖 80.0%，期望文献召回 26.7%。
- 旧版兼容聚合口径（原始 + 重排）：来源覆盖 90.0%，期望文献召回 63.3%。
- 端到端普通回答：来源覆盖 66.7%，期望文献召回 33.3%。
- 端到端综合分析：来源覆盖 66.7%，期望文献召回 22.2%。

## 代表性发现

1. `CUR-002`（Journal-029）是本轮表现最完整的单库题：目标文献命中，Context Precision/Recall 均为 1.000，Answer Correctness 为 0.683。
2. `CUR-001`、`CUR-003`、`CUR-004` 等题在原始检索中命中目标文献，但重排后被移出最终证据，说明问题集中在 reranker 排序/候选融合，而不是语料缺失。
3. `CUR-010` 三库综合题保持三类来源覆盖 1.000，并召回 3 篇期望文献中的 2 篇；这是跨库题中结构覆盖最好的样本。
4. Citation Accuracy 为 1.000 仅说明实际输出的引用可追溯，不能抵消目标文献召回不足；必须与 Expected Sample Recall 联合解读。
5. 冷重排 P95 达 216.9 秒，而热命中使总体 P50 保持约 1.0 秒，当前性能存在明显长尾。

## 输出与验证

- RAGAS：`ragas/current_report.md`、`ragas/current_report.csv`
- 系统测评：`system/performance.md`、`system/performance.json`
- 图表：9 组 PNG 和 9 组 PDF，文件名与旧版输出一一对应
- 专项测试：13 passed
- 全项目回归：484 passed，0 failed；2 条既有 FastAPI 弃用警告

本次代码改动限定在评测脚本、评测测试和评测文档；未修改生产检索、重排、问答、数据库或界面实现。
