# SSBR 官能化方案智能推荐系统

基于 RAG 语义检索的绿色轮胎材料解决方案推荐系统。

> **当前状态声明（2026-08-22）：** 本节是项目当前运行态的入口说明，优先于本文后半部分保留的历史部署记录。新用户请先阅读本节和 [README_LOCAL_RUN.md](README_LOCAL_RUN.md)，不要根据旧的 68/67 篇样本、双库、`Extended` 库、`.cache/chroma_db` 或 `build_vector_cache.py` 说明判断当前系统。

## 当前运行状态（2026-08-22）

### 当前知识库与索引

系统当前使用活动批次 `20260723_unified_three_library_v1` 和索引代次 `gen-20260726111150-90f3bc92`。运行时通过 [`knowledge_base/active_batch.json`](knowledge_base/active_batch.json) 解析项目本地的规范知识库和活动索引。

| 正式知识库 | 文档数 | 分块/向量数 | 当前 Collection |
|---|---:|---:|---|
| 期刊文献（Journal） | 76 | 1,562 | `ssbr_journal_canonical_v1` |
| 学位论文（Thesis） | 77 | 10,614 | `ssbr_thesis_canonical_v1` |
| 专利（Patent） | 26 | 488 | `ssbr_patent_canonical_v1` |
| **合计** | **179** | **12,664** | 三库混合检索 |

活动代次还包含 12,664 条 lexical/FTS 记录、12,664 条 evidence 记录和 89,029 条字段索引记录；正式检索不包含 admin/quarantine 分块。活动索引的 embedding 签名为 DashScope `text-embedding-v4`。不要将 `.env.example` 中用于开发或测试的默认 embedding 配置与已经构建的活动代次混用；更换 embedding 后必须生成并验证完整的新索引代次。

### 当前双语架构

- 统一入口仍为 `http://localhost:7870`，提供 `/zh`、`/en`、`/database?lang=zh`、`/database?lang=en` 和 `/status`。
- 中文版运行于 `E:\桌面\SSBR`，英文版运行于 `E:\桌面\SSBR（英文版）`。
- 两边是**项目本地、相互隔离的独立运行时**：各自使用自己的源码、`.venv`、`.env`、注册库和活动索引；统一入口只负责启动和路由。
- 两边当前具有相同的 179 个正式文档 ID、相同的 12,664 个索引分块，以及相同的公开功能和答案合同，但它们不是同一个进程，也不共享同一个活动索引路径。
- 中文独立端口默认为 7861，英文独立端口默认为 7862；日常使用推荐统一入口 7870。

当前 V54 前端使用 `qwen3.8-max` 生成答案，开启流式输出和 4,096 thinking budget；`deepseek-v4-pro-0813` 仅用于严格 RAGAS 评测，不进入用户回答链路。两端默认启用完整 `BAAI/bge-reranker-base` 重排，并保留 Search Only、Search and Answer、Synthesis、Comparison、Formula Design 以及双语数据库页面。

### 最新验收快照

- 2026-08-22 非敏感双语同步审计：80/80 PASS；
- 中文全量测试：748 passed，0 failed；英文全量测试：390 passed，0 failed/error；
- `/zh`、`/en`、双语 `/database` 以及五类公开任务路径均已现场验证；
- V54 严格 RAGAS 各 10 题：中文 Faithfulness / Answer Relevancy / Context Precision / Context Recall / Answer Correctness 为 `0.962 / 0.990 / 1.000 / 0.975 / 0.893`，英文为 `1.000 / 0.978 / 1.000 / 0.975 / 0.867`；每个核心单题单元均严格大于 0.7，答案生成无 fallback、空答案、模型退回、重试或超过 60 秒的题目。

这些数字是对应 V54 验收快照，不代表未来代码或知识库更新自动继续满足同一结果；更新运行时后应重新执行同步审计和严格评测。

### 当前启动与索引约定

日常启动：

```powershell
cd E:\桌面\SSBR
.\run_app.ps1
```

只读核验当前规范三库索引：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
```

`scripts/build_vector_cache.py`、`.cache/chroma_db`、`ssbr_summaries`、`ssbr_theses` 以及 68/67 篇样本的构建说明属于旧版缓存链路，不应再用于构建或描述当前 V54 活动三库。新增文献应通过数据库工作区的规范入库流程生成新索引代次并原子切换活动指针。

### 当前事实来源优先级

当历史 README、规格书或评测材料互相冲突时，按以下顺序判断“目前状态”：

1. [`knowledge_base/active_batch.json`](knowledge_base/active_batch.json) 及其 `index_manifest.json`；
2. 当前源码和启动脚本；`.env.example` 只用于配置模板，不决定活动索引身份；
3. [V54 双语前端运行时同步设计](docs/plans/2026-08-22-v54-frontend-runtime-sync-design.md)；
4. [V54 双语前端同步复盘](evaluation/context_precision_recall_optimization_20260809/frontend_v54_runtime_sync_20260822/frontend_sync_retrospective_v54.md)；
5. 更早的 README、规格书和迁移记录仅作为历史背景。

---

## 目录

- [当前运行状态（2026-08-22）](#当前运行状态2026-08-22)
- [当前本地运行说明](README_LOCAL_RUN.md)
- [旧版快速开始（历史缓存链路）](#历史快速开始旧版缓存链路)
- [历史环境配置](#历史环境配置)
- [历史模型下载说明](#历史模型下载说明)
- [历史常用命令](#历史常用命令)
- [历史项目结构](#历史项目结构)
- [历史核心功能](#历史核心功能)
- [历史数据规模](#历史数据规模)
- [历史故障排查](#历史故障排查)
- [历史开发指南](#历史开发指南)

---

## 历史：快速开始（旧版缓存链路）

> 本节及其后的旧项目说明保留用于追踪早期实现，不适用于当前 V54 规范三库。当前启动和索引核验请使用文首“当前运行状态”及 [README_LOCAL_RUN.md](README_LOCAL_RUN.md)。

### 1. 克隆项目

```bash
git clone <repository-url>
cd SSBR
```

### 2. 安装依赖

**系统要求**: Python 3.10+

```bash
pip install -r requirements.txt
```

> ⏱️ **安装时间**: 首次安装约需 5-10 分钟，主要取决于 `sentence-transformers` 和 `chromadb` 的下载速度。

<details>
<summary>📦 主要依赖说明（点击展开）</summary>

| 依赖 | 版本 | 用途 | 大小 |
|------|------|------|------|
| `openai` | ≥1.0.0 | Embedding API (text-embedding-3-small) | ~1 MB |
| `chromadb` | ≥0.4.0 | 向量数据库 | ~50 MB |
| `sentence-transformers` | ==2.7.0 | 交叉编码器重排 (bge-reranker-base) | ~200 MB |
| `transformers` | ==4.40.0 | Hugging Face 模型库 | ~300 MB |
| `gradio` | ≥4.0.0 | Web Demo 界面 | ~50 MB |
| `openpyxl` | ≥3.1.0 | Excel 读写 | ~5 MB |
| `anthropic` | ≥0.18.0 | Claude API (问答生成，可选) | ~5 MB |

**⚠️ 注意**: `sentence-transformers` 和 `transformers` 版本必须严格匹配，否则模型加载会失败。

</details>

### 3. 配置环境变量

**必须配置** OpenAI API（用于 Embedding）：

```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY = "sk-xxx"
$env:OPENAI_BASE_URL = "https://api.openai.com/v1"  # 可选，使用代理时设置

