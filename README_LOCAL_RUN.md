# SSBR 本地运行说明

本文档用于在 Windows 本机运行 SSBR 官能化方案 RAG 问答/推荐系统。

> **当前状态（2026-08-22）：** 运行时以 `knowledge_base/active_batch.json` 为唯一活动批次入口。当前为 `20260723_unified_three_library_v1` / `gen-20260726111150-90f3bc92`，包含 179 篇正式文献和 12,664 个索引分块。本说明中的当前命令优先于根 README 后半部分保留的旧版缓存构建记录。

## 1. 项目用途

SSBR 项目当前使用三个同级的规范知识库：

| 知识库 | 文档数 | 分块数 | Collection |
|---|---:|---:|---|
| `journal` | 76 | 1,562 | `ssbr_journal_canonical_v1` |
| `thesis` | 77 | 10,614 | `ssbr_thesis_canonical_v1` |
| `patent` | 26 | 488 | `ssbr_patent_canonical_v1` |

三库均从项目本地活动批次解析，通过向量、lexical/FTS 和字段索引混合召回，再由完整 `BAAI/bge-reranker-base` 重排。中文版与英文版是两个独立运行时，保持相同的文档 ID、公开功能和 V54 答案合同；统一入口负责路由，不让英文子应用导入中文项目源码或索引。

## 2. 环境要求

- Windows + PowerShell
- Python 3.10 或更高版本
- 建议使用项目内独立虚拟环境 `.venv`
- CPU 可运行；reranker 默认使用 CPU。GPU 不是必须项

## 3. 创建虚拟环境

```powershell
cd E:\桌面\SSBR
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

如果本机只有一个 Python，也可以：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

## 4. 安装依赖

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

## 5. `.env` 配置

从模板复制：

```powershell
copy .env.example .env
```

不要把真实 `.env` 或 API Key 提交到 Git。需要手动填写的关键项：

```env
OPENAI_API_KEY=
DASHSCOPE_API_KEY=
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen3.8-max
RAGAS_OPENAI_MODEL=deepseek-v4-pro-0813
LLM_STREAM=true
LLM_THINKING_BUDGET=4096
QA_ANSWER_THINKING_BUDGET=4096
QA_SYNTHESIS_THINKING_BUDGET=4096
RAGAS_RESPONSE_TIME_SLA_MS=60000
LLM_TIMEOUT=180

EMBEDDING_BACKEND=dashscope
EMBEDDING_MODEL=text-embedding-v4
EMBEDDING_API_KEY=
EMBEDDING_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1

RAG_CHUNK_MODE=markdown
RAG_CHUNK_SIZE=800
RAG_CHUNK_OVERLAP=120

THESIS_LLM_MODEL=deepseek-v4-flash-0731
ENABLE_RERANK=true
RERANK_MODEL=BAAI/bge-reranker-base
RAG_UI_ENABLE_RERANK=true

RAGAS_MAX_WORKERS=2
RAGAS_TIMEOUT=240
GRADIO_SERVER_PORT=7861
```

## 6. LLM API 配置

项目的 LLM 调用在 `scripts/utils/llm_client.py` 中读取：

- `OPENAI_API_KEY`
- `OPENAI_BASE_URL`
- `OPENAI_MODEL`
- `LLM_TIMEOUT`
- `LLM_ENABLE_FALLBACK`
- `LLM_STREAM`
- `LLM_THINKING_BUDGET`
- `QA_MAX_TOKENS`

阿里云百炼兼容模式示例：

```env
OPENAI_API_KEY=你的真实Key
DASHSCOPE_API_KEY=你的真实Key
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen3.8-max
RAGAS_OPENAI_MODEL=deepseek-v4-pro-0813
LLM_STREAM=true
LLM_THINKING_BUDGET=4096
```

如果某个模型名返回 `model_not_found`，说明当前账号或供应商不支持该模型，需要换成模型列表中实际可用的模型。

## 7. Embedding API 配置

Embedding 调用在 `scripts/utils/embedding.py` 中读取：

- `EMBEDDING_BACKEND`
- `EMBEDDING_MODEL`
- `EMBEDDING_API_KEY`
- `EMBEDDING_BASE_URL`
- `OPENAI_API_KEY`
- `DASHSCOPE_API_KEY`
- `OPENAI_BASE_URL`

OpenAI 官方：

```env
EMBEDDING_BACKEND=openai
EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_API_KEY=你的OpenAIKey
```

OpenAI-compatible：

```env
EMBEDDING_BACKEND=openai_compatible
EMBEDDING_MODEL=供应商embedding模型名
EMBEDDING_API_KEY=你的Key
EMBEDDING_BASE_URL=https://your-compatible-endpoint/v1
```

DashScope / 通义兼容：

```env
EMBEDDING_BACKEND=dashscope
EMBEDDING_MODEL=text-embedding-v4
EMBEDDING_API_KEY=你的百炼Key
EMBEDDING_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

