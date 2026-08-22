# SSBR 双语约束感知检索与重排设计

## 背景与证据

当前 10 题三知识库测评中，独立原始搜索接口能命中目标文献，但真实 QA RAG v2 链在禁用 cross-encoder 后的 Top-8 目标文献召回只有中文 0.533、英文 0.733。追踪显示，`canonicalize_query()` 把含 `Journal-071`、`Thesis-038`、`Patent-001` 的问题改写为泛化的 `ssbr silica ...`，随后严格查询计划退化为 `source_policy=any`，显式实体没有传递到旧检索适配层。目标文献即使进入候选，当前 reranker 也只是全局按未校准的 cross-encoder logit 排序并截断，没有显式文献保留或必需来源最低配额。

因此缺陷不是单一的 reranker 权重问题，而是四段链路共同造成：

1. 双语规范化丢失文献 ID 和稳定技术约束；
2. strict RAG v2 到现有检索器的适配没有显式实体合同；
3. cross-encoder 输入缺少规范化 Document ID；
4. 最终选择没有保护显式文献和 required sources。

## 方案比较

### A. 仅提高检索/词法权重

实现简单，但未进入候选池的目标文献无法恢复；cross-encoder logit 量纲不固定，继续增加常数权重也难以形成可证明的保留语义。否决。

### B. 在最终结果中直接注入用户写出的 ID

能快速提高召回，但会绕过真实索引、可能引用不存在或不可用的文献，并破坏“所有证据均经过实际检索和重排”的合同。否决。

### C. 端到端约束传播与约束感知选择（采用）

提取文献 ID、来源和双语稳定领域术语，作为结构化约束随查询传递。显式文献仍必须从活动索引真实取回，cross-encoder 仍对完整候选池评分。最终选择阶段先保留每个真实命中的显式文献，再为每个 required source 保留该来源最高分候选，剩余位置保持原语义排序。缺失 ID 不生成虚假候选，只记录诊断。

## 架构与数据流

```text
ZH/EN user query
  -> bilingual canonicalization + stable constraints
  -> deterministic/LLM rewrite (constraints must survive)
  -> strict query plan (explicit entities + required sources)
  -> canonical vector/lexical/field retrieval
  -> candidate metadata: explicit match / required source
  -> full cross-encoder + quality/retrieval scoring
  -> constraint-aware selector
  -> evidence fusion / answer generation
```

### 约束提取

新增共享的纯函数模块，识别：

- `journal::Journal-NNN`、`thesis::Thesis-NNN`、`patent::Patent-NNN`；
- 未限定来源的 `Journal-NNN`、`Thesis-NNN`、`Patent-NNN`；
- 既有可解析 legacy ID；
- DOI、测量约束和不会因中英文变化的领域缩写；
- 氨基、硅氧烷、卤代硅烷、无 VOC、端基/双端等双语领域概念的统一检索 token。

提取结果顺序稳定、去重且大小写规范。它只保留用户已提供的信息，不添加答案事实。

### 查询与计划

当前中文项目的双语 canonical query 在通用语义 token 后附加稳定约束，保证成对中英文问题产生同一个检索查询。QuestionRewriter 的 ID 校验扩展到当前三库 ID。strict planner 从 `original_query` 和 retrieval query 双重提取显式实体；适配到现有检索器时写入 `explicit_entities`，从而启用已经存在的精确实体读取与 `explicit_entity_match` 元数据。

多个显式 ID 跨来源时，source policy 必须是 balanced，并把这些来源标为 required；单来源 ID 只允许对应库。没有显式来源约束的普通查询保持原策略。

### 重排与融合

Document ID 加入 cross-encoder evidence header，但不替代正文。cross-encoder、质量分和检索分全部照常计算，不减少候选、不跳过模型。

最终 selector 执行：

1. 从已评分真实候选中，为每个显式文献选择最高分候选；
2. 为尚未覆盖的每个 required source 选择最高分候选；
3. 按既有最终分数顺序补齐到 `top_k`；
4. 保持所选集合内原有语义排序；
5. 记录 `constraint_selection_reasons`、未满足文献和来源，不静默伪造。

没有约束标记的查询必须返回与当前排序完全相同的结果。

## 中英文同步策略

当前中文版项目使用同一核心支持 `locale=zh/en`，先在这里实现共享约束合同并运行 10 对中英文题。相邻英文项目保留独立运行时，因此同步移植同一约束提取和 selector 语义，但不覆盖其本地化生成、索引路径和已有英文专用逻辑。两边分别运行测试。

## 错误处理与安全边界

- 显式 ID 不存在或已隔离：不生成候选；诊断列出 `unfulfilled_explicit_entities`。
- required source 无可用候选：不从其他来源伪装；诊断列出 `unfulfilled_required_sources`。
- `top_k` 小于显式文献数：按用户出现顺序选择能容纳的文献并记录 overflow。
- cross-encoder 失败：沿用当前异常行为，不新增静默降级。
- 普通无约束查询：selector 为恒等操作。

## 验收标准

1. 当前 10 对中英文题在同一 RAG v2、reranker 关闭时，Top-8 期望文献召回均为 1.000。
2. reranker 开启时，10 对题的 Top-8 期望文献召回和 required-source coverage 均为 1.000。
3. 所有保留文献都来自真实活动索引；不存在 ID 不得被合成。
4. 无显式 ID/required source 的候选排序与优化前一致。
5. cross-encoder 调用数量和候选数量不减少。
6. 中英文 canonical retrieval query 对 10 对题完全一致。
7. 中文项目与英文项目各自全量测试通过；数据库、问答、界面、摄取和已有 RAG 功能无回归。
8. 重新运行当前中文版系统/RAGAS 测评并输出优化前后复盘；英文至少完成同构 10 题真实检索重排验证。