# Windows (CMD)
set OPENAI_API_KEY=sk-xxx
set OPENAI_BASE_URL=https://api.openai.com/v1

# Linux/Mac
export OPENAI_API_KEY=sk-xxx
export OPENAI_BASE_URL=https://api.openai.com/v1
```

**可选配置** Anthropic API（用于问答生成，优先于 OpenAI）：

```bash
$env:ANTHROPIC_API_KEY = "sk-ant-xxx"
```

### 4. ⚠️ 构建向量缓存（首次使用/跨设备必需）

> **🔴 重要**：向量缓存（`.cache/chroma_db/`）**不会通过 Git 同步**，每台设备首次使用时必须重建。
>
> **此步骤会调用 OpenAI API**，请确保已配置 `OPENAI_API_KEY` 环境变量。

```bash
python scripts/build_vector_cache.py --force
```

预期输出：
```
============================================================
SSBR 向量缓存构建工具
============================================================

正在扫描 summary.md 文件...
  发现 68 个 summary.md 文件

正在构建向量缓存 (使用 ChromaDB)...
  处理进度: 100%|████████████████████████| 68/68 [00:45<00:00]

构建完成:
  总文档数: 68
  新增: 68
  耗时: 45.2 秒
  API 调用: ~68 次
  预估费用: < $0.01
```

**⏱️ 耗时**: 约 30-60 秒（取决于网络和 API 速度）

### 5. 🤖 预下载重排模型（推荐）

> **📦 模型大小**: `BAAI/bge-reranker-base` 约 **1.1 GB**
>
> 首次运行问答或检索功能时会自动下载。为避免首次使用时卡顿，建议提前下载：

```bash
python scripts/reranker.py --warmup
```

预期输出：
```
============================================================
Reranker 交叉编码器模块
============================================================

正在加载模型 BAAI/bge-reranker-base...
Downloading model.safetensors: 100%|██████████| 1.11G/1.11G [02:30<00:00]
模型加载完成！

设备: cuda (NVIDIA GeForce RTX 3060)  # 或 cpu
模型: BAAI/bge-reranker-base
预热完成，模型已就绪
```

**⏱️ 耗时**: 首次下载约 2-5 分钟（取决于网速），之后约 5-10 秒

**📁 模型存储位置**:
- Windows: `C:\Users\<用户名>\.cache\huggingface\hub\`
- Linux/Mac: `~/.cache/huggingface/hub/`

### 6. 启动 Web Demo

```bash
python demo/app.py
```

打开浏览器访问 http://localhost:7861

### 7. 验证安装

在 Web Demo 中尝试以下测试查询，验证系统是否正常工作：

| 测试查询 | 预期结果 |
|---------|----------|
| "改善白炭黑分散性" | 返回含硅烷偶联剂相关的样本 |
| "降低轮胎滚动阻力" | 返回低滞后损耗的官能化方案 |
| "提高湿地抓地力" | 返回高 tan δ (0°C) 的样本 |

如果能正常返回检索结果，说明安装成功！🎉

---

## 历史：环境配置

### 环境变量一览

| 变量名 | 必需 | 说明 |
|--------|------|------|
| `OPENAI_API_KEY` | ✅ | OpenAI API Key，用于 Embedding |
| `OPENAI_BASE_URL` | ❌ | OpenAI API 代理地址，默认官方 |
| `ANTHROPIC_API_KEY` | ❌ | Anthropic API Key，用于问答生成 |

### 永久配置（推荐）

**Windows**: 系统属性 → 高级 → 环境变量 → 新建用户变量

**Linux/Mac**: 添加到 `~/.bashrc` 或 `~/.zshrc`：

```bash
export OPENAI_API_KEY="sk-xxx"
```

---

## 历史：模型下载说明

本项目使用两个远程资源，首次运行时需要下载：

### 1. OpenAI Embedding API（在线调用）

- **模型**: `text-embedding-3-small`
- **维度**: 1536
- **调用方式**: 在线 API（需要 `OPENAI_API_KEY`）
- **费用**: ~$0.00002 / 1K tokens（非常便宜）
- **网络要求**: 需要能访问 `api.openai.com`（或配置 `OPENAI_BASE_URL` 代理）

### 2. 重排模型（本地下载）

- **模型**: `BAAI/bge-reranker-base`
- **大小**: **~1.1 GB**
- **存储位置**: `~/.cache/huggingface/hub/models--BAAI--bge-reranker-base/`
- **下载方式**: 首次调用时自动从 Hugging Face Hub 下载
- **网络要求**: 需要能访问 `huggingface.co`

#### 国内用户加速下载

如果下载速度慢，可以配置 Hugging Face 镜像：

```bash
# Windows (PowerShell)
$env:HF_ENDPOINT = "https://hf-mirror.com"