本地 embedding：

```env
EMBEDDING_BACKEND=local
LOCAL_EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5
LOCAL_EMBEDDING_DEVICE=cpu
```

本地模式会使用真实 sentence-transformers 模型，不会生成随机向量。

## 8. 检查当前规范索引

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
```

不带 `--build` 时，该命令只核验当前活动批次的规范索引。当前通过标准为：

- `journal=76`、`thesis=77`、`patent=26`；
- lexical、FTS、evidence 和 vector 总数均为 12,664；
- 三个规范 Collection 与 `index_manifest.json` 一致；
- 不包含 admin 或 quarantine 分块。

`scripts/build_vector_cache.py` 和 `.cache/chroma_db` 属于旧版缓存链路，不是当前 V54 活动三库的构建入口。正常启动不需要重建活动索引；新增文献时，由数据库工作区在校验、提交后创建新的不可变索引代次，并原子更新活动指针。不要直接覆盖当前代次。

## 9. 预热 reranker

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\reranker.py --warmup
```

默认模型：

```text
BAAI/bge-reranker-base
```

项目会优先使用本地 Hugging Face 缓存；如未缓存，可能需要联网下载。

## 10. Search-only 测试

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "改善白炭黑分散性" --search-only --top-k 3
```

成功时应看到样本 ID、similarity、rerank score、quality。

## 11. 完整问答测试

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "如何改善白炭黑分散性？" --top-k 3
```

成功时应看到 LLM 生成的中文回答、回答类型、来源样本和耗时。

## 12. 启动统一 Web UI

```powershell
.\run_app.ps1
```

访问：

```text
http://localhost:7870
```

`run_app.ps1` 默认启动中英文统一入口，并由统一入口托管中文与英文两个子应用。不要把 `demo/app.py` 当成项目主入口；它只是单语言子应用入口。

如果需要换统一入口端口：

```env
SSBR_UNIFIED_PORT=7871
```

## 13. 上传文献自动归纳入库 V2

统一入口默认是：

```text
http://localhost:7870
```

数据库页面位于统一入口下：

```text
http://localhost:7870/database
```

`run_app.ps1` 已固定调用 `run_unified_app.ps1`。不要用 `demo/app.py` 单独挂中文子应用作为日常入口；那会绕过中英文统一主页。

启动后可用下面的地址做一次入口检查，确认 `zh` 和 `en` 两个子应用都处于 `running: true`，并且日常对外只使用 `http://localhost:7870` 或 `http://localhost:7870/database`：

```text
http://localhost:7870/status
```

V2 上传归纳入库以 PostgreSQL 保存任务、草稿、提交和事件审计，不再使用 `.cache/kb_jobs` JSON 文件作为正式状态源。稳定上传文件保存在 `storage/ingestion/uploads`，`.cache/kb_drafts` 仅供底层归纳脚本生成工作草稿。

生产部署使用 PostgreSQL + Redis + Celery。当前 Windows 标准启动器为便于本机使用，默认设置 `SSBR_INGESTION_LOCAL_FALLBACK=true`：Redis 不可达时可启用本地后台线程处理任务；这只是单机开发降级，不是生产任务队列。生产环境应显式关闭该降级并运行独立 Celery worker。

首次启动基础设施：

```powershell
docker compose up -d postgres redis
.\.venv\Scripts\python.exe -m alembic upgrade head
```

启动前先跑硬环境检查：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\check_ingestion_runtime.py
```

生产检查必须通过 PostgreSQL UTF-8 和 Redis；正式部署不要降级为 SQLite、SQL_ASCII、本进程队列或 `.cache/kb_jobs` JSON 状态文件。本机开发可以使用启动器提供的后台线程降级，但仍应使用 PostgreSQL 作为任务状态源。

启动 Celery worker：

```powershell
.\.venv\Scripts\celery.exe -A scripts.ingestion_worker.celery_app worker --pool=solo --loglevel=INFO
```

启动统一 Web UI：

```powershell
.\run_app.ps1
```

V2 相关 `.env` 项：

```env
DATABASE_URL=postgresql+psycopg://ssbr:ssbr@localhost:5432/ssbr
REDIS_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/1
SSBR_INGESTION_LOCAL_FALLBACK=false
SSBR_STORAGE_ROOT=storage/ingestion
SSBR_UPLOAD_MAX_MB=200
SSBR_INGESTION_TASK_TIME_LIMIT=7200
SSBR_INGESTION_TASK_SOFT_TIME_LIMIT=6900

