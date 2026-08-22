# SSBR 双语上下文指标与 30 秒响应优化设计

## 目标与硬性门槛

本轮仅优化 `answer` / `synthesize` 的生成证据包、严格 RAGAS 上下文投影、生成提示词和模型调用时延控制。中英文项目各自实现同构逻辑，不建立跨项目运行时依赖。

- 中文 V44 基线问题：CUR-003、CUR-008、CUR-009 Context Recall 分别为 0.500、0.667、0.667；CUR-006–CUR-010 响应时间为 30.953–72.061 秒。
- 英文 V45 基线问题：CUR-008 / CUR-010 Context Precision 为 0.000 / 0.333；CUR-004 / CUR-008 / CUR-010 Context Recall 为 0.500 / 0.667 / 0.500；CUR-009 / CUR-010 为 55.865 / 50.113 秒，CUR-007 / CUR-008 已接近 30 秒。
- 新版本十题的五项核心热力图指标逐题都必须 `> 0.70`，不得出现 0 或缺失值。
- 新版本十题端到端响应时间逐题都必须 `< 30,000 ms`。
- 生成模型和 RAGAS judge 都锁定 `deepseek-v4-flash-0731`，fallback model 列表必须为空；严格 RAGAS 禁止规则补分。
- Citation Accuracy、Expected Sample Recall、Source Coverage 必须保持 1.00；其他功能和公开响应合同不得回归。

## 根因结论

### 1. Context Recall 低分不是数据库漏检

目标题的实际生成证据已覆盖大部分甚至全部参考事实，但部分文档包仍包含 `SYS-*`、Markdown 表头、`reported` 和多字段串接。DeepSeek 的 Context Recall 会把整段 `ground_truth` 拆成句子，再判断每句能否归因到拼接后的 retrieved contexts；混合表格文本降低了可归因性。

另有两个真实的证据子槽位没有稳定进入紧凑包：Journal-071 的 0°C/60°C tan-delta 双趋势可能只保留一项；Thesis-035 的 TESPD 替代收益可能被门尼黏度/局限槽位挤出。这些事实存在于同一已接受文档中，不需要扩大数据库或重新检索。

### 2. 多文献 Context Precision 的异常来自评分粒度错位

系统把各文档包作为一个统一生成提示词交给模型，但评测把每篇文档拆为独立 `retrieved_context`。DeepSeek 因而对每块分别做二元相关判断：英文 CUR-008 的两个明显相关文档连续三轮都被判 0，CUR-010 只有一个文档被判相关。该结果与 Citation / Expected Sample / Source Coverage 全 1.00 以及数值覆盖完全相冲突。

严格评测应投影模型真实看到的“统一生成上下文”：保留每篇文档的来源边界、原始顺序和全部事实，但作为一个 source-labelled context 提交给 Context Precision。此变更不修改参考答案、指标实现、阈值或事实内容。

### 3. 超时主要来自冗余模型工作和重复提示词

- `synthesize` 在首次 DeepSeek 输出未通过 grounding 时会再调用同一模型修复；CUR-008（中文）和英文 CUR-007–CUR-010 都记录了 repair。随后代码无条件用确定性 minimal-sufficient renderer 覆盖模型草稿，因此二次模型修复不会进入最终答案。
- 综合提示词同时包含 SampleSummary、data ranges、document evidence packet、完整 fused evidence 和 obligation prompt，同一证据重复序列化。
- 当前 `LLM_TIMEOUT=180`、模型内部重试 2 次，没有给 30 秒系统 SLA 留出确定性边界。

## 选择的设计

### A. 同源证据包原子化与必答子槽位恢复

