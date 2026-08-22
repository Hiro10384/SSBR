---
schema_version: 1
visible_id: Patent-014
internal_id: f0f5998e-9197-5cdb-b3c4-a41b0cd4ae11
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: d931a507569535ca9e982d7d9b65ec491da4b65dd07ef00b53d105ed167b3c67
full_text_sha256: 0dde947ef9deb64a841b494ce9e2413eeb0736b89a7ec1b755770e4e494a154f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 1
---
# Patent-014 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-014
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Patent experimental data indicate that functionalized elastomer blends (A-H) exhibit significantly higher 300% modulus compared to the control, but reduced tensile strength, elongation, and wear resistance (DIN abrasion). Dynamic mechanical indicators show substantially improved wet grip (tan δ at 0°C) and low-temperature performance (G' at -20°C), with a slight increase in rolling resistance indicator (tan δ at 30°C).

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile and Modulus Testing | Standard rubber specimen testing | M01@PDF_PAGE:8 |
| Dynamic Mechanical Analysis (DMA) | Tan δ measured at 0°C and 30°C, storage modulus G' measured at -20°C | M01@PDF_PAGE:8 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | - | 20.7/17.4/19.0/16.8/19.0/18.6/19.9/18.8 | MPa | Explicit source-table values | M01@PDF_PAGE:8 |
| 300% Modulus | Control vs A-H | 7.9 vs 8.5-10.1 | - | Experimental blends show higher modulus than control | M01@PDF_PAGE:8 |
| Elongation | Control vs A-H | 599 vs 471-546 | - | Experimental blends show significantly reduced elongation | M01@PDF_PAGE:8 |
| DIN Abrasion | Control vs A-H | 48 vs 62-113 | - | Experimental blends show increased abrasion loss (reduced wear resistance) | M01@PDF_PAGE:8 |
| Wet Grip Indicator Tan δ at 0°C | Control vs A-H | 0.27 vs 0.51-0.60 | - | Experimental blends show significantly improved wet grip indicator | M01@PDF_PAGE:8 |
| Rolling Resistance Indicator Tan δ at 30°C | Control vs A-H | 0.18 vs 0.19-0.27 | - | Experimental blends show slightly increased rolling resistance indicator | M01@PDF_PAGE:8 |
| Winter Performance G' at -20°C | Control vs A-H | 8 vs 29-54 | - | Experimental blends show substantially increased low-temperature storage modulus | M01@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Patent experimental examples indicate that formulation adjustments improve wet grip and low-temperature stiffness at the expense of some wear resistance and elongation, accompanied by a slight rise in the rolling resistance indicator, reflecting typical tire tread compound performance trade-offs. (M01@PDF_PAGE:8)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Data derived from patent experimental examples without detailed test standards or methods.
- Dynamic mechanical indicators (tan δ) serve as performance proxies rather than actual tire road test results.
- No statistical significance analysis or replicate experimental data provided.
- Limited sample scope covering only one control and eight experimental formulations.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | 35 40 45 50 TABLE 2 Samples Control Experimental A B C D E F G H Tread Wear/Abrasion 300% Modulus, MPa 7.9 8.5 8.8 9.1 8.9 9.5 10.1 9.9 Tensile Strength, MPa 20.7 17.4 19.0 16.8 19.0 18.6 19.9 18.8 Elongation 599 503 546 471 529 493 496 484 DIN (lower is better) 48 113 110 94 80 62 65 71 Wet Grip Indicator Tan D at 0° C. (higher the better) 0.27 0.51 0.53 0.55 0.58 0.53 0.57 0.60 Rolling Resistance Tan D at 30° C. (lower the better) 0.18 0.19 0.20 0.19 0.27 0.20 0.20 0.20 Winter Performance G’ -20° C. (lower the better) 8 29 36 38 54 35 38 45 | a27c1564f95e70d02e8c1e0ff42730f5c74ae902bfefeecb4f4480b011c33a1c |
