# SSBR Bilingual Version Parity Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** Make semantically equivalent Chinese and English SSBR requests use one canonical query, one retrieval/inference runtime, one structured result contract, and locale-only rendering.

**Architecture:** The Chinese workspace is the canonical runtime and index owner. Both language entry points receive a locale plus the same canonical root; semantic normalization and parity serialization sit before and after the shared core pipeline, while localized shells render the same schema.

**Tech Stack:** Python 3.11, Gradio, FastAPI, existing strict RAG v2 modules, pytest.

---

### Task 1: Lock semantic equivalence with failing tests

**Files:**
- Create: `tests/test_bilingual_semantic_parity.py`
- Create: `tests/test_bilingual_result_contract.py`

**Steps:**
1. Add the five required Chinese/English query pairs and typo/phrase variants.
2. Assert canonical objects, retrieval queries, planner types, required fields and subqueries are identical.
3. Add fake response fixtures and assert language-independent result fingerprints are identical.
4. Run the tests and confirm they fail before implementation.

### Task 2: Implement canonical semantic normalization

**Files:**
- Create: `scripts/rag_v2/bilingual.py`
- Modify: `scripts/utils/query_expansion.py`
- Modify: `scripts/utils/question_rewriter.py`
- Modify: `scripts/qa_engine.py`

**Steps:**
1. Define `CanonicalQuery`, canonical entity/property enums and bilingual alias rules.
2. Normalize white-carbon-black/silica, dispersion, wet grip, rolling resistance, hydroxyl/epoxy functionalization, Payne effect and Tg.
3. Generate one deterministic retrieval query and semantic cache key.
4. Make planner, rewriter and query caches consume the canonical query.
5. Run semantic and existing rewriter/planner tests.

### Task 3: Unify runtime, retrieval parameters and prompts

**Files:**
- Modify: `demo/unified_app.py`
- Modify: `scripts/qa_engine.py`
- Modify: `scripts/answer_generator.py`
- Modify: `scripts/utils/llm_client.py`
- Modify: `scripts/utils/prompt_templates.py`
- Modify: `.env.example`
- Modify: `E:/桌面/SSBR（英文版）/demo/app.py`

**Steps:**
1. Inject `SSBR_CANONICAL_PROJECT_ROOT` and `SSBR_LOCALE` from the unified launcher.
2. Load the canonical `scripts` package for both language apps.
3. Keep only a locale output instruction in Prompt construction; evidence and decision prompts remain shared.
4. Use temperature=0, top_p=1, one seed and identical top-k/threshold settings.
5. Resolve English display documents by canonical document ID without changing ranking or evidence identity.
6. Run QA/core tests in both workspaces.

### Task 4: Add the language-independent result contract

**Files:**
- Modify: `scripts/rag_v2/bilingual.py`
- Modify: `scripts/models.py`
- Modify: `scripts/qa_engine.py`

**Steps:**
1. Serialize canonical query, ordered documents, evidence, recommendations, comparison rows, formulation, confidence, limitations and citations.
2. Define stable table schemas for QA, synthesis, comparison and formula modes.
3. Compute a deterministic parity fingerprint excluding localized prose.
4. Store contract and fingerprint in workflow metadata.
5. Run contract tests and repeated-run tests.

### Task 5: Align the UI/component contract

**Files:**
- Create: `demo/ui_contract.py`
- Modify: `demo/app.py`
- Modify: `demo/data_formatter.py`
- Modify: `E:/桌面/SSBR（英文版）/demo/app.py`
- Modify: `E:/桌面/SSBR（英文版）/demo/data_formatter.py`

**Steps:**
1. Define shared page IDs, feature IDs, table column IDs, spacing, width, control height and breakpoints.
2. Make both localized shells render the same input/output blocks and table schemas.
3. Keep one canonical result key across locale switches.
4. Add empty/loading/error/download/detail states to the contract.
5. Run static UI parity and language-purity tests.

### Task 6: Execute required regression and runtime validation

**Files:**
- Create: `tests/test_bilingual_ui_contract.py`
- Create: `evaluation/bilingual_parity_20260713.md`

**Steps:**
1. Run semantic, result-contract, UI, language-purity and determinism tests.
2. Run full pytest suites for both projects.
3. Restart the unified service and submit the five required bilingual flows.
4. Save structured diffs for QA, search-only, synthesis, comparison and formula.
5. Record image-group conclusions, modified files, remaining limitations and final pass counts.

### Task 7: Commit (only with explicit user authorization)

**Files:** all task files above.

**Steps:**
1. Review `git diff` without touching unrelated dirty files.
2. Stage only bilingual-parity files.
3. Commit after the user explicitly requests a commit.
