# Patent and Unified Thesis Library Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task with review checkpoints.

**Goal:** Replace the language-split thesis libraries with one thesis library, add a first-class patent library, create evidence-first Chinese and English patent summarization skills, ingest all 26 supplied patents, and publish a verified bilingual three-library release.

**Architecture:** Build and validate a new immutable canonical batch containing `journal`, `thesis`, and `patent`; preserve internal UUIDs and legacy aliases; then switch PostgreSQL registry state and the active pointer under locks with a tested rollback path. Patent extraction uses page-aware direct text extraction with OCR fallback and bilingual evidence-grounded summaries.

**Tech Stack:** Python 3.10, SQLAlchemy/Alembic, PostgreSQL, SQLite FTS, Chroma, Gradio, PyMuPDF/pypdf, ONNX OCR, pytest.

---

### Task 1: Freeze baseline invariants and add failing contract tests

**Files:**
- Create: `tests/test_unified_three_library_contract.py`
- Modify: `tests/test_library_contract.py`
- Modify: `tests/test_canonical_source_policy.py`
- Modify: `tests/test_database_ingestion.py`

**Steps:**

1. Add tests asserting the only formal libraries are `journal`, `thesis`, `patent`.
2. Add tests for `Journal-NNN`, `Thesis-NNN`, `Patent-NNN` parsing and formatting.
3. Add tests that old `CN_Thesis-NNN` and `EN_Thesis-NNN` identifiers are legacy aliases, not allocatable new identifiers.
4. Add tests that the database list language is read from `record.language`.
5. Add upload target tests for all three libraries and no language-split thesis targets.
6. Run the focused tests and record the expected failures.

**Command:**

`.\.venv\Scripts\python.exe -m pytest tests/test_unified_three_library_contract.py tests/test_library_contract.py tests/test_canonical_source_policy.py tests/test_database_ingestion.py -q`

### Task 2: Change the canonical library contract and registry schema

**Files:**
- Modify: `scripts/library_contract.py`
- Modify: `scripts/ingestion_db.py`
- Modify: `scripts/library_registry.py`
- Create: `migrations/versions/20260723_0003_unified_thesis_patent.py`
- Modify: `tests/test_library_registry.py`

**Steps:**

1. Introduce `Library.THESIS` and `Library.PATENT`.
2. Introduce `DocumentType.THESIS` and `DocumentType.PATENT`.
3. Update visible-ID prefixes and strict validators.
4. Add a read-only legacy identifier parser for old thesis IDs.
5. Write the Alembic migration to replace library/type/visible-ID constraints and ingestion target constraints.
6. Preserve patent-specific fields in `metadata_json.patent`.
7. Test the migration on a disposable database/schema before touching the live registry.

### Task 3: Update canonical packages, indexes, and vector sources

**Files:**
- Modify: `scripts/canonical_library.py`
- Modify: `scripts/build_canonical_indexes.py`
- Modify: `scripts/build_rag_v2_indexes.py`
- Modify: `scripts/canonical_ingestion.py`
- Modify: `scripts/canonical_cutover.py`
- Modify: `scripts/bilingual_consistency.py`
- Modify: `scripts/canonical_package_audit.py`
- Modify: `scripts/utils/vector_store.py`
- Modify: `scripts/utils/lexical_index.py`
- Modify: `tests/test_canonical_index_builder.py`
- Modify: `tests/test_canonical_ingestion.py`
- Modify: `tests/test_canonical_package_audit.py`

**Steps:**

1. Replace all active formal-library loops with the new three-library contract.
2. Add stable thesis and patent collection names.
3. Update SQLite checks, index manifests, counts, metadata, root validation, package readers, and duplicate scans.
4. Ensure language is record metadata, never inferred from the library.
5. Keep legacy identifier resolution through aliases.
6. Run focused canonical package and index tests.

### Task 4: Create the Chinese and English patent synthesis skills

