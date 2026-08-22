# 当前三知识库双语评测指南

本指南对应测评集 `2026-08-06.current-three-library.v1`。正式评测同时覆盖 Journal、Thesis、Patent 三个当前知识库，不再使用旧版两库样本编号。

## 1. 固定语料快照

正式运行会在开始前校验活动批次和索引，避免拿旧题评新库，或拿新题误评其他索引。

| 项目 | 当前值 |
|---|---:|
| 活动批次 | `20260723_unified_three_library_v1` |
| 索引 generation | `gen-20260726111150-90f3bc92` |
| Journal | 76 篇 / 1,562 chunks |
| Thesis | 77 篇 / 10,614 chunks |
| Patent | 26 篇 / 488 chunks |
| 合计 | 179 篇 / 12,664 chunks |

若数据库再次更新，快照校验会失败；应先复核代表性证据并发布新的测评集版本，不能静默沿用本版本。

## 2. 测评集设计

中文和英文各 10 题，使用同一 `case_id`、任务类型、难度、期望文献和期望来源，功能严格对齐：

- 6 道单库问答：Journal、Thesis、Patent 各 2 道；
- 3 道双库综合：Journal + Thesis、Journal + Patent、Thesis + Patent 各 1 道；
- 1 道三库综合题；
- 题目覆盖官能化机理、工艺窗口、定量性能、无 VOC 路线、收益与局限；
- 参考答案和期望文献均来自当前活动数据库中的可核验证据。

测评集定义位于 `scripts/evaluation/current_dataset.py`。更新题目时必须同时更新中英文，并通过双语奇偶性测试。

## 3. 正式 RAGAS 评测

中文版：

```bash
python scripts/evaluation/ragas_evaluator.py \
  --mode current --language zh --export both \
  --output-dir evaluation/current_three_library_zh/ragas
```

英文版：

```bash
python scripts/evaluation/ragas_evaluator.py \
  --mode current --language en --export both \
  --output-dir evaluation/current_three_library_en/ragas
```

正式结果必须保持 reranker 开启，且不得传入 `--allow-rule-fallback`。如果任一核心 RAGAS 指标缺失，严格模式会拒绝生成 VALID 报告。`--quick-test` 和 `--no-rerank` 只用于链路诊断，不能作为正式成绩。

报告继续输出旧版已有的全部数据：Faithfulness、Answer Relevancy、Context Precision、Context Recall、Answer Correctness、Citation Accuracy、Recommendation Completeness、Expected Sample Recall、Source Coverage 和响应时间；同时新增测评集版本、语言、题目 ID、任务类型和语料快照元数据。

## 4. 系统性能测评

文件名 `dual_kb_performance.py` 为兼容旧工作流而保留；其当前实现实际测量三个知识库。

```bash
python scripts/evaluation/dual_kb_performance.py \
  --language zh \
  --output-dir evaluation/current_three_library_zh/system
```

默认执行原始检索与重排各 3 轮，单库回答与跨库综合各 1 轮。JSON 和 Markdown 保留旧版结构，包括均值、P50、P95、最小/最大耗时、启动、预热、内存、来源覆盖和期望文献召回。

## 5. 图表

```bash
python scripts/evaluation/visualize_ragas.py \
  --language zh \
  --input evaluation/current_three_library_zh/ragas/current_report.csv \
  --performance-json evaluation/current_three_library_zh/system/performance.json \
  --output-dir evaluation/current_three_library_zh/figures
```

会继续生成旧版对应的 9 组 PNG/PDF：雷达图、柱状图、对比图、响应时间图、热力图、分类对比图、三库性能图、综合仪表板和汇总表。

## 6. 验证

```bash
python -m pytest \
  tests/test_current_bilingual_evaluation.py \
  tests/test_current_evaluation_visualization.py -q
```

验证项包括：中英文严格对齐、当前快照、10 题覆盖、历史字段兼容、系统报告结构、Qwen/RAGAS 多候选兼容，以及中英文九类图表同功能输出。

## 7. 结果解释

- `Citation Accuracy` 高只代表引用可追溯，不代表检索到了预期文献；必须结合 `Expected Sample Recall` 和 `Context Precision/Recall`。
- 单库回答和跨库综合的耗时差异较大，应分别查看，不能只看总平均。
- 首次交叉编码会建立查询—候选评分缓存。系统报告应区分冷运行成本与后续热缓存性能。
- 低分是待优化信号，不得通过减少指标、关闭重排或启用规则兜底来美化。