# Linux/Mac
export HF_ENDPOINT="https://hf-mirror.com"

# 然后运行
python scripts/reranker.py --warmup
```

#### 手动下载（离线环境）

```bash
# 安装 huggingface-cli
pip install huggingface_hub

# 下载模型到本地
huggingface-cli download BAAI/bge-reranker-base --local-dir ./models/bge-reranker-base

# 然后修改 scripts/reranker.py 中的模型路径
# model_name = "./models/bge-reranker-base"
```

---

## 历史：常用命令

### 向量缓存管理

```bash
# 查看缓存状态
python scripts/build_vector_cache.py --stats

# 增量更新缓存（仅处理新增/修改的文档）
python scripts/build_vector_cache.py

# 强制重建缓存（首次使用/跨设备必需）
python scripts/build_vector_cache.py --force
```

### RAG 检索

```bash
# 命令行检索测试
python scripts/rag_search.py --query "改善白炭黑分散性" --top-k 5

# 只检索学位论文知识库
python scripts/rag_search.py --query "提高湿抓性能" --source thesis --top-k 5

# 查看双知识库索引统计
python scripts/rag_search.py --stats

# 输出机器可读 JSON
python scripts/rag_search.py --query "端基官能化 SSBR" --json

# 问答测试（包含 GPT 回答生成）
python scripts/qa_engine.py --query "如何改善白炭黑分散性？"

# 仅检索，不生成回答
python scripts/qa_engine.py --query "提高湿地抓地力" --search-only
```

### Web Demo

```bash
# 启动 Web 界面
python demo/app.py

# 指定端口
python demo/app.py --port 7862
```

### 样本管理

```bash
# 初始化新样本目录
python scripts/init_new_sample.py --sample-id SSBR-072

# 批量生成 summary.md
python scripts/generate_summaries.py

# 验证数据完整性
python scripts/update_vector_index.py --validate-only
```

### 元数据导入

```bash
# 预览导入（不实际写入）
python scripts/import_metadata.py --file dataset/extracted_data.md --dry-run

# 执行导入
python scripts/import_metadata.py --file dataset/extracted_data.md
```

---

## 历史：项目结构

```
SSBR/
├── .cache/                          # ⚠️ 缓存目录（不提交到 Git，需本地构建）
│   └── chroma_db/                   # ChromaDB 向量数据库
│       ├── chroma.sqlite3           # 元数据
│       └── [uuid]/                  # HNSW 索引文件
│
├── .gitignore                       # Git 忽略规则
├── CODEBUDDY.md                     # 开发指南（AI 生成）
├── README.md                        # 本文档
├── dataset/
│   ├── 数据.xlsx                    # 元数据 (A-X 列，24 列)
│   └── interpretations/             # 解读文档库
│       ├── SSBR-XXX/                # 各样本目录
│       │   ├── mechanical.md        # 力学解读
│       │   ├── dsc.md               # 热学解读
│       │   ├── nmr.md               # 核磁解读
│       │   ├── tem.md               # TEM 解读
│       │   └── summary.md           # 综合档案（RAG 检索核心）
│       └── TEMPLATE_*.md            # 模板文件
│
├── demo/
│   └── app.py                       # Gradio Web 应用
│
├── scripts/
│   ├── qa_engine.py                 # 问答引擎主入口
│   ├── rag_search.py                # RAG 检索核心
│   ├── answer_generator.py          # GPT 回答生成
│   ├── reranker.py                  # 交叉编码器重排
│   ├── quality_scorer.py            # 样本质量评估
│   ├── models.py                    # 数据类定义
│   ├── build_vector_cache.py        # 向量缓存构建
│   ├── build_quality_cache.py       # 质量缓存构建
│   ├── generate_summaries.py        # 批量生成 summary.md
│   ├── init_new_sample.py           # 新样本初始化
│   ├── import_metadata.py           # 元数据导入
│   ├── zotero_bridge.py             # Zotero 桥接工具
│   ├── utils/                       # 工具函数库
│   │   ├── vector_store.py          # ChromaDB 向量存储
│   │   ├── embedding.py             # Embedding 服务
│   │   ├── yaml_parser.py           # YAML 解析
│   │   ├── excel_handler.py         # Excel 读写
│   │   ├── prompt_templates.py      # Prompt 模板
│   │   └── ...
│   ├── synthesis/                   # 多文献综合模块
│   │   ├── aggregator.py            # 样本聚合
│   │   ├── trend_analyzer.py        # 趋势分析
│   │   ├── extrapolator.py          # 外推估计
│   │   ├── formula_designer.py      # 配方设计
│   │   └── ...
│   ├── evaluation/                  # 评测模块
│   │   └── ragas_evaluator.py       # RAGAS 评测
│   └── archive/                     # 归档的临时脚本
│
├── skills/                          # CodeBuddy AI Skills
│   ├── ssbr-recommender/            # RAG 推荐 Skill
│   ├── ssbr-summary-generator/      # 综合档案生成 Skill
│   └── ssbr-*-interpretation/       # 各类解读 Skills
│
├── specs/                           # 规范文档
│   ├── 001-ssbr-knowledge-recommender/
│   ├── 002-rag-data-migration/
│   └── 003-rag-qa-enhancement/
│
├── literature/                      # 原始文献 PDF
└── requirements.txt                 # Python 依赖
```

---

## 历史：核心功能

### 1. 语义检索推荐

基于 OpenAI Embedding API 的 RAG 检索系统，从 68 个官能化样本中智能匹配最相关的方案。

**示例查询**：
- "改善白炭黑分散性"
- "降低轮胎滚动阻力"
- "提高湿地抓地力"

### 2. 智能问答

集成 GPT/Claude 的自然语言问答系统，三级回答类型：

| 类型 | 相似度阈值 | 说明 |
|------|------------|------|
| DIRECT | ≥0.7 | 直接回答，置信度高 |
| REFERENCE | 0.5-0.7 | 参考回答，需用户判断 |
| GUIDANCE | <0.5 | 引导性建议 |

### 3. 多维度数据解读

11 个专用 AI Skills 支持：
- 力学解读（应力-应变、Payne 效应、DMA）
- 热学解读（DSC）
- 核磁解读（¹H NMR）
- TEM 形貌解读
- 综合档案生成

### 4. 交叉编码器重排

使用 `bge-reranker-base` 模型对检索结果进行精排，提升检索精度。

---

## 历史：Scripts 模块详解

### 核心模块依赖关系

```
qa_engine.py (主入口)
├── rag_search.py (检索)
│   └── utils/vector_store.py (ChromaDB)
│   └── utils/embedding.py (OpenAI Embedding)
├── reranker.py (重排)
├── quality_scorer.py (质量评估)
├── answer_generator.py (GPT生成)
│   └── utils/prompt_templates.py
└── synthesis/ (多文献综合)
    ├── aggregator.py
    ├── trend_analyzer.py
    └── extrapolator.py
