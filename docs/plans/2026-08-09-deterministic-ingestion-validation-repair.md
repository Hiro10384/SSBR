# Deterministic Ingestion Validation Repair Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 在不放宽事实、语言或双语一致性门禁的前提下，确定性修复期刊上传归纳中的材料牌号误判、稳定证据令牌被翻译改写、以及双语标题/作者英文投影失败三类缺陷，并证明批量上传、中英文展示、正式库与既有功能没有回归。

**Architecture:** 保留现有“中文结构化归纳 → 双语投影 → 严格校验 → 草稿 → 人工确认入库”的主链路，只在两个共享规范模块中加入三个可逆、可测试的确定性层：代码型材料/样本标识分类、翻译前证据令牌锁定与翻译后原值恢复、以及中英混排元数据中的原生英文别名解析。所有新处理完成后仍执行原有 CJK、稳定令牌、Markdown 结构和草稿校验；任何无法确定恢复的情况继续失败关闭。

**Tech Stack:** Python 3.11、pytest、PyYAML、PostgreSQL 16、现有 Gradio/FastAPI 统一入口与期刊归纳流水线。

---

## 1. 研究范围与不可破坏约束

- 仅修改 `scripts/literature_ingestion.py`、`scripts/bilingual_summary.py` 及直接对应测试；如运行验收发现前端无法显示精确错误，另立任务处理，不在本轮扩张范围。
- 中文端和英文端继续共用 `SSBR_CANONICAL_PROJECT_ROOT=E:\桌面\SSBR` 下的规范代码；不修改英文旧目录的独立副本。
- 不改变 DOI、SHA-256、ID、数值、正负号、百分比、单位、表格形状和 Markdown 标题层级的严格门禁。
- 不把英文残留直接删除，不把 `+5%` 与 `5%` 视为等价，不把任意含数字的英文短语当成材料牌号。
- 不自动提交三篇测试文献到正式库。真实验收只要求达到 `draft_ready` 并生成通过校验的 `summary_zh.md`、`summary_en.md`；正式提交仍由用户审核确认。
- 保留当前脏工作区，不 reset、clean、checkout 或覆盖无关文件。

## 2. 失败证据与基线

### 2.1 原始批次

- 批次：`batch_20260809085304_2045a80877a2`。
- `polymers-16-03212-v2.pdf`：`performance_rows[9].metric=SSBR 3402`、`performance_rows[10].metric=BR CB24` 被误判为未翻译英文。
- `polymers-17-01437.pdf`：英文投影把 `+5%` 改成 `5%`，稳定令牌校验正确拦截。
- `polymers-18-00348.pdf`：中文题名后已经括注完整英文原题，但英文元数据投影仍依赖一次模型翻译，输出残留中文后被拦截。
- 单篇重试仍出现上述类别中的失败，证明根因不是三文件批量调度。

### 2.2 运行与数据基线

- 统一入口 `7870`、中文 `7861`、英文 `7862` 当前就绪。
- Worker 处于 `local_fallback`，但任务能够经过 extracting、summarizing、validating；Redis 缺失不是本轮根因。
- 正式库当前 accepted 记录为 179：journal 76、thesis 77、patent 26。
- 活动索引 generation 为 `gen-20260726111150-90f3bc92`。
- 本轮改动前专项基线：`tests/test_bilingual_summary.py`、`tests/test_ingestion_language_contract.py`、`tests/test_database_ingestion.py` 共 69 passed。

## 3. 方案比较与选择

### 方案 A：放宽校验或把近似值视为等价

- 做法：允许代码型英文、忽略正号差异、英文标题只检查中文比例。
- 优点：改动最小、表面通过率高。
- 缺点：会让 `+5%` 和 `5%`、负值和正值等事实差异进入正式库；违反交接文档的事实门禁。
- 结论：拒绝。

### 方案 B：增加模型重试和术语词典

- 做法：扩大中文映射表，并对标题/证据错误多调用几轮模型。
- 优点：与现有结构接近。
- 缺点：不能保证模型保留符号；词典会随材料牌号增长；重试结果仍不稳定且成本更高。
- 结论：只保留现有有限重试作为兜底，不作为根因修复。

### 方案 C：确定性分类、令牌锁定与原生别名解析（采用）

- 材料牌号：只接受“已知聚合物/材料缩写前缀 + 含数字的有限代码片段”，例如 `SSBR 3402`、`BR CB24`；普通英文指标 `Tensile Strength` 仍必须翻译。
- 证据令牌：按非重叠 span 提取 DOI、可见 ID、SHA、测量值和独立数字，替换为唯一占位符后再翻译；翻译后要求每个占位符恰好出现一次并恢复原始大小写和正负号，之后继续运行原稳定令牌集合校验。
- 英文元数据：若中英混排标题/作者中存在足够长、无 CJK 的括号英文别名，则直接采用该原生英文文本；短缩写如 `(SSBR)` 不得被误认成完整标题。没有可靠别名时仍调用本地化模型，结果含中文则继续失败。
- 结论：修复是可解释、可重复、失败关闭的，不降低现有质量标准。

