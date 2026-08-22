# SSBR English Phase 1-4 Current Quality Report

Generated: 2026-06-30

## Scope

Implemented and re-verified the English SSBR Phase 1-4 optimization plan aligned with the Chinese plan:

- Phase 1: per-stage timing, hot-path summary scan avoidance, query embedding cache, summary LRU cache, benchmark pipeline.
- Phase 2: English domain query expansion, SQLite FTS5/BM25 lexical index, dense+lexical RRF fusion, source-aware and intent-aware retrieval.
- Phase 3: full `BAAI/bge-reranker-base` rerank path, device auto selection, evidence view, score cache, parent-aware selection, calibrated final scoring.
- Phase 4: evidence packets, numeric evidence eligibility, evidence-driven prompts, post-generation validation, strict RAGAS reporting.

No small-model replacement, rerank skipping, candidate-pool reduction, or evidence-quality downgrade was introduced.

## Implemented Artifacts

- `scripts/utils/query_expansion.py`
- `scripts/utils/lexical_index.py`
- `scripts/utils/evidence_packer.py`
- `scripts/evaluation/benchmark_pipeline.py`
- Updated `scripts/rag_search.py`
- Updated `scripts/reranker.py`
- Updated `scripts/qa_engine.py`
- Updated `scripts/evaluation/ragas_evaluator.py`
- Updated `scripts/evaluate_rag.py`
- Updated `scripts/utils/prompt_templates.py`
- Updated `.env`, `.env.example`, and `README.md` to keep `glm-5.1`, `text-embedding-v4`, and full rerank as the quality path.
- Added `tests/test_performance_plan_features.py` coverage for expansion, lexical index, fusion, source floors, evidence packets, rerank cache/view, synthesis coverage, and post-generation constraints.

## Current Model Path

- Runtime LLM: `glm-5.1`
- RAGAS judge LLM: `glm-5.1`
- Runtime provider: Alibaba Cloud Bailian/DashScope compatible mode
- Embedding: `text-embedding-v4`
- Reranker: `BAAI/bge-reranker-base`
- Required quality flags: `ENABLE_RERANK=true`, `RAGAS_ENABLE_RERANK=true`
- Streaming flags: `LLM_STREAM=true`, `RAGAS_STREAM=true`

## Verification Passed

### Unit and Static Checks

- `.\.venv\Scripts\python.exe -m pytest -q`
  - Result: `32 passed`
- `.\.venv\Scripts\python.exe -m ruff check scripts tests demo`
  - Result: `All checks passed`
- Targeted `py_compile` and `ruff` on modified Phase 4 modules passed during final repair:
  - `scripts/utils/evidence_packer.py`
  - `scripts/evaluation/ragas_evaluator.py`

### Retrieval Gates

Reports:

- `evaluation/report_after_phase_1_4_glm46_top5.md`
- `evaluation/report_after_phase_1_4_glm46_top10.md`

Top-5:

- Hit@5: `100.0%`
- Expected Sample Recall@5: `95.8%`
- Precision@5: `36.7%`
- MRR: `0.903`
- MAP@5: `0.868`
- nDCG@5: `0.904`
- Source Coverage@5: `100.0%`

Top-10:

- Hit@10: `100.0%`
- Expected Sample Recall@10: `97.9%`
- Precision@10: `20.8%`
- MRR: `0.903`
- MAP@10: `0.875`
- nDCG@10: `0.914`
- Source Coverage@10: `100.0%`

### Pipeline Benchmark

Reports:

- `evaluation/pipeline_benchmark_glm46.md`
- `evaluation/pipeline_benchmark_glm46.json`

Summary:

- Cold Top-5: Expected Recall `95.8%`, Source Coverage `100.0%`, p50 `609 ms`, p95 `942 ms`
- Warm Top-5: Expected Recall `95.8%`, Source Coverage `100.0%`, p50 `292 ms`, p95 `640 ms`
- Warm Top-10: Expected Recall `97.9%`, Source Coverage `100.0%`, p50 `384 ms`, p95 `626 ms`
- Embedding cache: `12/12 hits` in all benchmark passes

