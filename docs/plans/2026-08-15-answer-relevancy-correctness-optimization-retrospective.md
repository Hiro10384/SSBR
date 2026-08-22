# SSBR Answer Relevancy / Answer Correctness 双语优化复盘

## 1. 结论

本轮缺陷已经按既定验收口径解决。中英文正式 10 题评测均使用 `deepseek-v4-flash-0731`，RAGAS 0.4.3 严格评分，未启用规则 fallback。两端 Answer Relevancy、Answer Correctness 均超过 0.80，多文献子集 Context Precision / Recall 均超过 0.60 / 0.70，Faithfulness 保持在 0.90 以上，Citation Accuracy、Expected Sample Recall、Source Coverage 均为 1.00。

本轮只修改 answer/synthesize 的证据压缩、证据包和最小答案契约；未修改数据库、索引、分块、Embedding、reranker、模型规格、用户 top_k、UI、search_only、compare 或 design_formula。

## 2. 最后一个根因与修复

英文 V39 的 CUR-010 暴露出 Patent-001 的长工艺段压缩错误：规范摘要包含卤代硅烷端封、3-10 wt% 纳米白炭黑、链端结合填料以及 0°C/60°C tanδ，但证据包截掉了“halosilane”，同时保留了题目未要求的 70-100°C 和 60-120°C 工艺窗口。这使答案声明与导出的严格评测上下文不完全一致，导致该题 Faithfulness、Context Recall 和 Answer Correctness 同时下降。

修复后：

- 从同一规范摘要中提取原子化路线片段，保留“卤代硅烷端封 → 端基官能化 SSBR → 3-10 wt% 纳米白炭黑 → 链端与填料结合”。
- 同时保留实施例 1 的 0°C tanδ 0.417（对照 0.269）和 60°C tanδ 0.069（对照 0.076）。
- 只有显式询问工艺窗口时才保留 70-100°C、60-120°C 等过程条件；综合机理/量化题不再引入这些噪声。
- 答案契约阻止关系补全阶段把未请求的 Patent-001 工艺段再次加入答案。
- 中英文项目采用同构代码，各自读取自己的活动索引，不建立跨项目运行时依赖。

## 3. 正式结果

### 中文 V35

| 指标 | 全部 10 题 | 多文献 4 题 | 验收 |
|---|---:|---:|---|
| Faithfulness | 0.9794 | 0.9485 | 通过 |
| Answer Relevancy | 0.9993 | 0.9990 | 通过 |
| Context Precision | 0.9000 | 0.7500 | 通过 |
| Context Recall | 0.9667 | 0.9167 | 通过 |
| Answer Correctness | 0.8670 | 0.8765 | 通过 |
| Citation Accuracy | 1.0000 | 1.0000 | 通过 |
| Expected Sample Recall | 1.0000 | 1.0000 | 通过 |
| Source Coverage | 1.0000 | 1.0000 | 通过 |

相对同一端到端口径的中文 V34：Faithfulness 0.9412 → 0.9794，Context Precision 0.9000 → 0.9000，Context Recall 0.9667 → 0.9667，Answer Correctness 0.8632 → 0.8670。中文 CUR-010 为 Faithfulness 0.944、Context Precision 1.000、Context Recall 1.000、Answer Correctness 0.905。

### 英文 V40

| 指标 | 全部 10 题 | 多文献 4 题 | 验收 |
|---|---:|---:|---|
| Faithfulness | 0.9407 | 0.9375 | 通过 |
| Answer Relevancy | 0.9859 | 0.9647 | 通过 |
| Context Precision | 0.9583 | 0.8958 | 通过 |
| Context Recall | 0.8917 | 0.8542 | 通过 |
| Answer Correctness | 0.8375 | 0.8207 | 通过 |
| Citation Accuracy | 1.0000 | 1.0000 | 通过 |
| Expected Sample Recall | 1.0000 | 1.0000 | 通过 |
| Source Coverage | 1.0000 | 1.0000 | 通过 |

相对英文 V38：Faithfulness 0.9209 → 0.9407，多文献 Context Precision 0.5833 → 0.8958，多文献 Context Recall 0.7292 → 0.8542；Answer Correctness 为 0.8546 → 0.8375，仍高于 0.80 目标。相对直接暴露上下文错配的 V39，整体 Faithfulness 0.8817 → 0.9407、Answer Correctness 0.8335 → 0.8375。英文 CUR-010 为 Faithfulness 1.000、Context Precision 0.583、Context Recall 1.000、Answer Correctness 0.718；多文献聚合 Precision/Recall 已通过 0.60/0.70 门槛。

## 4. 内容级复核

中英文 CUR-010 的冻结 snapshot 均确认：

- Journal-071：保留约 200 nm → 90-125 nm，不再选择 25.6 nm 噪声。
- Thesis-038：保留 3.8%、0.877/0.079、0.431 cm3 和 47%。
- Patent-001：保留卤代硅烷端封、3-10 wt%、链端/填料结合、0.417/0.269、0.069/0.076。
- 综合答案与评测上下文均不含未请求的 70-100°C 和 60-120°C 工艺窗口。

## 5. 测试与兼容性

- 中文相关定向回归：157 passed。
- 中文全量回归：700 passed，2 个既有弃用警告，无失败。
- 英文相关定向回归：全部通过。
- 英文全量：303 项中 290 passed，仍为既有 13 项数据库/UI 本地化基线失败，无新增失败。
- 显式工艺窗口用例继续保留 Patent-001 完整温度/时间范围，证明修复没有降级单文献工艺问答。
- 搜索、普通回答、综合分析、对比分析、配方设计、引用、数据库加载均由全量/专项回归覆盖；本轮未增加新的 LLM、Embedding 或 reranker 调用。

## 6. 产物位置

中文正式结果目录：

`E:\桌面\SSBR\evaluation\context_precision_recall_optimization_20260809\zh_ragas_deepseek_relevancy_correctness_v35`

英文正式结果目录：

`E:\桌面\SSBR（英文版）\evaluation\context_precision_recall_optimization_20260809\en_ragas_deepseek_relevancy_correctness_v40`

每个目录包含 `dataset_snapshot.json`、`current_report.csv`、`current_report.md`、`figures/` 下的雷达图、柱状图、分组图、热力图、响应时间图、仪表盘、汇总表（PNG/PDF），以及 `comparison/` 下的前后对比 CSV、PNG、PDF。英文还包含 `comparison_v39_to_v40/`，用于定位最后一次修复的净变化。

## 7. 风险说明

DeepSeek 服务在生成阶段多次返回 HTTP 200 但正文为空，严格评审也出现延迟和重试；最终两次正式报告均完整导出，评分阶段未使用规则替代。中文 CUR-008 的单题 Context Precision 为 0.000，属于当前 RAGAS judge 的单题离散结果；多文献聚合 Precision 为 0.750，且同口径 V34 也是 0.750。该现象不影响本轮既定聚合验收，但后续若建立“每一道多文献题 Precision 均 >= 0.60”的新门槛，应单独冻结 snapshot 多轮重评并分析 judge 方差。

