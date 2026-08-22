# SSBR Three-Library Migration Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** Safely migrate every SSBR literature record into one of three validated canonical libraries with shared bilingual IDs and indexes, complete rollback support, required CSVs, and regression-tested UI/RAG behavior.

**Architecture:** Build an immutable migration batch from the pre-migration snapshot, classify and deduplicate against original PDFs, persist canonical records in a UTF-8 registry, then create three document roots and three fresh Chroma collections. Both locale apps read the same active-batch pointer; old roots remain untouched as rollback sources.

**Tech Stack:** Python 3.10/3.11, PostgreSQL 16, SQLAlchemy/Alembic, PyMuPDF/pypdf, ChromaDB, SQLite FTS/field indexes, Gradio, pytest.

---

### Task 1: Lock the migration contract with failing tests

**Files:**
- Create: `tests/test_library_contract.py`
- Create: `tests/test_document_quality_audit.py`
- Create: `tests/test_three_library_migration.py`
- Create: `tests/test_bilingual_library_consistency.py`

**Steps:**
1. Assert the only active libraries are `journal`, `cn_thesis`, and `en_thesis`.
2. Assert visible-ID prefixes, uniqueness, stable UUIDs, aliases, status filtering, and deterministic numbering.
3. Add fixtures for English theses with Chinese title/abstract, Chinese theses with English abstracts, duplicate SHA/DOI, corrupted text, missing metadata, and invalid images.
4. Assert bilingual list/search results return identical ordered visible-ID sets.
5. Run the tests and confirm contract failures before implementation.

### Task 2: Add the canonical library contract and UTF-8 registry

**Files:**
- Create: `scripts/library_contract.py`
- Create: `scripts/library_registry.py`
- Create: `migrations/versions/20260713_0002_three_library_registry.py`
- Modify: `scripts/ingestion_db.py`
- Modify: `scripts/ingestion_jobs.py`
- Modify: `run_unified_app.ps1`

**Steps:**
1. Define library/document/status enums, bilingual labels, prefix rules, normalization and UUID/alias helpers.
2. Add `migration_batches`, `document_records`, `document_aliases`, `document_assets`, and `document_evidence` with CHECK/UNIQUE/foreign-key constraints.
3. Create a new UTF-8 database from `template0`, restore ingestion tables, then apply Alembic migrations.
4. Update upload targets and commits to store canonical library and document identity.
5. Run registry and ingestion database tests.

### Task 3: Implement complete inventory, classification, quality, and dedup audit

**Files:**
- Create: `scripts/document_quality.py`
- Create: `scripts/library_migration.py`
- Create: `tests/fixtures/library_migration/`

**Steps:**
1. Discover all Chinese/English package roots, original PDFs, source JSON, Markdown, assets, existing indexes, aliases and references.
2. Match journal records to originals by SHA, DOI, PDF text and normalized title.
3. Detect original-language ratios from extracted text/PDF pages and classify actual journals/Chinese theses/English theses.
4. Score metadata, text, page order, replacement characters, image dimensions/blankness/blur/aspect, tables, formulas and traceability.
5. Merge duplicates by SHA, DOI and title-author-year; retain the best source and all aliases.
6. Emit the pre-migration inventory and dry-run reports without modifying active data.

### Task 4: Build canonical staging document packages

**Files:**
- Modify: `scripts/library_migration.py`
- Modify: `scripts/literature_ingestion.py`
- Modify: `scripts/ingest_extended_pdfs.py`
- Modify: `scripts/validate_journal_summary.py`
- Modify: `scripts/validate_extended_summary.py`

**Steps:**
1. Create `knowledge_base/.staging/<batch>/{journal,cn_thesis,en_thesis,quarantine}`.
2. Prefer original PDF text layers; re-extract damaged records with PyMuPDF layout-aware text and OCR only on textless pages.
3. Render flagged image regions at high resolution without stretching, retaining page/caption/source metadata.
4. Write canonical `record.json`, `summary.md`, `full_text.md`, evidence and assets for every accepted document.
5. Allocate deterministic visible IDs after deduplication and save every old-ID alias.
6. Produce `document_migration_mapping.csv`, `document_quality_report.csv`, and `rejected_or_quarantined_documents.csv`.

### Task 5: Rebuild shared retrieval and evidence indexes

**Files:**
- Modify: `scripts/utils/vector_store.py`
- Modify: `scripts/utils/rag_ingestion.py`
- Modify: `scripts/build_rag_v2_indexes.py`
- Modify: `scripts/rag_search.py`
- Modify: `scripts/rag_v2/presentation.py`
- Modify: `scripts/synthesis/citation_validator.py`

**Steps:**
1. Load only accepted canonical packages and exclude templates/index/admin files.
2. Chunk full text on page/section boundaries and attach complete canonical metadata.
3. Build fresh staging Chroma collections for all three libraries plus shared lexical/field indexes.
4. Verify document/chunk/vector counts and absence of old/isolated IDs.
5. Resolve old citation/detail URLs through aliases and verify no dangling evidence.

### Task 6: Unify bilingual runtime and simplify the database UI

**Files:**
- Modify: `scripts/kb_database.py`
- Modify: `demo/database_app.py`
- Modify: `demo/unified_app.py`
- Modify: `demo/ui_contract.py`
- Modify: `demo/app.py`
- Modify: `.env.example`
- Modify: `README.md`
- Modify: `E:/桌面/SSBR（英文版）/.env.example`

**Steps:**
1. Make both locales resolve the same canonical root, registry, active batch and indexes.
2. Replace old source selectors with the three library values and localized labels.
3. Limit the main table to visible ID, title, library/type, language, year and detail action; move internal metadata to details/admin views.
4. Keep shared column order, dimensions, pagination, filters and ID/title/author search.
5. Update statistics, uploads, exports, details and citation cards to canonical fields.
6. Run UI contract, language-purity and database page tests.

### Task 7: Validate, cut over, and report

**Files:**
- Create: `docs/SSBR_THREE_LIBRARY_MIGRATION_ACCEPTANCE_2026-07-13.md`
- Create: `evaluation/library_migration/<batch>/bilingual_consistency_report.csv`
- Modify: `tests/test_database_ingestion.py`
- Modify: `tests/test_multisource_rag.py`
- Modify: `tests/test_rag_v2_workflow.py`

**Steps:**
1. Run all required data-integrity, ID, classification, quality, rollback and bilingual tests.
2. Run the complete Chinese and English pytest suites.
3. Start the unified service against staging and verify list, search, filters, detail/PDF/images/tables, QA, search-only, synthesis, comparison, formula, citations, history, export and upload.
4. Compare bilingual document counts, classes, IDs, chunk counts and search-result ID sets; write `bilingual_consistency_report.csv`.
5. Atomically switch the active-batch pointer only if all gates pass; otherwise roll back.
6. Record modified files, table/index changes, before/after counts, mappings, re-extractions, quarantines, dangling-reference results, attachment fixes and unresolved limitations.
7. Do not commit unless the user explicitly authorizes a commit.

