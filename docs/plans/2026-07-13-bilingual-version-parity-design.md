# SSBR 双语版本一致性设计

日期：2026-07-13

## 目标

同一语义的中文或英文请求必须先转换成同一个语言无关查询对象，再进入同一个检索、重排、证据融合、充分性判断和推荐流程。界面语言只能影响最终标签、说明文本、文献显示文本和报告语言，不能改变文献 ID、证据 ID、排序、数值、等级、置信度、结论或表格 schema。

## 已确认的根因

1. `demo/unified_app.py` 目前只是 iframe 启动器；中文进程执行 `E:/桌面/SSBR` 的代码，英文进程执行 `E:/桌面/SSBR（英文版）` 的另一套代码。
2. 两项目的 `demo/app.py`、`scripts/qa_engine.py`、`scripts/rag_search.py`、`scripts/utils/query_expansion.py`、Prompt 和综合/对比/配方生成器均独立演化，文件规模、默认参数、查询扩展和展示 schema 明显不同。
3. 两套检索器使用不同知识库目录和不同索引实现；即使输入语义相同，也不能保证文献集合、证据片段和排序一致。
4. `rag_v2/query_planner.py` 虽然已经相同，但它导入了两个不同的 `utils/query_expansion.py`，所以规划器入口仍然受界面语言影响。
5. 中文核心路径在多个位置硬编码 `locale="zh"`，英文核心路径则维护独立 Prompt 和渲染分支，导致结论和表格不只存在语言差异。
6. LLM 默认 temperature 为 0.3，且 `top_p` 没有统一配置；缓存键仍可包含原始语言文本。

## 方案选择

### 采用：规范运行时 + 本地化薄壳

中文项目作为唯一规范运行时代码和唯一检索索引。统一启动器为中英文进程注入同一个 canonical root、相同检索参数和不同 `SSBR_LOCALE`。英文界面继续负责英文标签和同 ID 英文文献展示，但 QA、综合、对比和配方全部调用规范运行时。英文项目中的旧核心模块不再由统一入口执行。

查询首先由 `CanonicalQuery` 解析成稳定概念，例如 filler=`silica`、task=`improve_dispersion`、target_properties=`wet_grip`。查询扩展、规划器、embedding cache key、结果 cache key 和结构化 parity key 均使用 canonical query，不再使用原始中文/英文字符串。

### 未采用：继续同步两套核心文件

机械复制可以短期减少 diff，但两套代码仍会再次漂移，也无法天然保证使用同一索引，因此不符合长期一致性目标。

### 未采用：针对四组测试题缓存固定结果

该方式违反任务约束，也不能覆盖任意等价表达。

## 数据流

```text
中文/英文输入
  -> CanonicalQuery（语言无关概念、实体、任务、属性）
  -> 统一 query expansion / planner / cache key
  -> 唯一知识库与唯一检索参数
  -> 唯一 evidence fusion / sufficiency / confidence
  -> BilingualResultContract（语言无关 JSON）
  -> zh/en 本地化渲染与同 ID 文献显示
```

## 结构化结果合同

统一结果至少包含：`query_concept`、`retrieved_documents`、`evidence_items`、`recommendations`、`comparison_rows`、`formulation`、`confidence`、`limitations`、`citations`、`table_schema` 和 `parity_fingerprint`。指纹排除自然语言解释，仅覆盖需要在双语版本中完全相同的字段。

## 界面合同

两种 locale 使用同一功能 ID、输入 ID、按钮 ID、结果区块 ID、表格列 ID、CSS token 和响应式断点。允许标签长度引起自动换行，但禁止 locale 专属列、区块或布局宽度。语言切换由统一入口保留当前 workspace 和结果 key。

## 错误处理与安全边界

- 规范化失败时保留安全清洗后的原始词，但仍走同一检索器，不切换另一条语言专属链路。
- 单侧证据、条件不一致和证据不足由共享充分性规则决定。
- LLM 只负责按 locale 表述已经形成的结构化结论；不得重新计算推荐或数值。
- 关键生成参数固定为 temperature=0、top_p=1，并配置稳定 seed（供应商支持时）。

## 验证

测试直接比较中英文等价查询的 canonical object、规划器 subqueries、文献/证据 ID 顺序、推荐、对比行、配方、置信度、schema 和 parity fingerprint。另以静态 UI 合同测试、语言纯净性测试、重复运行测试和四模块真实请求完成验收。
