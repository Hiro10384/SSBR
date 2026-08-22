# English Database Performance Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Make the English SSBR database page responsive by eliminating repeated document parsing and all-record rendering while preserving search and ingestion behavior.

**Architecture:** Cache immutable per-source document indexes behind file fingerprints and a lock. Slice cached search results into 25-row server-side pages, render no document body until selection, and invalidate caches on explicit refresh or ingestion commit.

**Tech Stack:** Python 3.10, Gradio, pathlib, dataclasses, threading, pytest, FastAPI/Uvicorn.

---

### Task 1: Document index cache

**Files:**
- Modify: `scripts/kb_database.py`
- Test: `tests/test_database_ingestion.py`

**Step 1: Write failing tests**

Add tests proving that two unchanged `list_documents()` calls build a source index once, that editing a `summary.md` rebuilds it, and that explicit cache clearing rebuilds the selected source.

**Step 2: Run the focused tests**

Run: `python -m pytest -q tests/test_database_ingestion.py -k "cache"`

Expected: FAIL because cache APIs do not yet exist.

**Step 3: Implement the cache**

Add immutable indexed records, per-source fingerprints covering the manifest and summary files, an `RLock`, `clear_document_cache()`, and cached source loading. Preserve the existing search haystack and result ordering.

**Step 4: Re-run the focused tests**

Run: `python -m pytest -q tests/test_database_ingestion.py -k "cache"`

Expected: PASS.

### Task 2: Server-side pagination and lazy preview

**Files:**
- Modify: `demo/database_app.py`
- Test: `tests/test_database_ingestion.py`

**Step 1: Write failing tests**

Add tests for 25-row page slices, page clamping, Previous/Next state, first-page reset after filters, and absence of `read_document_by_key()` during initial refresh.

**Step 2: Run the focused tests**

Run: `python -m pytest -q tests/test_database_ingestion.py -k "page or refresh"`

Expected: FAIL because pagination outputs and lazy preview do not yet exist.

**Step 3: Implement paging callbacks and UI controls**

Introduce `DOCUMENT_PAGE_SIZE = 25`, pure page calculation, a `gr.State` page value, Previous/Next buttons, page status, first-page reset callbacks, explicit disk refresh, and page-local keys/dropdown choices. Return a selection prompt instead of reading the first full summary.

**Step 4: Integrate ingestion invalidation**

After a successful commit, clear the committed source cache and return the first refreshed page with the same paging outputs.

**Step 5: Re-run focused tests**

Run: `python -m pytest -q tests/test_database_ingestion.py`

Expected: PASS.

### Task 3: Regression and performance verification

**Files:**
- Verify: `demo/database_app.py`
- Verify: `scripts/kb_database.py`
- Verify: `tests/`

**Step 1: Run the complete English suite**

Run: `python -m pytest -q`

Expected: all tests pass.

**Step 2: Benchmark callbacks**

Measure cold and repeated `list_documents()` plus initial database refresh. Confirm the repeated callback is well below the previous 3.0–3.7 seconds and returns at most 25 rows with no full preview.

**Step 3: Restart and check HTTP behavior**

Restart the unified launcher, verify `/status`, `/database/`, and `/database/config`, and confirm no new traceback in the English log.

**Step 4: Browser acceptance**

Open `http://127.0.0.1:7870/database?lang=en`, verify the first page loads, count and pagination are correct, preview is initially empty, selecting a row loads detail, navigation changes rows, and console logs contain no errors. Capture and inspect a screenshot.

**Step 5: Completion audit**

Compare measured timings, payload size, DOM state, tests, and logs against every requirement in the design before declaring completion.
