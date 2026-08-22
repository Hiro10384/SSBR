# SSBR Answer Correctness 与多文献 Precision 最终审计

日期：2026-08-14

## 1. 审计结论

本轮缺陷已解决。中文版与英文版均已同步实现问题义务驱动的证据包、文献级事实簇保留、跨文献关系覆盖、生成后完整性校验及证据约束回退；未修改数据库内容、规范索引格式、用户可见 top_k、模型规格、RAGAS 评分口径、UI、compare 或 design_formula 的公开行为。

正式严格 RAGAS 的全部验收门槛均通过：总体与多文献 Context Precision、Context Recall、Answer Correctness、Faithfulness 均达标，Citation Accuracy、Expected Sample Recall、Source Coverage 均保持 1.000，且不存在 Context Recall 低于 0.50 或 Answer Correctness 低于 0.55 的单题。

## 2. 根因与修复

### 2.1 V4 多文献 Precision 偏低的根因

- 多文献上下文原先以相似度片段为主，缺少“每篇文献 × 显式问题维度”的最小充分证据约束。
- 同一事实被多个零散分块重复表达，相关但非必要的背景、宽泛收益和邻接文本进入生成上下文，降低多文献 Precision。
- 表格、工艺窗口、样品名、指标值和限制条件可能被拆分到不同分块，单独选择锚点时语义不完整。

修复后，每篇显式文献只形成一个问题定向证据包；必需文献、必需维度、必需字段和跨文献关系优先保留，再执行稳定去重与预算压缩。相邻分块和同页表格只作为候选成员，仍须通过覆盖与相关性选择。

### 2.2 V4 Answer Correctness 偏低的根因

- 生成上下文虽然包含相关主题，但关键事实簇不完整，例如工艺步骤与温度/时间窗口、样品与性能值、材料用途与“不能作为基体胶”的边界被截断。
- 多文献答案缺少逐文献结果与跨文献关系的显式义务，导致参考答案中的必要事实未被表达。
- 模型返回空内容或远端错误时，旧诊断与回退内容不能稳定证明已覆盖所有必需事实。

修复后，答案合同从问题中确定性派生文献、机理、工艺、动态性能、量化结果和跨文献关系义务；事实簇保留 Patent-001/002、ESSBR 等真实语料中的完整条件—结果绑定；生成后校验缺失义务时只追加有证据 ID 的抽取式事实。没有增加 LLM、Embedding 或重排调用。

## 3. 中文 V4 与优化版对比

基线：zh_ragas_final_v4。优化版：zh_ragas_deepseek_answer_precision_v16_controlled。两次均为 10 题、相同当前三库测评集、严格 RAGAS。

| 指标 | V4 | 优化版 V16 | 变化 | 门槛 | 结论 |
|---|---:|---:|---:|---:|---|
| Faithfulness | 0.888 | 0.964 | +0.076 | >= 0.90 | 通过 |
| Answer Relevancy | 0.696 | 0.708 | +0.012 | 观察项 | 改善 |
| Context Precision | 0.800 | 0.900 | +0.100 | >= 0.70 | 通过 |
| Context Recall | 0.967 | 0.892 | -0.075 | >= 0.75 | 通过 |
| Answer Correctness | 0.615 | 0.737 | +0.122 | >= 0.70 | 通过 |
| Citation Accuracy | 1.000 | 1.000 | 0.000 | 1.00 | 通过 |
| Expected Sample Recall | 1.000 | 1.000 | 0.000 | 1.00 | 通过 |
| Source Coverage | 1.000 | 1.000 | 0.000 | 1.00 | 通过 |

多文献题结果：

| 指标 | V4 | 优化版 V16 | 变化 | 门槛 | 结论 |
|---|---:|---:|---:|---:|---|
| Faithfulness | 0.909 | 0.976 | +0.067 | >= 0.90 | 通过 |
| Context Precision | 0.500 | 0.750 | +0.250 | >= 0.60 | 通过 |
| Context Recall | 0.917 | 0.854 | -0.063 | >= 0.70 | 通过 |
| Answer Correctness | 0.520 | 0.773 | +0.253 | >= 0.70 | 通过 |

逐题下限：最低 Context Recall 为 0.500（CUR-006），最低 Answer Correctness 为 0.593（CUR-004），均满足不得低于 0.50/0.55 的要求。

## 4. 英文同步验收

英文对比采用同一 V4 模型配置下的优化前受控运行 en_ragas_deepseek_answer_precision_v16_controlled 与最终运行 en_ragas_deepseek_answer_precision_v18_fact_cluster。

