# SSBR English Performance Optimization Audit

- Generated: 2026-06-27
- Scope: retrieval quality, reranking, generation latency, startup behavior, and evaluation coverage.
- Project: `E:\桌面\SSBR（英文版）`

## Executive Summary

The current system is already stable and accurate at the hit-rate level, but there is still meaningful room to improve model performance. The strongest opportunities are:

1. Use a smaller, higher-precision context set for normal QA.
2. Make reranking adaptive instead of always-on for interactive flows.
3. Compress prompt evidence before LLM generation.
4. Expand/tighten the evaluation set so improvements optimize real answer quality, not only Hit@K.
5. Improve startup/runtime configuration so CPU users do not accidentally pay the reranker cost.

One concrete configuration issue was fixed during this audit: the Web UI default rerank setting was still `true`, which contradicted the intended CPU-friendly default. It is now `false` in `demo/app.py`, `.env.example`, and `README.md`.

## Current Evidence

| Area | Evidence |
| --- | --- |
| Literature vector index | 970 chunks |
| Thesis vector index | 529 chunks |
| Retrieval evaluation Top-5 | Hit@5 100.0%, Precision@5 40.0%, MRR 0.917 |
| Retrieval evaluation Top-3 | Hit@3 100.0%, Precision@3 47.2%, MRR 0.917 |
| Retrieval evaluation Top-10 | Hit@10 100.0%, Precision@10 21.7%, MRR 0.917 |
| Light retrieval benchmark | cold first query 9717 ms; warm queries 470-569 ms |
| RAGAS mixed report, 2026-06-21 | Faithfulness 0.828, Answer Relevancy 0.801, Context Precision 0.742, Context Recall 0.945 |
| RAGAS single report, 2026-06-21 | Context Precision 0.917, Context Recall 1.000, average response time 27446 ms |
| RAGAS synthesis report, 2026-06-21 | Context Precision 0.479, Context Recall 0.863, average response time 36049 ms |
| UI availability after fix | HTTP 200 at `http://127.0.0.1:7862` |

## Findings And Recommendations

### P0 - Keep Web UI Rerank Off By Default

Status: fixed during this audit.

Problem:
- `demo/app.py` had `UI_ENABLE_RERANK = _env_bool("RAG_UI_ENABLE_RERANK", True)`.
- `.env.example` and `README.md` also showed `RAG_UI_ENABLE_RERANK=true`.
- On CPU, the reranker model can take tens of seconds to load and can dominate first-query latency.

Change made:
- `demo/app.py` now defaults to `False`.
- `.env.example` now says `RAG_UI_ENABLE_RERANK=false`.
- `README.md` documents that UI rerank should be enabled only for quality measurement or machines that can tolerate the load.

Expected benefit:
- More predictable interactive latency and fewer apparent first-query hangs.

### P1 - Prefer Top-3 Evidence For Normal QA

Problem:
- The evaluation shows Top-3 preserves Hit@K and MRR while improving precision:
  - Top-3: Precision 47.2%
  - Top-5: Precision 40.0%
  - Top-10: Precision 21.7%
- For LLM generation, extra marginal candidates add prompt noise and can weaken answer focus.

Recommendation:
- Keep `rerank_candidates` around 8-10 for candidate discovery.
- Use only Top-3 evidence for normal `answer()` prompts unless the query is explicitly synthesis/comparison.
- Keep Top-5 for synthesis and cross-KB comparison, where broader context is useful.

Implementation idea:
- Add `QA_PROMPT_TOP_K=3`.
- In `QAEngine.answer()`, retrieve/rerank as now, but pass only the prompt-top-k ranked results to `AnswerGenerator.generate()`.
- Keep the full ranked list available in the UI as optional evidence.

Expected benefit:
- Better answer focus, lower token cost, and likely lower hallucination risk without hurting Hit@K.

### P1 - Add Evidence Compression Before LLM Generation

Problem:
- `QAEngine._search_candidates()` builds candidate content as retrieved chunk plus full summary.
- `prompt_templates._format_samples()` can pass up to 2800 characters per candidate to the LLM.
- This is safe for provenance but expensive and may dilute the highest-signal retrieved evidence.

Recommendation:
- Build a compact evidence payload per candidate:
  - retrieved chunk
  - one-sentence summary
  - functionalization fields
  - key quantitative fields
  - limitations/status
  - source metadata
- Keep full summary only behind a debug flag or for detailed sample inspection, not ordinary QA generation.