OPENAI_API_KEY=
DASHSCOPE_API_KEY=
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=
JOURNAL_LLM_MODEL=
THESIS_LLM_MODEL=
PATENT_LLM_MODEL=
LLM_TIMEOUT=180

EMBEDDING_BACKEND=dashscope
EMBEDDING_MODEL=text-embedding-v4
EMBEDDING_API_KEY=
EMBEDDING_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

如果没有显式设置这些变量，当前 `run_unified_app.ps1` 会使用本机 bundled PostgreSQL `127.0.0.1:55433`、Redis `127.0.0.1:56379`，并开启本地 ingestion fallback；`.env.example` 中的 5432/6379 则是标准服务部署示例。

生产 PostgreSQL 必须使用 UTF-8 数据库编码。`docker-compose.yml` 中的官方 `postgres:16-alpine`
默认满足这一要求；如果在 Windows 上手动初始化 PostgreSQL，不要使用 `EUC_CN` 或 `SQL_ASCII`
作为正式数据库编码，否则包含特殊符号的论文标题、路径或 JSONB 事件可能写入失败。

当前 Windows 标准启动器的本机约定：

- 没有显式 `DATABASE_URL` 时，启动器只尝试恢复项目已经配置好的 bundled PostgreSQL（`127.0.0.1:55433/ssbr_utf8`）；它不会初始化或替换数据库。服务不可用时，问答仍可启动，但上传归纳会快速返回数据库错误。
- Redis 默认地址为 `127.0.0.1:56379`。Redis 不可用且 `SSBR_INGESTION_LOCAL_FALLBACK=true` 时，可信单机环境可使用后台线程降级。
- bundled 数据库和线程降级是当前工作站的开发/验收便利设施，不应复制为生产架构。

生产环境应使用正式 PostgreSQL 16 UTF-8 实例和独立 Redis/Celery。可使用 `docker compose up -d postgres redis`，也可提供现成服务；无论哪种方式，都应确认 `SHOW server_encoding;` 返回 `UTF8`，并显式设置 `SSBR_INGESTION_LOCAL_FALLBACK=false`。SQL_ASCII 仅可用于隔离排障，不能作为正式入库数据库。

页面流程：

1. 上传 PDF，选择 `journal`、`thesis` 或 `patent` 目标库。
2. 点击“提交后台归纳任务”，任务写入 PostgreSQL 并投递到 Celery。
3. 前端自动刷新任务状态，也可以手动点击“刷新任务状态”。
4. 草稿就绪后可编辑 `summary.md`，点击“保存草稿”或“重新校验”。
5. 只有 schema 校验通过的草稿才能写入共享知识库。
6. 点击“确认入库并刷新索引”后，系统写入对应目录并只刷新该来源的 v2 Chroma、lexical、field index。
7. 如果文件已入库但索引失败，任务状态为 `committed_index_failed`，可点击“重试索引刷新”。

状态含义：

```text
queued, running, draft_ready, validation_failed,
committed, committed_index_failed, failed
```

常见失败处理：

- 重复 PDF：默认阻止；勾选“允许重复 PDF 草稿”只允许生成草稿，最终入库仍会再次做 SHA-256 去重。
- `failed` + `needs_ocr`：PDF 文本质量不足，需要先 OCR。
- `queue_unavailable`：Redis/Celery 不可用且本地 fallback 被关闭；检查队列服务或仅在可信单机开发环境启用 fallback。
- LLM 配置缺失或额度/网络错误：检查模型 Key、base URL、模型名和额度。
- `committed_index_failed`：知识库文件已经写入，可单独重试索引刷新。

管理员常用命令：

```powershell
# 查看最近任务
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py list --limit 20

# 查看任务和事件流
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py show <job_id> --events

# 前台执行某个排队任务，用于 worker 调试
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py run-job <job_id>

# 单独重试索引
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py retry-index <job_id>

# 单独重建某个来源索引
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py rebuild-index journal
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py rebuild-index thesis
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py rebuild-index patent

# 清理 30 天前已结束任务记录；稳定上传文件保留用于审计
.\.venv\Scripts\python.exe -X utf8 scripts\manage_ingestion_jobs.py clean --days 30
```

## 14. RAGAS 评测

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py
```

当前三库专项评测（Journal + Thesis + Patent）：

```powershell
$env:OPENAI_MODEL="qwen3.8-max"
$env:RAGAS_OPENAI_MODEL="deepseek-v4-pro-0813"
$env:RAGAS_RESPONSE_TIME_SLA_MS="60000"
$env:RAGAS_MAX_WORKERS="2"
$env:RAGAS_TIMEOUT="360"