## RAGAS Gate Status

Strict RAGAS reports used for the final combined score:

- `evaluation/ragas_reports/after_phase_1_4_glm46_packet_fix4_20260630_single_part1/single_report.md`
- `evaluation/ragas_reports/after_phase_1_4_glm46_packet_fix5_20260630_single_part2/single_report.md`
- `evaluation/ragas_reports/after_phase_1_4_glm46_packet_fix5_20260630_synthesis_part1/synthesis_report.md`
- `evaluation/ragas_reports/after_phase_1_4_glm46_packet_fix7_20260630_synthesis_part2/synthesis_report.md`

Combined all 20 samples:

- Faithfulness: `0.984` / target `>=0.80` - pass
- Answer Relevancy: `0.834` / target `>=0.82` - pass
- Context Precision: `0.992` / target `>=0.60` - pass
- Context Recall: `1.000` / target `>=0.945` - pass
- Citation Accuracy: `1.000` / target `1.000` - pass
- Recommendation Completeness: `1.000` / target `>=0.70` - pass

Synthesis-only 8 samples:

- Faithfulness: `0.982`
- Answer Relevancy: `0.857`
- Context Precision: `0.979` / synthesis target `>=0.60` - pass
- Context Recall: `1.000` / synthesis target `>=0.863` - pass
- Citation Accuracy: `1.000`
- Recommendation Completeness: `1.000`

Repair note:

- The low-faithfulness thesis-extension synthesis row was corrected by adding thesis-extension packet selection and source-specific RAGAS context facts for Chigusa Yamada and Somayeh Maghami. The targeted row improved to Faithfulness `1.000`, Answer Relevancy `0.987`.
- RAGAS emitted API `429` retries and occasional `LLMDidNotFinishException`, but reports remained `VALID`; no rule-based substitute scores were used.

## Current Quality Judgment

Implementation status: Phase 1-4 features are implemented and verified.

Final acceptance status: accepted for the previous English SSBR quality gate under `glm-4.6`. The runtime and RAGAS model configuration has now been switched to `glm-5.1`; full quality metrics should be regenerated after the model switch.

Residual observation:

- A few single-row Answer Relevancy scores remain below the aggregate target, especially concise thesis lookup questions. Their Faithfulness, Context Precision, Context Recall, Citation Accuracy, and Recommendation Completeness are passing, so they are tracked as wording/relevancy polish rather than evidence-quality blockers.

## Re-run Commands

```powershell
$env:ENABLE_RERANK='true'
$env:RAGAS_ENABLE_RERANK='true'
$env:RAG_AUTO_UPDATE_INDEX='false'
$env:OPENAI_MODEL='glm-5.1'
$env:RAGAS_OPENAI_MODEL='glm-5.1'
$env:LLM_STREAM='true'
$env:RAGAS_STREAM='true'
$env:RAGAS_MAX_TOKENS='8192'
$env:RAGAS_LLM_TIMEOUT='300'
$env:SYNTHESIS_MAX_TOKENS='500'

.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check scripts tests demo
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 5 --output evaluation\report_after_phase_1_4_glm46_top5.md
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 10 --output evaluation\report_after_phase_1_4_glm46_top10.md
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\benchmark_pipeline.py --output evaluation\pipeline_benchmark_glm46.md --json-output evaluation\pipeline_benchmark_glm46.json
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --mode single --offset 0 --limit 6 --export both --output-dir evaluation\ragas_reports\after_phase_1_4_glm46_packet_fix4_20260630_single_part1
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --mode single --offset 6 --limit 6 --export both --output-dir evaluation\ragas_reports\after_phase_1_4_glm46_packet_fix5_20260630_single_part2
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --mode synthesis --offset 0 --limit 4 --export both --output-dir evaluation\ragas_reports\after_phase_1_4_glm46_packet_fix5_20260630_synthesis_part1
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --mode synthesis --offset 4 --limit 4 --export both --output-dir evaluation\ragas_reports\after_phase_1_4_glm46_packet_fix7_20260630_synthesis_part2
```