```

### utils/ - 工具函数库

| 文件 | 用途 |
|------|------|
| `yaml_parser.py` | YAML front matter 解析 |
| `excel_handler.py` | Excel 数据读写 (数据.xlsx) |
| `embedding.py` | OpenAI Embedding API 封装 |
| `similarity.py` | 余弦相似度计算、相关性分类 |
| `validators.py` | 数据验证（样本ID、YAML字段） |
| `query_preprocessor.py` | 查询预处理（分词、同义词扩展） |
| `vector_store.py` | ChromaDB 向量存储封装 |
| `vector_cache.py` | 向量缓存管理（性能优化） |
| `prompt_templates.py` | GPT Prompt 模板 |
| `exceptions.py` | 自定义异常类 |
| `llm_client.py` | LLM API 客户端封装 |
| `curve_validator.py` | 曲线数据验证 |

### synthesis/ - 多文献综合模块

实现多文献综合推理功能 (Feature 004)。

| 文件 | 用途 |
|------|------|
| `aggregator.py` | 样本聚合器 - 提取和聚合多个样本摘要 |
| `trend_analyzer.py` | 趋势分析器 - 识别数据趋势和规律 |
| `extrapolator.py` | 外推估计器 - 保守外推（50%边界） |
| `formula_designer.py` | 配方设计器 - 根据目标性能生成配方建议 |
| `comparison_table.py` | 对比表格生成器 - 多方案结构化对比 |
| `citation_validator.py` | 引用验证器 - 验证和格式化引用 |
| `hallucination_validator.py` | 幻觉验证器 - 确保数据可追溯 |

### evaluation/ - 评测模块

| 文件 | 用途 |
|------|------|
| `ragas_evaluator.py` | RAGAS 评测框架 - 评估检索和生成质量 |

### 批处理脚本

| 文件 | 用途 |
|------|------|
| `batch_generate_docs.py` | 批量生成解读文档 |
| `batch_interpret.py` | 批量调用解读 Skill |
| `batch_migrate_v2.py` | 批量迁移到 v2 格式 |
| `standardize_summaries.py` | 标准化 summary 格式 |
| `migrate_excel_data.py` | Excel 数据迁移 |
| `validate_migration.py` | 验证迁移结果 |

### archive/ - 归档脚本

包含 57 个已归档的临时脚本（一次性数据检查、修复脚本），不再日常使用。

---

## 历史：新设备一键初始化

如果你是在**新设备**上首次使用本项目，可以按以下顺序执行：

```bash
# 1. 克隆项目
git clone <repository-url>
cd SSBR

# 2. 创建虚拟环境（推荐）
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. 安装依赖 (约 5-10 分钟)
pip install -r requirements.txt

# 4. 配置环境变量 (必须)
# Windows PowerShell:
$env:OPENAI_API_KEY = "sk-xxx"
# 可选：如果使用 Claude 进行问答生成
$env:ANTHROPIC_API_KEY = "sk-ant-xxx"

# 5. 构建向量缓存 (约 1 分钟)
python scripts/build_vector_cache.py --force

# 6. 预下载重排模型 (约 2-5 分钟，1.1GB)
python scripts/reranker.py --warmup

# 7. 启动 Web Demo
python demo/app.py
```

**完成后访问**: http://localhost:7861

---

## 历史：数据规模

| 指标 | 数值 |
|------|------|
| 官能化样本数 | 68 |
| 解读文档数 | ~340 (每样本 5 个) |
| 文献来源 | 多篇 SCI 论文 |
| 覆盖官能团 | 羟基、羧基、氨基、环氧基、硅烷、胍基等 |
| 向量维度 | 1536 (text-embedding-3-small) |
| 向量数据库 | ChromaDB (HNSW 索引) |

---

## 历史：故障排查

### 向量缓存相关

#### ❌ 错误: "ChromaDB collection not found"

**原因**: 首次使用或跨设备未构建缓存

**解决**:
```bash
python scripts/build_vector_cache.py --force
```

#### ❌ 错误: "No summaries found"

**原因**: `dataset/interpretations/*/summary.md` 文件不存在

**解决**:
```bash
# 检查 summary.md 文件是否存在
ls dataset/interpretations/*/summary.md

