# QA Retrieval and Generation Restoration Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Restore the useful, evidence-rich intelligent-QA output while preserving the current UI layout, canonical three-library database, visible IDs, upload flow, and non-QA features.

**Architecture:** Keep the canonical page-level lexical/vector/evidence indexes as the evidence layer. Add a small local BGE document-level semantic index over the accepted bilingual summaries, use it to rerank and deduplicate ordinary QA/search candidates, then feed the selected canonical summaries to the existing LLM answer generator. Strict evidence-gated generation remains active for numeric/condition-sensitive requests, while ordinary direct/mechanism/property questions use the prior natural-language synthesis path with numeric validation.

**Tech Stack:** Python 3.10, sentence-transformers, BAAI/bge-small-zh-v1.5, NumPy, canonical Markdown summaries, Chroma/SQLite retrieval, pytest.

---

### Task 1: Document-level semantic retrieval

**Files:**
- Create: `scripts/utils/document_semantic_index.py`
- Modify: `scripts/rag_search.py`
- Test: `tests/test_qa_quality_restoration.py`

**Steps:**
1. Write tests proving that semantic document scores promote relevant documents, one document occupies only one recommendation position, and exact-ID queries bypass semantic reranking.
2. Implement a lazily loaded, persistent index over `summary_zh.md` and `summary_en.md`, using the locally cached BGE model and a batch/signature-specific cache.
3. Inject the ranker into `RAGSearchEngine` and apply it only to ordinary direct/mechanism/property QA and search-only requests.
4. Run the focused tests and verify the same sample question promotes silica-dispersion theses.

### Task 2: Restore evidence-rich LLM generation

**Files:**
- Modify: `scripts/qa_engine.py`
- Modify: `scripts/utils/prompt_templates.py`
- Test: `tests/test_qa_quality_restoration.py`
- Update: `tests/test_rag_v2_core.py` only if the existing contract must distinguish ordinary and strict question types.

**Steps:**
1. Write tests proving that the original user wording is retained, ordinary QA calls the natural-language generator, and the static graded table cannot overwrite the generated answer.
2. Resolve selected canonical documents to the locale-appropriate summary and extract query-relevant, page-traceable sections for generation.
3. Continue using strict `AnswerContext` generation for numeric/condition-sensitive questions; use the prior synthesis generator for direct/mechanism/property questions.
4. Update prompt source labels for `cn_thesis` and `en_thesis`, require actionable evidence-backed recommendations, and prohibit placeholder rows or unsupported numbers.

### Task 3: Build and verify the shared semantic cache

**Files:**
- Generated cache under `.cache/document_semantic/`

**Steps:**
1. Build the cache once from all 141 accepted canonical documents and verify 282 localized summary vectors with no quarantined entries.
2. Run the sample question in Chinese and English; verify relevant document IDs, useful recommendations, source titles, and page evidence.
3. Run targeted QA, bilingual, retrieval, and presentation tests.
4. Run the complete test suite, restart both localized services, and verify existing HTTP/UI entry points without changing layout.

### Task 4: Delivery

**Files:**
- Update: `docs/plans/2026-07-14-qa-retrieval-generation-restore.md` if implementation facts differ from the plan.

**Steps:**
1. Report the diagnosed regression causes, exact files changed, before/after retrieval results, tests, and any remaining model limitations.
2. Do not commit, stage, reset, or overwrite unrelated dirty-worktree changes unless explicitly requested by the user.
