# Bilingual SSBR context-metrics and latency retrospective (ZH V45 / EN V46)

Date: 2026-08-20  
Formal generation and judge model: `deepseek-v4-flash-0731`

## Outcome

The defect is resolved under the agreed acceptance criteria. Both projects retain the full model path and structurally equivalent behavior. No rule-based scoring, fallback model, reduced capability, reference-answer edits, or relaxed metric thresholds were used.

## Implemented scope

- Decoupled display `top_k` from the internal generation candidate pool without changing public ordering or response fields.
- Added deterministic document × explicit-facet coverage slots and global required-field slots.
- Added same-document adjacent-chunk and same-page table windows with a safe anchor fallback.
- Projected multi-document generation packets into one source-labelled RAGAS context matching the actual unified generation prompt.
- Serialized evidence once, removed a redundant second model repair call, skipped diagnostic-only remote rewriting for deterministic queries, disabled implicit transport retries, and added per-question snapshot recovery.
- Optimized exact-threshold evidence deduplication with safe quick-ratio upper bounds and normalized-text caching.
- Kept database content, chunk/index format, UI, search display, compare, formula design, and all unrelated features unchanged.

## Formal results

| Metric | ZH V45 | EN V46 | Acceptance |
|---|---:|---:|---:|
| Faithfulness | 0.963 | 0.993 | ≥ 0.90 |
| Answer Relevancy | 0.955 | 0.989 | observed |
| Context Precision | 1.000 | 1.000 | ≥ 0.70 |
| Context Recall | 0.917 | 0.900 | ≥ 0.75 |
| Answer Correctness | 0.859 | 0.848 | ≥ 0.70 |
| Citation Accuracy | 1.000 | 1.000 | = 1.00 |
| Expected Sample Recall | 1.000 | 1.000 | = 1.00 |
| Source Coverage | 1.000 | 1.000 | = 1.00 |
| Multi-document Context Precision | 1.000 | 1.000 | ≥ 0.60 |
| Multi-document Context Recall | 0.917 | 0.875 | ≥ 0.70 |

Minimum per-case Context Recall was 0.500 in both languages and was never below the 0.50 limit. Minimum Answer Correctness was 0.743 in Chinese and 0.723 in English, both above 0.55. All 20 formal samples completed below 30 seconds.

Against the recorded initial Chinese baseline, Context Precision improved from 0.400 to 1.000, Context Recall from 0.517 to 0.917, and Answer Correctness from 0.552 to 0.859. Against the immediately previous English V45, V46 improved Context Precision by 0.167 and Context Recall by 0.058.

The small adjacent-run Answer Correctness changes (ZH -0.016, EN -0.007) are not evidence of answer regression. For example, the Chinese CUR-010 question, reference, and answer were byte-identical between runs (answer SHA-256 prefix `A267B673D275`), while the LLM judge score changed by -0.158. Several English cases show the same score variance with identical answers. No full-run reroll was used to select a higher score.

## Failure recovery

During the initial English generation pass, CUR-006 received empty model responses and CUR-010 timed out once. Successful cases were retained in `dataset_snapshot.json`; CUR-010 recovered within its question-level retry, and the next invocation regenerated CUR-006 only. The model never changed and no fallback answer was scored.

## Performance and regression

- CUR-010 selector profile: 25,877,980 → 7,796,669 calls; total 22.647 s → 12.391 s; selector 11.664 s → 1.951 s.
- Chinese full suite: 726 passed, with two pre-existing FastAPI deprecation warnings.
- English full suite: 362 tests collected, full run exit code 0.
- Bilingual semantic/structural/runtime-isolation/response-contract parity suite: 92 passed.
- Visual QA confirmed fully English dashboard/summary-table titles, legends, and summaries, with the same 30-second SLA used by formal evaluation.

## Artifacts

- Chinese: `E:/桌面/SSBR/evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_context_latency_v45/`
- English: `E:/桌面/SSBR（英文版）/evaluation/context_precision_recall_optimization_20260809/en_ragas_deepseek_context_latency_v46/`
- Each directory contains `current_report.md`, `current_report.csv`, `dataset_snapshot.json`, and a `figures/` directory with radar, bar, per-query comparison, heatmap, latency, category, dashboard, summary-table, and before/after PNG/PDF outputs.

## Final determination

The defect is closed under the current thresholds. Cases at exactly 0.500 Context Recall remain monitoring candidates; raising the per-case floor in a future iteration should be handled as a new evidence-completeness task without changing references or scoring rules.
