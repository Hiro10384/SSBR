# SSBR 中英文版本一致性验收报告

日期：2026-07-13  
范围：图 1—图 18、主应用四模块、统一入口、文献管理/入库页面、真实索引与自动化回归

## 1. 原始不一致根因

1. 7870 原先只是两个独立项目的 iframe 启动器；中英文子进程分别导入两套 `qa_engine`、`rag_search`、query expansion、Prompt、formatter 和配方逻辑。
2. 英文版使用自己的知识库与 Chroma 索引，中文版使用 journal/thesis/extended 三库，无法保证文档 ID、证据与排序一致。
3. 两套 `query_expansion.py` 和 Prompt 独立演化；相同 planner 文件仍会因依赖不同而产生不同子查询。
4. `white carbon black`、白碳黑、`adhesion to wet surfaces`、`wetland traction`、羟基/环氧等没有先映射为同一标准枚举。
5. 短别名 `Tg` 原先采用紧凑子串匹配，会跨越 `wet grip` 的词边界误命中；无显式 task hint 时英文 `Compare` 也未被识别为 comparison。
6. 中文问答路径有硬编码 `locale="zh"`，英文路径维护另一套 Prompt/后处理，证据充分性与输出结构可能分叉。
7. LLM 默认 temperature=0.3，top_p 未统一，缓存键可能包含原始语言文本。
8. 智能问答结果区曾分别使用中文六列/卡片和英文五列表；综合、对比、配方的第二输出区也不一致。
9. 两个数据库页面的上传归纳流程不同：中文具备后台任务、校验、入库和索引重试，英文仅有简化草稿流程。
10. Windows Chroma 的 HNSW reader 在英文 sibling 进程收到含中文目录的绝对路径时无法重开索引；中文进程因路径位于 cwd 下自动转为相对路径而正常。

## 2. 修改文件

规范项目：

- `scripts/rag_v2/bilingual.py`
- `scripts/qa_engine.py`
- `scripts/answer_generator.py`
- `scripts/utils/llm_client.py`
- `scripts/utils/prompt_templates.py`
- `scripts/utils/question_rewriter.py`
- `scripts/utils/vector_store.py`
- `demo/ui_contract.py`
- `demo/unified_app.py`
- `demo/app.py`
- `demo/data_formatter.py`
- `demo/database_app.py`
- `.env.example`

英文薄壳：

- `E:/桌面/SSBR（英文版）/demo/app.py`

测试与文档：

- `tests/test_bilingual_semantic_parity.py`
- `tests/test_bilingual_result_contract.py`
- `tests/test_bilingual_ui_contract.py`
- `tests/test_bilingual_runtime_isolation.py`
- `docs/SSBR_BILINGUAL_FUNCTION_MATRIX_2026-07-13.md`
- `docs/plans/2026-07-13-bilingual-version-parity-design.md`
- `docs/plans/2026-07-13-bilingual-version-parity-implementation.md`
- `evaluation/bilingual_parity_20260713.md`

## 3. 功能对照

完整矩阵见 `docs/SSBR_BILINGUAL_FUNCTION_MATRIX_2026-07-13.md`。主应用两端现有相同的四页签、智能回答、仅检索、详情、四类导出、空/错/加载状态。数据库两端均使用规范 `demo/database_app.py`，暴露同一组 18 个端点，并共享文档查询、上传任务、草稿保存、校验、入库和索引重试状态机。

历史记录和独立设置页在两个版本中均不存在，因此没有单边功能。

## 4. 页面与组件复用

- 主应用共享 `demo/ui_contract.py` 的 CSS token、组件 ID 与表格列合同。
- 相同 viewport 下两端均为 4 个页签、22 个按钮、1440px 主宽；控件高度 42px、卡片 padding 20px、移动断点 760px。
- 智能问答/仅检索统一为五列结果表；对比统一六列；配方/综合统一五列证据边界表。
- 英文数据库入口直接导入规范数据库组件，只在组件标签和回调输出处本地化。
- 数据库组件的 Gradio 国际化配置在 FastAPI 挂载层显式保留，并统一关闭框架页脚；中文浏览器环境下实测英文页的上传提示、表头、状态和辅助文本均为英文。
- 文献详情以 canonical `sample_id` 关联；英文优先读取相同 ID 的英文摘要，不生成新文献 ID。

## 5. 查询标准化位置

`scripts/rag_v2/bilingual.py` 定义 `CanonicalQuery` 与 `canonicalize_query()`。已覆盖：

- 白炭黑、白碳黑、white carbon black、silica → `silica`
- 白炭黑分散/分散性/dispersibility → `improve_dispersion`
- 湿地抓地力、wet grip、wet traction、wetland traction、adhesion to wet surfaces → `wet_grip`
- 滚动阻力 → `rolling_resistance`
- 羟基/环氧官能化及其英文变体 → 标准 functionalization 枚举
- Payne effect、玻璃化转变温度/Tg → 标准性能字段

规范对象先生成唯一 `retrieval_query` 和 `semantic_key`，再进入 planner、rewriter、embedding 与 cache。

## 6. 检索参数统一

