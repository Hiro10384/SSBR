# SSBR 三文献库迁移设计

日期：2026-07-13

## 目标与已确认现状

本迁移把当前按 `journal / thesis / extended` 分散维护的 Markdown 文档包、Chroma 集合、SQLite 检索索引和双语副本，重构为唯一规范数据源：期刊文献库、中文学位论文库、英文学位论文库。中英文界面只负责本地化显示，文献记录、内部主键、可见 ID、证据片段和索引完全共用。

迁移前盘点确认：中文侧有 68 个期刊 `summary.md` 包、79 个 Thesis 包、51 个 Extended 包；三套 Chroma 分别含 2,804、13,942、3,651 个向量。现有索引错误包含 `TEMPLATE`、`INDEX.md`，且部分元数据已乱码。19 个 Extended 学位论文与 Thesis 具有相同 SHA-256；若干 Extended 期刊记录与期刊样本具有相同 DOI。附件图 2 所示英文博士论文 `THESIS-201642CB237B` 的原 PDF 为英文，但旧摘要元数据标记为 `zh-CN`。英文项目没有独立期刊和扩展 Chroma 目录，仅有一套与中文计数不同的 Thesis 集合。PostgreSQL 当前是 `SQL_ASCII`，只保存上传任务状态，不适合作为新的中文规范注册表。

## 方案比较

采用“规范注册表 + 单份文档包 + 临时三库 + 活动批次指针”。新建 UTF-8 PostgreSQL 数据库保存稳定记录、旧 ID 别名、资源、证据关系、质量报告和迁移批次；规范文档包只存于中文项目的 `knowledge_base`，两个 locale 读取同一活动批次。三套新 Chroma 集合和全文索引也归属该批次。全部验收通过后只原子替换活动指针，不改写原目录。

不采用原地逐条改名：它会让旧外键、引用、缓存和向量 metadata 在迁移期间处于混合状态。也不采用在中英文项目分别生成三库：这会继续制造 ID、数量和分类漂移。暂不把 PDF 二进制写入数据库；数据库保存哈希和可追溯路径，文件快照负责二进制回滚，避免无必要扩大数据库体积。

## 数据模型与编号

`document_records` 使用不可变 UUID 主键；`visible_id` 按库分别为 `Journal-NNN`、`CN_Thesis-NNN`、`EN_Thesis-NNN`。初次编号在去重、分类和质量验收后，按年份、标准化标题、原稳定 ID 排序生成；以后仅从各库最大序号递增。`document_aliases` 保存所有旧 ID、旧来源类型和旧链接映射。`document_assets` 保存 PDF、图片、表格和公式资源的哈希、页码、图题及质量状态；`document_evidence` 保存片段 ID、页码、章节和源定位；`migration_batches` 保存快照、状态、计数和回滚信息。

正式状态仅允许 `pending_review / accepted / rejected / quarantined`；普通检索只读取 `accepted`。库枚举仅允许 `journal / cn_thesis / en_thesis`，文献类型与库有数据库 CHECK 约束。原 `extended` 只能作为迁移来源，不能成为活动库。

## 质量、分类与去重

分类依据原 PDF 或原始提取文本，而非翻译后的摘要或文件名。学位论文通过正文主要语言、摘要/章节语言、学位页和元数据判定；期刊以 DOI、期刊题录和原文为准。去重优先级为源文件 SHA-256、规范 DOI、标准化标题+作者+年份；合并时保留质量最高原文件和全部旧 ID 别名。

质量验收检查文件可读性、元数据完整度、替换字符/乱码、正文长度与页序、双栏交叉、表格/公式破坏、图片尺寸/空白/黑块/模糊/拉伸、页码可追溯和重复性。优先使用 PDF 文本层；仅对无文本层页面 OCR。无法可靠修复或没有合格原文的记录进入隔离 CSV，不进入正式目录和索引。重新提取结果先写入批次 staging，不覆盖旧文档。

## 索引、切换与回滚

索引器从规范注册表和活动批次文档包生成三套 Chroma 集合、一个共享全文/字段索引和证据 metadata。索引只接收 `accepted` 文献，排除 `INDEX.md`、模板、迁移日志和内部错误文本。片段 metadata 至少包含内部 UUID、可见 ID、库、类型、原文语言、作者、年份、页码、章节、片段序号和源定位。

切换前依次验证注册表约束、文档质量、向量数量、别名解析、悬空引用、双语 ID 集合、核心 RAG 功能和真实页面。通过后原子更新 `knowledge_base/active_batch.json`；失败时恢复旧指针和旧数据库 URL。迁移前原文件、索引、配置及 PostgreSQL dump 已保存在 `.cache/migration_snapshots/20260713_212913_three_library_pre_migration`，不执行物理删除。

