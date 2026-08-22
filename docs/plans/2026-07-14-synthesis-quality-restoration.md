# Synthesis Quality Restoration Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Restore useful evidence-grounded synthesis answers in both SSBR languages without changing the UI layout or any other feature.

**Architecture:** Keep the shared RAG v2 retrieval and evidence pipeline. Preserve the validated LLM synthesis as the primary `answer_text`, and reserve the deterministic evidence-boundary report for blocked or empty-generation fallback only. Both localized UIs render the same shared response contract.

**Tech Stack:** Python 3.10, Gradio, pytest, SSBR RAG v2, OpenAI-compatible Qwen client.

---

### Task 1: Lock the regression in tests

**Files:**
- Modify: `tests/test_ui_language_safety.py`
- Create: `tests/test_synthesis_quality_restoration.py`

**Step 1:** Add a test proving that a supported generated synthesis answer is retained instead of being overwritten by the deterministic empty recommendation report.

**Step 2:** Add a test proving that the Chinese synthesis renderer consumes `response.answer.answer_text` while comparison and formula retain their existing authoritative renderers.

**Step 3:** Run `python -m pytest -q tests/test_synthesis_quality_restoration.py tests/test_ui_language_safety.py` and confirm the new assertions fail before implementation.

### Task 2: Restore the shared synthesis result selection

**Files:**
- Modify: `scripts/qa_engine.py`

**Step 1:** Remove the unconditional replacement of validated `answer_text` in `_synthesize_v2()`.

**Step 2:** Add a synthesis-only result selector that returns the validated generated text when non-empty and uses `recommendation_evidence_report()` only as a fallback.

**Step 3:** Preserve fused-evidence citations, confidence metadata, bilingual result contract and all other module paths.

**Step 4:** Run the new engine regression test and the existing RAG v2/graded-evidence tests.

### Task 3: Restore the Chinese synthesis renderer

**Files:**
- Modify: `demo/app.py`
- Verify only: `E:/桌面/SSBR（英文版）/demo/app.py`

**Step 1:** Render `response.answer.answer_text` as the main Chinese synthesis content.

**Step 2:** Retain the existing output component, statistics line and evidence/confidence annotations without changing Gradio layout or CSS.

**Step 3:** Verify the English renderer already reads the same shared `answer_text`; make no English layout changes.

### Task 4: End-to-end bilingual verification

**Files:**
- Test: `tests/test_synthesis_quality_restoration.py`
- Test: `tests/test_bilingual_ui_contract.py`

**Step 1:** Run targeted synthesis, UI-contract, bilingual-result and LLM tests.

**Step 2:** Restart the unified service so both language processes load the shared fix.

**Step 3:** Call `/synthesize_answer` in Chinese and English with equivalent silica-dispersion/wet-grip questions.

**Step 4:** Confirm both outputs contain actionable answer sections and do not collapse to an all-empty recommendation table; confirm the other API endpoint sets and service status remain unchanged.

