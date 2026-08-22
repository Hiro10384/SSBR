# SSBR 中英文功能与页面对照表

日期：2026-07-13

| 功能 | 中文版 | 英文版 | 最终是否一致 | 修复情况 |
|---|---|---|---|---|
| 首页/统一入口 | `/zh` → 7861 | `/en` → 7862 | 是 | 统一入口管理相同工作区与子服务状态 |
| 文献管理/数据库 | 规范文档库组件 | 同一规范组件、英文本地化 | 是 | 两端共用查询、上传、任务、校验、提交和索引重试状态机 |
| 知识库管理 | journal/thesis/extended | 同一物理三库索引 | 是 | 英文薄壳不再加载英文独立索引 |
| 文献检索 | 规范 `RAGSearchEngine` | 导入同一规范 `RAGSearchEngine` | 是 | 文档 ID、排序和分数由同一查询对象与索引产生 |
| 智能问答 | 有 | 有 | 是 | 共享查询规范化、证据融合、充分性与结果合同 |
| AI 检索并生成回答 | 有 | 有 | 是 | 同一证据报告，最终按 locale 渲染 |
| 仅检索推荐 | 五列表格 | 五列表格 | 是 | 列为排名、文献/方案、来源、相关度、证据预览 |
| 综合分析 | 推荐与证据边界 | Recommendation and Evidence Boundary | 是 | 同一 evidence pool、推荐规则、置信度和限制 |
| 对比分析 | 六列证据分级矩阵 | 六列证据分级矩阵 | 是 | 同一 comparison schema 与单侧证据规则 |
| 配方设计 | 五列证据边界表 | 五列证据边界表 | 是 | 同一候选、证据、实验边界和顺序 |
| 证据详情 | 有 | 有 | 是 | 相同 evidence/document ID，本地化标签 |
| 文献详情 | 有 | 有 | 是 | 相同 document ID；英文优先显示同 ID 英文摘要，缺失时保留原文 |
| 历史记录 | 无独立页面 | 无独立页面 | 是 | 两端均无，不形成单边功能 |
| 导出功能 | 四模块 Markdown | 四模块 Markdown | 是 | 同一导出合同，语言随 locale |
| 语言切换 | 统一入口 | 统一入口 | 是（工作区级） | 主应用与数据库工作区对应切换；不改变索引与结果算法 |
| 错误提示 | 中文本地化 | 英文本地化 | 是 | 共享错误/证据状态，文案本地化 |
| 空状态 | 有 | 有 | 是 | 相同输出区块和操作入口 |
| 加载状态 | Gradio 队列状态 | Gradio 队列状态 | 是 | 两端相同队列交互 |
| 设置页面 | 无独立设置页 | 无独立设置页 | 是 | 两端均无 |

## 统一参数

| 参数域 | 统一结果 |
|---|---|
| query expansion | `CanonicalQuery` 先统一术语、任务、属性和官能化枚举，再生成唯一检索式 |
| retrieval implementation | 两端运行规范项目的同一个 `RAGSearchEngine` / RAG v2 workflow |
| knowledge base/index | 同一物理 journal 2804、thesis 13942、extended 3651 向量集合 |
| embedding | DashScope `text-embedding-v4`，两端相同 |
| planner / evidence fusion / sufficiency | 同一规范模块与配置 |
| rerank / top-k / thresholds | 同一 `QAEngineConfig` 和环境变量；UI 默认返回数均为 3 |
| Prompt | 同一规范 Prompt 与 evidence-bound system instruction，仅追加输出语言要求 |
| LLM sampling | temperature=0、top_p=1；seed 配置为 20260713（供应商支持时使用） |
| cache key | 等价双语输入使用 canonical semantic key |
| result schema | `ssbr-bilingual-result-v1`，含 parity fingerprint |
| UI | 同一 CSS token：1440px 主宽、42px 控件、20px 卡片 padding、760px 断点 |

## 已验证接口集合

主应用两端均暴露：`search_and_answer`、`search_only`、`search_and_answer_submit`、`show_detail`、`synthesize_answer`、`synthesize_answer_submit`、`compare_schemes`、`design_formula`。

数据库两端均暴露 18 个相同端点，包括 `refresh_documents`、`submit_job`、`open_job`、`save_draft`、`validate_draft`、`commit_job` 与 `retry_index`。
