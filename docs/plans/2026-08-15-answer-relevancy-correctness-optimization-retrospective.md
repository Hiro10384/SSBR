# SSBR bilingual Answer Relevancy / Answer Correctness optimization retrospective

## Outcome

The targeted defect is resolved under the agreed acceptance criteria. Both formal 10-case evaluations used `deepseek-v4-flash-0731`, RAGAS 0.4.3 strict scoring, and no rule-score fallback. Answer Relevancy and Answer Correctness exceed 0.80 in both languages; multi-document aggregate Context Precision / Recall exceed 0.60 / 0.70; Faithfulness remains above 0.90; Citation Accuracy, Expected Sample Recall, and Source Coverage are all 1.00.

Only answer/synthesize evidence compaction, evidence packets, and the minimal-answer contract were changed. Database content, indexes, chunks, embeddings, reranker, model specification, visible top_k, UI, search_only, compare, and design_formula were not changed.

## Final correction

V39 showed that Patent-001's long process paragraph lost the word “halosilane” during compaction while retaining unrequested 70-100°C and 60-120°C process windows. The final implementation preserves the atomic interface route, 3-10 wt% nanosilica, chain-end/filler bonding, and the 0.417/0.269 and 0.069/0.076 tan-delta comparisons. Process-window details remain available only when explicitly requested. The Chinese and English projects contain isomorphic logic and access their own active indexes.

## Formal metrics

| Language / subset | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Answer Correctness |
|---|---:|---:|---:|---:|---:|
| Chinese V35, all | 0.9794 | 0.9993 | 0.9000 | 0.9667 | 0.8670 |
| Chinese V35, multi-document | 0.9485 | 0.9990 | 0.7500 | 0.9167 | 0.8765 |
| English V40, all | 0.9407 | 0.9859 | 0.9583 | 0.8917 | 0.8375 |
| English V40, multi-document | 0.9375 | 0.9647 | 0.8958 | 0.8542 | 0.8207 |

Chinese CUR-010 scored Faithfulness 0.944, Context Precision 1.000, Context Recall 1.000, and Answer Correctness 0.905. English CUR-010 scored 1.000, 0.583, 1.000, and 0.718 respectively; the English multi-document aggregate comfortably passes its 0.60 / 0.70 Precision / Recall thresholds.

## Regression status

- Chinese targeted regression: 157 passed.
- Chinese full regression: 700 passed, two pre-existing deprecation warnings, no failures.
- English targeted regression: all passed.
- English full regression: 303 collected, 290 passed, and the same 13 pre-existing database/UI localization failures; no new failures.
- Explicit Patent-001 process-window tests still retain all requested temperature/time ranges.

## Artifacts

Chinese: `E:\桌面\SSBR\evaluation\context_precision_recall_optimization_20260809\zh_ragas_deepseek_relevancy_correctness_v35`

English: `E:\桌面\SSBR（英文版）\evaluation\context_precision_recall_optimization_20260809\en_ragas_deepseek_relevancy_correctness_v40`

Each directory contains the frozen dataset snapshot, CSV and Markdown reports, PNG/PDF charts, and before/after comparisons. The English directory additionally contains `comparison_v39_to_v40/` for the final mismatch correction.

## Residual observation

The DeepSeek endpoint intermittently returned HTTP 200 with an empty body and occasionally required retries. Both final reports nevertheless completed with strict scoring and no rule substitution. Chinese CUR-008 received a single-run Context Precision of 0.000 while the multi-document aggregate remained 0.750, identical to the prior V34 aggregate. A future requirement that every individual synthesis case exceed 0.60 would need a separate frozen-snapshot repeated-judge analysis.

