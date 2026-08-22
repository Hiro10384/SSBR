# SSBR 中文版模型性能优化质量报告

生成日期：2026-06-28

## 总体结论

本轮按 1-4 阶段计划完成了中文版 SSBR 项目的模型性能优化，未进行模型降级、轻量化替换或关闭 reranker。核心优化集中在检索召回、hybrid retrieval、证据级 rerank、缓存与生成证据约束。

当前主要验收结果：

| 验收项 | 结果 |
|---|---:|
| 单元测试 | 19 passed |
| 编译检查 | scripts compileall 通过 |
| 双知识库检索 Top-5 期望样本召回 | 1.000 |
| 双知识库检索 Top-10 期望样本召回 | 1.000 |
| 双知识库检索 Top-5 来源覆盖 | 1.000 |
| 双知识库检索 Top-10 来源覆盖 | 1.000 |
| 检索基准平均耗时 | 285.43 ms |
| 新进程首条检索耗时 | 1516.29 ms |
| smoke test | PASS |
| RAGAS quick-test | 完成，严格 RAGAS，无规则 fallback；faithfulness 0.704 |

## Phase 1：性能观测、缓存、热路径修复

状态：完成

质量等级：高

完成内容：

- 增加 `StageTiming`，为 query preprocess、embedding、dense search、lexical search、rerank、generation 等阶段提供可追踪诊断。
- 增加 query embedding cache，避免重复 query 反复调用远程 embedding。
- 让 summary 读取进入 mtime-aware 缓存，减少同一进程内重复磁盘读取。
- 将默认索引自动更新切到显式控制，避免每次查询扫描并重建索引。
- 修复 lexical index 跨进程反复重建问题：将 Python 随机化 `hash()` 改为稳定 SHA-256 签名。
- 增加 `RAG_VERIFY_LEXICAL_INDEX`，默认在 `RAG_AUTO_UPDATE_INDEX=false` 时复用已有 FTS 索引，避免新进程冷启动全量签名扫描。

证据：

- `python -X utf8 -m pytest -q`：19 passed。
- `python -X utf8 -m compileall scripts`：通过。
- 检索基准中首条查询 lexical_ready 降至 journal 14.88 ms、thesis 11.83 ms；后续查询 lexical_ready 约 0 ms。

残余风险：

- Chroma collection 首次打开仍有 1 秒级固定开销，这是向量库初始化成本，不是本轮代码热路径扫描。

## Phase 2：领域扩展与 Hybrid Retrieval

状态：完成

质量等级：高

完成内容：

- 增加 SSBR 领域 query expansion，覆盖 DPHL、白炭黑/SiO2、低滚阻、高湿抓、双端、ESSBR、BEP、氨基、硅氧烷/TMPB/VTPH/VTFS、星形、POSS 等术语。
- 增加 query intent detection，区分 thesis_pure、journal_pure、cross_kb、general。
- 增加持久化 SQLite FTS5 lexical index，与 Chroma dense retrieval 进行 RRF 融合。
- 对明确来源意图添加小幅可配置 `RAG_SOURCE_INTENT_BOOST`，不影响 cross_kb 双库竞争。
- 保留 source-balanced 融合，避免单库结果挤掉跨库问题所需来源。

证据：

- `evaluation/retrieval_benchmark_latest.json`：10 个双知识库黄金样本。
- Top-5 / Top-10 expected_sample_recall 均为 1.000。
- Top-5 / Top-10 source_coverage 均为 1.000。
- 之前漏召回的 `thesis::THESIS-FD8D6F1D8835` 在硅氧烷查询中进入 rank 1；cross_kb 硅氧烷/氨基查询中进入 rank 2。

残余风险：

- query expansion 是领域词表驱动，新增术语族需要继续维护词表；但不会影响已有 dense retrieval。

## Phase 3：完整 Reranker Evidence View、Score Cache 与校准

状态：完成

质量等级：高

完成内容：

- 保留完整 `BAAI/bge-reranker-base` cross-encoder reranker，未替换为轻量模型。
- 将 reranker 输入从原始全文改为 evidence packet + 命中片段 + 必要补充摘要，提升 cross-encoder 看到的证据密度。
- 增加 rerank score cache，cache key 包含模型、max_length、query、候选 ID、证据文本 hash。
- 优化缓存路径：当所有候选均 cache hit 时不再加载 cross-encoder 模型。
- 增加 cross-encoder、quality、retrieval fused score、lexical exact signal 的可配置融合。
- 暴露 `model_info`、cache hit/miss、predict time 等诊断信息。

