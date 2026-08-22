# SSBR Evidence Presentation and I18n Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** Make Chinese and English SSBR outputs evidence-consistent, fully localized, free of internal identifiers, and readable as traceable research reports.

**Architecture:** Add an identical evidence-presentation module to both projects and make the answer, synthesis, comparison, formula, and UI layers consume it. Keep internal IDs for retrieval and validation only, then convert them to deduplicated readable citations before user-visible rendering.

**Tech Stack:** Python 3, dataclasses, Gradio Markdown, pytest, existing RAG v2 evidence models.

---

### Task 1: Lock the presentation contract with failing tests

**Files:**
- Modify: `tests/test_graded_evidence_policy.py`
- Create: `tests/test_user_visible_presentation.py`
- Mirror the tests in: `E:/桌面/SSBR（英文版）/tests/`

**Steps:**
1. Add fixtures for direct, indirect, one-sided, conflicting, incomplete-metadata, and duplicate evidence.
2. Assert localized metric/status labels and safe unknown-field fallback.
3. Assert no `EXT-`, `ev-`, `chunk_id`, raw enum, Python/JSON artifact, or opposite-language status enters rendered output.
4. Assert one-sided evidence retains its value but never claims the missing side is worse.
5. Assert weak/direct recommendation dependency behavior and composition-versus-functionalization semantics.
6. Run both test files in both projects and confirm the new assertions fail before implementation.

### Task 2: Implement the shared terminology and safe-text layer

**Files:**
- Create: `scripts/rag_v2/presentation.py`
- Mirror: `E:/桌面/SSBR（英文版）/scripts/rag_v2/presentation.py`

**Steps:**
1. Define canonical bilingual maps for evidence dimensions, properties, statuses, confidence, match levels, recommendation levels, source types, conditions, and conclusion states.
2. Implement field-context-aware localization, including the distinct meanings of time fields.
3. Implement safe fallback without exposing the raw identifier and emit a developer log entry.
4. Implement Markdown/HTML cleanup and user-visible internal-ID detection.
5. Run terminology and leakage tests in both projects.

### Task 3: Build readable evidence references and deduplication

**Files:**
- Modify: `scripts/rag_v2/models.py`
- Modify: `scripts/rag_v2/evidence_fusion.py`
- Modify: `scripts/rag_v2/graded_output.py`
- Mirror all changes in the English project.

**Steps:**
1. Preserve title, author, year, type, journal/school, page, and support text in fused evidence metadata.
2. Create readable-reference resolution with incomplete-metadata fallback.
3. Deduplicate by document identity, page, normalized excerpt, and claim similarity.
4. Replace `_source_label()` ID concatenation with readable references.
5. Replace internal citations in validated answer text after grounding checks.
6. Run citation, deduplication, and leakage tests in both projects.

### Task 4: Unify confidence and relevance semantics

**Files:**
- Modify: `scripts/answer_generator.py`
- Modify: `scripts/qa_engine.py`
- Modify: `scripts/models.py` if a response field is required
- Modify: `demo/app.py`
- Mirror all changes in the English project.

**Steps:**
1. Compute document relevance, condition consistency, evidence strength, evidence coverage, mechanism consistency, and conclusion confidence deterministically.
2. Apply safety caps for low relevance, one-sided comparison, indirect-only evidence, and conflict.
3. Store the profile in response workflow metadata.
4. Use the profile instead of `sufficient => high` in RAG v2 answer generation.
5. Render distinct, explained indicators in the question-answer UI and rename sample match to document relevance.
6. Run confidence mismatch tests and answer-flow tests in both projects.

### Task 5: Enforce recommendation dependency semantics

**Files:**
- Modify: `scripts/rag_v2/graded_output.py`
- Modify: `scripts/qa_engine.py`
- Modify: `demo/app.py`
- Mirror all changes in the English project.

**Steps:**
1. Classify recommendation state as none, candidate, strong, or directly validated.
2. Separate polymer composition parameters from functionalization degree.
3. Gate reagent, degree, and performance claims on the selected modification path and evidence grade.
4. Label inferred ranges and indirect mechanisms as candidates requiring validation.
5. Render reason, grade, conditions, limitations, and validation need for every recommendation.
6. Run no/weak/direct recommendation tests in both projects.

### Task 6: Replace the legacy comparison view with evidence-aware rows

**Files:**
- Modify: `scripts/rag_v2/graded_output.py`
- Modify: `scripts/synthesis/comparison_table.py` only where model compatibility requires it
- Modify: `demo/app.py`
- Mirror all changes in the English project.

**Steps:**
1. Group evidence by canonical metric and comparison arm without combining incompatible conditions.
2. Assign A—D/no-evidence grades and localized data states per arm.
3. Compute direct comparability and bounded conclusion per metric.
4. Show single-side numeric or qualitative evidence with source and conditions.
5. Remove the misleading winner column and suppress the legacy first-value table when fused evidence is available.
6. Run same-condition, one-sided, mismatched-condition, trend-only, and conflict tests in both projects.

### Task 7: Complete UI and dynamic i18n cleanup

**Files:**
- Modify: `demo/app.py`
- Modify: `demo/data_formatter.py`
- Modify: `demo/database_app.py` where shared statuses appear
- Modify relevant report/export renderers found by the scan
- Mirror all changes in the English project.

**Steps:**
1. Route dynamic headings, fields, warnings, empty states, errors, and confidence text through the shared maps.
2. Remove raw query-rewrite enums and developer diagnostics from the normal results area.
3. Ensure formulas and properties use canonical localized labels.
4. Verify English display sanitization still removes all Chinese content.
5. Add static user-visible string scans and dynamic renderer tests.

### Task 8: Regression, runtime, and requirement audit

**Files:**
- Modify: `docs/SSBR_CURRENT_WINDOW_HANDOFF_2026-07-13.md` only after verified completion
- Create: `docs/SSBR_EVIDENCE_PRESENTATION_ACCEPTANCE_2026-07-13.md`

**Steps:**
1. Run the new presentation tests and `test_graded_evidence_policy.py` in both projects.
2. Run full pytest suites in both projects.
3. Run a scoped static scan of all user-visible templates and renderers.
4. Check `http://127.0.0.1:7870/status`, restart only if needed, and submit the eight bilingual core flows.
5. Inspect rendered outputs/screenshots for readability, language purity, ID leakage, duplication, and evidence logic.
6. Audit every explicit objective item and all fifteen tests against authoritative evidence.
7. Record files, root causes, rules, tests, remaining issues, bilingual results, and image-by-image fixes.
