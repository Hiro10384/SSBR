# Canonical Derived Interpretations Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add evidence-grounded bilingual mechanical, DSC, NMR, and TEM documents to every accepted canonical package and use a fail-open secondary index to enrich answers after primary document retrieval.

**Architecture:** Keep the immutable full-text primary indexes and rankings unchanged. Generate twelve localized derived assets per package through a deterministic evidence extractor, constrained interpretation step, and strict validator. Publish a separate generation-based SQLite FTS5 index, then append its evidence only to already-ranked candidate documents.

**Tech Stack:** Python 3.10, PyYAML, SQLite FTS5, existing OpenAI-compatible LLM client, pytest, Gradio application runtime.

---

### Task 1: Freeze the package and interpretation contracts

**Files:**
- Create: `scripts/derived_contract.py`
- Create: `tests/test_derived_contract.py`

**Step 1: Write the failing contract tests**

Cover the four allowed interpretation types, three availability states, bilingual filenames, base/Chinese alias rule, page locators, evidence hashes, and placeholder semantics.

**Step 2: Run the focused test**

Run: `.venv\Scripts\python.exe -m pytest tests/test_derived_contract.py -q`  
Expected: FAIL because the contract module does not exist.

**Step 3: Implement the minimal contract**

Add typed constants/data classes, front-matter parsing, filename resolution, CJK/stable-token checks, and one-document validation.

**Step 4: Run the focused test**

Expected: PASS.

### Task 2: Create and validate the five new project Skills

**Files:**
- Create: `skills/ssbr-canonical-mechanical/**`
- Create: `skills/ssbr-canonical-dsc/**`
- Create: `skills/ssbr-canonical-nmr/**`
- Create: `skills/ssbr-canonical-tem/**`
- Create: `skills/ssbr-canonical-characterizations/**`

**Step 1: Scaffold each Skill with the official `init_skill.py`**

Use project-local `skills/` as the output directory and generate `agents/openai.yaml`.

**Step 2: Write concise evidence-first instructions**

Move detailed schemas and library-specific rules to references. Explicitly forbid old sample data, unsupported curve estimates, invented numbers, and cross-document evidence.

**Step 3: Add a bundle validator script to the orchestrator Skill**

The script calls the project contract validator and emits machine-readable JSON.

**Step 4: Validate all five Skills**

Run the official `quick_validate.py` on every Skill and execute the bundle validator on fixtures.

### Task 3: Build the evidence extraction and rendering pipeline

**Files:**
- Create: `scripts/derived_interpretations.py`
- Create: `tests/test_derived_interpretations.py`

**Step 1: Write failing extraction/rendering tests**

Use page-addressable synthetic journal, thesis, and patent fixtures. Test available, not-reported, insufficient-evidence, bilingual output, resumability, and no cross-package access.

**Step 2: Implement page parsing and domain candidate selection**

Extract bounded evidence windows with exact page locators and SHA-256 hashes. Keep separate mechanical, DSC, NMR, and TEM vocabularies.

**Step 3: Implement constrained JSON generation**

Use one model request per package, cache raw response and manifest, validate against candidate evidence, and render all twelve files. Provide a deterministic extractive fallback.

**Step 4: Add strict bilingual and citation validation**

Reject unsupported page numbers, altered stable numeric tokens, malformed Markdown structure, or English CJK.

**Step 5: Run focused tests**

Expected: PASS.

### Task 4: Forward-test `Journal-008`

**Files:**
- Modify only staged pilot output under the active canonical batch after validation.
- Create: `evaluation/derived_interpretations/pilot_Journal-008.json`
- Create: `evaluation/derived_interpretations/pilot_Journal-008.md`

**Step 1: Generate to a temporary pilot directory**

Run the pipeline for `journal/Journal-008` without publishing.

**Step 2: Validate against source and current summary**

Check all page locators, evidence hashes, stable tokens, bilingual parity, structure, section coverage, and quality score.

**Step 3: Publish only if the gate passes**