# 如果不存在，重新生成
python scripts/generate_summaries.py
```

### API 相关

#### ❌ 错误: "OpenAI API key not found"

**原因**: 环境变量未设置

**解决**: 参考 [环境配置](#环境配置) 设置 `OPENAI_API_KEY`

#### ❌ 错误: "Rate limit exceeded"

**原因**: OpenAI API 调用频率过高

**解决**: 等待几分钟后重试，或升级 API 计划

### Reranker 相关

#### ❌ 错误: "Model not found: BAAI/bge-reranker-base"

**原因**: 首次使用需要下载模型（约 1.1GB）

**解决**: 确保网络畅通，首次运行会自动下载：
```bash
python scripts/reranker.py --warmup
```

### 依赖相关

#### ❌ 错误: "No module named 'chromadb'"

**原因**: 依赖未安装

**解决**:
```bash
pip install -r requirements.txt
```

---

## 历史：开发指南

### 新样本录入 SOP

详见 `specs/002-rag-data-migration/new-sample-sop.md`

```bash
# 1. 初始化目录
python scripts/init_new_sample.py --sample-id SSBR-072

# 2. 在 Excel 中添加元数据

# 3. 使用 Skills 生成解读文档
# @ssbr-mechanical-interpretation 请解读 SSBR-072 的力学数据

# 4. 生成综合档案
python scripts/generate_summaries.py --sample SSBR-072

# 5. 更新向量缓存
python scripts/build_vector_cache.py
```

### 代码规范

- Python: PEP 8
- YAML: 2 空格缩进，字符串用双引号
- Markdown: 标准 CommonMark

### 相关文档

| 文档 | 路径 |
|------|------|
| 数据模型 | `specs/002-rag-data-migration/data-model.md` |
| YAML Schema | `specs/002-rag-data-migration/contracts/yaml-schema.md` |
| 检索接口 | `specs/002-rag-data-migration/contracts/search-api.md` |
| 问答系统设计 | `specs/003-rag-qa-enhancement/spec.md` |
| 新样本录入 | `specs/002-rag-data-migration/new-sample-sop.md` |

---

## 许可证

本项目仅用于学术研究和毕业设计演示。

---

*SSBR 官能化知识库 · RAG 语义检索系统 · 2026*

## 历史：中文学位论文知识库

项目现同时检索三个同级知识库：

| 来源 | 摘要目录 | ChromaDB Collection |
|---|---|---|
| 期刊文献 | `dataset/interpretations` | `ssbr_summaries` |
| 中文学位论文 | `Thesis` | `ssbr_theses` |
| 扩展文献 | `Extended` | `ssbr_extended` |

用户查询只生成一次查询向量，分别检索多个 Collection，再以同一余弦相似度统一排序。结果按“来源类型 + 文档 ID”去重，不设置来源配额。

中文学位论文由 `skills/ssbr-chinese-thesis-synthesis` 归纳。每篇论文保留作者、学校、年份、多个实验体系和 `PDF p.N` 证据。学位论文可以参与普通问答、综合分析、对比分析和配方设计，但只有具备明确单位、实验体系和 PDF 页码的绝对数值能够进入数据范围或配方数值计算。

扩展文献由 `scripts/ingest_extended_pdfs.py` 从桌面扩展包中的有效 PDF 生成独立 `Extended/{document_id}` 文档包，并复用中文版论文 skill 的 PDF 抽取与 evidence 页面选择逻辑。扩展库默认参与普通检索，但来源标签为“扩展文献”，便于回答时区分其证据优先级。

构建全部索引：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --source all --force
```

---

## 历史：本机适配版相对原项目的改动说明

> 本节记录 2026-05-11 在本机路径 `E:\桌面\SSBR` 中，为了让项目在 Windows 本机完整运行、接入阿里云百炼兼容接口、完成 RAG 检索与 RAGAS 评测而做的改动。真实 API Key 只写在本机 `.env` 中，没有写入代码或 README。

### 1. LLM 与 API 配置适配

- `scripts/utils/llm_client.py`
  - 将原本偏 OpenAI 的调用方式扩展为 OpenAI-compatible 配置。
  - 支持从 `.env` 读取 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`OPENAI_MODEL`。
  - 当前本机配置使用的是阿里云百炼兼容地址与 `OPENAI_MODEL=deepseek-v4-flash-0731`。
  - 本机配置支持通过 `LLM_TIMEOUT` 调整请求超时。
  - 对 qwen 推理模型增加了关闭思考输出的兼容配置，避免回答或结构化输出夹带额外思考内容。

- `.env.example`
  - 新增/整理了本地运行所需的 LLM、Embedding、DashScope、ChromaDB、Gradio 端口等配置模板。
  - 只保留占位符，不包含真实密钥。

### 2. Embedding 链路增强

- `scripts/utils/embedding.py`
  - 保留原 OpenAI embedding 能力。
  - 新增 `EMBEDDING_BACKEND` 配置，支持：
    - `openai`
    - `openai_compatible`
    - `dashscope`
    - `local`
  - 支持从 `.env` 读取：
    - `EMBEDDING_MODEL`
    - `EMBEDDING_API_KEY`
    - `EMBEDDING_BASE_URL`
    - `LOCAL_EMBEDDING_MODEL`
    - `LOCAL_EMBEDDING_DEVICE`
  - 本机验证使用 `dashscope` backend 与 `text-embedding-v4`。
  - 明确禁止 fake embedding、random embedding、硬编码向量；配置错误时会报错。

### 3. 向量库与 chunk 切分增强

- `scripts/utils/vector_store.py`
- `scripts/build_vector_cache.py`

主要改动：

- ChromaDB 仍使用本地目录 `.cache/chroma_db`。
- collection 名称保持为 `ssbr_summaries`。
- 新增可配置 Markdown chunk 切分：
  - `RAG_CHUNK_MODE=markdown`
  - `RAG_CHUNK_SIZE=800`
  - `RAG_CHUNK_OVERLAP=120`
- 优先按 Markdown 标题切分，长段落再按字符长度切分。
- chunk metadata 增强，包含：
  - `source_file`
  - `sample_id`
  - `title`
  - `section_heading`
  - `chunk_index`
  - `chunk_id`
- 构建索引时会输出原始文档数、chunk 数、平均/最大/最小 chunk 长度。

本机已验证：

