# SSBR English Quality Remediation Report

- Generated: 2026-06-26T23:32:12
- Total scored samples: 67
- Average score: 84.5%
- High / medium / low quality: 58 / 8 / 1
- Manifest statuses: complete=4, partial=62, rejected=1

## Action Summary

| Action | Count |
| --- | ---: |
| add or verify evidence flags; review partial manifest status | 24 |
| review partial manifest status | 18 |
| normalize functionalization fields; add or verify evidence flags; review partial manifest status | 14 |
| normalize functionalization fields; review partial manifest status | 6 |
| add or verify evidence flags | 2 |
| keep rejected; exclude by default; only surface for explicit validity queries | 1 |
| normalize functionalization fields; add or verify evidence flags | 1 |
| monitor only | 1 |

## Lowest 20 Samples

| Rank | Sample | Score | Status | Recommended action | Missing / flags |
| ---: | --- | ---: | --- | --- | --- |
| 1 | SSBR-100 | 3.8% | rejected | keep rejected; exclude by default; only surface for explicit validity queries | kb_status: rejected, rejection_reason: DOI-to-formulation ambiguity: The requested sample ID 'SSBR-100' does not map to any SSBR formulation in this paper; The paper studies ENR33 and ENR50 blended with NR/silica, not SSBR; SSBR is only mentioned in the introduction as the conventional material being replaced, not as an experimental material |
| 2 | SSBR-095 | 50.5% | partial | add or verify evidence flags; review partial manifest status | data_completeness.mechanical_or_mechanical_evidence, data_completeness.dsc_or_Tg_evidence, data_completeness.dma_payne_or_dynamic_evidence, kb_status: partial |
| 3 | SSBR-097 | 51.1% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.type, functionalization.reagent, functionalization.functional_group, +5 more |
| 4 | SSBR-045 | 51.4% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.type, functionalization.reagent, functionalization.functional_group, +4 more |
| 5 | SSBR-075 | 53.5% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, functionalization.degree, data_completeness.mechanical_or_mechanical_evidence, +2 more |
| 6 | SSBR-112 | 58.7% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.type, functionalization.reagent, functionalization.functional_group, +4 more |
| 7 | SSBR-034 | 68.9% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.degree, data_completeness.dsc_or_Tg_evidence, data_completeness.dma_payne_or_dynamic_evidence, kb_status: partial |
| 8 | SSBR-081 | 70.0% | partial | normalize functionalization fields; review partial manifest status | functionalization.is_functionalized, functionalization.type, functionalization.reagent, functionalization.functional_group, +3 more |
| 9 | SSBR-017 | 73.6% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.degree, data_completeness.dsc_or_Tg_evidence, kb_status: partial |
| 10 | SSBR-079 | 75.8% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, functionalization.degree, data_completeness.dsc_or_Tg_evidence, +1 more |
| 11 | SSBR-031 | 78.0% | partial | add or verify evidence flags; review partial manifest status | data_completeness.mechanical_or_mechanical_evidence, data_completeness.dma_payne_or_dynamic_evidence, kb_status: partial |
| 12 | SSBR-043 | 78.2% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, data_completeness.mechanical_or_mechanical_evidence, kb_status: partial |
| 13 | SSBR-044 | 78.2% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, data_completeness.mechanical_or_mechanical_evidence, kb_status: partial |
| 14 | SSBR-093 | 78.4% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.degree, data_completeness.dsc_or_Tg_evidence, kb_status: partial |
| 15 | SSBR-107 | 78.8% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, data_completeness.dsc_or_Tg_evidence, kb_status: partial |
| 16 | SSBR-049 | 79.6% | partial | normalize functionalization fields; add or verify evidence flags; review partial manifest status | functionalization.is_functionalized, data_completeness.mechanical_or_mechanical_evidence, data_completeness.dsc_or_Tg_evidence, kb_status: partial |
| 17 | SSBR-030 | 81.4% | partial | add or verify evidence flags; review partial manifest status | data_completeness.mechanical_or_mechanical_evidence, kb_status: partial |
| 18 | SSBR-068 | 82.3% | partial | normalize functionalization fields; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, functionalization.degree, kb_status: partial |
| 19 | SSBR-042 | 82.8% | partial | normalize functionalization fields; review partial manifest status | functionalization.is_functionalized, functionalization.functional_group, kb_status: partial |
| 20 | SSBR-071 | 82.9% | partial | add or verify evidence flags; review partial manifest status | data_completeness.dsc_or_Tg_evidence, kb_status: partial |

## Notes

- Rejected records are intentionally retained for provenance but should not influence default recommendations.
- Low-score records should be repaired only against the source PDF or manifest, not by inventing missing measurements.
- Re-run `scripts/build_quality_cache.py --force` before regenerating this report after corpus edits.
