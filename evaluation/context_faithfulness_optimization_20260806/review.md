# SSBR 分块上下文选择与答案忠实度优化复盘

## 结论

本轮目标缺陷已解决：在同一套 10 题、当前三知识库、严格 RAGAS 口径下，Faithfulness 从上一轮重排优化后的 0.4275 提升至 0.956；Context Precision 从 0.3333 提升至 0.400，Context Recall 从 0.4333 提升至 0.517，Answer Correctness 从 0.4789 提升至 0.552。最终报告状态为 `VALID`，评分模式为“严格 RAGAS”，未启用规则评分回退。

“已解决”不等于所有指标已经完美。Answer Relevancy 为 0.623，较重排优化基线 0.6512 小幅下降 0.0282；严格上下文精度仍为 0.400，综合题仍有压缩空间。此次结论限定为：分块上下文丢失关键证据、回答产生无证据声明、跨文档回退遗漏关键事实这三个缺陷已经被可重复测试和正式测评消除。

## 缺陷根因

1. 检索虽然已经命中目标文献，但生成阶段仍可能把多个宽泛、重复或 OCR 噪声片段全部送入模型，缺少“文档 × 问题维度 × 必需字段”的二次选择。
2. 原始页片段适合溯源，却会把表格行、页眉、断行和无关数值混在一起；只使用原始页片段使 Context Precision/Recall 分别跌至 0.025/0.092。
3. 普通回答和综合回答曾使用不同的上下文路径，实际送给模型的证据与 RAGAS 导出的 contexts 不能始终保持同一份对象。
4. 模型首次生成或同模型修复失败后，旧回退策略按全局分数取片段，跨文档问题会遗漏某个来源或某个字段；例如 CUR-009 曾遗漏 14.73%、22.8 MPa 和门尼黏度边界。
5. 数字校验曾把 `-33%` 与自然语言“降低 33%”判为不一致，也会把 `D400`、PDF 页码或 Markdown 表头误识别为答案事实。

## 实施结果

- 查询层：中英文请求被映射到相同的 canonical facets、显式文档和 required fields；中文与英文保持同一功能合同。
- 上下文层：从真实 fused evidence pool 中按显式文档、required source、问题维度和字段进行确定性选择；每个显式文档先获得最低覆盖，再进行全局补齐。
- 摘要增强：只给已经由严格检索选中的文档加入活动数据库中已验收的本地化 canonical summary；不改变检索结果、rerank 顺序或 sufficiency 判断。
- 精确证据包：生成提示、生成后数字校验、逐声明引用校验和 RAGAS contexts 共用同一批 `generation_evidence_ids`，消除评测与运行时上下文漂移。
- 表格与分块：Markdown 表格行和标注 bullet 被保留为独立语义单元，OCR 普通换行仍会合并；字段选择优先可量化的真实指标行，并排除 PDF 页码和 `D400` 等材料名造成的假数值。
- 回退策略：规范摘要优先，原始页片段只补摘要未覆盖的维度；先保证 required fields，再补宽泛 facets；多文档问题按文档和维度轮询，不再被单一来源占满配额。
- 忠实度护栏：所有实质性声明必须携带有效 evidence ID，数值必须存在于精确证据包；失败时使用同一个完整模型做一次定向修复，仍不通过才输出确定性抽取式证据回答。
- 语义修正：有符号来源值可支持自然语言幅度表达，但不能支持相反符号；Markdown 表头不当作事实声明，数据行仍必须有引用。
- 评测修正：Citation Accuracy 读取运行时 claim grounding；Recommendation Completeness 按任务类型处理，非推荐题不再被错误扣分。

## 严格 RAGAS 前后对比