Implementation idea:
- Add `QA_PROMPT_MAX_DOCUMENT_CHARS=1200`.
- Add `QA_INCLUDE_FULL_SUMMARY_IN_PROMPT=false`.
- Reuse `SampleAggregator` output as the primary prompt payload.

Expected benefit:
- Lower LLM latency, better answer relevancy, and less distractor text.

### P1 - Adaptive Reranking

Problem:
- Reranking is valuable but costly on CPU.
- Not every query needs cross-encoder reranking. Explicit sample-ID queries, DOI queries, and high-confidence vector results can skip it.

Recommendation:
- Add an adaptive rerank policy:
  - Skip rerank for explicit `SSBR-###`, `THESIS-...`, or DOI-targeted queries.
  - Skip rerank when top vector similarity margin is high.
  - Use rerank for ambiguous comparison/synthesis queries.
  - Use rerank in RAGAS/offline quality mode.

Implementation idea:
- Add `RERANK_POLICY=adaptive|always|never`.
- Add margin thresholds, e.g. `RERANK_SKIP_TOP_MARGIN=0.08`.

Expected benefit:
- Better interactive latency while preserving rerank quality for hard queries.

### P1 - Source-Aware Query Routing

Problem:
- Literature and thesis KBs are always searched together.
- This is good for recall, but ordinary literature queries can receive thesis distractors and thesis queries can receive literature distractors.

Current mitigation:
- Thesis weight is query-sensitive (`RAG_THESIS_WEIGHT=0.92`, `RAG_THESIS_QUERY_WEIGHT=1.05`).

Recommendation:
- Add explicit source routing before retrieval:
  - thesis/dissertation terms -> thesis-prioritized search
  - `SSBR-###` or reagent/sample-specific questions -> literature-prioritized search
  - synthesis/cross-KB language -> balanced search

Expected benefit:
- Higher context precision, especially for synthesis where current RAGAS context precision is only 0.479.

### P2 - Improve Evaluation Labels And Coverage

Problem:
- Retrieval Hit@K is saturated at 100%, so it no longer distinguishes good from better.
- Top-K precision is low for single-answer queries because only one result is labeled relevant.
- RAGAS synthesis context precision is weak, and several detailed synthesis cases report context precision 0.000.

Recommendation:
- Expand `evaluation/test_queries.yaml` with:
  - more hard negative queries
  - exact-answer queries
  - cross-KB comparison queries
  - thesis-only queries
  - rejected/validity queries
- Add nDCG@K or MAP@K instead of relying only on Hit/Precision/MRR.
- Re-label acceptable related samples where domain-adjacent results are genuinely useful.

Expected benefit:
- Better tuning signal and less risk of optimizing for a too-small test set.

### P2 - Add Answer-Level Regression Checks

Problem:
- Current retrieval evaluation does not verify that generated answers include required facts.
- RAGAS exists but is expensive and not run on every change.

Recommendation:
- Add a small rule-based answer regression suite for 8-12 known questions.
- Check required citations, key numeric values, and prohibited claims.

Expected benefit:
- Faster confidence before running full RAGAS.

### P2 - Separate Interactive And Evaluation Profiles

Problem:
- The project has competing goals:
  - interactive UI latency
  - maximum reranked answer quality
  - strict RAGAS measurement

Recommendation:
- Add named profiles:
  - `interactive`: no UI rerank, Top-3 prompt, compact evidence
  - `quality`: adaptive/always rerank, Top-5 evidence, full evaluation
  - `batch_eval`: rerank preloaded, fixed seeds, full reports

Expected benefit:
- Fewer accidental slow runs and clearer performance comparisons.

### P3 - Optional Local Embedding Cache For Queries

Problem:
- Warm retrieval is already about 0.5 seconds, mostly due to embedding API roundtrip.
- Repeated evaluation queries pay this cost repeatedly.

Recommendation:
- Cache query embeddings by normalized query text and embedding signature.

Expected benefit:
- Faster repeated evaluation and UI repeated searches.

## Concrete Next Implementation Order

1. Keep the Web UI rerank default fix already made.
2. Add `QA_PROMPT_TOP_K=3` and compact evidence payloads.
3. Add `RERANK_POLICY=adaptive`.
4. Add source-aware retrieval routing.
5. Expand evaluation labels and add nDCG/MAP.
6. Add small answer-level regression checks.
7. Add named runtime profiles.
8. Add query embedding cache.

## Verification To Use After Implementing The Next Round

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check demo\app.py scripts tests
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick --timeout-seconds 60
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 3 --output evaluation\report_perf_audit_top3.md
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 5 --output evaluation\report_after_retrieval_tuning.md
```
