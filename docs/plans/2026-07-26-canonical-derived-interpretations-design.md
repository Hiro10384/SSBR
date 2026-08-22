# 规范库专业解读文档与二级索引设计

**日期：** 2026-07-26  
**适用批次：** `20260723_unified_three_library_v1`  
**范围：** 期刊、学位论文、专利三库；中文与英文运行时

## 1. 目标与不变条件

每个已接收的规范文献包必须继续以论文/学位论文/专利为唯一实体，并在原有
`summary.md`、`summary_zh.md`、`summary_en.md`、`full_text.md` 和 `source.pdf`
基础上增加四类论文级专业解读：

- `mechanical.md`、`mechanical_zh.md`、`mechanical_en.md`
- `dsc.md`、`dsc_zh.md`、`dsc_en.md`
- `nmr.md`、`nmr_zh.md`、`nmr_en.md`
- `tem.md`、`tem_zh.md`、`tem_en.md`

基础文件名保留中文正文，兼容旧版文件约定；`*_zh.md` 是其逐字节一致的中文投影，
`*_en.md` 是结构和稳定数据一致、正文无中文的英文投影。

下列行为不得变化：

- 前端文档表格和详情仍只展示本地化 `summary_*.md`。
- 主检索仍以现有规范全文页级索引决定候选论文及其排序。
- 原 PDF、全文、摘要、可见 ID、三库数量和正式入库流程不被替换。
- 缺失解读文件不得解释成试验结果为零，也不得编造曲线或数值。

## 2. 旧版审计结论

旧版四个专业 Skill 以 `SSBR-xxx` 实验样本和 Excel 行为入口，同一论文可以拆成多个
样本；现行规范库以文献为入口，两者实体粒度不同。旧版文档可用于继承术语、测试
项目和输出组织方式，但不能直接复制到规范包，因为部分旧样本与正式论文存在历史
错配，且旧 Skill 允许对图像曲线进行人工估读。

新版只从当前包内 `full_text.md`、`record.json` 和 `summary_*.md` 取证。第一版不对
PDF 图片进行曲线数字化；只有正文或表格明确报告的数字才写入结构化结果。图像存在
但文本抽取不足时，状态为 `insufficient_evidence`，而不是推测数值。

## 3. Skill 组织方案

评估过三种方式：

1. 按“三库 × 四表征”创建 12 个 Skill：触发精确，但规则重复、维护时容易漂移。
2. 只创建一个巨型 Skill：维护集中，但四类专业规则和触发边界过宽。
3. 创建四个领域 Skill，加一个编排 Skill：领域规则独立，三库共用证据契约，由编排
   Skill 统一双语、占位、校验和发布。

采用方案 3：

- `ssbr-canonical-mechanical`
- `ssbr-canonical-dsc`
- `ssbr-canonical-nmr`
- `ssbr-canonical-tem`
- `ssbr-canonical-characterizations`

四个领域 Skill 均明确处理期刊、学位论文和专利，不再依赖旧 Excel、Zotero 或
`SSBR-xxx` 样本目录。编排 Skill 负责一次生成四类结果、双语投影和质量门禁。

## 4. 文档证据契约

每个文件使用 YAML front matter，核心字段如下：

```yaml
schema_version: 1
visible_id: Journal-008
internal_id: ...
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: ...
full_text_sha256: ...
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.0
pipeline_version: ssbr-derived-v1
evidence_count: 6
```

`availability` 只有三种取值：

- `available`：当前规范全文中存在足以支持解读的直接证据。
- `not_reported`：全文检索完成且没有发现该测试被报告。
- `insufficient_evidence`：发现测试/图表迹象，但抽取文本不足以形成可靠解读。

正文统一包含：

1. 文献身份与分析范围；
2. 方法/条件；
3. 结构化结果表；
4. 证据支持的专业解释；
5. 局限与不可外推范围；
6. 来源追溯表（`PDF_PAGE:n`、证据摘录和证据哈希）。