证据：

- 真实 UTF-8 硅氧烷查询：rerank 后 `thesis::THESIS-FD8D6F1D8835` rank 1。
- 重复同一查询：10/10 rerank cache hit，模型未加载，predict_ms 为 0。
- `.cache/rerank_scores.json` 当前有 86 条 score cache。
- smoke test 检索 top-k：耗时 0.3s，reranker 状态 PASS。

残余风险：

- CPU 冷启动完整 cross-encoder 推理仍然较重；这是完整模型推理成本，不属于降级处理范围。GPU 可用时会自动走 CUDA。

## Phase 4：Evidence Packer、生成校验与质量报告

状态：完成

质量等级：中高

完成内容：

- 增加 `EvidencePacker`，统一为 reranker、prompt 和生成后校验提供结构化证据包。
- Thesis 数值证据按页码和明确数值进行资格标注；不满足条件的证据用于定性说明，不进入数值计算。
- Prompt 中注入证据包、来源类型、标题、命中章节、关键数值、页码证据和不确定性。
- 生成后增加数值 claim 校验，拦截回答中未被证据包支持的实验数值。
- 修复低质量误报：`tanδ@0/60℃` 温度标签、DOI 前缀数字不再被误判为实验数值。
- 收紧综合回答 prompt：不再允许把相近样本外推成新的实验事实，缺失官能化程度/试剂/关键数值时必须写"数据不足"。
- 增加本质量报告。

证据：

- smoke test：embedding、向量库、检索、reranker、LLM 问答全部 PASS。
- smoke test 最新运行无 evidence validator warning。
- RAGAS quick-test 在严格 RAGAS 模式下完成，无规则 fallback；prompt 收紧后 faithfulness 从 0.381 提升到 0.704，context precision 从 0.500 提升到 0.639。
- 新增 validator 单元测试覆盖 unsupported number、tanδ 温度标签、DOI 数字。

残余风险：

- RAGAS quick-test 的 answer relevancy 为 0.568，说明旧综合问答 quick 样本仍有回答风格/问题贴合度提升空间。本轮主目标是模型性能与双知识库检索质量，未把旧 quick-test 调成唯一验收门槛。
- 生成校验目前是实验数值 claim 级规则校验，不能替代完整事实一致性评测。

## 复查中发现并已修正的问题

| 问题 | 处理 |
|---|---|
| 硅氧烷 Thesis 样本在早期基准中漏召回 | 增加硅氧烷/TMPB/VTPH/VTFS 词组扩展，hybrid RRF 后 rank 1/2 |
| journal/thesis 明确意图下来源错位 | 增加来源意图 boost，仅 thesis_pure/journal_pure 生效，cross_kb 不加 |
| FTS lexical index 每个进程反复重建 | 用 SHA-256 稳定签名替代 Python `hash()` |
| 性能默认仍扫描 lexical 源文件签名 | 增加 `RAG_VERIFY_LEXICAL_INDEX=false` 默认路径 |
| rerank cache hit 仍加载模型 | 延迟模型加载到存在 cache miss 时才发生 |
| 生成校验误报 `tanδ@60℃` | 跳过 tanδ 指标温度标签 |
| 生成校验误报 DOI `10.xxxx` | DOI 上下文过滤 |
| RAGAS quick-test faithfulness 偏低 | 收紧综合 prompt 的外推权限，faithfulness 从 0.381 提升到 0.704 |

## 未作为通过证据的项目

- `scripts/evaluation/dual_kb_performance.py --search-runs 1 --answer-runs 0 --synthesis-runs 0` 在 360 秒超时，未生成完整报告，因此未作为本轮通过证据。该脚本会预热并批量跑完整 CPU cross-encoder 重排，适合在 GPU 或更长超时时间下运行。

## 建议后续优化

- 为 dual_kb_performance 增加 incremental output 和阶段级超时，避免长评测失败时丢失已完成记录。
- 针对 RAGAS faithfulness 低分的旧综合 quick 样本，单独做生成策略优化：减少超出 ground truth 的泛化推荐，强化引用句和证据句对齐。
- 若部署环境有 NVIDIA GPU，明确配置 `RERANK_DEVICE=cuda` 并建立冷启动预热服务，可显著降低完整 reranker 首次延迟。