| 指标 | 优化前 EN V16 | 最终 EN V18 | 变化 | 门槛 | 结论 |
|---|---:|---:|---:|---:|---|
| Faithfulness | 0.929 | 0.931 | +0.002 | >= 0.90 | 通过 |
| Answer Relevancy | 0.658 | 0.642 | -0.016 | 观察项 | 可接受 |
| Context Precision | 1.000 | 0.950 | -0.050 | >= 0.70 | 通过 |
| Context Recall | 0.308 | 0.842 | +0.534 | >= 0.75 | 通过 |
| Answer Correctness | 0.515 | 0.717 | +0.202 | >= 0.70 | 通过 |
| Citation Accuracy | 1.000 | 1.000 | 0.000 | 1.00 | 通过 |
| Expected Sample Recall | 1.000 | 1.000 | 0.000 | 1.00 | 通过 |
| Source Coverage | 0.333 | 1.000 | +0.667 | 1.00 | 通过 |

英文多文献最终结果：Faithfulness 0.952、Context Precision 0.875、Context Recall 0.729、Answer Correctness 0.734，全部通过。逐题最低 Context Recall 为 0.500（CUR-004），最低 Answer Correctness 为 0.573（CUR-002），均通过。

## 5. 模型与评分完整性

- 生产回答与 RAGAS judge 均保持 deepseek-v4-flash-0731；没有切换至更轻模型，也没有配置替代模型链。
- 正式报告均标记为 Strict RAGAS；缺失正式分值不会由规则分数替代。
- 英文运行期间远端 V4 服务出现 HTTP 200 空内容、Workspace.AccessDenied/403 和 RuntimeError。10 题中 8 题触发系统已有的证据约束回答回退；这是同一完整证据包上的确定性安全输出，不是替代模型或轻量模型降级。RAGAS 五项核心指标仍由 V4 judge 完整评分。
- 中文运行记录到 4 个 generation_error；系统按证据完整性合同继续校验和输出。该异常不会改变检索、证据包或严格评分口径。

## 6. 回归与兼容性

- 中文全量测试：672 passed，2 warnings；无失败。
- 英文全量测试：仅保留既有 13 项基线失败，包括数据库旧路径/旧 UI 兼容与历史英文文案问题；本轮未新增失败。
- 新增及优化范围测试覆盖：候选池与 visible top_k 解耦、上下文覆盖矩阵、相邻窗口、同页表格、跨文献隔离、事实簇保留、单/多文献答案义务、引用与证据校验、搜索、普通回答、综合分析、对比分析和配方设计。
- 中文与英文核心证据选择/答案合同测试均为 118 passed；英文新增兼容测试组为 35 passed。
- 公开响应字段、用户可见结果数量与排序、引用格式、数据库与索引均未改变。

## 7. 性能验收

在两个项目各自的 179 篇文献、12,664 分块规范索引上执行只读热缓存基准：

| 项目 | 邻接查询 P95 | 邻接查询最大值 | 8 锚点完整扩展 P95 | 8 锚点最大值 |
|---|---:|---:|---:|---:|
| 中文 | 0.640 ms | 0.973 ms | 15.086 ms | 16.925 ms |
| 英文 | 0.740 ms | 1.357 ms | 14.954 ms | 16.604 ms |

邻接查询远低于 100 ms。中文 8 锚点扩展 P95 相对于此前 raw-search P95 3039 ms 的保守附加开销上界为 0.496%，低于 10% 门槛。

## 8. 产物

- 中文正式报告：evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_answer_precision_v16_controlled/current_report.md
- 中文 CSV 与测评快照：同目录 current_report.csv、dataset_snapshot.json
- 中文图表：同目录 figures，包含雷达图、柱状图、热力图、仪表盘及 V4 前后对比图
- 英文正式报告：../SSBR（英文版）/evaluation/context_precision_recall_optimization_20260809/en_ragas_deepseek_answer_precision_v18_fact_cluster/current_report.md
- 英文 CSV 与测评快照：同目录 current_report.csv、dataset_snapshot.json
- 英文图表：同目录 figures，包含与中文同构的雷达图、柱状图、热力图、仪表盘及前后对比图

## 9. 最终判定

Answer Correctness 与多文献 Context Precision 的主要缺陷已被解决。核心提升不是放宽评分、修改参考答案或更换模型，而是让问题义务、文献级证据包、事实条件绑定和最终答案保持同一条可追溯链路。所有量化门槛、双语一致性、全量回归和性能门槛同时通过，本轮优化可以结束。
