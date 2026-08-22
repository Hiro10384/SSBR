# SSBR 分块上下文选择与答案忠实度优化设计

## 目标与成功标准

本轮只优化 RAG 生成前的证据块编排、回答忠实度合同和测评上下文口径，不修改数据库文献、活动索引、摄取、数据库管理或无关 UI。现有 dense/lexical/field 检索、候选池规模和 `BAAI/bge-reranker-base` 全部保留。成功必须同时满足：显式目标文献和来源覆盖继续保持 1.000；CUR-003 不再返回“数值校验阻断”占位答案；CUR-007 至 CUR-010 的实际生成上下文包含每个指定文献的相关证据，而不是正文开头；中英文查询得到相同的请求分面、证据文献集合和输出合同；所有新增及既有 RAG 回归通过。正式中文严格 RAGAS 中，综合题 context precision/recall 不再全部为 0，整体 faithfulness、context precision、context recall 不低于本轮优化前基线。

## 根因

现有链路已能保留目标文献，但“文献命中”不等于“关键证据块命中”。双语 canonical query 只保留少数领域概念和文献 ID，丢失了“封端条件、封端效率、工艺窗口、证据互补、局限、量化效果”等请求分面；单文献问题因此可能只被规划成 `thesis_only` 或 `patent_only`，没有相应 required fields。融合后 `_structured_summary` 直接取前 20 个 evidence item，缺少显式文献×请求分面的覆盖、重复抑制和字符预算编排。

综合提示词又无条件要求“推荐官能团/试剂/官能化程度”表格，即使用户问的是证据互补或工艺边界，也会诱导模型输出无关推荐。现有后校验只检查数值是否在任一证据包出现，不能检查事实句是否引用有效证据。最后，RAGAS 没有使用模型实际看到的 evidence packets，而是读取每篇文献完整摘要并截取开头 2500–3000 字；关键结果常位于后半部，因而产生“目标文献已命中、context 仍为 0”的口径偏差。

## 方案选择

采用确定性证据编排加同模型条件修复，而不是只改提示词或用额外模型预摘要全文。查询规范化新增语言无关的 request facets；规划器在来源限制之外保留条件、效率、动态性能、机理、制备、应用、收益/局限和证据角色等信息。重排与融合完成后，对真实 evidence items 重新排序：先保障每个显式文献和 required source，再覆盖请求分面与 required fields，抑制近重复块，最后按原始相关度补齐。生成预算不小于当前上限，未选块仍保留在完整 evidence pool 中供充分性、引用和诊断使用。

回答层根据任务生成输出合同：证据综合题按“逐来源证据—综合关系—边界”回答；条件/数值题逐项回答要求；只有明确要求推荐或配方时才输出推荐表。事实句必须使用有效 evidence ID，渲染后仍显示人类可读文献。首次生成若出现无效引用、引用覆盖不足或无支持数值，使用同一配置、同一完整模型做一次证据约束修复；仍失败才使用证据边界回退，绝不保留无支撑声明。

## 数据流与兼容性

`canonicalize_query` 生成稳定 facets → `SSBRQueryPlanner` 形成 required fields 和问题类型 → 现有检索/重排保持不变 → `EvidenceFusion` 形成完整 pool → 新的 `EvidenceContextSelector` 生成有序 generation subset 和诊断 → sufficiency 仍在完整 pool 上计算 → prompt 只使用 generation subset → claim/citation/numeric 校验 → 人类可读引用渲染。`AnswerContext` 只增加有默认值的字段，旧调用者兼容；响应继续使用已有 `evidence_packets` 字段承载模型真实上下文。

RAGAS 优先从 `response.evidence_packets` 构建 contexts，并记录来源；仅在旧响应没有 evidence packets 时使用原有摘要回退。这样 context 指标评估真实生成依据，不向测评器注入 ground truth，也不按题目硬编码段落。中文版和主项目英文 locale 共用同一算法；英文独立项目同步相同选择器、规划、生成与校验能力，其旧数据库不支持的来源仍按现有能力边界处理，不伪造数据。

## 错误处理与验证

选择器只从真实融合证据中选择，不满足某个分面时在诊断中标记 `uncovered_facets`，不合成文本。字符预算不足时先保留显式文献和来源底线；近重复判断只影响生成顺序，不删除完整 pool。生成修复最多一次，避免无限循环；修复仍无效时返回可追溯的证据边界答案。

验证分四层：纯函数测试覆盖双语 facets、显式文献底线、分面覆盖、去重和稳定顺序；提示与校验测试覆盖非推荐综合题不再强制推荐表、事实句引用和修复触发；集成测试覆盖 QA/synthesis response 的 evidence packets 与实际 prompt 一致；最后运行中英文 RAG 专项、主项目完整回归、英文项目现有回归和中文真实严格 RAGAS。复盘同时报告准确性、覆盖、延迟与任何无关工作区失败，不把冷缓存或并发外部改动归因于本轮。
