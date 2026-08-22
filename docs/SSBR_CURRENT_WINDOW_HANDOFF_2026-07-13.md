# SSBR 当前窗口工作总结与新窗口交接文档

> 更新时间：2026-07-13  
> 中文项目：`E:\桌面\SSBR`  
> 英文项目：`E:\桌面\SSBR（英文版）`  
> 统一入口：<http://127.0.0.1:7870>

## 1. 文档用途

本文档用于在新的 Codex 对话窗口中快速恢复上下文。当前窗口已经完成中英文 SSBR 系统的启动配置、上传归纳、证据检索、对比分析、配方设计、英文界面语言纯度及真实前端验收等多轮修复。

新窗口开始工作时，应首先阅读本文档，再以当前工作区文件、运行服务和测试结果为准，不要根据旧提交或初始代码覆盖现有改动。

## 2. 当前系统状态

### 2.1 服务端口

| 服务 | 地址 | 当前状态 |
|---|---|---|
| 统一中英文入口 | `http://127.0.0.1:7870` | 正常 |
| 中文版 | `http://127.0.0.1:7861/app` | 正常 |
| 中文数据库 | `http://127.0.0.1:7861/database` | 正常 |
| 英文版 | `http://127.0.0.1:7862/app` | 正常 |
| 英文数据库 | `http://127.0.0.1:7862/database` | 正常 |

统一服务通过以下脚本启动：

```powershell
cd E:\桌面\SSBR
.\run_unified_app.ps1
```

运行状态接口：

```powershell
Invoke-RestMethod http://127.0.0.1:7870/status
```

### 2.2 上传归纳后台

- 中文上传归纳后台处于 `ready=true`。
- 当前 Redis 不可用时会自动使用 Web 进程内的本地后台线程，即 `local_fallback` 模式。
- PostgreSQL 使用本机已有数据目录和端口 `55433`，启动脚本只恢复已有数据库，不会初始化或覆盖数据库。
- 上传归纳的中文版输出已调整为中文。

### 2.3 底层模型

- 问答、综合分析、对比分析和配方设计会调用底层 LLM。
- 回答速度较快主要来自已有向量缓存、查询缓存、字段索引、词法索引及关闭默认重排器预加载，并不代表绕过了 LLM。
- 本轮没有重新生成已有文献的向量。

## 3. 本窗口完成的主要工作

### 3.1 修复全部模块曾经统一报错的问题

已处理启动配置、数据库连接和服务重启问题，使以下模块恢复正常：

- 智能问答
- 综合分析
- 对比分析
- 配方设计
- 数据库浏览
- 上传归纳

统一启动脚本已经包含：

- PostgreSQL 已有数据目录自动恢复。
- Redis 不可用时的本地回退。
- 中英文子服务端口管理。
- 中文上传归纳队列配置。

### 3.2 中文上传文献自动归纳改为中文

中文版上传归纳流程已增加中文语言契约，使最终摘要、字段和正文面向中文用户输出中文，不再默认返回英文总结。

英文项目仍保持英文输出。

### 3.3 实施双语对比分析与配方设计可靠性方案

已经完成以下核心改造：

1. 双语方案名称和同义词规范化。
2. 方案 A、方案 B 的独立实体标签传递。
3. 去重时保留多实体、多子查询和多证据类别来源。
4. 配方四类证据重新分类。
5. 数值冲突按方案、材料体系、配方、单位和测试条件分组。
6. 局部缺失或局部冲突不再阻断整份结果。
7. 支持完整、部分、单侧和零证据四级输出。
8. 精确数值继续接受零幻觉校验。

主要模块：

- `scripts/rag_v2/domain_ontology.py`
- `scripts/rag_v2/evidence_fusion.py`
- `scripts/rag_v2/sufficiency.py`
- `scripts/rag_v2/graded_output.py`
- `scripts/rag_v2/strategy_metadata.py`
- `scripts/rag_search.py`
- `scripts/qa_engine.py`

中文和英文项目内均有对应实现。

## 4. 最近一轮六个问题的根因与解决方式

### 4.1 英文智能问答方案详情夹带中文

#### 根因

英文检索结果会把完整源 Markdown 附加到候选内容。部分英文文档正文虽然是英文，但 YAML、作者、机构、注释或本机源文件路径仍是中文，因此会进入英文方案详情和模型上下文。

#### 修复

新增英文显示净化层：

- 去除 YAML front matter。
- 去除用户可见内容中的残留中文。
- 保留英文正文、数值、单位、化学名称和证据 ID。
- 中文 PDF 路径统一显示为 `Original source PDF (see source hash)`。
- 原始来源文件不改写，继续用于证据追溯。

关键文件：

- 英文版 `scripts/utils/display_language.py`
- 英文版 `scripts/rag_search.py`
- 英文版 `demo/app.py`

