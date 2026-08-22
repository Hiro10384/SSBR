# SSBR 三文献库迁移实施与验收报告

执行批次：`20260713_three_library_v2`  
执行时间：2026-07-13—2026-07-14  
中文项目：`E:\桌面\SSBR`  
英文项目：`E:\桌面\SSBR（英文版）`  
结论：**通过验收，当前活动数据已原子切换到三个正式文献库。**

## 1. 最终状态

普通用户可见且参与检索的正式文献库严格限定为：

| 内部值 | 中文名称 | 英文名称 | 正式文献数 | 可见 ID 范围 |
|---|---|---|---:|---|
| `journal` | 期刊文献库 | Journal Literature Database | 64 | `Journal-001`—`Journal-064` |
| `cn_thesis` | 中文学位论文库 | Chinese Thesis Database | 53 | `CN_Thesis-001`—`CN_Thesis-053` |
| `en_thesis` | 英文学位论文库 | English Thesis Database | 24 | `EN_Thesis-001`—`EN_Thesis-024` |
| **合计** |  |  | **141** | 141 个唯一、连续的可见 ID |

141 篇正式文献全部为 `accepted`，使用不可变内部 UUID 和独立的用户可见 ID。中文、英文界面共享同一 PostgreSQL 注册表、同一活动批次、同一原始资源和同一套文本、证据、字段及向量索引；locale 只改变界面文案和双语展示字段。

## 2. 迁移前盘点和备份

迁移前共 197 条记录：

| 原文献库 | 记录数 |
|---|---:|
| 期刊库 | 67 |
| 学位论文库（未按正文语言拆分） | 79 |
| 扩展库 | 51 |
| **合计** | **197** |

迁移前清单：`evaluation/library_migration/20260713_initial/pre_migration_inventory.csv`。清单包含旧 ID、标题、旧库/类型、语言、原文件路径、质量状态、向量存在性及引用状态；197/197 条均找到可读取的源 PDF、旧向量记录和引用记录。

不可变迁移前快照位于：

`E:\桌面\SSBR\.cache\migration_snapshots\20260713_212913_three_library_pre_migration`

快照包含 3,808 个文件，约 4.60 GB，包括原始 PDF、已提取文本、图片/表格/公式资源、元数据、索引、证据关系、配置、SHA-256 清单和 PostgreSQL custom dump。`pg_restore -l` 已验证备份目录可读取。旧 `ssbr` 数据库和旧资源目录保留为回滚材料，但不再被活动指针、普通用户界面或正式检索使用。

## 3. 质量审计、重提取、分类和去重

本次不是复用旧低质量正文：对去重后的 143 个候选文献均从源 PDF 重新提取，并保留页码定位；检查标题、作者、年份、来源机构/期刊、正文语言、替换字符、异常私用字符、页面顺序、图片/图题、表格、公式、摘要完整性和源文件完整性。PDF 审计覆盖 330 个文件，其中 305 个内容哈希唯一。

处理结果：

| 项目 | 数量 | 说明 |
|---|---:|---|
| 旧记录/别名 | 197 | 全量进入映射表 |
| 去重后候选 | 143 | 通过文件哈希、DOI、规范化标题、作者和年份合并 |
| 正式接收 | 141 | 全部重新切片并重建索引 |
| 隔离 | 2 | 不参与普通用户显示、全文检索或向量检索 |
| 合并的重复别名 | 54 | `197 - 143` |

按旧记录口径重新分类后，目标为期刊 99 条、中文学位论文 53 条、英文学位论文 45 条；去重、质量验收和隔离后形成 64/53/24 篇正式文献。

### 原扩展库处理

原扩展库 51 条记录已全部退出正式分类：32 条按真实类型归为期刊，19 条归为英文学位论文。按唯一文献计，最终涉及 37 篇（期刊 18、英文学位论文 19），另外 14 个扩展库别名与更高质量或已存在的同一文献合并。没有 `extended`、`thesis` 等旧库名残留在活动注册表、索引 metadata 或普通用户筛选项中。

### 无法修复并隔离的文献

