# Current Three-Library Bilingual Evaluation Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build and run a current-database, strictly aligned Chinese/English RAGAS and system-evaluation suite without changing production functionality.

**Architecture:** Keep all implementation inside evaluation modules and tests. A single paired dataset contract feeds both the locale-aware RAGAS runner and the three-library system benchmark, while existing output metrics and figure names remain compatible with prior runs.

**Tech Stack:** Python 3.11, pytest, RAGAS, existing SSBR QA/RAG pipeline, matplotlib, CSV/JSON/Markdown

---

### Task 1: Lock the bilingual current-corpus contract

**Files:**
- Create: `scripts/evaluation/current_dataset.py`
- Create: `tests/test_current_bilingual_evaluation.py`

**Steps:**

1. Write failing tests asserting exactly ten Chinese/English case pairs with identical IDs, task types, categories, difficulties, expected sources, and expected current document IDs.
2. Assert coverage of journal, thesis, patent, pairwise cross-library, and all-three-library cases.
3. Assert every expected `library::Visible-ID` resolves to an accepted record in the active canonical batch.
4. Implement the bilingual case dataclass, dataset metadata, corpus snapshot reader, and validation helpers.
5. Run `./.venv/Scripts/python.exe -m pytest tests/test_current_bilingual_evaluation.py -q`; expect all tests to pass.

### Task 2: Make the RAGAS runner current-corpus and locale aware

**Files:**
- Modify: `scripts/evaluation/ragas_evaluator.py`
- Modify: `tests/test_current_bilingual_evaluation.py`

**Steps:**

1. Add failing tests for locale propagation, task-aware answer versus synthesis execution, and backward-compatible mode handling.
2. Add case ID, task type, locale, dataset version, active batch, and corpus-count metadata without removing historical metric fields.
3. Add `--language zh|en` and canonical `--mode current`; retain `dual` as a compatibility alias and preserve `single`, `synthesis`, and `all`.
4. Configure QA generation with the selected locale and use each case's declared task type.
5. Localize Markdown report structure and keep strict RAGAS failure behavior.
6. Run the targeted test file and Python compilation checks.

### Task 3: Upgrade the system benchmark to all three libraries

**Files:**
- Modify: `scripts/evaluation/dual_kb_performance.py`
- Modify: `tests/test_current_bilingual_evaluation.py`

**Steps:**

1. Add failing tests for bilingual case parity, three-library vector reporting, historical performance-stage keys, and report schema.
2. Source cases from `current_dataset.py`, including patent and all-three-library expectations.
3. Add `--language zh|en`, localized Markdown, active-corpus metadata, expected-document recall, and three-library source coverage.
4. Preserve raw search, reranked search, ordinary answer, synthesis, startup, warm-up, memory, and latency summaries.
5. Run targeted tests and a zero/diagnostic-run schema check before live benchmarking.

### Task 4: Preserve and localize the established figures

**Files:**
- Modify: `scripts/evaluation/visualize_ragas.py`
- Create: `tests/test_current_evaluation_visualization.py`

**Steps:**

1. Add a synthetic paired CSV/performance fixture and a failing test for the complete expected figure-name set.
2. Read locale and current category metadata from the report, with an explicit `--language` override.
3. Update category labels from the old two-library taxonomy to the current taxonomy while preserving historical plots.
4. Update the system-performance plot title and vector/source wording to three libraries.
5. Generate the same PNG/PDF charts for Chinese and English and compare output sets.

### Task 5: Verify isolation and regressions

**Files:**
- Evaluation files and tests only

**Steps:**

1. Review `git diff --name-only` and fail the task if any production module outside the approved evaluation/test/docs scope was modified by this work.
2. Run focused evaluation tests.
3. Run the complete existing pytest suite.
4. Run syntax compilation on all modified evaluation scripts.
5. Confirm the production application smoke tests still pass.

### Task 6: Execute and package the Chinese evaluation

**Files:**
- Generate under: `evaluation/current_three_library_zh_<timestamp>/`

**Steps:**

1. Capture the active corpus/index snapshot and non-secret model configuration.
2. Run the ten-case Chinese strict RAGAS evaluation with real QA generation.
3. Run the Chinese system benchmark using the same dataset contract.
4. Generate Markdown, CSV, JSON, PNG, and PDF outputs matching the previous result types.
5. Validate that every expected file is non-empty and every formal metric is finite.
6. Summarize overall, category-level, retrieval, latency, memory, and failure findings for the user, with direct links to reports and figures.