```text
summary.md 文档数: 67
chunk 数: 850
ChromaDB 向量数: 850
向量库路径: .cache/chroma_db
```

### 4. 检索、重排与问答链路修复

- `scripts/rag_search.py`
  - 适配新的 embedding/vector store 配置。
  - search-only 能返回真实 ChromaDB 检索结果。
  - 输出来源、分数与片段，便于判断是否真的来自知识库。

- `scripts/qa_engine.py`
  - 确保问答流程使用同一套 embedding、检索、LLM 配置。
  - 支持 `--search-only` 验证纯检索链路。
  - 完整问答会基于检索上下文构造 prompt，再调用 LLM。

- `scripts/reranker.py`
  - 保留 `BAAI/bge-reranker-base` 完整模型重排能力。
  - 增强 warmup 与错误提示，避免重排失败时被误认为成功。

已验证命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "改善白炭黑分散性" --search-only --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "如何改善白炭黑分散性？" --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\reranker.py --warmup
```

### 5. Web UI 本机运行适配

- `demo/app.py`
  - 支持从 `.env` 读取 `GRADIO_SERVER_PORT`。
  - 本机默认端口为 `7861`。

启动命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 demo\app.py
```

访问地址：

```text
http://localhost:7861
```

### 6. RAGAS 评测适配 deepseek-v4-flash-0731

- `scripts/evaluation/ragas_evaluator.py`

相对原项目的重要改动：

- RAGAS LLM 统一使用 `deepseek-v4-flash-0731`。
- 现在按优先级读取：
  - `RAGAS_OPENAI_MODEL`
  - `OPENAI_MODEL`
  - 默认值 `deepseek-v4-flash-0731`
- RAGAS embedding 不再固定 `text-embedding-3-small`，支持读取：
  - `RAGAS_EMBEDDING_MODEL`
  - `EMBEDDING_MODEL`
- 当前本机验证为：
  - LLM: `deepseek-v4-flash-0731`
  - Embedding: `text-embedding-v4`
- 针对 Qwen 结构化输出偶发不符合 RAGAS 解析器预期的问题，保留了兼容处理：
  - 如果 qwen 返回外层 `{"text": "...内层 JSON..."}`，脚本会提取内层 JSON 再交给 RAGAS 解析。
  - 如果 RAGAS 的 `StatementGeneratorOutput` 期望 `statements: list[str]`，但 qwen 返回了带 `statement/reason/verdict` 的 NLI 风格对象，脚本只提取真实 `statement` 文本，不补 verdict、不伪造分数。
  - 如果当前 `langchain-community` 缺少 RAGAS 导入时引用的可选 VertexAI chat 模块，脚本会安装一个仅用于导入兼容的占位模块；SSBR 实际评测仍走 OpenAI-compatible qwen。
  - 不使用 mock、不伪造 RAGAS 响应。
- 增加 `RAGAS_MAX_WORKERS` 与 `RAGAS_TIMEOUT` 配置；默认 `max_workers=2`，用于降低百炼兼容接口在完整 RAGAS 评测中的 429 限流风险，不减少样本数。
- 增加 `_clean_score()`，避免 `nan` 污染平均分。
- 修复 `0.000` 被误显示为 `N/A` 的问题。
- 当 RAGAS 个别指标仍缺失时，仅对缺失项使用规则 fallback 补齐，并保留其它 RAGAS 成功分数。
- 当 QA 生成阶段因为 API 额度、权限或限流导致样本没有真实回答时，脚本会直接失败退出，不再把 `Error:` 文本送进 RAGAS，也不会用 fallback 分数冒充完整真实评测。