.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\dual_kb_performance.py `
  --search-runs 3 --answer-runs 1 --synthesis-runs 1 `
  --output-dir evaluation\dual_kb_run

.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py `
  --mode dual --export both `
  --output-dir evaluation\dual_kb_run\ragas
```

脚本名和 `--mode dual` 是兼容旧调用保留的名称；当前数据集和检索路径已经覆盖 Journal、Thesis、Patent 以及跨三库综合问题。
默认启用严格 RAGAS：指标缺失时直接失败，不使用规则分数补齐。只有显式传入
`--allow-rule-fallback` 才允许规则评估，该选项不应生成正式验收报告。

RAGAS 默认复用：

- `OPENAI_MODEL`
- `EMBEDDING_MODEL`

如果需要单独指定评测模型，可在 `.env` 中添加：

```env
RAGAS_OPENAI_MODEL=deepseek-v4-pro-0813
RAGAS_EMBEDDING_MODEL=
RAGAS_MAX_WORKERS=2
RAGAS_TIMEOUT=240
RAGAS_RESPONSE_TIME_SLA_MS=60000
```

本机脚本已对百炼 `qwen3.8-max` 的 RAGAS 结构化输出与 JSON 修复路径做兼容，并处理 RAGAS 对可选 VertexAI 模块的导入兼容。评分采用确定性的非思考模式，以兼容 RAGAS 多候选指标调用；生产回答仍保留流式输出和 4,096 思考预算。若百炼返回额度或配额错误，脚本会停止并返回非 0 状态，不会把错误文本或 fallback 分数冒充真实 RAGAS 评分。

## 15. 一键脚本

```powershell
.\run_build_index.ps1
.\run_search_test.ps1
.\run_qa_test.ps1
.\run_app.ps1
.\run_all_check.ps1
```

## 16. 一键诊断

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py
```

该脚本会检查 Python、虚拟环境、关键依赖、`.env`、embedding、LLM、reranker、三库活动索引、联合 search-only 和 Web UI 入口。

## 17. 冒烟测试

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_test.py
```

输出包括：

- 文档数量
- chunk 数量
- 向量数量
- 检索 top-k
- reranker 状态
- LLM 状态
- 最终结论

## 18. 常见问题

API Key 未配置：

检查 `.env` 中 `OPENAI_API_KEY`、`DASHSCOPE_API_KEY`、`EMBEDDING_API_KEY` 是否填写。不要在代码中硬编码 Key。

embedding 服务不可用：

检查 `EMBEDDING_BACKEND`、`EMBEDDING_MODEL`、`EMBEDDING_BASE_URL` 是否与供应商一致。如果 LLM 模型可用，不代表 embedding 模型也可用。

活动索引缺失或数量不一致：

先执行只读核验：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
```

如果核验失败，不要运行旧版 `build_vector_cache.py` 覆盖缓存。应检查 `knowledge_base/active_batch.json`、对应代次的 `index_manifest.json` 和三库路径，或通过规范入库/恢复流程切换到已验证代次。

reranker 下载失败：

检查网络或手动准备 Hugging Face 模型缓存。CPU 可运行，不必须使用 GPU。

Python 编码 GBK：

所有运行命令建议加 `-X utf8`，例如：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "测试"
```

端口被占用：

修改 `.env`：

```env
GRADIO_SERVER_PORT=7862
```

维度不一致：

当前活动索引使用 DashScope `text-embedding-v4`。切换 embedding 模型或 backend 后，必须生成一套完整的新规范索引代次，验证 lexical、field、evidence 和三库向量数量后再原子切换活动指针；不能对当前代次做混合增量写入。

RAGAS 额度或限流：

完整 RAGAS 会发起较多 LLM 调用。如果出现 `429 Too Many Requests`，可降低 `RAGAS_MAX_WORKERS`；如果出现 `AllocationQuota.FreeTierOnly` 或 `Arrearage`，这是百炼账号额度/计费问题，代码不能绕过，需要在控制台处理后重跑。

## 19. 最终推荐运行命令

首次检查当前工作区：

```powershell
cd E:\桌面\SSBR
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
.\.venv\Scripts\python.exe -X utf8 scripts\reranker.py --warmup
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "改善白炭黑分散性" --search-only --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "如何改善白炭黑分散性？" --top-k 3
.\run_app.ps1
```

日常启动：

```powershell
cd E:\桌面\SSBR
.\run_app.ps1
```
