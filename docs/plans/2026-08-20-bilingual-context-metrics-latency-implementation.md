# SSBR 双语上下文指标与 30 秒响应优化实施计划

> 本计划在 V44/V45 审计后新增，不覆盖此前上下文忠实度、正确性或候选池优化记录。每一步均先写失败测试，再实现中英文同构修改。

## Step 1：锁定基线和不可变合同

- Output：保存 V44/V45 逐题指标、响应时间、目标题 contexts / ground truth、repair 标记和正式模型配置审计。
- Test：断言中文目标低分/超时题和英文目标低分/超时题与当前 CSV 一致；断言生成/judge 都是 `deepseek-v4-flash-0731` 且 fallback 列表为空。

## Step 2：先增加证据包失败测试

- Files：`tests/test_answer_faithfulness_contract.py`、`tests/test_current_bilingual_evaluation.py`，英文镜像测试。
- Output：覆盖 Thesis-014 原子条件/效率、Thesis-035 替代收益与局限、Journal-071 双温 tan-delta、Patent-002 制备证据、三文献 Q10 证据边界的失败用例。
- Test：每个 packet 必须包含问题要求的原子事实，禁止 `SYS-*` / 表头 / `reported`；中英文事实槽位和文档顺序一致。

## Step 3：实现同源子槽位恢复和自然语言 packet

- Files：`scripts/rag_v2/answer_contract.py`，英文同路径文件。
- Output：扩展 evidence-role projection；从同一 canonical document 恢复缺失子槽位；保持原 evidence ID、页码、成员 chunk 和字符预算。
- Test：运行 Step 2 用例，并回归现有 answer contract、faithfulness、numeric consistency、citation tests。

## Step 4：先增加统一生成上下文失败测试

- Files：`tests/test_current_bilingual_evaluation.py`，英文镜像测试。
- Output：证明多个 packet 仍保留全部 source labels / facts，但 RAGAS 得到一个与真实 prompt 粒度一致的 context；单 packet 行为兼容；空 packet 回退不变。
- Test：稳定排序、去重、revision、packet/context counts、旧快照刷新和双语 parity。

## Step 5：实现统一 context 投影和可审计快照

- Files：`scripts/evaluation/ragas_evaluator.py`，英文同路径文件。
- Output：统一生成上下文；快照新增 packet/context count、stage timing 和 latency policy 诊断；已有 CSV 字段不变。
- Test：Step 4 用例、snapshot resume/retry、formal model lock、可视化 N/A 处理全部通过。

## Step 6：先增加生成延迟失败测试

- Files：`tests/test_qa_quality_restoration.py`、`tests/test_answer_faithfulness_contract.py`、综合/性能相关测试，英文镜像测试。
- Output：测试首次 DeepSeek 调用仍存在；prompt 不重复证据；grounding 失败时无第二次模型调用；完整确定性校验仍执行；22 秒预算/一次尝试被应用；timeout 不破坏在线回答；正式评测只重跑失败题。
- Test：模型 stub call count 必须为 1，最终事实/引用/义务与当前 minimal-sufficient 输出等价；search/compare/design 路由不受影响。

## Step 7：实现 compact prompt、确定性 repair 和 SLA

- Files：`scripts/utils/prompt_templates.py`、`scripts/answer_generator.py`、`scripts/qa_engine.py`、`.env.example`、评测器；英文同路径文件。
- Output：一次性完整 evidence prompt；无冗余二次 repair；`QA_ANSWER_MODEL_TIMEOUT=22`、`QA_SYNTHESIS_MODEL_TIMEOUT=22`、`QA_GENERATION_MODEL_MAX_ATTEMPTS=1`；阶段计时与失败原因可见。
- Test：Step 6、普通回答、综合分析、citation rendering、sufficiency、用户可见 `top_k` / 排序兼容测试。

## Step 8：真实语料与性能验证

- Output：在不调用 judge 的情况下先运行 CUR-003/004/008/009/010 证据包检查；再用 DeepSeek 运行双语十题生成性能测试。
- Test：目标题每项 reference fact 都能定位到 packet；每题总时延 `<30,000 ms`。遇到模型错误、空输出或 fallback，只重跑失败题并保留已成功快照。

## Step 9：中英文回归

- Output：中文和英文各自独立完成 focused + full test。
- Test：中文不得低于当前 716 passed 且无新增失败；英文不得低于当前 355 passed 且无新增失败。单独覆盖 search、answer、synthesize、compare、design_formula、引用、数据库/索引加载、可视化。

## Step 10：严格 RAGAS、图表和复盘

- Output：创建新的中文 V45 和英文 V46 目录，保留 V44/V45；生成 `dataset_snapshot.json`、`current_report.csv/md`、全部 figures、comparison 和复盘文档。
- Test：十题 Faithfulness、Answer Relevancy、Context Precision、Context Recall、Answer Correctness 全部逐题 `>0.70`；无 0 / N/A；十题响应时间全部 `<30s`；Citation Accuracy、Expected Sample Recall、Source Coverage 全 1.00；模型锁、双语 parity、全量回归同时通过。
- Failure policy：任何模型调用故障只重跑该题；指标门槛不通过时只继续调整本计划中的 packet/context/prompt/latency 模块，不改数据集参考答案或评分标准。