| 旧 ID | 文献 | 原因 |
|---|---|---|
| `THESIS-1F7BC2E16FAE` | Puchong Thaptong 学位论文来源 | 源文件不完整，且检测到疑似乱码；不得补写缺失内容 |
| `THESIS-49E10D0F6433` | *Elastomeric Nanocomposites* | 仅有摘要材料，缺作者和年份，无法证明为完整学位论文 |

两条均保留原始文件和审计记录，仅进入隔离清单。建议取得完整原文后重新走“待解析 → 待验收 → 通过 → 发布”的受控入库流程。

### 附件图 1—图 3 所反映问题

- 图 1 所示扩展库模糊、乱码、图文对应和字段堆积问题：已对全部候选源 PDF 重提取并设质量门禁；不合格源被隔离；普通列表仅保留必要字段。
- 图 2 所示英文论文错分为中文学位论文：已按正文主体语言复核全部学位论文，并同步修正数据库、列表、筛选、统计、证据和向量 metadata。
- 图 3 所示库结构及中英文不一致：已取消正式扩展库和笼统学位论文库，中文/英文页面共用同一活动批次和同一 ID。

逐文献的旧分类、新分类、纠错原因、质量指标和提取结果不在本报告中重复展开，均保存在第 10 节 CSV 中。

## 4. 数据库结构、字段和约束

新注册表位于 UTF-8 PostgreSQL 数据库 `ssbr_utf8`。本次涉及的核心表为：

| 表 | 用途/关键字段 |
|---|---|
| `migration_batches` | 批次、状态、根目录、manifest、活动标记、时间戳 |
| `document_records` | 内部 UUID、可见 ID、library、document_type、language、质量状态、标题、作者、年份、源哈希 |
| `document_aliases` | 完整的旧 ID/旧来源到内部 UUID 和新可见 ID 的映射 |
| `document_assets` | PDF、文本、摘要、图片、表格、公式等资源及哈希 |
| `document_evidence` | 文档—切片—页码—章节—源定位关系 |
| `ingestion_jobs` / 相关入库表 | 上传任务、阶段、错误、重试和发布状态 |

数据库约束和应用契约共同保证：library 仅允许 `journal/cn_thesis/en_thesis`；library 与 document_type、主体语言一致；可见 ID 全局唯一且前缀正确；正式可检索记录必须为 `accepted`；同一源哈希/UUID 不会跨库重复入库。

注册结果：1 个批次、143 个候选文档、141 个正式文档、2 个隔离文档、197 个旧别名、2,511 个资源记录、11,927 个证据片段。不存在指向非正式文档的活动证据。

## 5. 文本、字段、证据和向量索引

所有正式文档均从新提取文本重新切片，没有继续使用旧低质量向量。

| 索引 | 结果 |
|---|---:|
| 全文/词法切片 | 11,927 |
| 证据片段 | 11,927 |
| 向量 | 11,927 |
| 字段索引记录 | 82,977 |

向量按库分布：期刊 1,313、中文学位论文 5,757、英文学位论文 4,857。字段索引按库分布：9,591、38,478、34,908。

正式向量集合严格为：

- `ssbr_journal_canonical_v1`
- `ssbr_cn_thesis_canonical_v1`
- `ssbr_en_thesis_canonical_v1`

向量运行时位于：

`C:\Users\home\.ssbr\canonical-indexes\20260713_three_library_v2\chroma`

原计划使用的远程 DashScope embedding 在英文库构建中因账户欠费（`Arrearage`）终止；失败的候选构建未切换到生产且已清理。为避免把不完整索引上线，最终采用项目内可复现的本地双语特征哈希模型 `ssbr-hashing-char-word-v1`：1024 维、词 1—2 gram 与字符 2—5 gram、L2 归一化、无网络依赖。全量冷启动复开验证通过；稳定语义清单 SHA-256 为 `ba680725cde2a75ea69e0ae403d707ef443f7baa1962e9e8db05c5962b30314d`。

索引中没有管理员记录、隔离记录、旧扩展库记录或悬空 chunk；每个 chunk 均含内部 UUID、可见 ID、标题、库、类型、语言、作者、年份、页码、章节、切片序号和源定位。

## 6. 活动切换和回滚

正式活动指针：`knowledge_base/active_batch.json`，指向：