已验证命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --quick-test
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py
```

最近一次在 API 额度可用时的完整 RAGAS 输出示例：

```text
样本数: 12
Faithfulness:      0.377
Answer Relevancy:  0.000
Citation Accuracy: 1.000
```

后续再次运行完整 RAGAS 时，如果百炼返回 `AllocationQuota.FreeTierOnly`，表示模型免费额度已耗尽且控制台启用了“仅使用免费额度”；脚本会停止并返回非 0 状态，需要在百炼控制台关闭该限制或开通付费后再重跑。

报告输出位置：

```text
evaluation/ragas_reports/synthesis_report.md
evaluation/ragas_reports/synthesis_report.csv
```

### 7. 新增诊断、冒烟测试与一键脚本

新增文件：

```text
scripts/doctor.py
scripts/smoke_test.py
run_build_index.ps1
run_search_test.ps1
run_qa_test.ps1
run_app.ps1
run_all_check.ps1
README_LOCAL_RUN.md
```

用途说明：

- `scripts/doctor.py`
  - 检查 Python、虚拟环境、依赖、`.env`、embedding、LLM、reranker、dataset、ChromaDB、search-only 与 Web UI 入口。
- `scripts/smoke_test.py`
  - 执行最小 RAG 验收：文档数量、chunk 数量、向量数量、检索 top-k、reranker 状态、LLM 状态与最终结论。
- `run_*.ps1`
  - 给 Windows 用户提供一键运行入口，避免每次手输长命令。
- `README_LOCAL_RUN.md`
  - 记录本机运行、配置、排错与推荐命令。

### 8. 当前本机运行状态

本机已经验证通过的链路：

```text
[PASS] 虚拟环境可用
[PASS] requirements 已安装
[PASS] pip check 无依赖冲突
[PASS] DashScope / 百炼 LLM 可调用
[PASS] DashScope embedding 可调用
[PASS] ChromaDB 向量库可构建
[PASS] search-only 可返回真实检索结果
[PASS] reranker 模型可 warmup
[PASS] qa_engine 可基于检索结果生成回答
[PASS] Gradio Web UI 可启动
[PASS] RAGAS 评测代码可运行并生成报告
```

注意：RAGAS 完整评分依赖百炼模型额度。若外部 API 返回 `AllocationQuota.FreeTierOnly` 或 `Arrearage`，代码链路仍可用，但不能把该次评分视为完整真实 RAGAS 验收。

### 9. 后续使用推荐命令

每次重新构建和检查：

```powershell
cd E:\桌面\SSBR
.\run_all_check.ps1
```

只启动网页：

```powershell
cd E:\桌面\SSBR
.\run_app.ps1
```

只做问答测试：

```powershell
cd E:\桌面\SSBR
.\run_qa_test.ps1
```

只跑 RAGAS：

```powershell
cd E:\桌面\SSBR
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py
```

### 10. 注意事项

- `.env` 中的真实 API Key 不应提交到 Git。
- `.cache/chroma_db` 是本机生成的向量库目录，通常不提交到 Git。
- Hugging Face reranker 模型缓存在用户目录，例如 `~/.cache/huggingface/`，通常不提交到 Git。
- RAGAS 使用百炼 Qwen 模型时，仍可能出现多候选生成数量提示，例如 `LLM returned 1 generations instead of requested 3`；这是兼容接口行为差异，当前脚本会继续评分。
- RAGAS 完整评测会发起较多 LLM 调用，本机默认 `RAGAS_MAX_WORKERS=2`；如果仍触发百炼限流或免费额度耗尽，应先处理百炼控制台额度/计费设置，再重跑评测。
- 如果切换 embedding 模型或维度，应重新构建 ChromaDB，避免向量维度不一致。

---

## 历史：新机器启动项目改动说明

这一段专门回答：本机版相比 GitHub 原项目到底改了哪些文件、这些改动带来了什么功能变化，以及哪些只是为了让项目能在这台 Windows 电脑上顺利部署运行。

### 1. 总体结论

本次改动不是单纯“让项目能启动”的轻量改动，而是分为三类：

| 类型 | 是否改变原项目功能 | 说明 |
|------|------------------|------|
| 本机部署适配 | 不改变核心业务逻辑 | 让项目能在 `E:\桌面\SSBR`、Windows、`.venv`、阿里云百炼 API、PowerShell 环境下稳定运行。 |
| RAG 功能增强 | 改变/增强原项目运行能力 | 增加多 embedding backend、Markdown chunk 切分、metadata、ChromaDB 构建统计、RAGAS qwen 兼容等能力。 |
| 诊断与验收工具 | 不改变用户问答结果，但增强可维护性 | 新增 doctor、smoke test、一键脚本、本地运行文档，方便新机器复现部署和排错。 |

也就是说：这些改动既包括“本机成功部署运行所必需的适配”，也包括“让 RAG 流程更完整、更可验证、更接近原作者预期效果的增强”。没有做的事情包括：没有删除原作者功能、没有使用 fake embedding、没有随机向量、没有硬编码检索结果、没有硬编码 LLM 回答。

### 2. 已修改文件清单

| 文件 | 改动类型 | 主要改动 | 对原项目功能的影响 |
|------|----------|----------|------------------|
| `.env.example` | 配置模板增强 | 增加 OpenAI-compatible、DashScope、本地 embedding、RAG chunk、Gradio 端口等配置示例。 | 功能增强。原项目更偏 OpenAI 配置，现在新机器可按模板切换不同供应商。 |
| `demo/app.py` | 本机部署适配 | 支持从 `.env` 读取 `GRADIO_SERVER_PORT`。 | 主要是部署适配。Web UI 功能不变，但端口可配置，避免端口冲突。 |
| `scripts/utils/llm_client.py` | LLM 接入增强 | 支持 OpenAI-compatible base URL 与 `.env` 模型名，当前配置为百炼 `deepseek-v4-flash-0731`。 | 功能增强。原项目主要按 OpenAI 方式调用，现在可走百炼兼容接口。 |
| `scripts/utils/embedding.py` | Embedding 链路增强 | 新增 `EMBEDDING_BACKEND`，支持 `openai`、`openai_compatible`、`dashscope`、`local`。 | 功能增强。原项目 embedding 更容易卡在 OpenAI Key，现在可用 DashScope 或本地模型。 |
| `scripts/utils/vector_store.py` | 向量库与 chunk 增强 | 增加 Markdown chunk 切分、chunk metadata、ChromaDB 统计、维度一致性处理。 | 功能增强。原项目偏整篇 summary 入库，现在可细粒度检索，chunk 数明显多于文档数。 |
| `scripts/build_vector_cache.py` | 构建索引增强 | 构建时输出文档数、chunk 数、平均/最大/最小 chunk 长度，并支持强制重建验证。 | 功能增强 + 部署验收。更容易判断向量库是否真的建成。 |
| `scripts/rag_search.py` | 检索链路增强 | 适配新的 embedding/vector store，search-only 能输出真实来源、分数、片段。 | 功能增强。方便确认检索结果是否来自知识库，而不是模型自由发挥。 |
| `scripts/qa_engine.py` | 问答链路适配 | 统一使用新的 embedding、检索和 LLM 配置；保留 search-only 与完整问答两种路径。 | 主要是功能稳定性增强。业务目标不变，但链路更可验证。 |
| `scripts/answer_generator.py` | LLM 生成适配 | 从 `.env` 读取 `LLM_TIMEOUT`，避免长回答因默认短超时而中断。 | 部署适配 + 稳定性增强。问答逻辑不变，但慢速请求可完成生成。 |
| `scripts/reranker.py` | 重排验证增强 | 保留 `BAAI/bge-reranker-base`，增强 warmup、日志和失败提示。 | 部署适配 + 可靠性增强。重排功能不被静默跳过。 |
| `scripts/evaluation/ragas_evaluator.py` | RAGAS 评测增强 | RAGAS LLM 从 `.env` 读取 `OPENAI_MODEL`，当前配置为 `deepseek-v4-flash-0731`；RAGAS embedding 读取 `EMBEDDING_MODEL`；兼容 Qwen 返回外层 `text`、NLI 风格 `StatementGeneratorOutput`、RAGAS 可选 VertexAI 导入缺失；增加 `RAGAS_MAX_WORKERS` / `RAGAS_TIMEOUT`；清理 `nan` 与 `0.000` 显示问题；当 QA 生成失败时 fail-fast，不再导出误导性评分报告。 | 功能增强。现在可用统一百炼模型完成真实评测；若百炼额度不足，需先处理外部额度/计费。 |
| `evaluation/ragas_reports/synthesis_report.md` | 评测结果文件 | 运行 RAGAS 后生成/更新的 Markdown 报告。 | 不是代码功能改动，是验收产物。可用于查看最近一次评测结果。 |
| `evaluation/ragas_reports/synthesis_report.csv` | 评测结果文件 | 运行 RAGAS 后生成/更新的 CSV 报告。 | 不是代码功能改动，是验收产物。可用于统计每条样本的指标。 |
| `README.md` | 文档更新 | 增加本机适配说明和本节变更清单。 | 文档改动，不影响运行。 |

### 3. 新增文件清单

| 文件 | 用途 | 属于功能增强还是部署适配 |
|------|------|------------------------|
| `README_LOCAL_RUN.md` | 本地运行、配置、排错、推荐命令说明。 | 部署适配文档。 |
| `scripts/doctor.py` | 一键检查 Python、虚拟环境、依赖、`.env`、embedding、LLM、reranker、dataset、ChromaDB、search-only、Web UI 入口。 | 诊断工具，不改变原问答功能。 |
| `scripts/smoke_test.py` | 最小 RAG 验收：文档数量、chunk 数量、向量数量、检索 top-k、reranker 状态、LLM 状态。 | 验收工具，不改变原问答功能。 |
| `run_build_index.ps1` | Windows 下一键重建向量库。 | 部署适配脚本。 |
| `run_search_test.ps1` | Windows 下一键执行 search-only 检索测试。 | 部署适配脚本。 |
| `run_qa_test.ps1` | Windows 下一键执行完整问答测试。 | 部署适配脚本。 |
| `run_app.ps1` | Windows 下一键启动 Gradio Web UI。 | 部署适配脚本。 |
| `run_all_check.ps1` | Windows 下一键执行 doctor、构建索引、reranker warmup、检索测试、问答测试。 | 部署适配 + 验收脚本。 |

### 4. 本机生成但不属于核心代码的文件或目录

| 文件/目录 | 说明 | 是否建议提交 |
|----------|------|--------------|
| `.env` | 本机真实 API Key 与模型配置文件。README 不记录真实 Key。 | 不建议提交。 |
| `.cache/chroma_db` | 本机生成的 ChromaDB 向量库，已验证向量数为 850。 | 通常不提交。新机器重新构建。 |
| Hugging Face cache | reranker 模型缓存，例如 `~/.cache/huggingface/`。 | 不提交。新机器按需下载或复用缓存。 |
| `scripts/evaluation/evaluation/` | 早期运行评测时生成的额外输出目录，不是核心代码。 | 不建议作为核心改动提交，可确认后清理。 |
| `desktop.ini` | Windows 系统自动生成文件。 | 不建议提交。 |

### 5. 功能上真正发生变化的部分

以下改动属于“功能增强”，不只是为了启动项目：

1. Embedding 后端从单一 OpenAI 扩展为多后端。
2. 文档入库从偏整篇 summary 入库，增强为 Markdown chunk 切分。
3. ChromaDB metadata 更完整，检索结果更容易追踪来源。
4. 构建向量库时能报告文档数、chunk 数、向量数和 chunk 长度统计。
5. RAGAS 评测使用 `.env` 中的统一百炼 Qwen 模型。
6. RAGAS 对 qwen 结构化输出不稳定做了兼容处理，避免合法 JSON 因格式包装差异导致整项评分失败。
7. 检索、问答、重排、评测都增加了更清晰的日志和失败提示。

这些增强不会改变项目的领域目标：仍然是 SSBR 官能化方案 RAG 问答/推荐系统。

### 6. 主要只是为了本机部署运行的部分

以下改动主要是为了让项目在你的电脑上更容易跑通，不改变原项目核心功能：

1. `demo/app.py` 支持 `GRADIO_SERVER_PORT`。
2. 新增 PowerShell 一键脚本。
3. 新增 `README_LOCAL_RUN.md`。
4. 新增 `scripts/doctor.py` 和 `scripts/smoke_test.py` 作为检查工具。
5. `.env.example` 增加本机配置模板。
6. 生成 RAGAS 报告文件作为验收记录。

### 7. 新机器启动时应该怎么理解这些改动

如果把项目复制到另一台新电脑，不需要重新理解所有源码，按下面顺序做即可：

```powershell
cd E:\桌面\SSBR
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