## 4. 实施任务

### Task 1: 为三类真实缺陷添加失败测试

**Files:**

- Modify: `tests/test_ingestion_language_contract.py`
- Modify: `tests/test_bilingual_summary.py`

**Step 1: 添加材料牌号测试**

- 构造包含足够中文叙述、且性能指标分别为 `SSBR 3402`、`BR CB24` 的 facts。
- 断言 `_journal_untranslated_paths()` 不返回这两个路径，且 `_ensure_chinese_journal_facts()` 不调用模型。
- 同时构造 `Tensile Strength`，断言仍触发 `performance_rows[...].metric`，防止分类规则过宽。

**Step 2: 添加带符号测量值端到端测试**

- 中文源正文包含重复 `+5%`、负值、温度、phr、DOI。
- 假本地化器尝试执行 `.replace("+5%", "5%")`。
- 断言生成的中英文摘要仍逐次保留原始 `+5%`，且 `stable_tokens_preserved=True`。
- 增加删除占位符的恶意/异常本地化器，断言仍抛出 `BilingualSummaryError`，证明没有放宽门禁。

**Step 3: 添加英文别名测试**

- 使用真实失败标题的缩小样本：`中文题名（Preparation of ... Composites）`。
- 断言英文标题直接取括号内完整英文原题，并且标题翻译器无需处理该字段。
- 使用 `中文题名（SSBR）` 作为反例，断言短缩写不会被当成英文标题，未翻译输出仍被 CJK 门禁拦截。

**Step 4: 运行测试确认先失败**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_bilingual_summary.py tests\test_ingestion_language_contract.py -q
```

Expected: 新增测试因缺少确定性规则而失败，原有测试保持通过。

### Task 2: 修复材料牌号的中文门禁误判

**Files:**

- Modify: `scripts/literature_ingestion.py`
- Test: `tests/test_ingestion_language_contract.py`

**Step 1: 新增私有分类函数**

- 规范化空白。
- 必须包含数字。
- 必须由有限数量的代码 token 组成。
- 首 token 必须是受控的橡胶/聚合物材料缩写，例如 SSBR、SBR、BR、NR、IR、ESBR、ENR、NBR。
- 后续 token 只能由字母、数字、斜杠、点、正负号等代码字符组成。

**Step 2: 接入 `is_untranslated`**

- 在普通英文自然语言判定前豁免通过分类函数的代码值。
- 保留现有专有缩写和固定中文标签映射。

**Step 3: 运行专项测试**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_ingestion_language_contract.py tests\test_database_ingestion.py -q
```

Expected: 材料牌号不再触发修复，普通英文指标仍被拒绝。

### Task 3: 实现可逆的稳定证据令牌保护

**Files:**

- Modify: `scripts/bilingual_summary.py`
- Test: `tests/test_bilingual_summary.py`

**Step 1: 统一稳定令牌 span 提取**

- 先匹配 DOI、ID、SHA、测量值，再匹配不与前述范围重叠的独立数字。
- `_stable_tokens()` 与保护逻辑复用同一 span 语义，避免校验和保护的口径漂移。

**Step 2: 翻译前保护**

- 对每个 occurrence 分配唯一 ASCII 占位符。
- 保存 `placeholder -> 原始精确文本` 映射，不小写、不归一化符号。
- 仅对确实需要跨语言翻译的正文执行；源语言侧保持原文。

**Step 3: 翻译后恢复**

- 每个占位符必须恰好出现一次。
- 缺失、重复或新增保护标记立即抛出明确错误。
- 恢复后继续执行原有 CJK、稳定 token Counter、结构签名校验。

**Step 4: 更新旧测试语义**

- 原“翻译器把 `21.2 MPa` 删除后必须失败”的测试改为“保护层阻止删除并恢复原值”。
- 新增“翻译器删除保护占位符仍失败”的测试，保持失败关闭覆盖。

**Step 5: 运行专项测试**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_bilingual_summary.py -q
```

Expected: 全部通过，且 `+5%` 在中英文两侧计数和符号完全一致。

### Task 4: 确定性解析中英混排标题/作者

**Files:**

- Modify: `scripts/bilingual_summary.py`
- Test: `tests/test_bilingual_summary.py`

**Step 1: 新增英文别名解析器**

- 同时支持 ASCII/全角括号。
- 候选不得含 CJK。
- 候选必须达到最小拉丁字母数和词数；短缩写、单位、年份、样本号不合格。
- 多候选时选择信息量最大的合格项，并规范化空白及英文标点。

**Step 2: 接入标量本地化**

- `target_language=en` 时先尝试原生英文别名。
- 模型输出若仍是中英混排，再尝试从输出中解析完整英文别名。
- 无可靠别名且仍含中文时保持原异常，不删除中文、不伪造英文。

**Step 3: 运行专项测试**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_bilingual_summary.py tests\test_ingestion_language_contract.py -q
```