| 指标 | 重排优化后基线 | 本轮最终 | 变化 |
|---|---:|---:|---:|
| Faithfulness | 0.4275 | 0.956 | +0.5285 |
| Answer Relevancy | 0.6512 | 0.623 | -0.0282 |
| Context Precision | 0.3333 | 0.400 | +0.0667 |
| Context Recall | 0.4333 | 0.517 | +0.0837 |
| Answer Correctness | 0.4789 | 0.552 | +0.0731 |
| Citation Accuracy | 1.000 | 1.000 | 0.000 |
| Recommendation Completeness | 0.500 | 1.000 | +0.500 |
| Expected Sample Recall | 1.000 | 1.000 | 0.000 |
| Source Coverage | 1.000 | 1.000 | 0.000 |
| 平均响应时间 | 26.4 s | 56.3 s | +29.9 s |

最终忠实度的逐题最低值为 0.833；6/10 题达到 1.000。所有 10 题的 Citation Accuracy、Expected Sample Recall 和 Source Coverage 均为 1.000。

## 关键题验收：CUR-009

对“Patent-002 制备证据如何与 Thesis-035 应用证据互补”的真实活动数据库链路，最终确定性证据回答同时覆盖：

- H2O2/过氧化氢与甲酸；
- 40 ℃、50 ℃和 2 h；
- 6.87%、14.73%、32.68% 三组环氧度；
- 22.8 MPa 拉伸强度；
- 高环氧度导致门尼黏度升高的应用边界；
- 两个目标来源同时进入回答；
- 逐声明引用覆盖率 1.000，数字校验通过；
- 无关的 `0.1–0.2 MPa` 防水试验噪声未进入最终回答。

正式 RAGAS 中 CUR-009 的 Faithfulness 为 0.905、Context Recall 为 0.667、Answer Correctness 为 0.525，引用准确性、目标文献召回和来源覆盖均为 1.000。

## 系统覆盖与非降级验证

当前三知识库系统报告中，raw search、reranked search、answer 和 synthesis 的期望文献召回率与来源覆盖率全部为 1.000。运行使用当前活动索引、真实 `BAAI/bge-reranker-base`、`qwen3.7-flash-2026-07-15` 和 `text-embedding-v4`，没有减少候选规模、替换轻量模型或跳过重排。

回归结果：

- 中文项目：`534 passed`，只有 2 个既有 FastAPI `on_event` 弃用警告。
- 英文项目目标范围：`125 passed`。
- 英文全量：仍只有既有 13 个失败，其中 12 个属于数据库摄取路径/缓存基线，1 个属于旧格式器跨项目导入；本轮新增失败为 0。
- 双语上下文/忠实度聚焦合同：中文 14 项、英文 12 项全部通过。

本轮没有修改数据库内容、活动索引、数据库摄取/UI 逻辑或其他业务模块；变更只落在 RAG v2 上下文选择、回答忠实度护栏、对应中英文同步实现、评测指标和测试。

## 保留问题与后续边界

1. Answer Relevancy 较重排优化基线下降 0.0282，说明完整证据保留仍会增加回答长度；如果继续优化，应在不降低 Faithfulness 的前提下做答案层去重和结构压缩。
2. CUR-001、CUR-003、CUR-007 至 CUR-010 的严格 Context Precision 为 0；目标文献并未丢失，但 RAGAS 裁判认为部分证据包相对参考答案不够直接。后续应优化“同一字段的多行去重”，不能重新牺牲文档/字段覆盖。
3. 平均响应时间从 26.4 s 增至 56.3 s。完整模型修复和严格护栏没有降级能力，但带来延迟成本；若优化性能，应复用生成/验证缓存，不应关闭 reranker、减少知识库或换轻量模型。

## 产物

- 设计：`../../docs/plans/2026-08-06-evidence-context-faithfulness-design.md`
- 实施计划：`../../docs/plans/2026-08-06-evidence-context-faithfulness.md`
- 精确对比数据：`before_after_metrics.json`
- 中文严格 RAGAS：`ragas_final_v2/current_report.md`、`ragas_final_v2/current_report.csv`
- 中文系统测评：`system/performance.md`、`system/performance.json`
- 图表（PNG + PDF）：`figures_final_v2/`
- 优化前后核心指标图：`figures_final_v2/before_after_core_metrics.png`、`figures_final_v2/before_after_core_metrics.pdf`

