# SSBR Database Usability and Reliability Fix Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Make database table rows open documents, restore successful draft commits, prevent idle tab resets, and resize the refresh control in both locales without changing unrelated behavior.

**Architecture:** Preserve the current escaped HTML table and shared bilingual database module. Add a Gradio HTML custom event for row selection, remove the page-wide periodic repaint while retaining explicit job refresh, restore a missing draft PDF from durable upload storage immediately before commit, and scope the CSS change to the refresh button.

**Tech Stack:** Python 3.11, Gradio 6.14, SQLAlchemy, pytest, FastAPI/Gradio unified launcher.

---

### Task 1: Lock down the four regressions

**Files:**
- Modify: `tests/test_database_ingestion.py`
- Modify: `tests/test_ingestion_v2.py`

**Step 1: Write failing renderer and event tests**

Assert that rendered rows contain escaped document keys, keyboard focus metadata, and that a custom event key loads the expected summary without relying on the dropdown.

**Step 2: Write a failing background-refresh test**

Assert that the database page no longer registers a periodic timer that can repaint the tab contents; keep the explicit job-status refresh callback covered.

**Step 3: Write a failing PDF-restoration commit test**

Create a persisted job whose generated source directory has no PDF, invoke commit with the canonical function stubbed, and assert `source.pdf` exists with the durable upload bytes before publication.

**Step 4: Run the focused tests**

Run: `.\.venv\Scripts\python.exe -m pytest tests\test_database_ingestion.py tests\test_ingestion_v2.py -q`

Expected: the new assertions fail before implementation and pass afterward.

### Task 2: Add table-row document opening

**Files:**
- Modify: `demo/database_app.py`
- Test: `tests/test_database_ingestion.py`

**Step 1: Render stable row keys**

Pass keys from the dropdown-choice update into `_render_document_table`, HTML-escape each `data-document-key`, and keep the six visible columns unchanged.

**Step 2: Add one delegated custom event**

Configure `gr.HTML(js_on_load=...)` to handle click, Enter, and Space on keyed rows and trigger `document_select` with the selected key.

**Step 3: Reuse the existing preview path**

Translate the custom event into `preview_document(key)` and update only the preview component. Keep the dropdown as a fallback.

**Step 4: Run the renderer/preview tests**

Run: `.\.venv\Scripts\python.exe -m pytest tests\test_database_ingestion.py -q`

Expected: PASS.

### Task 3: Preserve the selected database tab while idle

**Files:**
- Modify: `demo/database_app.py`
- Test: `tests/test_database_ingestion.py`

**Step 1: Remove the page-wide periodic repaint**

Remove the timer registration that reconciles ten upload controls every four seconds and can reset the selected tab.

**Step 2: Preserve manual refresh**

Keep the explicit Refresh Job Status button connected to `open_job`, allowing a user to refresh any terminal job on demand.

**Step 3: Run polling tests**

Run: `.\.venv\Scripts\python.exe -m pytest tests\test_database_ingestion.py -q`

Expected: PASS.

### Task 4: Restore canonical ingestion commits

**Files:**
- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_ingestion_v2.py`

**Step 1: Restore the durable PDF**

Before the existing Markdown validation and canonical lock, verify the draft source directory contains a PDF. If absent, copy the job's durable upload to `source.pdf` and verify its SHA-256 against the stored file record.

**Step 2: Keep the publication transaction unchanged**

Continue through `commit_ingestion_draft` with the same validation, overwrite, duplicate, advisory-lock, canonical publication, and index-refresh parameters.

**Step 3: Run ingestion and canonical tests**

Run: `.\.venv\Scripts\python.exe -m pytest tests\test_ingestion_v2.py tests\test_canonical_ingestion.py -q`

Expected: PASS.

### Task 5: Resize only the refresh control

**Files:**
- Modify: `demo/database_app.py`
- Test: `tests/test_database_ingestion.py`

**Step 1: Add a stable element class**

Assign a refresh-specific class to the button so the change is independent of Chinese or English text.

**Step 2: Match the requested size**

Set the control to fill the toolbar field height, center its label horizontally and vertically, and moderately increase font size. Do not alter other buttons.

**Step 3: Verify the CSS contract**

Assert the class and scoped rules exist, then inspect both locale configurations.

### Task 6: Regression and live verification

**Files:**
- Verify only; no additional production files expected.

**Step 1: Compile changed modules**

Run: `.\.venv\Scripts\python.exe -m py_compile demo\database_app.py scripts\ingestion_jobs.py`

Expected: exit code 0.

**Step 2: Run focused bilingual contracts**

Run: `.\.venv\Scripts\python.exe -m pytest tests\test_database_ingestion.py tests\test_ingestion_v2.py tests\test_canonical_ingestion.py tests\test_bilingual_ui_contract.py -q`

Expected: PASS.

**Step 3: Run the full suite**

Run: `.\.venv\Scripts\python.exe -m pytest -q`

Expected: PASS, apart from already documented warnings.

**Step 4: Restart and inspect both locales**

Restart ports 7861, 7862, and 7870 through the existing launcher; confirm row selection, terminal idle stability, refresh sizing, and shared Chinese/English configuration.