Expected: 真实标题模式通过，纯中文未翻译和短缩写反例仍失败。

### Task 5: 代码级集成与批量回归

**Files:**

- Verify only; no production data edits.

**Step 1: 运行归纳与批量专项**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_bilingual_summary.py tests\test_ingestion_language_contract.py tests\test_database_ingestion.py tests\test_ingestion_v2.py tests\test_ingestion_batch.py tests\test_bilingual_runtime_isolation.py tests\test_bilingual_ui_contract.py -q
```

Expected: 全部通过；1–5 文件批量、独立任务状态、统一提交条件和中英文运行隔离不回归。

**Step 2: 运行全量测试**

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -q
```

Expected: 全量通过；若出现与本次无关的既有失败，必须单独证明基线并报告，不能隐藏。

### Task 6: 用三篇真实 PDF 复跑

**Files/Data:**

- Read: `storage/ingestion/uploads/9d/9d22...b7c3b.pdf`
- Read: `storage/ingestion/uploads/09/0970...e02d4.pdf`
- Read: `storage/ingestion/uploads/a1/a143...c48b.pdf`
- Create: 新的 PostgreSQL ingestion job/event/draft 记录及 `.cache/kb_drafts` 工作产物。

**Step 1: 重启统一服务树**

- 重启前查询 PostgreSQL，确认 queued/running 为 0。
- 使用现有统一启动脚本重启，避免单独启动英文旧目录。
- 校验 `/status` 中 zh/en endpoint_ready 与 worker ready。

**Step 2: 提交一个三文件中文审阅批次**

- target_kb=`journal`、review_locale=`zh`、allow_duplicate=`false`。
- 保持三个独立 job 和一个 batch ID。

**Step 3: 等待终态并审计**

- 三个任务都必须达到 `draft_ready`，不得只接受“错误类型改变”。
- 检查 `ingestion_events` 完整经过 extracting、summarizing、validating。
- 检查每个 draft 均有 `summary.md`、`summary_zh.md`、`summary_en.md`、`bilingual_projection.json`。
- 英文正文 CJK 计数为 0；中英文稳定令牌 Counter 与源摘要一致；标题、DOI、年份、PDF SHA 和结构一致。

**Step 4: 不做正式提交**

- `ingestion_commits` 对新任务仍为 0。
- accepted 文档计数仍为 179，active generation 仍为 `gen-20260726111150-90f3bc92`。

### Task 7: 运行态与其他功能验收

**Step 1: 中英文数据库入口**

- 访问 `/database?lang=zh` 与 `/database?lang=en`，确认 HTTP 200。
- 验证文档列表仍可加载，正式记录数不变。

**Step 2: 只读功能冒烟**

- 运行项目现有 smoke/contract tests，覆盖文档库、检索、问答引用、推荐/对比展示所依赖的共享模块。
- 检查 zh/en 日志在重启后没有新的 Traceback、数据库连接异常或索引 generation 错误。

**Step 3: 数据与索引一致性**

- 再查 PostgreSQL accepted 分库计数。
- 再读 `active_batch.json`；因为没有正式提交，generation 和正式文档数必须保持不变。

## 5. Definition of Done

- 三个原始失败 PDF 在同一三文件批次中全部达到 `draft_ready`。
- `SSBR 3402`、`BR CB24` 保持原材料牌号，不触发中文误判；普通英文指标仍不能通过。
- `+5%`、负值、单位、DOI、ID、SHA 在中英文投影中逐 occurrence 精确保留；任何保护标记丢失仍失败。
- 英文版从可靠中英混排标题中取得完整英文原题；纯中文未翻译输出仍失败。
- 双语摘要、结构签名、CJK 门禁和稳定令牌门禁全部通过。
- 专项测试、批量/双语集成测试、全量测试全部通过。
- 7870、中文数据库、英文数据库恢复运行；正式库 accepted 计数和 active generation 未改变。
- 最终复盘列出根因、方案、测试数、真实任务结果、未修改范围及剩余风险。

## 6. 回滚策略

- 代码回滚只涉及本计划列出的两个脚本与两个测试文件；不得使用仓库级 reset。
- 新真实验收任务若失败，保留事件和草稿产物用于审计，不自动删除。
- 本轮不提交正式文献，因此无需回滚正式 package 或索引 generation。
- 如果服务重启异常，使用统一启动器恢复旧进程映射，不直接启动英文旧工程。
