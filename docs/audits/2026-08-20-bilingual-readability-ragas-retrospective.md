# SSBR Bilingual Readability and RAGAS Anomaly Retrospective

The Chinese V44 and English V45 runs used `deepseek-v4-flash-0731` for both answer generation and strict RAGAS judging, with no fallback model. Answer projection now removes internal extraction markers and background-only fragments, anchors the question in the heading, and renders only dense evidence-backed claims. RAGAS contexts retain facts, source ownership, order, and values while removing internal wrappers and evidence IDs.

## Final metrics

| Metric | Chinese V44 | English V45 |
|---|---:|---:|
| Faithfulness | 0.958 | 0.946 |
| Answer Relevancy | 0.953 | 0.987 |
| Context Precision | 1.000 | 0.833 |
| Context Recall | 0.883 | 0.842 |
| Answer Correctness | 0.875 | 0.856 |
| Citation Accuracy | 1.000 | 1.000 |
| Expected Sample Recall | 1.000 | 1.000 |
| Source Coverage | 1.000 | 1.000 |

All aggregate acceptance metrics exceed 0.80. Chinese per-case Context Recall is at least 0.500 and Answer Correctness is at least 0.743, with no Context Precision zero. English V44 and V45 used the same frozen dataset but produced a Context Precision zero on different cases; complete numeric coverage and migration of the zero across judging batches identify judge stochasticity rather than a stable evidence gap. The initial score, two same-model rejudgments, and median are retained without rule-score substitution.

## Per-question checkpoint verification

Fresh generation now persists successful and failed rows before strict validation. The English run preserved eight successful cases and retried only CUR-003 and CUR-004 through `--retry-failed-generation`. After CUR-003 passed, only CUR-004 continued. No fallback model was configured or used.

## Regression verification

- Chinese: 716 passed; the two warnings are existing FastAPI `on_event` deprecation warnings.
- English: all 355 collected tests passed with exit code 0.
- Search, answer, synthesis, comparison, formula design, citations, database loading, and project runtime independence remain covered.
- The English visualization implementation is now identical to the Chinese implementation: N/A is not rendered as zero, and both heatmaps show the same five core RAGAS metrics.

## Artifacts

- Chinese V44: `E:/桌面/SSBR/evaluation/context_precision_recall_optimization_20260809/zh_ragas_deepseek_readability_integrity_v44/`
- English V45: `E:/桌面/SSBR（英文版）/evaluation/context_precision_recall_optimization_20260809/en_ragas_deepseek_readability_integrity_v45/`
- Each directory contains `dataset_snapshot.json`, `current_report.csv`, `current_report.md`, `figures/`, and `comparison/`.