- 两端导入同一规范 `RAGSearchEngine` 与 RAG v2 workflow。
- 实际加载同一物理索引：journal 2804、thesis 13942、extended 3651 条向量。
- embedding 均为 DashScope `text-embedding-v4`。
- top-k、candidate pool、field/lexical/dense 路由、rerank 开关、evidence fusion、充分性和置信度均来自同一配置。
- `_chroma_client_path()` 在 Windows 同盘 sibling 目录间统一生成相对路径，避免英文进程因 CJK 绝对路径无法加载同一 HNSW。

## 7. Prompt 与确定性

- 英文薄壳不再导入英文项目的独立 Prompt；所有模块使用规范 Prompt 与 evidence-bound system instruction。
- locale 只追加输出语言要求，不改变检索、证据或推荐规则。
- temperature=0、top_p=1；`.env.example` 提供 seed=20260713（供应商支持时使用）。
- 四模块最终用户结果均由共享 evidence pool 和 graded-output renderer 形成；LLM 不再决定文献、数值、推荐顺序或证据边界。

## 8. 结构化结果 schema

版本：`ssbr-bilingual-result-v1`

字段：

`query_concept`、`retrieved_documents`、`evidence_items`、`recommendations`、`comparison_rows`、`formulation`、`confidence`、`limitations`、`citations`、`table_schema`、`parity_fingerprint`。

指纹只覆盖语言无关数据，排除本地化标题、解释段落和 UI 文案。

## 9. 图 1—图 18 对照结论

| 图组 | 模块 | 结论 |
|---|---|---|
| 图 1—8 | 智能问答—AI 回答与详情 | 同一 canonical query、Top‑5 文档、证据池、置信度与五列表；答案只做 locale 渲染 |
| 图 9—10 | 仅检索推荐 | 文档 ID、顺序和分数逐项相同；详情指向同一 sample ID |
| 图 11、13 | 综合分析 | `adhesion to wet surfaces` 正确归一为 wet grip；推荐、证据等级、限制与表格 schema 相同 |
| 图 12、14—15 | 对比分析 | 羟基/环氧统一枚举；两侧证据、单侧不可比规则、六列表格和结论一致 |
| 图 16—18 | 配方设计 | wetland traction 归一为 wet grip；候选、证据、实验边界、风险与五列表格一致 |

## 10. 四组问题修复前后 diff

修复前：

```text
runtime: zh core != en core
index: zh journal/thesis/extended != en translated/direct-English indexes
query: raw localized text -> different expansion/plans
QA table: zh 6 columns/cards != en 5 columns
comparison/formula: independent prompts and renderers
result contract: absent
```

修复后真实索引比较：

```text
answer         equal=true  fingerprint=2ae8ac33c91e02b05955c092f80b2c9fd71977dbfb9d3215d24078542187c8dc
synthesize     equal=true  fingerprint=8e47ec75225c7c1af918226ce18c97af88c58f3cd6cb8ec815c289af383a99c3
compare        equal=true  fingerprint=7ae85c5dc12da25d7e55e333ec48611dbf78c5e2be2feb168216e539bbe2400b
design_formula equal=true  fingerprint=3b86571a64350edf081d7f9f28f000a4b7e78fb01dc2cf53a815125f54e33744
```

“改善白炭黑分散性”/“Improve the dispersibility of white carbon black”真实 Top‑5：

```text
extended::EXT-AAFF0D3EE75A  0.04387169
extended::EXT-D3542CB6ACCD  0.03904601
extended::EXT-D3542CB6ACCD  0.03657428
extended::EXT-DF18C556E340  0.03514071
thesis::THESIS-B2258B52F3F4 0.03395252
```

其余湿抓/滚阻、羟基/环氧、配方三组的真实 Top‑5 ID、顺序与 8 位分数也均逐项相等。

## 11. 自动化与实测结果

- 新增双语语义、结果合同、UI/API、运行路径与确定性测试。
- 中文规范项目：173 passed。
- 英文项目：99 passed，另有 6 subtests passed。
- 双语专项回归：31 passed。
- 四模块真实 Gradio API：中文与英文 8 次调用全部成功，无 unavailable/error 返回。
- 主应用 API 两端端点集合相同；数据库 API 两端 18 个端点相同。
- 浏览器在 1280px 实测主应用结构、宽度、控件数量和视觉布局一致。

## 12. 尚未完全对齐的内容

- Gradio iframe 在语言切换时会重新创建另一 locale 的前端组件状态，因此“当前已展开的折叠区/滚动位置”不会跨语言保留；底层查询、索引和结果算法不变。若要求无刷新地保留像素级前端状态，需要后续将两个 locale 合并为单一 Gradio DOM，而不是两个本地化薄壳。
- 文献正文/原始标题可能保持来源语言；这是同一 document ID 的原文展示，不是界面字段或结论的语言泄漏。
- FastAPI `on_event` 有弃用警告，但不影响功能与一致性。

## 13. 最终回归

中文版 173/173 通过；英文版 99/99 通过，6 个 subtests 通过。统一服务状态显示 zh/en 子应用均 running，数据库本地 fallback worker ready。

## 14. 四模块底层一致性结论

- 智能问答：已实现。
- 综合分析：已实现。
- 对比分析：已实现。
- 配方设计：已实现。

四模块现均由同一 canonical query、同一物理知识库/索引、同一检索和证据规则、同一结构化结果合同驱动；中英文差异限制在最终本地化表达。