最终审计了 1,069 个用户可见 Markdown 文件，经过正式显示管线后的残留中文数量为 0。

### 4.2 英文数据库 Markdown 预览夹带中文

#### 根因

数据库预览直接显示原始 `summary.md`，同时表格最后一列显示了带有中文目录名的本机绝对路径。

#### 修复

- 数据库预览接入同一英文净化层。
- 隐藏 YAML 元数据。
- 作者、标题和关键词只显示英文内容。
- 无英文作者时显示 `See original source metadata`，不展示中文作者名。
- 表格路径改为项目相对路径。
- 中文源 PDF 路径替换为英文来源说明。

关键文件：

- 英文版 `scripts/kb_database.py`
- 英文版 `demo/database_app.py`
- 英文版 `scripts/utils/display_language.py`

真实数据库验收结果：

- 79 篇英文项目学位文献正常列出。
- 表格无中文。
- 预览无中文。
- 路径全部为相对路径。
- 预览不显示 YAML。

### 4.3 中文智能问答出现“未知官能化”且排在第二

#### 根因

这不是底层 Markdown 结构差。出现问题的文献研究的是原位白炭黑和填料分散策略，而旧解析器只识别聚合物官能化，因此错误地把填料策略放入“官能团”字段并显示未知。

#### 修复

新增确定性策略分类：

- 聚合物官能化
- 填料偶联
- 原位白炭黑分散
- 高分散白炭黑
- 混炼工艺优化
- 反应性混炼
- 苯乙烯含量调控

对于真实无法识别且元数据稀疏的结果才执行降序；已经识别为填料或工艺策略的文献保留正常语义排名。

指定查询 `改善白碳黑分散性` 的第二条结果现在显示：

- `原位白炭黑分散策略`
- `TEOS/溶胶-凝胶前驱体`
- 文献支持时显示 TESPT

关键文件：

- 中文版 `scripts/rag_v2/strategy_metadata.py`
- 中文版 `demo/data_formatter.py`
- 中文版 `demo/app.py`

### 4.4 综合分析出现“未知官能团”和“研究者”

#### 根因

与上一问题部分相同，同时还有两个原因：

1. 聚合器以前只解析检索命中的局部片段，未读取完整 `summary.md`。
2. 作者缺失时引用模块会自动生成“研究者”等没有来源的占位词。

#### 修复

- 聚合器优先读取命中文献的完整摘要。
- 对完整内容执行策略识别。
- 学位论文、期刊和扩展文献分别生成引用。
- 没有作者时只显示方案名、文献名和证据编号，不再虚构“研究者”。
- `未报告` 也会进入策略补识别，例如识别为“苯乙烯含量调控策略”。

关键文件：

- 两个项目的 `scripts/synthesis/aggregator.py`
- 两个项目的 `scripts/synthesis/citation_validator.py`
- 两个项目的 `scripts/rag_v2/strategy_metadata.py`

### 4.5 对比表大量“数据不足”，综合评价却有信息

#### 原因说明

旧界面中的两个区域来源不同：

- 下方旧对比表只读取 `SampleSummary` 中少量固定结构化字段。
- 上方综合评价由 LLM 根据 RAG 证据片段生成，因此可能有定性文献证据，但没有旧表要求的标准数值字段。

这就是“表格数据不足、总结却有信息”的直接原因。总结内容来自实际检索证据包，并非无来源生成，但以前缺少清晰的可比性和来源展示。

#### 修复

新增“证据可比性矩阵”，每一行展示：

- 方案
- 证据维度
- 文献直接证据
- 允许的推断范围
- 文献、证据 ID 和页码

推断规则：

- 同指标、同单位、同材料体系和同测试条件时，允许数值比较。
- 条件不完整时，只允许候选方向。
- 单侧证据只描述该侧，不得推断另一侧。
- 局部冲突只影响对应指标。
- 不做总体优劣结论，除非存在直接可比证据。

额外修复了一个重要实体歧义：

- `白炭黑表面硅羟基` 不再被识别为 `羟基官能化 SSBR`。

指定的 `羟基官能化` 与 `环氧官能化` 对比现在得到：

- 覆盖率 `1/2`。
- 羟基侧显示“未找到该方案的合格证据”。
- ENR-51 等环氧证据只归入环氧侧。
- 环氧侧可输出有来源的定性说明。

关键文件：

- 两个项目的 `scripts/rag_v2/domain_ontology.py`
- 两个项目的 `scripts/rag_v2/evidence_fusion.py`
- 两个项目的 `scripts/rag_v2/graded_output.py`
- 两个项目的 `scripts/rag_v2/sufficiency.py`

### 4.6 配方设计只列“已检索到的可用证据”

#### 根因

旧的安全回退只列证据元数据，同时旧详情卡继续调用独立的确定性设计器，因此可能出现：

