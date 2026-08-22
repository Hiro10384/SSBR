# ADR-0001：采用单一 UTF-8 规范注册表和批次化三文献库

## 状态

Accepted

## 背景

SSBR 当前以两个独立项目、三类旧目录和多套 Chroma/SQLite 索引维护文献。已确认存在双语数量漂移、英文论文误标中文、相同 SHA/DOI 重复、内部索引文件进入向量库、旧 ID 与引用耦合以及 PostgreSQL `SQL_ASCII` 编码问题。迁移必须满足零原文丢失、可回滚、引用可追溯、普通用户只见三类正式库，并在约 200 篇文献和约 2 万证据片段规模下保持当前单机运行复杂度。

非功能要求：迁移 RPO 为 0（迁移前物理快照与数据库 dump），失败回滚时间不超过一个服务重启周期；批次构建不污染活动数据；文档列表和检索不因 locale 改变身份或排序；敏感配置不进入用户页面或报告；不引入额外常驻服务。

## 决策

1. 保持现有 Python/Gradio 模块化单体，不拆分微服务。
2. 创建 UTF-8 PostgreSQL 规范注册表，保存不可变内部 UUID、用户可见 ID、库/类型/语言、质量状态、旧 ID 别名、资源、证据和迁移批次。
3. PDF、完整文本、图片、表格和公式继续保存在单份规范文档包中，数据库保存哈希和定位信息。
4. 正式库枚举仅为 `journal`、`cn_thesis`、`en_thesis`；普通检索只读取 `accepted`。
5. 每次迁移在独立 staging 批次构建文档和索引，使用 PostgreSQL advisory lock 防止并发迁移；外部提取和 embedding 在事务外完成，最终注册与切换使用短事务。
6. 中英文进程读取同一个活动批次指针、同一个规范注册表和同一组三套索引，locale 只控制标签与说明。
7. 原目录和旧索引不做物理删除，作为回滚源；旧 ID 通过别名解析。

```mermaid
flowchart LR
    A["原 PDF / 旧文档包 / 旧索引"] --> B["只读盘点与质量审计"]
    B --> C["迁移批次 staging"]
    C --> D["UTF-8 PostgreSQL 规范注册表"]
    C --> E["journal / cn_thesis / en_thesis 文档包"]
    E --> F["三套 Chroma + 共享全文索引"]
    D --> G["统一中文/英文运行时"]
    F --> G
    H["active_batch.json"] --> G
```

## 后果

### 正面

- 数据库约束可阻止错误库值、重复 ID、悬空别名和悬空证据。
- 文档二进制只维护一份，中英文不会再次漂移。
- 批次指针使切换和回滚可验证，避免半迁移状态。
- 可见 ID 与内部主键分离，后续新增文献不会重排旧编号。

### 负面

- 需要维护 PostgreSQL 注册表与文件包/Chroma 的跨存储一致性校验。
- 首次迁移必须重建全部正式片段向量，耗时和 API 成本高于仅改标签。
- 旧代码中硬编码的 `extended/thesis` 需要系统性更新。

### 中性

- 旧 PostgreSQL 数据库保留为只读回滚源；新运行时切换到 UTF-8 数据库。
- UI 可继续使用分页表格，但数据来源从目录扫描改为规范注册表。

## PostgreSQL 实现约束

- 表和字段使用小写 snake_case；时间使用 `timestamptz`，灵活元数据使用 `jsonb`。
- 所有外键列建索引；列表使用 `(library, visible_id)`、`(quality_status, library, visible_id)` 复合/部分索引。
- `visible_id`、`source_sha256`（非空时）和别名使用唯一约束；约束名稳定且迁移可重复检查。
- 批量导入使用批量 INSERT/UPSERT，深分页使用可见 ID/内部 ID 游标。
- 迁移临界区使用 advisory lock，数据库事务不包含 PDF、OCR、网络或 embedding 操作。

## 备选方案

**原地修改旧目录和旧 Chroma**：拒绝，因为无法保证跨存储原子性，且失败会留下半迁移状态。

**中英文项目各自迁移**：拒绝，因为不能从结构上保证 ID、分类、数量和索引一致。

**把 PDF 与所有资源写入 PostgreSQL**：暂不采用；会扩大备份、恢复和数据库膨胀成本，当前文件哈希与快照已满足可追溯性。

**只使用 JSON/SQLite 清单**：拒绝作为最终注册表；跨文档别名、证据关系和完整性约束更适合 PostgreSQL。

## 参考

- `docs/plans/2026-07-13-three-library-migration-design.md`
- `docs/plans/2026-07-13-three-library-migration-implementation.md`
- `.cache/migration_snapshots/20260713_212913_three_library_pre_migration`

