# Constraint-Aware Reranking Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Preserve explicit current-corpus documents and required knowledge sources through bilingual query rewriting, retrieval, full reranking, and final evidence selection without degrading unconstrained queries.

**Architecture:** Add a deterministic bilingual retrieval-constraint contract, propagate it through canonicalization and the strict-to-canonical search adapter, and apply a post-score constraint-aware selector that retains real explicit-document and required-source candidates. Keep the full cross-encoder and existing score calculation intact; only the final top-k selection becomes constraint aware.

**Tech Stack:** Python 3.10, dataclasses, regex, pytest, ChromaDB canonical indexes, BAAI/bge-reranker-base, existing RAG v2 workflow.

---

### Task 1: Freeze the defect with unit and integration tests

**Files:**
- Create: `tests/test_constraint_aware_reranking.py`
- Modify: `tests/test_bilingual_semantic_parity.py`
- Modify: `tests/test_question_rewriter.py`
- Modify: `tests/test_canonical_source_policy.py`

**Steps:**

1. Add failing tests that extract and normalize one, two, and three current IDs in both languages.
2. Add a failing test proving canonical ZH/EN pairs retain identical explicit IDs and stable domain tokens.
3. Add a failing test proving the strict-to-canonical adapter passes explicit entities and required sources.
4. Add reranker tests with deterministic fake cross-encoder scores where requested documents would otherwise rank below `top_k`.
5. Add tests that all candidates are still scored, missing IDs are not fabricated, required source floors survive, and unconstrained ranking is unchanged.
6. Run the focused tests and record the expected failures.

### Task 2: Add deterministic retrieval constraints

**Files:**
- Create: `scripts/utils/retrieval_constraints.py`
- Modify: `scripts/rag_v2/bilingual.py`
- Modify: `scripts/utils/question_rewriter.py`

**Steps:**

1. Implement normalized current/qualified ID extraction and optional legacy resolution.
2. Implement ordered required-source derivation and bilingual stable-term extraction.
3. Append only stable constraints to `CanonicalQuery.retrieval_query` and expose them in `to_dict()`.
4. Extend rewriter required-term validation to current Journal/Thesis/Patent IDs.
5. Run Task 1 canonicalization/rewriter tests until green.

### Task 3: Propagate constraints into real retrieval

**Files:**
- Modify: `scripts/rag_v2/query_planner.py`
- Modify: `scripts/rag_search.py`

**Steps:**

1. Extract explicit entities from both original and retrieval queries in the strict planner.
2. Derive single-source or balanced policy from those entities before subquery generation.
3. Add explicit entities to plan diagnostics.
4. Pass them into the canonical search plan in `_legacy_plan_from_strict()`.
5. Mark real candidates with explicit-document and required-source metadata.
6. Run planner, adapter, multisource, and no-rerank 10-pair integration checks.

### Task 4: Make full reranking constraint aware

**Files:**
- Modify: `scripts/utils/evidence_packer.py`
- Modify: `scripts/reranker.py`

**Steps:**

1. Put canonical Document ID at the start of every cross-encoder evidence view.
2. Implement a pure selection helper over already scored results.
3. Reserve the best real candidate for every requested document.
4. Reserve the best remaining candidate for every required source.
5. Fill remaining slots in unchanged score order and attach audit diagnostics.
6. Verify fake-model tests prove every input candidate was scored.
7. Verify unconstrained output ordering is byte-for-byte equivalent at the ID level.

### Task 5: Synchronize the independent English runtime

**Files:**
- Create: `E:/桌面/SSBR（英文版）/scripts/utils/retrieval_constraints.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/utils/question_rewriter.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/rag_v2/query_planner.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/rag_search.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/reranker.py`
- Create or modify matching English tests under `E:/桌面/SSBR（英文版）/tests/`

**Steps:**

1. Port the same normalized constraint extractor without overwriting English-localized generation behavior.
2. Preserve current IDs in English rewriter validation and planning.
3. Apply identical explicit-document/required-source selection semantics after full scoring.
4. Run focused English tests, then the English full suite.

### Task 6: Run live bilingual defect verification

**Files:**
- Create: `evaluation/reranker_optimization_20260806/before_after.json`
- Create: `evaluation/reranker_optimization_20260806/review.md`

**Steps:**

1. Run all 10 ZH and 10 EN cases through RAG v2 with reranker disabled and record expected-document recall/source coverage.
2. Run all 10 ZH and 10 EN cases with the real reranker enabled and record the same metrics plus latency/cache state.
3. Assert both languages meet 1.000 expected-document recall and required-source coverage at Top-8.
4. Run the formal Chinese system benchmark and strict RAGAS evaluation with the unchanged 10-case set.
5. Generate the same historical charts and compare before/after metrics.

### Task 7: Regression and completion audit

**Files:**
- Modify: `docs/ragas-evaluation-guide.md` if operational commands or diagnostics changed.

**Steps:**

1. Run Python compilation for all changed modules in both projects.
2. Run the Chinese full pytest suite.
3. Run the English full pytest suite.
4. Audit changed paths to confirm no database documents, indexes, ingestion outputs, or unrelated UI logic changed.
5. Review every acceptance criterion against concrete test/report evidence.
6. Document remaining risks and only mark the goal complete if all criteria are proven.

