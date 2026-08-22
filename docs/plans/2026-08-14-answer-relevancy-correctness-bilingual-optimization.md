# SSBR Answer Relevancy / Answer Correctness 双语优化实施计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 在不降低模型规格、不改数据库/检索/UI/公开响应契约的前提下，使中英文正式严格 RAGAS 的 Answer Relevancy 与 Answer Correctness 均超过 0.80，并保持其他连续指标不低于 0.80、命中类指标为 1.00。

**Architecture:** 仅修改 `answer` 与 `synthesize` 的答案组织、答案验收以及测评诊断层。把现有“义务缺失后追加原始证据”升级为“问题义务 → 必需事实 → 最小答案结构 → 完整性与数值一致性验收”；中文版与英文版各自保留同构实现，不建立跨项目运行时依赖。正式 RAGAS 指标、权重和参考答案完全不变，自定义指标改为可解释的连续覆盖率。

**Tech Stack:** Python 3.10+、pytest、RAGAS 0.4.3、现有完整 LLM/Embedding/重排器、Matplotlib/Seaborn 报告链路。

---

## 1. 现状结论与优先级 4/5 合并方式

- 优先级 4“答案完整性校验”已经部分实现：系统能派生必答义务、检测缺失并补入证据，也能在 grounding 失败时调用同规格模型修复。
- 当前缺陷是校验只追求“有没有”，没有同时控制“是否只回答问题、是否自然、是否重复、结论是否与数字方向一致”。结果是完整性提高但答案膨胀，额外事实成为 Answer Correctness 的 FP，也使 Answer Relevancy 的代理问题偏离原问题。
- 因此保留优先级 4，但改成双门验收：必需义务全部覆盖；非必需事实、原始表格噪声、重复内容和冲突结论不得进入最终答案。
- 优先级 5“测评诊断层”不直接改变用户答案，作为本轮辅助验收实现：保留官方 RAGAS 历史口径，增加原子事实覆盖、问题义务覆盖、引用粒度和多轮均值/标准差等诊断。

## 2. 允许修改的边界

- 允许：`scripts/rag_v2/answer_contract.py`、`scripts/answer_generator.py`、`scripts/qa_engine.py` 中仅 answer/synthesize 的生成与验收逻辑；`scripts/evaluation/ragas_evaluator.py` 和可视化报告中的自定义诊断；对应测试和文档。
- 禁止：数据库、索引、分块、检索排序、用户可见 top_k、Embedding、重排器、模型规格、search_only、compare、design_formula、UI 和其他公开响应字段。
- 不增加新的常规模型调用；保留现有同规格 grounding repair 调用。模型失败时使用同一证据包的确定性自然语言 fallback。

## 3. 测试驱动任务

### Task 1：最小充分答案契约

1. 先为中英文增加失败测试，覆盖单文献 CUR-001/002/003/004/006 与多文献 CUR-007/008/009/010 的代表性证据。
2. 为每个答案义务标记 `required` 或 `optional`；主答案只消费 required 事实，optional 事实只有在用户明确提问时才可进入。
3. 对同一事实按“义务覆盖、问题词命中、数值与指标绑定、证据顺序”稳定选取一个原子事实，去除重复改写。
4. 不按字符硬截断事实；达到结构预算后停止加入可选事实，并在诊断中记录省略原因。

### Task 2：自然语言 fallback 与答案结构

1. 单文献答案使用“直接结论 + 用户要求的维度”结构；不输出 `Evidence-bound answer`、空标题、内部 SYS 编号、`reported`、L1/L2 质量标签或原始表格管道。
2. 多文献答案使用“直接结论、共同点、差异、证据角色、适用边界、各文献关键证据”的固定语义结构；不存在证据的栏目不输出空壳。
3. 文献标题仅用于定位，正文按自然句重组；每个事实保留证据 ID，最终仍走现有可读引用渲染。
4. 普通模型答案也经过最小性验收；若包含明显原始表格噪声、重复事实或必需义务缺失，则使用相同证据包重建，不修改其他任务路径。

### Task 3：数值比较与结论一致性

