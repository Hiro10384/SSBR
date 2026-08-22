# SSBR Bilingual Project / SSBR 中英文项目

本仓库保存 SSBR（溶聚丁苯橡胶）知识推荐与 RAG 问答系统的中文、英文两个项目版本。`main` 分支作为项目导航页；实际源码、测试和版本文档分别位于 `chinese` 与 `english` 分支。

This repository hosts the Chinese and English editions of the SSBR knowledge recommendation and RAG question-answering system. The `main` branch is the navigation page; project code, tests, and release documentation live in the `chinese` and `english` branches.

## 项目分支 / Project branches

| 分支 | 项目定位 | 运行入口 | 当前提交 |
|---|---|---|---|
| [`chinese`](https://github.com/Hiro10384/SSBR/tree/chinese) | 中文工作区、中文界面，以及中英文统一入口 | 中文独立入口 `http://127.0.0.1:7861`；统一入口 `http://localhost:7870` | `c20ad1a` |
| [`english`](https://github.com/Hiro10384/SSBR/tree/english) | 英文工作区与英文独立运行界面 | 英文独立入口 `http://127.0.0.1:7862`；统一入口中的英文路由 `http://localhost:7870/en` | `bd5301e` |

## 项目解决什么问题 / What the project does

SSBR 项目面向官能化溶聚丁苯橡胶研究，将期刊论文、学位论文和专利资料整理为可检索、可引用的知识库，用于：

- 根据目标性能、配方约束和实验条件检索相关证据；
- 生成带来源引用的科研问答与多文献综合分析；
- 对不同文献、配方和技术路线进行比较；
- 辅助官能化方案与配方设计，同时保留证据追溯信息；
- 通过中英文界面访问同一套统一三库知识体系。

The project turns journal articles, theses, and patents about functionalized solution-polymerized styrene-butadiene rubber into a traceable retrieval system. It supports evidence-grounded QA, multi-document synthesis, literature and formulation comparison, and functionalization/formulation design through Chinese and English interfaces.

## 当前统一知识库状态 / Current unified knowledge base

截至 2026-08-22，中英文运行时均指向以下活动版本：

- 活动批次 / Active batch: `20260723_unified_three_library_v1`
- 索引代次 / Index generation: `gen-20260726111150-90f3bc92`
- 正式文档 / Formal documents: **179**
  - Journal: 76
  - Thesis: 77
  - Patent: 26
- 索引分块 / Indexed chunks: **12,664**
- 结构化字段 / Structured fields: **89,029**
- Embedding: DashScope `text-embedding-v4`

## 获取指定版本 / Clone an edition

中文版：

```powershell
git clone --branch chinese --single-branch https://github.com/Hiro10384/SSBR.git SSBR-ZH
```

English edition:

```powershell
git clone --branch english --single-branch https://github.com/Hiro10384/SSBR.git SSBR-EN
```

克隆后请优先阅读对应分支中的 `README.md` 和 `README_LOCAL_RUN.md`。中文版的 `run_unified_app.ps1` 用于启动中英文统一入口；英文版可通过 `run_app.ps1` 独立启动。

After cloning, read `README.md` and `README_LOCAL_RUN.md` in the selected branch. Use `run_unified_app.ps1` from the Chinese edition for the bilingual gateway, or `run_app.ps1` in the English edition for the standalone English runtime.

## 测试与基线 / Verification and baselines

2026-08-22 发布前验证结果：

- 中文版：748 项测试通过；
- 英文版：390 项测试通过；
- 两个应用入口均完成导入与启动前检查；
- 两个发布分支均经过敏感信息和 GitHub 大文件限制检查。

详细审计记录：

- [中文版 Git 基线审计](https://github.com/Hiro10384/SSBR/blob/chinese/docs/baselines/2026-08-22-git-baseline-audit.md)
- [English Git baseline audit](https://github.com/Hiro10384/SSBR/blob/english/docs/baselines/2026-08-22-git-baseline-audit.md)

## 数据与安全边界 / Data and security boundary

GitHub 分支保存源码、测试、规格、配置模板和可读评测证据，不包含：

- `.env`、API 密钥或其他真实凭据；
- 正式论文 PDF、完整知识库和活动向量索引；
- PostgreSQL/SQLite/Chroma 数据库、模型缓存和运行临时文件。

因此，克隆代码并不等于恢复完整运行数据。部署完整 RAG 系统时，还需要按对应基线审计中的批次 ID、索引代次和校验信息恢复受控数据快照，并自行配置 `.env`。

The Git branches contain code and reproducible documentation, not the complete research corpus or runtime indexes. A full deployment also requires the matching controlled data snapshot and locally configured credentials.

## Repository layout

```text
main      Project navigation / 项目导航
chinese   Chinese workspace and bilingual gateway / 中文工作区与双语统一入口
english   English standalone workspace / 英文独立工作区
```