Atomically add the twelve files and update `record.json` assets. Otherwise fix the Skill/pipeline and repeat the pilot.

### Task 5: Build the generation-based secondary index

**Files:**
- Create: `scripts/build_derived_index.py`
- Create: `scripts/utils/derived_index.py`
- Create: `tests/test_derived_index.py`

**Step 1: Write failing index tests**

Test FTS schema, available-only indexing, locale/domain/document filters, immutable generation switching, stale-handle safety, and absent-index fallback.

**Step 2: Implement builder and read-only adapter**

Build into `.building`, verify counts/hashes, rename to an immutable generation, and atomically update `indexes/derived/active.json`.

**Step 3: Run focused tests**

Expected: PASS.

### Task 6: Integrate secondary evidence without changing primary ranking

**Files:**
- Modify: `scripts/qa_engine.py`
- Create: `tests/test_qa_derived_enrichment.py`

**Step 1: Write failing integration tests**

Prove that document IDs, order, scores, titles, source types, and UI paths remain unchanged; only generation content and diagnostics gain matching derived evidence.

**Step 2: Implement intent routing and enrichment**

After the existing localized-summary enrichment, query the secondary index with the already-ranked IDs and current locale. Append bounded evidence sections and diagnostics.

**Step 3: Implement fail-open behavior**

Any missing/corrupt/empty secondary index leaves the exact original result content intact.

**Step 4: Run focused and QA regression tests**

Expected: PASS.

### Task 7: Batch-generate and transactionally publish all 179 packages

**Files:**
- Modify: `scripts/derived_interpretations.py`
- Create: `evaluation/derived_interpretations/full_batch_<timestamp>.json`
- Modify: accepted package files and each package `record.json`

**Step 1: Run dry-run inventory**

Confirm 76 journal, 77 thesis, 26 patent, no rejected/quarantine packages.

**Step 2: Generate all packages resumably to staging**

Keep per-package manifests and errors. Do not publish partial or invalid package output.

**Step 3: Run the complete pre-publish audit**

Require 179 package passes and 2148 derived files, with base/Chinese identity and English CJK zero.

**Step 4: Publish under the canonical interprocess write lock**

Back up only files being replaced, atomically install valid outputs, update asset manifests, and refresh the batch manifest.

**Step 5: Build and activate the derived index**

Verify counts and run representative Chinese/English searches for all four domains.

### Task 8: Keep future uploads consistent

**Files:**
- Modify: `scripts/canonical_ingestion.py`
- Modify: `scripts/ingestion_jobs.py`
- Modify: `tests/test_canonical_ingestion.py`
- Modify: `tests/test_ingestion_v2.py`

**Step 1: Add failing upload transaction tests**

Test derived generation before package publication, asset registration, secondary-index refresh, retry semantics, and primary commit survival when only the secondary refresh fails.

**Step 2: Integrate the shared generator**

Do not duplicate Skill or rendering logic in ingestion.

**Step 3: Add idempotent derived-index retry**

Expose the failure distinctly from primary-index failure while preserving the committed visible ID.

**Step 4: Run focused ingestion tests**

Expected: PASS.

### Task 9: Full regression, service restart, and live verification

**Files:**
- Create: `evaluation/derived_interpretations/acceptance_<timestamp>.md`

**Step 1: Run all automated tests**

Run: `.venv\Scripts\python.exe -m pytest -q`  
Expected: all tests pass.

**Step 2: Run canonical and derived audits**

Confirm existing 179 source/summary identities and primary index generation remain valid, then verify all derived assets and the secondary generation.

**Step 3: Restart Chinese, English, and unified services through the supported launcher**

Verify 7861, 7862, and 7870 health without leaving orphan processes.

**Step 4: Perform bilingual live smoke tests**

Use equivalent Chinese/English NMR, DSC, TEM, and mechanical questions. Confirm identical ranked document IDs, locale-correct titles/content, derived diagnostics, and unchanged database upload/view functions.