1. 提取同一语句或证据原子中的指标、样品、数值、单位、比较对象和方向。
2. 对“高于/低于/增加/降低/优于”做算术方向校验；例如滚阻指数 100 相对 107.7 必须描述为更低，禁止写成更高。
3. 对 0°C tan δ、60°C tan δ、滚动阻力指数等仅在证据明确给出性能含义时输出优劣结论；否则只报告数值差异。
4. 冲突结论优先确定性修正；无法唯一判断时删除结论但保留有证据的数字。

### Task 4：完整性与相关性联合验收

1. 扩展现有 `ensure_answer_obligation_coverage` 诊断：required/covered/missing、optional_suppressed、deduplicated、numeric_consistency、structure_used。
2. 缺失事实只从对应义务的最佳证据原子补入，不再把整段表格或整份证据包追加为“必需证据补充”。
3. 多文献每篇至少保留一个问题相关事实和一个证据角色；共同点/差异/边界仅在证据可支持时生成。
4. 完整性、claim grounding、数值一致性三项同时通过才接受；fallback 也必须经过同一验收。

### Task 5：评分规则审计与连续诊断

1. 官方 Faithfulness、Answer Relevancy、Context Precision、Context Recall、Answer Correctness 保持 RAGAS 0.4.3 原公式和参考答案不变。
2. Expected Sample Recall 与 Source Coverage 保持集合交集比例；无期望集合时标记 N/A 语义并在汇总中排除，不用人为 1.00 抬高均值。
3. Citation Accuracy 从单个 `valid=True` 的布尔分改成“已验证事实声明数 / 全部事实声明数”或“有效引用数 / 全部引用数”的连续值；没有事实声明/引用时按任务适用性处理并记录分母。
4. Recommendation Completeness 从关键词命中改为“已覆盖必需字段 / 问题要求字段”的连续比例；非推荐问题标记 N/A，不参与平均。
5. 新增 Atomic Fact Coverage、Required Obligation Coverage、Within-document Evidence Precision 诊断；这些字段为增量字段，不替代历史正式指标。
6. 输出评分规则审计表，逐项说明指标类型、分子、分母、N/A 规则和是否保留命中制。

### Task 6：双语同构与回归

1. 中文实现和测试稳定后，将同构逻辑镜像到英文项目；只允许 locale 文案和项目路径差异。
2. 增加双语结构一致性测试：相同义务类型、选择顺序、诊断字段、数值判断和任务路由。
3. 中文全量测试不得低于当前 672 passed 且不得新增失败；英文不得在既有 13 项基线失败之外新增失败。
4. 单独验证 search_only、compare、design_formula、引用渲染、数据库加载和用户 top_k 未变化。

## 4. 正式测评与验收

1. 先用固定 `deepseek-v4-flash-0731` 完整模型运行中文版 10 题严格 RAGAS；禁止规则 fallback 评分，服务异常只重试同模型。
2. 中文通过后运行英文同构 10 题；生成 CSV、Markdown、雷达图、柱状图、热力图和前后对比图。
3. 主要门槛：中英文 Answer Relevancy > 0.80，Answer Correctness > 0.80。
4. 保护门槛：Faithfulness、Context Precision、Context Recall 及其他连续适用指标均 >= 0.80；Citation Accuracy、Expected Sample Recall、Source Coverage 等命中/覆盖指标在有分母的正式样本上为 1.00。
5. 单题不允许出现未解释的数值方向错误、必需文献缺失、无引用事实或 fallback 原始表格噪声。
6. 若未达标，只继续调整本计划限定的答案组织、验收和诊断模块；不得降低模型、改参考答案、改 RAGAS 权重或放宽门槛。

## 5. 最终复盘交付

- 中英文逐题前后对比：答案长度、必需/可选事实、FP/FN 原因、fallback 状态、数值一致性和五项 RAGAS。
- 评分规则审计矩阵及新增连续诊断说明。
- 双语测试结果、既有英文 13 项失败基线对照、非目标功能回归清单。
- 全部报告和图表的绝对路径。
- 只有双语指标、评分合理性、全量回归和功能对齐同时通过，才判定缺陷已解决。
