# 中文版 SSBR 对齐英文版性能优化执行报告

- 日期：2026-06-28
- 中文项目：`E:\桌面\SSBR`
- 英文项目：`E:\桌面\SSBR（英文版）`
- 目标：让中文版在不降低模型能力、不做轻量化替代的前提下，对齐英文版的性能优化机制、评测指标和工程验证面。

## 1. 已完成的对齐项

### 1.1 Reranker 性能路径

- 引入 SQLite 级 `RerankScoreCache`，支持批量 `get_many/put_many`，避免 JSON 缓存整文件读写。
- rerank cache key 绑定 `chunk_id` 或 source-aware `qualified_id`，并加入 evidence view hash，避免同一文献不同 chunk 之间误复用分数。
- reranker 不再在缓存命中时加载 CrossEncoder；第二次 smoke test 的检索阶段已从首次 `74.8s` 降至 `0.4s`。
- 增加 `RERANK_MAX_DOCUMENT_CHARS`，对 evidence view 做稳定预算控制，避免长摘要拖慢 CPU rerank。
- 增加 `RERANK_CPU_THREADS`，CPU 环境可控线程数；默认模板设置为 8。
- 本地 Hugging Face snapshot 解析增加权重文件校验，避免选中只有 `config.json` 的不完整缓存。
- `warmup/rerank/score_pairs` 均关闭进度条输出，诊断日志更干净。
- 保持完整模型能力：`ENABLE_RERANK=true`、`BAAI/bge-reranker-base`、`RERANK_MAX_LENGTH=512`、`RERANK_BATCH_SIZE=32`，没有替换为轻量模型。

### 1.2 检索与跨库召回

- 中文版保留 dense + lexical hybrid RRF，并显式暴露 `RAG_FUSION_METHOD=rrf`。
- 增加 `RAG_CROSS_KB_MIN_PER_SOURCE=3`，cross-KB 查询会优先保留每个知识库的多条候选，降低单库挤占风险。
- `SearchResult/Candidate/RankedResult/QAResponse` 对齐英文版诊断字段：`chunk_id`、`section_heading`、`evidence_view`、`final_score`、`final_score_components`、`diagnostics`、`evidence_packets`、`post_generation_validation`。
- QA 生成阶段传递 evidence packets，回答后保留 post-generation validation 结果。

### 1.3 配置与 UI 启动策略

- `.env.example` 增加英文版兼容变量：`RAG_QUERY_EMBEDDING_CACHE*`、`RERANK_CACHE_PATH`、`RAG_UI_ENABLE_RERANK`、`RAG_UI_PRELOAD_CACHE`、`RAG_UI_PRELOAD_RERANKER` 等。
- Embedding 查询缓存兼容 `RAG_QUERY_EMBEDDING_CACHE*` 新命名，同时保留旧的 `EMBEDDING_QUERY_CACHE*`。
- Web UI 拆分向量缓存预加载和 reranker 预加载。核心 pipeline 仍可启用 rerank；UI 默认不强制启动时加载 CPU CrossEncoder，避免演示启动被重模型阻塞。

### 1.4 评测与 parity 工具

- `retrieval_benchmark.py` 增加英文版同级指标：Hit Rate、Precision、MRR、Expected Sample Recall、MAP、nDCG、Source Coverage、分类 breakdown、cold/warm latency。
- 新增 `benchmark_pipeline.py`，提供与英文版同名的 benchmark 入口，复用中文版 dual-KB golden set。
- 新增 `compare_project_parity.py`，中英文核心共享文件检查结果为：Missing In Chinese = None，Missing In English = None，Unexpected = None。

## 2. 当前中文指标

基准文件：`evaluation/retrieval_benchmark_latest.json`

| 指标 | Top-5 | Top-10 |
| --- | ---: | ---: |
| Hit Rate | 100.0% | 100.0% |
| Expected Sample Recall | 100.0% | 100.0% |
| Avg Precision | 28.0% | 14.0% |
| MRR | 0.833 | 0.833 |
| MAP | 0.837 | 0.837 |
| nDCG | 0.882 | 0.882 |
| Source Coverage | 100.0% | 100.0% |

延迟：

- Cold start：4977.14 ms
- Warm latency excluding first：avg 357.66 ms，p50 351.05 ms，p95 448.44 ms

知识库规模：

- 期刊文献：67 documents，850 chunks
- 中文学位论文：53 documents，783 chunks

英文版参考基线：

- Top-5：Hit 100.0%，Precision 40.0%，MRR 0.917，Expected Sample Recall 93.75%，MAP 0.850，nDCG 0.889，Source Coverage 100.0%
- Top-10：Hit 100.0%，Precision 21.7%，MRR 0.917，Expected Sample Recall 97.9%，MAP 0.864，nDCG 0.910，Source Coverage 100.0%

解读：

- 中文版命中率、期望样本召回和来源覆盖已经达到 100%。
- 中文版 Precision 低于英文版，主要因为中文 dual-KB golden set 的 expected samples 更少、Top-K 更容易被非标注但相关的候选稀释；这不是检索失败，但后续可以继续扩充 golden labels 或增加 graded relevance。
- 中文版 MAP/nDCG 已接近英文版，同时 Expected Recall 高于英文版。

## 3. 验证结果

- `.\.venv\Scripts\python.exe -X utf8 -m compileall scripts demo tests`：PASS
- `.\.venv\Scripts\python.exe -X utf8 -m pytest -q`：24 passed
- `.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\retrieval_benchmark.py --top-k 5,10 --output evaluation\retrieval_benchmark_latest.json`：PASS
- `.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\benchmark_pipeline.py --top-k 5,10 --output evaluation\pipeline_benchmark_latest.md --json-output evaluation\pipeline_benchmark_latest.json`：PASS
- `.\.venv\Scripts\python.exe -X utf8 scripts\compare_project_parity.py --output evaluation\project_parity_report_20260628.md`：PASS
- `.\.venv\Scripts\python.exe -X utf8 scripts\smoke_test.py`：PASS
- `.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py`：PASS，11 PASS / 0 WARN / 0 FAIL

## 4. 剩余风险与下一步

- CPU reranker 强制 warmup 仍然重；doctor 中模型加载约 10.6s，首次 smoke 曾出现 36.8s 模型加载。SQLite 分数缓存已显著改善重复查询，但生产部署建议使用 GPU 或常驻服务预热。
- ChromaDB 首次进程加载存在波动，本轮 direct benchmark cold start 在约 2.9s 到 5.0s 区间，pipeline wrapper 在系统负载较高时曾到 7.4s。报告已单独列出 cold/warm latency。
- UI 默认 `RAG_UI_ENABLE_RERANK=false` 是启动性能策略，不是核心模型降级；核心 `.env.example` 仍保留 `ENABLE_RERANK=true`。
- 若要继续追齐英文版 Precision/MRR，可扩展中文 golden set 的相关样本标注，或引入 graded relevance，把“非 expected 但语义正确”的候选纳入评测。