- 正文只列证据，不给实验方向。
- 详情卡仍显示无证据的官能团。
- 同一检索块继承多个查询标签后，四类覆盖率虚高。

#### 修复

配方输出现在会生成：

1. 结构改性候选。
2. 填料与偶联候选。
3. 性能筛选依据。
4. 机理与工艺边界。
5. 可执行的实验验证顺序。

安全边界：

- 精确官能化程度、填料用量和偶联剂比例必须有直接来源。
- 没有直接来源时显示“待实验确定”。
- 性能目标可显示“定性改善方向有文献证据，改善幅度待实验确定”。
- 详情卡必须与正文使用同一融合证据。
- 旧设计器给出的官能团若无法在融合证据中验证，会被删除或替换为待实验确定。

指定中文配方查询目前显示：

- 官能团类型：待实验确定。
- 官能化程度：待实验确定。
- 填料体系：白炭黑填料候选，用量和偶联剂比例待实验确定。
- 湿地抓地力和滚动阻力：定性方向有文献证据，幅度待实验确定。
- 包含完整实验落地顺序。

## 5. 证据分类与冲突规则

### 5.1 配方四类证据

| 类别 | 有效证据要求 |
|---|---|
| 结构改性 | 官能团、官能化、接枝、封端、试剂、程度或改性方法 |
| 填料偶联 | 白炭黑、炭黑、填料、偶联剂、硅烷、TESPT、用量或处理方式 |
| 性能指标 | 湿抓、滚阻、tan delta、Payne、拉伸、伸长率、硬度等 |
| 机理与工艺 | 相互作用、氢键、分散机理、混炼、硫化、加工条件等 |

查询标签和索引标签只能作为来源信息，不能单独证明类别成立。正文或结构化指标必须独立支持该类别。

### 5.2 数值冲突

冲突键已经按以下上下文划分：

```text
指标 + 方案 + 材料体系 + 配方标识 + 测试条件 + 规范单位 + 对照组
```

因此：

- 不同方案的数值不同不是冲突。
- 0 摄氏度和 60 摄氏度分开。
- 不同应变、填料份数和硫化条件分开。
- 可换算单位先规范化。
- 条件缺失时标记不可直接比较。
- 真正同上下文冲突不自动平均。

## 6. 英文项目公共崩溃修复

真实英文前端验收时，综合、对比和配方曾同时出现：

```text
'str' object has no attribute 'get'
```

根因是显示净化后的 Markdown 水平分隔线被质量评分器误识别为 YAML；`yaml.safe_load` 返回字符串后，代码继续调用 `.get()`。

已在英文版 `scripts/quality_scorer.py` 增加类型检查：只有字典类型才作为 YAML 元数据处理。

同时证据融合现在会在结构化字段证据之外保留同源定性上下文，避免问答只看到 Payne 数值而看不到同一文献块中的机理描述。

## 7. 索引和向量处理策略

用户明确要求复用已有向量，因此本轮没有执行全量向量重建。

实际执行命令：

```powershell
.\.venv\Scripts\python.exe scripts\build_rag_v2_indexes.py --skip-vector --force
```

中英文项目均只重建了：

- ingestion manifest
- field index
- lexical index

没有执行文献向量 upsert。服务启动日志也显示英文三套向量缓存均为 `already up to date`。

注意：正常用户查询仍需要对“本次查询文本”进行向量编码，这是检索必需步骤，不是重新处理知识库文献。

## 8. 测试和验收结果

### 8.1 自动测试

| 项目 | 结果 |
|---|---|
| 中文完整测试 | `118 passed` |
| 英文完整测试 | `74 passed` |
| 中文证据专项测试 | `21 passed` |
| 英文证据、质量和数据库专项测试 | `30 passed` |

运行命令：

```powershell
# 中文
cd E:\桌面\SSBR
.\.venv\Scripts\python.exe -m pytest -q

# 英文
cd 'E:\桌面\SSBR（英文版）'
.\.venv\Scripts\python.exe -m pytest -q
```

### 8.2 指定的八个前端流程

已通过真实 Gradio 页面或其正式前端 API 提交以下查询：

| 模块 | 中文 | 英文 | 结果 |
|---|---|---|---|
| 智能问答 | 改善白碳黑分散性 | Improve the dispersibility of white carbon black | 正常 |
| 综合分析 | 如何同时改善白碳黑分散性和湿地抓地力？ | How can both the dispersion of silica and the adhesion to wet surfaces be improved simultaneously? | 正常 |
| 对比分析 | 羟基官能化 vs 环氧官能化 | Hydroxyl functionalization vs Epoxy functionalization | 正常，单侧证据 1/2 |
| 配方设计 | 高湿地抓地力、低滚动阻力 | High wetland traction and low rolling resistance | 正常，证据约束候选方案 |