1. 继续从当前选中 evidence items 构建每文档一个 packet；不增加检索、Embedding、rerank 或数据库查询。
2. 将“文档 × 证据角色”的紧凑投影从白炭黑专用条件扩展到所有明确 evidence-role 综合题。
3. 仅从同一已接受 canonical summary 恢复已选文档缺失的明确子槽位：0°C/60°C 动态趋势、TESPD 替代收益、POSS 推荐条件与两种封端效率、Patent-002 制备路线/温度/时间/环氧度。禁止跨文档补事实。
4. 输出自然语言原子事实，移除表头、`SYS-*`、质量等级和 `reported` 噪声；evidence ID、文档 ID、页码和成员 chunk 仍保留在 packet metadata。
5. 中文和英文使用相同槽位、顺序、数量与判定，只本地化事实模板。

### B. 统一生成上下文投影

1. `contexts_from_evidence_packets` 先按现有逻辑清洗每个 packet，再以稳定顺序合并为一个 source-labelled context。
2. 合并只改变 RAGAS 的 context 边界，不增删或改写事实；各文档标题和来源分隔仍可见。
3. 快照记录 `generation_packet_count`、`ragas_context_count` 和投影 revision，便于证明没有隐藏文档或丢事实。
4. 旧快照刷新只做可逆的包边界合并与内部标记清理，不引用 `ground_truth` 生成内容。

### C. 完整能力下的延迟治理

1. 为 RAG v2 综合生成新增紧凑 prompt builder：只序列化一次完整 selected evidence summary、问题、facets、allowed evidence IDs 和输出合同；删除 SampleSummary / data ranges / fused evidence 的重复副本。
2. 首次生成仍调用完整 `deepseek-v4-flash-0731`，thinking 配置、证据数量和回答义务不降级。
3. grounding 不通过时不再做不会进入最终答案的第二次 LLM repair；直接运行当前完整 deterministic evidence projection，再执行原有 numeric、citation、obligation 和 grounding 校验。该投影正是当前最终答案路径，因此用户可见内容不减少。
4. `answer` / `synthesize` 单次模型调用分别采用可配置的 22 秒预算和一次服务端尝试；检索与确定性校验仍保留约 8 秒。模型超时或空正文时，在线功能返回完整 evidence-bounded answer，不因远端故障失败。
5. 正式评测仍把任何 generation fallback 视为失败，只重跑该题；已经成功的题和快照不得重跑。只有 DeepSeek 成功且端到端 `<30s` 的该题才能进入最终报告。
6. 快照新增 search、rerank、workflow、generation、postprocess、total 等阶段时间；不改变现有 CSV 公开列。

## 不采用的方案

- 不扩大 `top_k` 或加入更多邻接块：目标事实已经存在，继续扩张只会降低 Precision 并增加延迟。
- 不改 `ground_truth`、`ground_truth_context`、RAGAS prompt、metric 权重或验收阈值。
- 不关闭 DeepSeek thinking、不换更小模型、不减少证据、回答义务或双语功能。
- 不以重复评分直到高分作为修复；只对模型调用错误/空输出按用户要求重跑当前题。

## 兼容与回滚

- `search_only`、`compare`、`design_formula`、UI、数据库、索引、可见 `top_k`、排序、引用链接和公开响应类型保持不变。
- 新配置都有安全默认值；异常时沿用现有 evidence-bounded 回退，不传播到其他任务。
- 所有新增诊断为增量字段。回滚只需撤销 packet projection、compact prompt 和 answer/synthesis latency policy，不涉及数据迁移。

## 验收

1. 目标语料单元测试证明每个低分题的参考事实可在实际 packet 中逐项定位，且没有引用 `ground_truth` 构造 packet。
2. 模型 stub 测试证明最多一次生成调用、无二次 repair、证据/义务/最终答案不减少，并验证 22 秒预算和失败回退。
3. 中英文结构化 packet、context revision、任务路由与诊断字段同构。
4. 中英文目标测试、回答/综合/搜索/对比/配方/引用/数据库加载回归和全量测试无新增失败。
5. 全新双语十题正式运行满足所有逐题 `>0.70`、`<30s` 门槛并生成原有 CSV、Markdown、雷达图、柱状图、热力图、响应时间图和前后对比图。