占位文件保留相同章节，明确检索范围和状态，不写伪数值、不把“未找到”写成
“论文证明不存在”。

## 5. 生成架构

采用“确定性证据候选 + 受约束模型解读 + 确定性校验”：

1. 按页解析 `full_text.md`。
2. 使用四类术语词典和邻近窗口筛选证据，保留页码和原文哈希。
3. 仅将候选证据、记录身份和摘要背景交给模型，一次返回四类结构化 JSON。
4. 校验返回内容：页码必须存在、证据摘录必须来自候选窗口、所有稳定数字/DOI/配方
   token 必须可追溯、未知字段必须为 `null`。
5. 确定性渲染中文文档，再生成结构等价英文投影；校验英文 CJK 为零、表格形状和
   稳定 token 与中文一致。
6. 模型不可用或单类结果校验失败时，该类降级成结构化
   `insufficient_evidence` 占位，绝不发布未经校验的内容。

批处理可恢复：每包保存输入哈希、模型、Skill 版本、状态和错误；输入与版本未变化时
跳过。发布前全部在临时目录完成，单包通过后才原子替换新增文件并更新 `record.json`。

## 6. 二级索引

主索引不加入衍生文档，避免占位文本改变论文召回和排序。新增独立只读 SQLite FTS5
二级索引：

```text
<batch>/indexes/derived/
  active.json
  generations/<generation-id>/
    derived_fts.sqlite3
    derived_manifest.json
```

索引只收录 `availability=available` 的文档；记录包含文献 ID、库、表征类型、语言、
章节、正文、来源页和哈希。`active.json` 原子切换，旧打开句柄可以完成当前查询。

运行时流程：

```text
用户问题
  -> 现有主索引检索与重排（保持不变）
  -> 得到候选文献 ID
  -> 识别 mechanical / DSC / NMR / TEM 意图
  -> 二级索引仅在候选 ID + 当前语言 + 对应表征内检索
  -> 将命中的专业证据追加为 generation context
  -> 生成答案；候选论文排序、标题和前端展示不变
```

若问题不涉及四类表征、二级索引不存在、没有可用命中或读取失败，运行时无条件回退到
原有摘要上下文。因此二级功能是增强项而不是主流程单点故障。

## 7. 质量门禁

前向测试使用 `Journal-008`，通过条件：

- 12 个衍生文件齐全，四个基础文件与 `*_zh.md` 相同。
- 四类状态均符合原文证据；每条证据页码在 `full_text.md` 存在。
- 不出现无来源数字；英文文件不含 CJK；中英文表格结构和稳定 token 一致。
- 每个可用解读至少包含方法、结果、解释、限制和来源追溯。
- 解读覆盖度和可追溯性不低于现有 `summary_zh.md`，且不复用旧样本错配数据。
- 二级索引能对 NMR、DSC、TEM 和力学查询返回 `Journal-008` 的对应类型。

前向测试通过后才批量处理其余 178 个包。

全库验收：

- 179 个正式包 × 12 个衍生文件全部存在。
- 基础中文别名一致率 100%，英文 CJK 计数为 0。
- 716 个“文献 × 表征”状态均合法，所有引用页码与证据哈希有效。
- 二级索引数量等于所有 `available` 本地化文档的可索引章节数量。
- 中英文相同查询保持相同候选文献 ID；深层证据语言随界面语言切换。
- 原有全量测试、规范包审计、主索引冷启动、前端中英文冒烟测试全部通过。

## 8. 未来正式入库

正式入库事务在生成本地化摘要后运行同一衍生文档管线。新包只有在 12 个文件和
`record.json` 资产清单校验通过后才发布；随后生成新的二级索引 generation 并原子
切换。二级索引刷新失败不撤销已经成功的正式文献入库，但任务状态必须明确标记
“正式库已更新、二级索引待重试”，并提供只重建二级索引的幂等操作。

