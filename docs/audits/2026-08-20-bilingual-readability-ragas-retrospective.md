# SSBR 双语答案可读性与 RAGAS 异常优化复盘

## 结论

中文版 V44 在严格 RAGAS、无规则 fallback、回答模型与 judge 模型均为 `deepseek-v4-flash-0731` 的条件下通过验收。智能问答和综合分析不再展示“信息未可靠提取”、方法性背景、孤立数字和内部证据标签；问题锚定标题恢复了 Answer Relevancy，上下文纯事实投影消除了中文热力图的 Context Precision 异常零分。

## 实施范围

- 仅修改答案投影、RAGAS 上下文投影、严格模型锁、异常复核与逐题断点保存。
- 未修改数据库内容、索引格式、UI 协议、用户可见 top_k、搜索、对比分析和配方设计路由。
- 中英文两个项目保持同构实现，无跨项目运行时导入。

## 中文严格测评

| 指标 | V44 |
|---|---:|
| Faithfulness | 0.958 |
| Answer Relevancy | 0.953 |
| Context Precision | 1.000 |
| Context Recall | 0.883 |
| Answer Correctness | 0.875 |
| Citation Accuracy | 1.000 |
| Expected Sample Recall | 1.000 |
| Source Coverage | 1.000 |

单题 Context Recall 最低为 0.500，Answer Correctness 最低为 0.743，Context Precision 无零分。Snapshot SHA-256 为 `e0e70a0d06b481d5945af7511a6144e1c42b73648e401ea9dafdeb3947ed1aa3`。

## 英文严格测评

| 指标 | V45 |
|---|---:|
| Faithfulness | 0.946 |
| Answer Relevancy | 0.987 |
| Context Precision | 0.833 |
| Context Recall | 0.842 |
| Answer Correctness | 0.856 |
| Citation Accuracy | 1.000 |
| Expected Sample Recall | 1.000 |
| Source Coverage | 1.000 |

英文所有汇总指标同样高于 0.80。V44 与 V45 使用同一冻结快照，但 Context Precision 零分分别出现在 CUR-010 和 CUR-008；对应上下文的数值覆盖均为 1.000，零分题随复评批次转移，因此判定为 DeepSeek Context Precision judge 的随机性，而不是固定的证据缺失。报告保留首判、两次同模型复核和中位数，未使用规则分覆盖。

## 断点重跑验证

- 新建测评会在严格校验前先写入全部行，失败行也保留错误和尝试历史。
- 英文正式运行首轮保存 8 个成功题，仅 CUR-003、CUR-004 进入 `--retry-failed-generation`。
- CUR-003 通过后只继续 CUR-004；其他 8 题未重新生成。
- 所有尝试均固定 `deepseek-v4-flash-0731`，备用模型列表为空。

## 回归与兼容性

- 中文全量：716 passed；2 个警告均为既有 FastAPI `on_event` 弃用警告。
- 英文全量：355 项收集测试全部通过，退出码 0。
- 覆盖搜索、普通问答、综合分析、对比分析、配方设计、引用渲染、数据库加载和双语项目独立性。
- 英文可视化脚本已与中文版对齐：N/A 不再绘制为 0，热力图同样展示 Faithfulness、Answer Relevancy、Context Precision、Context Recall 和 Answer Correctness。

## 输出位置

- 中文 V44：`evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_readability_integrity_v44/`
- 英文 V45：`E:/桌面/SSBR（英文版）/evaluation/context_precision_recall_optimization_20260809/en_ragas_deepseek_readability_integrity_v45/`
- 每个目录含 `dataset_snapshot.json`、`current_report.csv`、`current_report.md`、`figures/` 和 `comparison/`。

## 剩余限制

缺陷的系统侧原因已解决：答案可读性、信息密度、中文零分热力图和逐题断点均完成验证。英文 DeepSeek judge 在同一快照上仍有 Context Precision 批次波动；该限制已通过严格复核轨迹显式化，不影响所有汇总指标高于 0.80 的验收结论。
