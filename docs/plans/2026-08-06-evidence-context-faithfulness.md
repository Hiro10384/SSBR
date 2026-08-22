# Evidence Context Selection and Answer Faithfulness Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Preserve all existing retrieval capability while selecting query-relevant evidence chunks and producing citation-complete, evidence-faithful bilingual answers.

**Architecture:** Extend canonical queries with language-independent request facets, then add a deterministic selector between evidence fusion and generation. Keep the full evidence pool for sufficiency and diagnostics, expose only the selected real evidence packets to generation and RAGAS, and apply a task-aware prompt plus one same-model grounding repair when validation fails.

**Tech Stack:** Python 3.11/3.12, dataclasses, existing SSBR RAG v2, BAAI bge reranker, pytest, RAGAS, existing bilingual locale layer.

---

### Task 1: Freeze the failing contracts

**Files:**
- Create: `tests/test_evidence_context_selector.py`
- Create: `tests/test_answer_faithfulness_contract.py`
- Modify: `tests/test_bilingual_semantic_parity.py`
- Modify: `tests/test_current_bilingual_evaluation.py`

**Step 1:** Add paired Chinese/English assertions for request facets covering process conditions, efficiency, evidence roles, preparation/application, mechanism, quantitative effects, benefits and limitations.

**Step 2:** Add synthetic evidence items proving the selector keeps every explicit document/source, covers available facets, rejects near duplicates and remains deterministic without fabricating missing evidence.

**Step 3:** Add prompt assertions proving cross-library evidence synthesis does not force a recommendation table and requires claim-level evidence IDs.

**Step 4:** Add evaluator assertions proving generation evidence packets are preferred over arbitrary summary prefixes.

**Step 5:** Run the new tests and confirm they fail for the intended missing contracts.

Run: `.venv\\Scripts\\python.exe -m pytest -q tests/test_evidence_context_selector.py tests/test_answer_faithfulness_contract.py tests/test_bilingual_semantic_parity.py tests/test_current_bilingual_evaluation.py`

Expected: failures identify missing facets, selector, task-aware prompt and generation-context extraction.

### Task 2: Preserve bilingual request facets through planning

**Files:**
- Modify: `scripts/rag_v2/bilingual.py`
- Modify: `scripts/rag_v2/query_planner.py`
- Modify: `scripts/rag_v2/models.py`
- Test: `tests/test_bilingual_semantic_parity.py`
- Test: `tests/test_rag_v2_core.py`

**Step 1:** Add `request_facets` to `CanonicalQuery` with bilingual aliases and canonical retrieval tokens.

**Step 2:** Ensure source-only detection does not erase a more specific numeric, condition, mechanism or property intent.

**Step 3:** Map facets to required fields, including end-capping efficiency, process conditions, formulation boundaries and dynamic-performance metrics.

**Step 4:** Assert current 10 Chinese/English cases yield the same facets, explicit entities, source policy and required-field contract.

**Step 5:** Run the focused planner/parity tests.

Expected: all pass and no existing question type is downgraded.

### Task 3: Implement deterministic generation-context selection

**Files:**
- Create: `scripts/rag_v2/evidence_context.py`
- Modify: `scripts/rag_v2/workflow.py`
- Modify: `scripts/rag_v2/models.py`
- Test: `tests/test_evidence_context_selector.py`

**Step 1:** Implement normalized text extraction, facet matching, document/source identity and near-duplicate detection for real evidence items.

**Step 2:** Implement constraint-first selection: explicit-document floor, required-source floor, available-facet coverage, required-field coverage, then score-ordered fill under an unchanged-or-larger character budget.

**Step 3:** Store selected evidence IDs and diagnostics in `AnswerContext` and `RetrievalTrace`; retain the full `EvidencePool` for sufficiency and citations.

**Step 4:** Build `structured_evidence_summary` only from selected items with enough local evidence text and stable ordering.

**Step 5:** Run selector and workflow tests.

Expected: target/facet coverage is complete whenever real matching evidence exists, while missing facets are explicitly diagnosed.

### Task 4: Make generation task-aware and claim-grounded

**Files:**
- Create: `scripts/utils/claim_grounding.py`
- Modify: `scripts/utils/prompt_templates.py`
- Modify: `scripts/answer_generator.py`
- Modify: `scripts/qa_engine.py`
- Test: `tests/test_answer_faithfulness_contract.py`
- Test: `tests/test_synthesis_quality_restoration.py`

**Step 1:** Add bilingual synthesis profiles for evidence synthesis, process/numeric answer, comparison and recommendation; recommendation tables appear only when requested.

**Step 2:** Require every factual/numeric/comparative claim to cite one of the selected evidence IDs and require each requested document to be represented.

**Step 3:** Validate citation IDs, claim citation coverage and numeric grounding before rendering internal IDs.

**Step 4:** On validation failure, run one repair pass with the same configured full model and selected evidence; if it still fails, use an evidence-bounded deterministic answer.

**Step 5:** Return the exact selected generation evidence through existing response `evidence_packets` and add validation diagnostics.

**Step 6:** Run answer/synthesis tests.

Expected: CUR-003-style supported numbers are no longer blocked because the correct chunks are present; unsupported claims cannot survive validation.

### Task 5: Align RAGAS contexts with actual generation evidence

**Files:**
- Modify: `scripts/evaluation/ragas_evaluator.py`
- Test: `tests/test_current_bilingual_evaluation.py`

**Step 1:** Add a helper that renders contexts from response evidence packets using qualified ID, title, page, metric, condition and exact evidence text.

**Step 2:** Deduplicate packet contexts without reordering them and use the legacy full-summary prefix only when packets are absent.

**Step 3:** Record context provenance in the prepared dataset and report diagnostics.

**Step 4:** Run evaluator tests.

Expected: RAGAS sees the same evidence as the answer model and no ground-truth text is injected into retrieval contexts.

### Task 6: Synchronize full English capability

**Files:**
- Create/Modify corresponding files under `E:/桌面/SSBR（英文版）/scripts/`
- Create: `E:/桌面/SSBR（英文版）/tests/test_evidence_context_selector.py`
- Create: `E:/桌面/SSBR（英文版）/tests/test_answer_faithfulness_contract.py`

**Step 1:** Port the selector, model fields, planning facets, prompt profiles, validation and QA integration without changing the English project’s database/index ownership.

**Step 2:** Assert English user-visible prose remains English and unsupported patent data is never synthesized where that project lacks a patent library.

**Step 3:** Run the English focused RAG suite and compile all changed modules.

Expected: functional parity with the main English locale, without a lighter model or smaller candidate pool.

### Task 7: Real verification, regression and review

**Files:**
- Create: `evaluation/context_faithfulness_optimization_20260806/`
- Create: `evaluation/context_faithfulness_optimization_20260806/review.md`
- Create: `evaluation/context_faithfulness_optimization_20260806/before_after_metrics.json`

**Step 1:** Run focused bilingual tests, then the full main-project suite and the English-project suite; classify unrelated pre-existing/concurrent failures separately.

**Step 2:** Run the current 10-case real Chinese system evaluation and strict RAGAS without rule fallback.

**Step 3:** Generate the same PNG/PDF chart set as the prior report.

**Step 4:** Compare per-case context precision/recall/faithfulness, overall metrics, target-document recall, source coverage and latency against `reranker_optimization_20260806`.

**Step 5:** Write a review proving whether the defect is solved, documenting residual boundaries without overstating improvements.

Expected: no target/source regression, zero-context synthesis failures eliminated or explicitly tied to absent source evidence, and a reproducible report for the user’s next decision.