然后创建 `.env`，至少填写：

```env
OPENAI_API_KEY=你的百炼或 OpenAI-compatible Key
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=deepseek-v4-flash-0731

EMBEDDING_BACKEND=dashscope
EMBEDDING_MODEL=text-embedding-v4
EMBEDDING_API_KEY=你的百炼或 DashScope Key
EMBEDDING_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1

RAG_CHUNK_MODE=markdown
RAG_CHUNK_SIZE=800
RAG_CHUNK_OVERLAP=120
RAG_FUSION_MODE=source_balanced
RAG_PER_SOURCE_K=25
RAG_AUTO_UPDATE_INDEX=true
ENABLE_RERANK=true
RERANK_MODEL=BAAI/bge-reranker-base
GRADIO_SERVER_PORT=7861
```

再执行：

```powershell
.\run_all_check.ps1
.\run_app.ps1
```

如果只想手动执行核心命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "改善白炭黑分散性" --search-only --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "如何改善白炭黑分散性？" --top-k 3
.\.venv\Scripts\python.exe -X utf8 demo\app.py
```

结论：新机器上真正必须重新生成的是 `.env`、`.cache/chroma_db` 和本地/用户目录中的 reranker 模型缓存；源码中的这些改动是为了让上述过程可重复、可诊断、可验证。
