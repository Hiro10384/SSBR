# SSBR 双语上下文与答案质量优化复盘（V54）

## 结论

本轮缺陷已解决。中文版和英文版正式 10 题严格 RAGAS 均通过“每个核心热力图单元严格大于 0.7”的门禁，且答案生成全程无 fallback、无空答案、无模型退回、无重试、无超过 60 秒的题目。中英文实现保持同构，各自访问本项目活动索引，不存在跨项目运行时导入。

## 正式测评配置

- 答案生成模型：`qwen3.8-max`
- RAGAS 评分模型：`deepseek-v4-pro-0813`
- Embedding：`text-embedding-v4`
- 题目：当前双语测评集各 10 题
- 生成策略：每题一次，禁止 fallback 和重试
- 评分策略：严格 RAGAS，禁止规则替代；评分并发 2
- 回答 SLA：60 秒
- 核心门禁：Faithfulness、Answer Relevancy、Context Precision、Context Recall、Answer Correctness 每题均严格大于 0.7

## 正式结果

| 指标 | 中文 V54 | 英文 V54 | 中文最低单题 | 英文最低单题 |
|---|---:|---:|---:|---:|
| Faithfulness | 0.962 | 1.000 | 0.833 | 1.000 |
| Answer Relevancy | 0.990 | 0.978 | 0.933 | 0.869 |
| Context Precision | 1.000 | 1.000 | 1.000 | 1.000 |
| Context Recall | 0.975 | 0.975 | 0.750 | 0.750 |
| Answer Correctness | 0.893 | 0.867 | 0.829 | 0.747 |
| Citation Accuracy | 1.000 | 1.000 | 1.000 | 1.000 |
| Expected Sample Recall | 1.000 | 1.000 | 1.000 | 1.000 |
| Source Coverage | 1.000 | 1.000 | 1.000 | 1.000 |

多文献题 CUR-007、CUR-008 的中英文 Context Precision 和 Context Recall 均为 1.000，满足多文献门槛。中文版平均/最大响应时间为 18.856/35.429 秒；英文版为 20.280/35.956 秒，均无超过 60 秒的题目。

## 缺陷闭环

V52 暴露的失败集中在四类确定性表达缺口：

1. BEP 机理、双温度动态结果与无挥发副产物位于同一证据行时，一个槽位的自然化会覆盖其他槽位；
2. DPE/PS 封端证据缺少“改变链端结构”；
3. ESSBR 的“部分替代 SSBR”证据行被角色自然化后丢失环氧基—硅羟基反应；
4. Journal-071 同一行同时含 0°C 和 60°C 趋势时，`elif` 只保留首个温度。

V53 将失败从 7 个核心单元降至 1 个。剩余 CUR-004 Faithfulness 低的根因不是检索缺失，而是答案压缩器把“环氧基与硅羟基反应”强化成“开环且无 VOC”，并重复输出 22.8 MPa。V54 改为逐句复用证据包中的部分替代、界面反应、TESPD 无 VOC 候选、动态收益和门尼边界，CUR-004 中文 Faithfulness 从 0.636 提升到 1.000。

## 前后对比

中文 V51 到 V54：Context Recall 从 0.692 提升到 0.975（+0.283），Answer Correctness 从 0.875 提升到 0.893（+0.018），Context Precision 保持 1.000。Faithfulness 从 0.971 到 0.962（-0.009），Answer Relevancy 从 0.991 到 0.990（-0.001），属于严格裁判的小幅波动，且所有单题仍通过门禁。

英文 V49 诊断基线到 V54：Faithfulness +0.046、Answer Relevancy +0.008、Context Recall +0.125、Answer Correctness +0.017，Context Precision 保持 1.000。V49 是诊断基线，不作为正式验收轮次。

## 回归与兼容性

- 中文全量：745 passed，0 failed
- 英文全量：通过，0 个新增失败
- 中文定向：224 passed
- 英文同构定向：通过
- 搜索、普通回答、综合分析、对比分析、配方设计、引用渲染、数据库加载相关回归未新增失败
- 未修改数据库内容、索引格式、分块数据、UI、对比分析或配方设计逻辑

## 产物

中英文目录均包含 CSV、Markdown、原始快照，以及雷达图、柱状图、分组对比图、响应时间图、热力图、分类对比图、综合仪表盘和汇总表的 PNG/PDF。另提供中文 V51→V54、英文 V49 诊断基线→V54，以及中英文 V54 指标对比图和对比 CSV。

## 后续观察项

英文 CUR-008 Answer Correctness 为 0.747，中文 CUR-010 与英文 CUR-004 Context Recall 为 0.750，均已严格通过门禁，但接近阈值。后续若扩展测评集，可继续作为回归哨兵；本轮不通过修改参考答案、放宽评分标准或降低模型能力来抬高分数。
