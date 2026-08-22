# SSBR 约束感知检索与重排优化复盘

## 结论

本轮低分的直接原因不是单一 reranker 权重，而是显式文献 ID 和来源约束在“查询规范化 → strict 计划 → 旧检索适配 → cross-encoder → Top-k/综合摘要”链路中丢失。优化后，当前 10 对中英文题在真实活动索引和真实 `BAAI/bge-reranker-base` 上均达到 Top-8 目标文献召回 1.000、来源覆盖 1.000；中文正式系统测评的 search / answer / synthesis 三阶段也全部达到 1.000。

## 缺陷证据与修复

1. 优化前同一 RAG v2 链、关闭 reranker 时，中文 Top-8 目标文献召回仅 0.533，英文为 0.733。查询规范化会把 `Journal-071`、`Thesis-038`、`Patent-001` 等 ID 丢掉。
2. strict 计划没有显式实体字段，适配到现有检索计划时 `explicit_entities` 为空；已有精确实体召回逻辑因此未生效。
3. cross-encoder 证据文本没有规范文献 ID，最终排序仅全局按分数组合截断，没有显式文献或 required-source 保留。
4. 综合分析另有固定 Top-5 摘要截断，CUR-010 中 Patent-001 曾在 rerank Top-8 命中后再次被重复分块挤掉。

修复后的合同为：

- 中英文 canonical query 保留同一组显式文献 ID 和稳定技术约束；
- strict 计划显式携带 `explicit_entities`，并从实体生成精确的单库或多库来源策略；
- 旧检索适配器把实体交给已有真实索引精确召回，并为 reranker 标记 required sources；
- cross-encoder 仍对全部候选评分，证据视图增加规范 `Document ID`；
- 评分完成后只从真实候选中保留显式文献与每个 required source，再按原分数顺序补齐；
- 综合摘要的 5 个槽位复用同一选择规则，避免 rerank 后二次丢失。

不存在按测评题硬编码答案或 ID 到输出的逻辑；不存在的文献只记录为未满足约束，不会被合成。

## 中英文真实检索/重排验证

| 验证 | 中文 | 英文 |
|---|---:|---:|
| 关闭 reranker 的真实 Top-8 目标文献召回 | 1.000 | 1.000 |
| 关闭 reranker 的 required-source coverage | 1.000 | 1.000 |
| 真实 cross-encoder Top-8 目标文献召回 | 1.000 | 1.000 |
| 真实 cross-encoder required-source coverage | 1.000 | 1.000 |
| 逐题 PASS | 10/10 | 10/10 |
| 中英文最终目标文献集合一致 | 10/10 | 10/10 |

中文记录：`zh_search/performance.json`；英文记录：`en_search/performance.json`。

## 中文正式系统测评

| 阶段 | 优化前目标文献召回 | 优化后 | 优化前来源覆盖 | 优化后 |
|---|---:|---:|---:|---:|
| Search | 0.633 | 1.000 | 0.900 | 1.000 |
| Answer | 0.333 | 1.000 | 0.667 | 1.000 |
| Synthesis | 0.222 | 1.000 | 0.667 | 1.000 |

最终报告：`zh_system_final/performance.json` 和 `zh_system_final/performance.md`。一次中间报告发现 CUR-010 综合摘要丢失 Patent-001（0.667），修复摘要层二次截断后，实际单题复测和完整最终报告均恢复为 1.000。

## 中文严格 RAGAS 对比

| 指标 | 优化前 | 优化后 | 变化 |
|---|---:|---:|---:|
| Faithfulness | 0.295 | 0.427 | +0.133 |
| Answer Relevancy | 0.519 | 0.651 | +0.133 |
| Context Precision | 0.100 | 0.333 | +0.233 |
| Context Recall | 0.100 | 0.433 | +0.333 |
| Answer Correctness | 0.462 | 0.479 | +0.016 |
| Citation Accuracy | 1.000 | 1.000 | 0.000 |
| Recommendation Completeness | 0.475 | 0.500 | +0.025 |
| Expected Sample Recall | 0.167 | 1.000 | +0.833 |
| Source Coverage | 0.700 | 1.000 | +0.300 |
| 平均响应时间 | 68.6 s | 26.4 s | -42.2 s |

严格报告状态为 `VALID`，评分模式为“严格 RAGAS”，没有启用规则回退。完整报告位于 `zh_ragas/current_report.md` 和 `zh_ragas/current_report.csv`。

回答质量仍有明确改进空间：综合题 CUR-007 至 CUR-010 的 context precision/recall 为 0，CUR-003 的 faithfulness 为 0。这不是目标文献丢失导致的，因为这些题的 Expected Sample Recall 与 Source Coverage 已经都是 1.000；后续若继续优化，应聚焦分块上下文选择与生成忠实度，而不是再次调整显式文献保留。

## 性能解释

新 `Document ID` 进入证据视图后，旧 rerank score cache 按设计失效。正式系统基准运行期间缓存仍在重建，reranked-search 平均时间为 117.8 s（优化前 26.7 s），answer 为 134.1 s（优化前 73.3 s）；synthesis 为 38.8 s（优化前 43.9 s）。稍后运行且缓存更充分的严格 RAGAS 平均端到端响应为 26.4 s，低于优化前的 68.6 s。

因此不能把本轮系统基准的冷缓存耗时解释为稳定态延迟，也不能声称所有性能指标都提升。准确性修复没有减少候选数量、没有更换轻量模型、没有跳过 cross-encoder；代价是新证据合同首次运行需要重建分数缓存。

## 回归与范围审计

- 主项目在下游综合修复前的完整回归：492 passed，2 个既有 FastAPI 弃用警告；最终改动模块全部 `py_compile` 通过，相关 RAG 聚焦测试最终为 95 passed。
- 英文项目改动模块全部 `py_compile` 通过，相关 RAG 聚焦测试最终为 35 passed；改动前已存在 9 个数据库摄取/UI 失败。
- 20:19–20:41 期间，工作区出现本轮范围之外的并发数据库/UI 文件变化：主项目测试数由 492 增至 516 并新增 1 个数据库英文状态失败，英文项目数据库/UI 失败由 9 增至 13。相关文件为 `demo/database_app.py`、`tests/test_database_ingestion.py` 等；本轮没有修改这些文件，也没有越界修复。
- 本轮代码改动只涉及 query canonicalization、query planning、RAG search adapter、reranker、evidence packing、synthesis source-summary selection、对应测试及测评报告；未修改数据库文献、活动索引、摄取产物或无关 UI 逻辑。

## 产物

- 设计：`../../docs/plans/2026-08-06-constraint-aware-reranking-design.md`
- 实施计划：`../../docs/plans/2026-08-06-constraint-aware-reranking.md`
- 精确指标：`before_after_metrics.json`
- 中文系统报告：`zh_system_final/`
- 中文严格 RAGAS：`zh_ragas/`
- 中英文 10 题真实重排：`zh_search/`、`en_search/`
- 图表（PNG + PDF）：`figures/`
