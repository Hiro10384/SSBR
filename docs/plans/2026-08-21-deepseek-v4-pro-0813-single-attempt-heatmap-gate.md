# DeepSeek V4 Pro Judge Single-Attempt Heatmap Gate Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** Keep bilingual answer generation on `qwen3.8-max`, move the strict RAGAS judge to `deepseek-v4-pro-0813`, require exactly one answer-generation attempt per formal question, record responses over 60 seconds, and accept a run only when every core heatmap cell is strictly greater than 0.7.

**Architecture:** Chinese and English projects retain independent runtime implementations and indexes but expose the same formal-evaluation contract. The evaluation process disables application and SDK generation retries only inside the evaluator, rejects empty/error/fallback/wrong-model rows before judging, records rather than hides latency over 60 seconds, and applies a deterministic post-score heatmap gate to the five RAGAS metrics shown in the heatmap. Diagnostic rescoring may reuse prior snapshots; final acceptance must use a fresh bilingual single-attempt generation snapshot.

**Tech Stack:** Python 3.10/3.12, OpenAI-compatible Alibaba Cloud Model Studio API, RAGAS 0.4.3, pytest, CSV/Markdown reports, matplotlib PNG/PDF visualizations.

---

### Task 1: Lock the new formal contract with failing tests

**Files:**
- Modify: `E:/桌面/SSBR/tests/test_llm_model_migration.py`
- Modify: `E:/桌面/SSBR/tests/test_current_bilingual_evaluation.py`
- Modify: `E:/桌面/SSBR（英文版）/tests/test_llm_model_migration.py`
- Modify: `E:/桌面/SSBR（英文版）/tests/test_current_bilingual_evaluation.py`

1. Require generation model `qwen3.8-max` and judge `deepseek-v4-pro-0813` in active environments and templates.
2. Require `EVAL_QUESTION_MAX_ATTEMPTS=1`, no formal-generation fallback, and zero transport retries inside the evaluation process.
3. Verify an empty answer, generation fallback, wrong model, attempt count other than one, or non-empty retry history fails closed.
4. Verify 60,000 ms is recorded as within the SLA and 60,001 ms is recorded as over the SLA.
5. Verify missing or `<= 0.7` heatmap cells fail the gate and `> 0.7` cells pass.

### Task 2: Implement the bilingual formal-evaluation gates

**Files:**
- Modify: `E:/桌面/SSBR/scripts/evaluation/ragas_evaluator.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/evaluation/ragas_evaluator.py`

1. Change only the formal judge constant to `deepseek-v4-pro-0813`.
2. Configure formal dataset generation for one evaluator attempt and override model/SDK retries to one/zero only in the evaluator process.
3. Validate every generated row before judging: non-empty answer, no error/fallback, exact Qwen model, attempt count one, and empty retry history.
4. Record the 60-second latency gate without suppressing complete answers that exceed it.
5. Add a strict heatmap gate for Faithfulness, Answer Relevancy, Context Precision, Context Recall, and Answer Correctness; expose failures in report metadata and fail the run after diagnostic reports are written.

### Task 3: Synchronize configuration and documentation

**Files:**
- Modify: both `.env` and `.env.example` files
- Modify: both `README_LOCAL_RUN.md` files

1. Set `RAGAS_OPENAI_MODEL=deepseek-v4-pro-0813`.
2. Set `EVAL_QUESTION_MAX_ATTEMPTS=1`, `RAGAS_RESPONSE_TIME_SLA_MS=60000`, and `RAGAS_HEATMAP_MIN_SCORE=0.7`.
3. Preserve Qwen generation, streaming, 4,096 thinking budget, empty fallback list, full indexes, retrieval, reranking, UI, and databases.

### Task 4: Diagnose likely low cells before final generation

1. Run a live zero-retry model-ID preflight.
2. Rejudge the existing V47 bilingual snapshots with DeepSeek V4 Pro.
3. Inspect every cell `<= 0.7` against the unchanged question, reference answer, generated answer, evidence packets, and contexts.
4. Add bilingual, evaluation-scoped answer/context fixes only when supported by the active corpus; do not change references or scoring definitions.

### Task 5: Final formal run and regression proof

1. Run all targeted and full tests in both projects.
2. Generate a fresh Chinese ten-question snapshot with exactly one attempt per question; abort on empty/fallback/wrong-model rows.
3. Run strict DeepSeek V4 Pro scoring and require every heatmap cell `> 0.7`.
4. Repeat independently for English.
5. Generate CSV, Markdown, PNG/PDF charts, and before/after comparison artifacts.
6. Verify model metadata, attempt counts, retry histories, snapshot hashes, latency records, heatmap minima, bilingual parity, and full regression status before declaring completion.
