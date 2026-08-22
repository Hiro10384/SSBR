# SSBR 双语上下文指标与时延优化复盘（ZH V45 / EN V46）

日期：2026-08-20  
正式模型：`deepseek-v4-flash-0731`（答案生成与 RAGAS judge 均相同）

## 结论

本轮缺陷已按既定验收口径解决。中英文版本都保持完整模型能力和同构功能，没有启用规则评分、备用模型或轻量化路径。Context Precision、Context Recall、Answer Correctness、Faithfulness、多文献指标、引用与来源覆盖、单题下限、30 秒响应 SLA、双语一致性和全量回归全部通过。

## 实施范围

本轮只改动 RAG 回答/综合任务的候选与上下文处理、回答证据投影、评测快照与故障恢复，以及相关配置和测试：

- 展示 `top_k` 与内部生成候选池解耦；展示数量、顺序和公开响应结构不变。
- 使用文献 × 显式问题维度覆盖槽位选择证据；全局必需字段不再要求每篇文献重复覆盖。
- 使用同文献相邻分块和同页表格窗口补齐表头、样品、指标、数值、单位与条件；失败时回退原锚点。
- 多文献证据包在 RAGAS 中合并成一个带来源标签的生成上下文，避免把一次统一生成输入错误拆成多个互相竞争的 context。
- 回答/综合提示词只序列化一次证据，移除会被确定性渲染覆盖的第二次 LLM 修复调用；没有增加 LLM、Embedding 或重排调用。
- 确定性问题跳过仅供诊断的远程 query rewrite；OpenAI-compatible transport 隐式重试设为 0，外层生成尝试为 1，单次生成默认超时 22 秒。
- `SequenceMatcher` 增加保持原 0.80 判定阈值不变的安全上界短路与归一化缓存。
- 正式评测按题保存快照；模型空响应、超时或响应超过 30 秒时只重跑失败题，不重新生成已成功题目。

数据库内容、规范索引格式、分块数据、UI、搜索展示、对比分析、配方设计和其他业务功能均未修改。

## 正式测评结果

### 中文版 V45

| 指标 | 本轮原始基线 | 相邻 V44 | V45 | 验收门槛 | 结果 |
|---|---:|---:|---:|---:|---|
| Faithfulness | 0.956 | 0.958 | 0.963 | ≥ 0.90 | 通过 |
| Answer Relevancy | — | 0.953 | 0.955 | — | 保持 |
| Context Precision | 0.400 | 1.000 | 1.000 | ≥ 0.70 | 通过 |
| Context Recall | 0.517 | 0.883 | 0.917 | ≥ 0.75 | 通过 |
| Answer Correctness | 0.552 | 0.875 | 0.859 | ≥ 0.70 | 通过 |
| Citation Accuracy | — | 1.000 | 1.000 | = 1.00 | 通过 |
| Expected Sample Recall | — | 1.000 | 1.000 | = 1.00 | 通过 |
| Source Coverage | — | 1.000 | 1.000 | = 1.00 | 通过 |
| 多文献 Context Precision | — | — | 1.000 | ≥ 0.60 | 通过 |
| 多文献 Context Recall | — | — | 0.917 | ≥ 0.70 | 通过 |

逐题下限：最低 Context Recall = 0.500（CUR-003），最低 Answer Correctness = 0.743（CUR-006），均未低于验收线。10 题响应时间范围为 5,797–28,623 ms，全部低于 30,000 ms。

### 英文版 V46

| 指标 | 相邻 V45 | V46 | 变化 | 验收门槛 | 结果 |
|---|---:|---:|---:|---:|---|
| Faithfulness | 0.947 | 0.993 | +0.047 | ≥ 0.90 | 通过 |
| Answer Relevancy | 0.987 | 0.989 | +0.002 | — | 提升 |
| Context Precision | 0.833 | 1.000 | +0.167 | ≥ 0.70 | 通过 |
| Context Recall | 0.842 | 0.900 | +0.058 | ≥ 0.75 | 通过 |
| Answer Correctness | 0.856 | 0.848 | -0.007 | ≥ 0.70 | 通过 |
| Citation Accuracy | 1.000 | 1.000 | 0.000 | = 1.00 | 通过 |
| Expected Sample Recall | 1.000 | 1.000 | 0.000 | = 1.00 | 通过 |
| Source Coverage | 1.000 | 1.000 | 0.000 | = 1.00 | 通过 |
| 多文献 Context Precision | — | 1.000 | — | ≥ 0.60 | 通过 |
| 多文献 Context Recall | — | 0.875 | — | ≥ 0.70 | 通过 |