`E:\桌面\SSBR\knowledge_base\.staging\20260713_three_library_v2`

切换前执行了批次文件哈希、数据库注册表、三个向量集合、切片计数、证据关系和双语一致性验证；验证通过后才原子发布。

已完成一次真实回滚演练：活动指针删除、数据库批次变为 `rolled_back/is_active=false`，同时确认 141 个正式包未被物理删除；随后重新全量验证并激活。回滚返回 `data_deleted:false`，证明切换和数据保留解耦。旧物理资源暂不删除，这是目标中“保留可用迁移前快照”的安全要求，不代表旧数据仍处于活动状态。

## 7. 中英文一致性和界面

双语一致性审计结果为 **141/141 通过，0 失败**：文献总数、库分类、内部 UUID、可见 ID、源文件、质量状态、证据片段、向量集合及检索入口完全一致。

数据库页面中文和英文均使用同一列表组件，默认表格只显示：可见 ID、标题、文献库、语言、年份、详情入口。作者、摘要、关键词、源路径、内部 UUID、向量 ID、哈希、批次和解析日志均移至详情/管理信息，不在普通主列表暴露。筛选项和上传分类仅有三个正式库。

实际页面验收已覆盖：

- 中文主应用 `/zh`：中文导航、检索、问答/综合分析/对比分析/配方设计均正常加载。
- 英文主应用：英文标题、导航、标签、按钮和检索界面正常加载，不再混入中文子应用。
- 中文数据库页 `/database?lang=zh`：三库筛选、六列列表及详情入口正确。
- 英文数据库页 `/database?lang=en`：服务返回 200，队列处理成功；Gradio 配置确认三库英文名称、六个英文列名和三个上传分类值均正确。自动化浏览器读取大型 DataFrame DOM 时发生过一次超时，但服务日志、页面配置接口和后续回归均正常，不构成功能故障。

## 8. 新文献上传

活动批次存在时，上传不再写入旧目录或旧分类：系统先生成候选规范包，检测跨库源哈希/UUID/DOI/标题重复，执行质量检查，分配当前库的下一个可见 ID，构建候选全文、字段、证据和向量修订版，冷启动校验后再发布 PostgreSQL 记录和活动指针。失败时恢复索引备份并回滚注册事务。删除既有文献不会触发已有 ID 重排。

当前下一编号分别为 `Journal-065`、`CN_Thesis-054`、`EN_Thesis-025`。为保持本次正式基线计数，没有向生产批次写入虚构测试文献；编号、去重、分类和失败补偿由自动化测试覆盖，页面上传分类配置已在实际运行时核验。

## 9. 功能与自动化回归

最终完整测试：**221 passed，2 warnings，36.98s**。两条 warning 均为 FastAPI `on_event` 弃用提示，不影响本次功能。双语及界面定向测试：**27 passed，2 warnings**。

覆盖内容包括：三库唯一性和 ID 前缀、编号连续性、语言/类型一致性、扩展库消失、质量门禁、隔离排除、旧 ID 别名、详情/证据定位、全文/向量检索、问答、综合/对比/配方工作流、双语检索结果、列表字段、上传分类与下一编号、事务补偿、SQLite 多线程安全、冷启动向量复开及迁移回滚。

运行时冒烟测试确认：`kb_database.list_documents()` 只返回 141 篇三库正式文献；从期刊、中文学位论文和英文学位论文三个集合均能取得 RAG 结果；中文和英文服务均加载同一 11,927 条向量。

## 10. 可保存迁移交付物

所有 CSV 位于：`evaluation/library_migration/20260713_three_library_v2`

- `document_migration_mapping.csv`：197 条旧 ID、内部 UUID、新 ID、旧/新分类、去重和处理状态。
- `document_quality_report.csv`：143 个唯一候选的元数据、文本、乱码、图片、表格、公式、源文件和验收结果。
- `rejected_or_quarantined_documents.csv`：2 条隔离文献及不可修复原因。
- `bilingual_consistency_report.csv`：141 条正式文献的中英文 ID、分类、计数、资源和索引一致性；141 通过、0 失败。

其他关键交付物：