英文四个模块的最终输出均满足：

- 无 Python 错误。
- 无中文残留。
- 无 `unknown functional group`。
- 对比显示证据可比性矩阵。
- 配方显示实验顺序。

## 9. 本轮主要修改文件

### 9.1 中文项目

- `demo/app.py`
- `demo/data_formatter.py`
- `demo/database_app.py`
- `scripts/qa_engine.py`
- `scripts/rag_search.py`
- `scripts/kb_database.py`
- `scripts/quality_scorer.py`
- `scripts/rag_v2/domain_ontology.py`
- `scripts/rag_v2/evidence_fusion.py`
- `scripts/rag_v2/graded_output.py`
- `scripts/rag_v2/strategy_metadata.py`
- `scripts/rag_v2/sufficiency.py`
- `scripts/synthesis/aggregator.py`
- `scripts/synthesis/citation_validator.py`
- `tests/test_graded_evidence_policy.py`
- `tests/test_database_ingestion.py`

### 9.2 英文项目

- `demo/app.py`
- `demo/database_app.py`
- `scripts/qa_engine.py`
- `scripts/rag_search.py`
- `scripts/kb_database.py`
- `scripts/quality_scorer.py`
- `scripts/utils/display_language.py`
- `scripts/rag_v2/domain_ontology.py`
- `scripts/rag_v2/evidence_fusion.py`
- `scripts/rag_v2/graded_output.py`
- `scripts/rag_v2/strategy_metadata.py`
- `scripts/rag_v2/sufficiency.py`
- `scripts/synthesis/aggregator.py`
- `scripts/synthesis/citation_validator.py`
- `tests/test_graded_evidence_policy.py`
- `tests/test_database_ingestion.py`
- `tests/test_quality_remediation.py`

## 10. 新窗口工作时的重要注意事项

1. 当前工作区包含大量用户已有改动和生成数据，不要执行 `git reset --hard`、`git checkout --` 或批量回滚。
2. 不要为了语言纯度直接批量改写原始来源证据；英文项目采用“原始证据层 + 英文显示层”分离设计。
3. 不要全量重建已有文献向量；优先复用缓存。只改字段规则时使用 `--skip-vector`。
4. 羟基与环氧指定对比的 `1/2` 是当前知识库真实证据结果，不是功能故障。
5. `白炭黑表面硅羟基` 不能归类为羟基官能化聚合物。
6. 局部数据不足不能让整个模块报错，但也不能用 LLM 补造精确数值。
7. 配方详情卡和正文必须使用同一证据池，避免出现互相矛盾的推荐。
8. 英文数据库表格不能重新暴露带中文目录名的绝对路径。
9. 服务重启后先检查 `/status`，再进行前端验收。
10. 若改动检索、融合或充分性规则，必须同时运行中英文 `test_graded_evidence_policy.py`。

## 11. 建议的新窗口启动检查

```powershell
# 1. 检查服务
Invoke-RestMethod http://127.0.0.1:7870/status

# 2. 检查端口
Get-NetTCPConnection -State Listen |
  Where-Object { $_.LocalPort -in 7861, 7862, 7870 }

# 3. 中文专项测试
cd E:\桌面\SSBR
.\.venv\Scripts\python.exe -m pytest tests\test_graded_evidence_policy.py -q

# 4. 英文专项测试
cd 'E:\桌面\SSBR（英文版）'
.\.venv\Scripts\python.exe -m pytest tests\test_graded_evidence_policy.py -q
```

如果服务未运行：

```powershell
cd E:\桌面\SSBR
.\run_unified_app.ps1
```

## 12. 当前结论

截至本交接文档生成时：

- 中英文 SSBR 四个核心模块均可正常使用。
- 中文未知策略和虚构作者占位已经修复。
- 对比分析可以利用真实定性证据做有边界推断。
- 配方设计可以输出可追溯候选方向和实验顺序。
- 英文问答与数据库用户可见内容无中文残留。
- 上传归纳后台正常。
- 完整测试全部通过。
- 服务已经启动，可从统一入口继续使用。

## 13. 2026-07-13 证据展示与国际化收尾

本窗口在前述基础上继续完成了系统级证据展示、推荐依赖、置信度、对比规则、可读引用、双语动态内容、数据库显示和报告导出收尾。

最终验收记录见：

- `docs/SSBR_EVIDENCE_PRESENTATION_ACCEPTANCE_2026-07-13.md`

最新状态：

- 中文完整测试：143 passed。
- 英文完整测试：98 passed，退出码 0。
- 中英文四个核心真实流程通过。
- 中英文导出报告语言一致且无内部 ID。
- 英文四个页签可见内容无中文，Gradio 开发页脚已隐藏。
- 7870、7861、7862 与上传后台均正常。
- 文献向量未重建，继续复用已有缓存。
