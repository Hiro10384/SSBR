# Qwen3.8-Max Bilingual Evaluation Migration Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** Migrate only the Chinese and English answer-generation paths to Alibaba Cloud `qwen3.8-max`, with bounded thinking, streaming transport, and per-question retry/resume, while keeping the strict RAGAS judge on `deepseek-v4-flash-0731`.

**Architecture:** Each language project keeps its own runtime implementation and active index. The shared behavioral contract is generation model `qwen3.8-max`, streaming enabled, thinking enabled with an explicit token budget, no alternate model fallback, and a formal evaluation lock that independently validates the generation and judge models. Existing dataset snapshots remain the recovery boundary so only failed questions are regenerated.

**Tech Stack:** Python 3.12, OpenAI-compatible SDK, Alibaba Cloud Model Studio, pytest, RAGAS 0.4.3, Markdown/CSV evaluation reports, matplotlib visualizations.

---

### Task 1: Lock the migration contract with failing tests

**Files:**
- Modify: `E:/桌面/SSBR/tests/test_llm_client_reliability.py`
- Modify: `E:/桌面/SSBR/tests/test_llm_model_migration.py`
- Modify: `E:/桌面/SSBR/tests/test_current_bilingual_evaluation.py`
- Modify: `E:/桌面/SSBR（英文版）/tests/test_llm_client_reliability.py`
- Create: `E:/桌面/SSBR（英文版）/tests/test_llm_model_migration.py`
- Modify: `E:/桌面/SSBR（英文版）/tests/test_current_bilingual_evaluation.py`

1. Assert the default generation model is `qwen3.8-max` in both projects.
2. Assert Qwen generation defaults to streaming, enables thinking, and sends one explicit 4,096-token `thinking_budget` without `reasoning_effort`.
3. Assert streamed reasoning chunks are ignored, final content chunks are concatenated, and a `length` finish reason is rejected as incomplete.
4. Assert the formal model lock accepts Qwen generation plus DeepSeek judging and rejects a changed generation model, changed judge, missing model metadata, or non-empty fallback list.
5. Assert per-question recovery preserves successful rows and regenerates only failed/fallback rows.
6. Run the selected tests and confirm they fail before implementation.

### Task 2: Implement the bilingual generation client migration

**Files:**
- Modify: `E:/桌面/SSBR/scripts/utils/llm_client.py`
- Modify: `E:/桌面/SSBR/scripts/answer_generator.py`
- Modify: `E:/桌面/SSBR/scripts/qa_engine.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/utils/llm_client.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/answer_generator.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/qa_engine.py`

1. Make `qwen3.8-max` the answer-generation default only.
2. Add an optional positive `thinking_budget` to `LLMConfig`, loaded from `LLM_THINKING_BUDGET`.
3. Default Qwen3.8-Max to streaming and send `stream_options.include_usage=true`.
4. Return only final `content`; consume but never expose `reasoning_content`.
5. Treat empty content and `finish_reason=length` as retryable generation failures.
6. Preserve the existing answer and synthesis token ceilings, grounding validation, evidence-bounded failure marker, and no-model-fallback behavior.

### Task 3: Split formal generation and judge locks

**Files:**
- Modify: `E:/桌面/SSBR/scripts/evaluation/ragas_evaluator.py`
- Modify: `E:/桌面/SSBR（英文版）/scripts/evaluation/ragas_evaluator.py`

1. Define independent formal generation and judge constants.
2. Validate every generated row as `qwen3.8-max` and the RAGAS judge as `deepseek-v4-flash-0731`.
3. Keep strict RAGAS and the current metric definitions unchanged.
4. Keep recursive generation retry scoped to the failed case and preserve successful snapshot rows.
5. Record generation model, judge model, retry count/history, and snapshot hash in reports.

### Task 4: Configure both active projects without changing other LLM workflows

**Files:**
- Modify: `E:/桌面/SSBR/.env`
- Modify: `E:/桌面/SSBR/.env.example`
- Modify: `E:/桌面/SSBR（英文版）/.env`
- Modify: `E:/桌面/SSBR（英文版）/.env.example`
- Modify: `E:/桌面/SSBR/README_LOCAL_RUN.md`
- Modify: `E:/桌面/SSBR（英文版）/README_LOCAL_RUN.md`

1. Set `OPENAI_MODEL=qwen3.8-max` and `RAGAS_OPENAI_MODEL=deepseek-v4-flash-0731`.
2. Set `LLM_STREAM=true`, `LLM_DISABLE_THINKING=false`, and identical bounded budgets in both projects: 4,096 for answer and synthesis tasks.
3. Set the response-time SLA to 45 seconds in both projects, while retaining per-question retry/resume.
4. Keep `LLM_FALLBACK_MODELS` empty and `LLM_ENABLE_FALLBACK=false`.
5. Keep ingestion, translation, localization, embeddings, retrieval, reranking, UI, and database settings unchanged.

### Task 5: Verify behavior and regressions

**Files:**
- Test only: both project test suites.

1. Run the new migration/reliability/evaluation-contract tests in Chinese.
2. Run the mirrored tests in English.
3. Run QA, synthesis, citation, RAGAS, and bilingual parity regression groups.
4. Run both full suites and compare failures with each project's existing baseline.
5. Run one live Chinese and one live English smoke question; verify the model metadata, streaming success, non-empty answer, and no fallback.

### Task 6: Run and publish strict bilingual evaluation

**Files:**
- Create: `E:/桌面/SSBR/evaluation/context_precision_recall_optimization_20260809/zh_ragas_qwen38_max_<run>/`
- Create: `E:/桌面/SSBR（英文版）/evaluation/context_precision_recall_optimization_20260809/en_ragas_qwen38_max_<run>/`

1. Run the unchanged 10-question Chinese set with Qwen generation and DeepSeek judging.
2. Persist `dataset_snapshot.json`; if a generation fails, invoke snapshot retry for only that question until the dataset is ready.
3. Run strict RAGAS without rule fallback and export Markdown plus CSV.
4. Repeat the identical process for English.
5. Generate radar, bar, heatmap, and bilingual/previous-run comparison charts using the existing visualization script.
6. Verify all report metadata names Qwen as generator and DeepSeek as judge, then summarize scores, retries, latency, regressions, and artifact paths.