逐题下限：最低 Context Recall = 0.500（CUR-003、CUR-010），最低 Answer Correctness = 0.723（CUR-010），均未低于验收线。10 题响应时间范围为 8,642–29,562 ms，全部低于 30,000 ms。

## 逐题与评分波动复核

- 中文 CUR-008 的 Context Recall 相对 V44 提升 0.333；CUR-009 在统一上下文后保持 Precision 1.000，并补足跨来源互补证据。
- 英文 CUR-008 的 Context Precision 从 0.000 提升到 1.000、Recall 提升 0.333；CUR-010 的 Context Precision 从 0.333 提升到 1.000；CUR-009 的 Recall 提升 0.250、Answer Correctness 提升 0.145。
- 中文 V44→V45 的 Answer Correctness 均值变化为 -0.016，英文 V45→V46 为 -0.007。该变化没有达到系统退化证据标准：中文 CUR-010 的答案、问题和参考答案完全相同（答案 SHA-256 前缀均为 `A267B673D275`），但 judge 分数变化 -0.158；英文 CUR-002、CUR-005 等也在答案文本完全相同时出现分数变化。因此这里主要反映 LLM-as-judge 的单次采样波动。相对本轮明确记录的原始 0.552 基线，中文 Answer Correctness 已提高到 0.859。
- 没有修改问题、参考答案或评分阈值，也没有通过重复整套测评挑选高分。

## 故障恢复复核

英文首次生成时，CUR-006 收到空响应；CUR-010 收到一次超时。程序保存其余成功题，只在同题内重试；CUR-010 当轮恢复，随后从 `dataset_snapshot.json` 只重跑 CUR-006。恢复后再进行 10 题严格评分。故障全过程没有更换模型、没有生成 fallback 答案、没有从头重跑数据集。

## 性能复核

- CUR-010 实际选择器剖析：总调用数从 25,877,980 降至 7,796,669。
- 同一剖析总耗时从 22.647 s 降至 12.391 s；context selector 从 11.664 s 降至 1.951 s。
- 优化只增加 `real_quick_ratio` / `quick_ratio` 的安全上界短路，并在必要时仍执行原始精确 `.ratio()`；去重阈值和选择语义不变。
- 正式中英文 20 个样本全部低于 30 秒 SLA；没有新增模型调用。

## 兼容性与回归

- 中文全量：726 passed，2 条既有 FastAPI `on_event` 弃用警告，无失败。
- 英文全量：362 tests collected，完整运行退出码 0，无失败。
- 双语结构、语义、运行时隔离、响应契约与 Answer Precision parity 专项：92 passed。
- 英文综合仪表板和汇总表已做视觉复检：标题、图例与摘要完全英文化，响应时间图与正式评测一致使用 30 秒 SLA。
- 覆盖搜索、普通回答、综合分析、对比分析、配方设计、引用渲染、数据库加载、候选池、覆盖矩阵、表格/邻接窗口、索引缺失回退及单题 SLA 重试。

## 产物

- 中文报告：`evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_context_latency_v45/current_report.md`
- 中文逐题 CSV：`evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_context_latency_v45/current_report.csv`
- 中文图表：同目录 `figures/`，包含雷达图、柱状图、逐题对比、热力图、响应时间、分类对比、仪表板、汇总表和 V44→V45 前后对比图，均有 PNG/PDF。
- 英文报告：英文项目 `evaluation/context_precision_recall_optimization_20260809/en_ragas_deepseek_context_latency_v46/current_report.md`
- 英文逐题 CSV：同目录 `current_report.csv`
- 英文图表：同目录 `figures/`，包含与中文版同构的全部 PNG/PDF 及 V45→V46 前后对比图。

## 最终判定

本轮缺陷判定为已解决。仍应把 Recall = 0.500 的边界样本作为后续观测点，但它们没有低于当前验收下限；若未来把单题下限提高到 0.75，应新开一轮只针对证据完整性的优化，不应修改本轮参考答案或评分标准。