- `knowledge_base/.staging/20260713_three_library_v2/batch_manifest.json`
- `knowledge_base/.staging/20260713_three_library_v2/indexes/vector_runtime_manifest.json`
- `docs/plans/2026-07-13-three-library-migration-design.md`
- `docs/plans/2026-07-13-three-library-migration-implementation.md`
- `docs/adr/0001-canonical-three-library-registry.md`

## 11. 本目标涉及的代码文件

核心迁移与数据契约：

- `scripts/library_contract.py`
- `scripts/document_quality.py`
- `scripts/library_migration.py`
- `scripts/migration_audit.py`
- `scripts/remediate_canonical_summaries.py`
- `scripts/canonical_library.py`
- `scripts/build_canonical_indexes.py`
- `scripts/build_rag_v2_indexes.py`
- `scripts/bilingual_consistency.py`

注册、切换、上传和回滚：

- `scripts/ingestion_db.py`
- `scripts/library_registry.py`
- `scripts/canonical_cutover.py`
- `scripts/canonical_ingestion.py`
- `scripts/literature_ingestion.py`
- `scripts/ingestion_jobs.py`
- `scripts/utils/field_index.py`

运行时检索与展示：

- `scripts/kb_database.py`
- `scripts/rag_search.py`
- `scripts/rag_workflow_v2.py`
- `scripts/rag_v2/ingestion.py`
- `scripts/rag_v2/query_planner.py`
- `scripts/rag_v2/presentation.py`
- `scripts/utils/embedding.py`
- `scripts/utils/query_expansion.py`
- `scripts/utils/query_planner.py`
- `scripts/utils/evidence_fusion.py`
- `scripts/utils/evidence_packer.py`
- `scripts/utils/rag_ingestion.py`

前端和双语运行时：

- `demo/app.py`
- `demo/database_app.py`
- `demo/ui_contract.py`
- `demo/unified_app.py`
- `E:\桌面\SSBR（英文版）\demo\app.py`
- `E:\桌面\SSBR（英文版）\demo\database_app.py`
- `E:\桌面\SSBR（英文版）\run_app.py`

数据库迁移、配置和测试：

- `alembic.ini`
- `alembic/versions/20260713_0001_canonical_three_library_registry.py`
- `.env.example`
- `tests/test_library_contract.py`
- `tests/test_document_quality_audit.py`
- `tests/test_three_library_migration.py`
- `tests/test_migration_audit.py`
- `tests/test_library_registry.py`
- `tests/test_canonical_index_builder.py`
- `tests/test_canonical_ingestion.py`
- `tests/test_canonical_source_policy.py`
- `tests/test_database_ingestion.py`
- `tests/test_ingestion_language_contract.py`
- `tests/test_ingestion_v2.py`
- `tests/test_bilingual_result_contract.py`
- `tests/test_bilingual_runtime_isolation.py`
- `tests/test_bilingual_semantic_parity.py`
- `tests/test_bilingual_ui_contract.py`
- `tests/test_ui_language_safety.py`
- `tests/test_ui_text_config.py`
- `tests/test_user_visible_presentation.py`
- `tests/test_multisource_rag.py`
- `tests/test_rag_v2_core.py`
- `tests/test_rag_v2_golden_queries.py`
- `tests/test_rag_v2_workflow.py`
- `tests/test_graded_evidence_policy.py`

## 12. 未解决事项和建议

1. 两个隔离源文件本身不完整，无法在不编造内容的前提下修复。建议获取出版机构/学校提供的完整 PDF，再按受控上传流程重新验收。
2. DashScope 账户欠费导致远程 embedding 不可用。当前本地模型稳定、可复现且无需凭据；若未来恢复远程模型，必须在新候选批次中全量重建、做检索基准和冷启动验证后再切换，不能混用两种向量。
3. FastAPI 的两个 `on_event` 弃用 warning 可在后续维护中迁移到 lifespan API；不影响本次数据库迁移。
4. 迁移前快照和旧物理目录暂时保留用于灾难恢复。待备份保留期结束、业务方书面确认且再次验证没有旧链接后，才可离线归档；不建议直接删除。

除以上已明确隔离或维护性事项外，未发现悬空引用、无效可见 ID、跨库重复、旧低质量片段继续参与检索、中英文数据分叉或正式扩展库残留。
