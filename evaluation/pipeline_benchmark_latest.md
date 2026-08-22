# SSBR Chinese Pipeline Benchmark

- Generated: 2026-06-28T12:02:50
- Test cases: 10
- Top-K passes: 5, 10
- Cold start: 7396.18 ms
- Warm latency excluding first query: avg 634.72 ms, p50 617.13 ms, p95 1166.34 ms

## Summary

| Top-K | Hit | Expected Recall | Precision | MRR | MAP | nDCG | Source Coverage |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 100.0% | 100.0% | 28.0% | 0.833 | 0.837 | 0.882 | 100.0% |
| 10 | 100.0% | 100.0% | 14.0% | 0.833 | 0.837 | 0.882 | 100.0% |

## Category Breakdown

### thesis_pure (4 cases)
- Top-5: hit=100.0%, recall=100.0%, precision=25.0%, MRR=1.000, MAP=1.000, nDCG=1.000, source_coverage=100.0%
- Top-10: hit=100.0%, recall=100.0%, precision=12.5%, MRR=1.000, MAP=1.000, nDCG=1.000, source_coverage=100.0%

### journal_pure (3 cases)
- Top-5: hit=100.0%, recall=100.0%, precision=20.0%, MRR=0.778, MAP=0.778, nDCG=0.833, source_coverage=100.0%
- Top-10: hit=100.0%, recall=100.0%, precision=10.0%, MRR=0.778, MAP=0.778, nDCG=0.833, source_coverage=100.0%

### cross_kb (3 cases)
- Top-5: hit=100.0%, recall=100.0%, precision=40.0%, MRR=0.667, MAP=0.678, nDCG=0.772, source_coverage=100.0%
- Top-10: hit=100.0%, recall=100.0%, precision=20.0%, MRR=0.667, MAP=0.678, nDCG=0.772, source_coverage=100.0%