**Files:**
- Create: `skills/ssbr-chinese-patent-synthesis/`
- Create: `skills/ssbr-english-patent-synthesis/`
- Create or modify shared helper modules under: `scripts/patent_pipeline/`
- Create: `tests/test_patent_extraction.py`
- Create: `tests/test_patent_summary_validation.py`

**Steps:**

1. Scaffold both skills with the system `init_skill.py`.
2. Add concise `SKILL.md`, `agents/openai.yaml`, scripts and schema references.
3. Implement page-aware PDF extraction and text-quality scoring.
4. Add ONNX OCR fallback for missing/weak pages, supporting Chinese and English.
5. Parse patent bibliographic fields, abstract, claims, description, examples and tables into evidence JSON.
6. Add bilingual patent summary renderers and validators.
7. Require page evidence for technical boundaries and every quantified claim.
8. Run `quick_validate.py` for both skills and run their unit tests.

### Task 5: Pilot one patent and iterate to the quality gate

**Files:**
- Generate under: `tmp/patent_pilot/`
- Modify skill prompts, schemas or validators as failures are found.
- Create: `docs/audits/2026-07-23-patent-pilot-audit.md`

**Steps:**

1. Select a patent that exercises real patent structure and page evidence.
2. Extract/OCR it, generate Chinese and English summaries, and validate them.
3. Compare against the existing journal/thesis package expectations:
   - structured metadata completeness;
   - evidence density and page reachability;
   - numeric fidelity;
   - absence of unsupported claims;
   - bilingual semantic parity;
   - readable database detail rendering.
4. Inspect representative source pages visually.
5. Iterate until all quality gates pass.
6. Preserve the pilot audit as the acceptance baseline for the remaining 25 patents.

### Task 6: Unify upload, ingestion, database UI, and details

**Files:**
- Modify: `scripts/literature_ingestion.py`
- Modify: `scripts/ingestion_jobs.py`
- Modify: `scripts/kb_database.py`
- Modify: `demo/database_app.py`
- Modify: `demo/data_formatter.py`
- Modify: `scripts/bilingual_summary.py`
- Modify: `tests/test_ingestion_v2.py`
- Modify: `tests/test_ingestion_language_contract.py`
- Modify: `tests/test_bilingual_ui_contract.py`

**Steps:**

1. Replace upload targets with journal/thesis/patent.
2. Detect thesis source language without creating separate library types.
3. Route patents through the new patent pipeline and keep the existing draft/review/commit workflow.
4. Show only three knowledge-base choices in both languages.
5. Render true source language in column 4.
6. Add patent metadata, source PDF, evidence links and bilingual summary to the detail view.
7. Keep journal and thesis rendering behavior unchanged.

### Task 7: Add patent-aware retrieval, recommendations, and citations

**Files:**
- Modify: `scripts/utils/query_planner.py`
- Modify: `scripts/rag_v2/query_planner.py`
- Modify: `scripts/rag_v2/models.py`
- Modify: `scripts/utils/rag_v2_models.py`
- Modify: `scripts/utils/query_expansion.py`
- Modify: `scripts/utils/question_rewriter.py`
- Modify: `scripts/utils/document_semantic_index.py`
- Modify: `scripts/utils/evidence_packer.py`
- Modify: `scripts/utils/prompt_templates.py`
- Modify: `scripts/rag_search.py`
- Modify: `scripts/rag_v2/presentation.py`
- Modify: `scripts/rag_v2/comparison_metric_evidence.py`
- Modify: `scripts/synthesis/aggregator.py`
- Modify: `demo/app.py`
- Modify: `tests/test_multisource_rag.py`
- Modify: `tests/test_rag_v2_core.py`
- Modify: `tests/test_rag_v2_workflow.py`
- Modify: `tests/test_user_visible_presentation.py`

**Steps:**

1. Add `patent_only` and unified `thesis_only` policies.
2. Recognize `Patent-NNN`, publication numbers and common Chinese/English patent intent terms.
3. Map legacy thesis IDs through aliases.
4. Include patents in general and cross-library retrieval where policy allows.
5. Add patent labels and citation format in Chinese and English.
6. Ensure recommendations can open the patent detail and PDF evidence.
7. Add focused planner, retrieval, recommendation and citation tests.

