# glm-4.5-air Evaluation Summary

Generated: 2026-06-28

## Model Switch

- Runtime LLM: `glm-4.5-air`
- RAGAS judge LLM: `glm-4.5-air`
- Provider endpoint unchanged: `https://dashscope.aliyuncs.com/compatible-mode/v1`
- Streaming enabled for `glm-4.5-air`: `LLM_STREAM=true`, `RAGAS_STREAM=true`

## Verification

- `scripts/doctor.py --quick`: PASS, 11 checks passed.
- LLM smoke test: PASS, `glm-4.5-air` returned `SSBR model check OK`.
- Python compile check: PASS for `scripts/utils/llm_client.py` and `scripts/evaluation/ragas_evaluator.py`.

## Pipeline Performance Benchmark

Test cases: 12

| Pass | Top-K | Hit Rate | Expected Recall | Precision | MRR | Source Coverage | Avg Latency | P50 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cold | 5 | 100.0% | 95.8% | 40.0% | 0.903 | 100.0% | 1975.6 ms | 1440 ms | 1991 ms |
| warm | 5 | 100.0% | 95.8% | 40.0% | 0.903 | 100.0% | 1555.6 ms | 1317 ms | 1962 ms |
| warm | 10 | 100.0% | 97.9% | 21.7% | 0.903 | 100.0% | 1616.1 ms | 1471 ms | 1663 ms |

Reports:

- `evaluation/pipeline_benchmark_glm_4_5_air_20260628.md`
- `evaluation/pipeline_benchmark_glm_4_5_air_20260628.json`
- `evaluation/figures/glm_4_5_air_20260628/performance/pipeline_benchmark_summary.png`

## RAGAS Synthesis Evaluation

Completed samples: 8 synthesis samples.

| Metric | Value |
| --- | ---: |
| Faithfulness | 0.895 |
| Answer Relevancy | 0.976 |
| Context Precision | 0.798 |
| Context Recall | 0.852 |
| Citation Accuracy | 0.943 |
| Recommendation Completeness | 1.000 |
| Average Response Time | 16011 ms |

Reports:

- `evaluation/ragas_reports/glm_4_5_air_20260628/synthesis_report.md`
- `evaluation/ragas_reports/glm_4_5_air_20260628/synthesis_report.csv`
- `evaluation/figures/glm_4_5_air_20260628/synthesis/`

## RAGAS Single-Sample Evaluation

Completed samples: 12 single-sample QA samples.

| Metric | Value | Scored Samples |
| --- | ---: | ---: |
| Faithfulness | 0.847 | 7 |
| Answer Relevancy | 0.360 | 5 |
| Context Precision | 0.875 | 12 |
| Context Recall | 0.956 | 12 |
| Citation Accuracy | 1.000 | 12 |
| Recommendation Completeness | 1.000 | 12 |
| Average Response Time | 97724 ms | 12 |

Reports:

- `evaluation/ragas_reports/glm_4_5_air_20260628/single_report.md`
- `evaluation/ragas_reports/glm_4_5_air_20260628/single_report.csv`
- `evaluation/figures/glm_4_5_air_20260628/single/`

## Overall RAGAS Summary

Combined samples: 20 total samples, including 8 synthesis samples and 12 single-sample QA samples.

| Metric | Value | Scored Samples |
| --- | ---: | ---: |
| Faithfulness | 0.867 | 12 |
| Answer Relevancy | 0.591 | 8 |
| Context Precision | 0.846 | 19 |
| Context Recall | 0.918 | 19 |
| Citation Accuracy | 0.977 | 20 |
| Recommendation Completeness | 1.000 | 20 |
| Average Response Time | 65039 ms | 20 |

Reports:

- `evaluation/ragas_reports/glm_4_5_air_20260628/overall_report.csv`
- `evaluation/figures/glm_4_5_air_20260628/overall/`

Note: Some RAGAS judge metrics are blank in the CSV, so the averages above are calculated over valid finite scores only. The single-sample run wrote the complete report but did not return cleanly before the command timeout; no residual Python evaluation process remains.