### Task 8: Build the immutable migration and rollback tool

**Files:**
- Create: `scripts/migrate_to_unified_three_libraries.py`
- Create: `scripts/rollback_unified_three_libraries.py`
- Create: `tests/test_unified_library_migration.py`

**Steps:**

1. Implement `--dry-run`, `--prepare`, `--validate`, `--activate`, and `--rollback`.
2. Snapshot the active pointer and export affected PostgreSQL tables.
3. Copy 69 journal packages byte-for-byte except release metadata.
4. Transform 77 formal thesis packages using the approved deterministic mapping.
5. Preserve internal UUIDs, content files, hashes and all previous aliases.
6. Keep the two quarantined records quarantined and outside formal indexes.
7. Validate mapping uniqueness, package counts, source PDF hashes and bilingual assets.
8. Add failure-injection tests proving pointer and registry rollback.

### Task 9: Ingest the complete patent corpus into the staged release

**Files:**
- Input: `E:\桌面\专利\*.pdf`
- Generate under the new staged batch: `patent/Patent-001..026/`
- Generate: `docs/audits/2026-07-23-patent-corpus-audit.json`

**Steps:**

1. Inventory and hash all 26 PDFs.
2. Process the remaining 25 patents with the pilot-approved skills.
3. Validate every package individually.
4. Produce corpus statistics for direct extraction vs OCR, page coverage, language, metadata completeness and evidence counts.
5. Fail the batch if any expected file is missing, duplicated, unnumbered or not bilingual.

### Task 10: Rebuild and audit all indexes

**Files:**
- Generate inside the staged batch: `indexes/generations/<generation_id>/`
- Generate outside the source tree: a new immutable Chroma runtime directory
- Create: `docs/audits/2026-07-23-unified-release-audit.json`

**Steps:**

1. Build SQLite, lexical, semantic and Chroma indexes from the staged three-library tree.
2. Verify counts: 69 journal, 77 thesis, 26 patent, 172 total.
3. Compare all existing formal document UUIDs, PDF hashes and bilingual summary hashes against the pre-migration snapshot.
4. Validate registry/index/file parity and no orphan chunks.
5. Run representative journal, thesis, patent, legacy-ID and cross-library queries in both UI languages.

### Task 11: Activate safely and run full regression

**Files:**
- Update atomically: `knowledge_base/active_batch.json`
- Update transactionally: PostgreSQL registry rows

**Steps:**

1. Stop only the SSBR application services that read the active release.
2. Acquire migration locks and recheck the baseline has not changed.
3. Apply the schema migration and registry mapping in one transaction.
4. Atomically switch the active pointer.
5. Restart Chinese, English and gateway services.
6. Run targeted tests, then the complete suite.
7. Run package, bilingual, migration and index audits.
8. Perform browser regression on database filtering, upload choices, details, recommendations and old-ID lookup in Chinese and English.
9. If any runtime gate fails, execute the tested rollback and diagnose before retrying.

**Commands:**

`.\.venv\Scripts\python.exe -m pytest tests -q`

`.\.venv\Scripts\python.exe scripts\canonical_package_audit.py`

`.\.venv\Scripts\python.exe scripts\bilingual_consistency.py`

`.\.venv\Scripts\python.exe scripts\smoke_test.py`

### Task 12: Requirement-by-requirement completion audit

**Files:**
- Create: `docs/audits/2026-07-23-patent-thesis-final-audit.md`

**Steps:**

1. Map each user requirement to implementation evidence and test evidence.
2. Confirm there are exactly three visible databases and one thesis upload option.
3. Confirm all 26 patents are present, bilingual and usable in recommendations.
4. Confirm all 146 former formal documents remain available and all 77 theses use `Thesis-*`.
5. Confirm legacy thesis IDs resolve but are not shown as active library types.
6. Record final service endpoints, active batch/generation IDs, test totals and any explicitly accepted limitations.
