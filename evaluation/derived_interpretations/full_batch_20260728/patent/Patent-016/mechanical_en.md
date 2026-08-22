---
schema_version: 1
visible_id: Patent-016
internal_id: 3841c63d-7c9d-5e7d-9fa2-0619c5241c04
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 4900ef0982ed6d8b40f576468a5f41d16890c20e741c59bf5c306d58db3099c6
full_text_sha256: d777f7ed67b0294f7fd592dc1acc7fe2066793e1b8c9165cad11146575851c4a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Patent-016 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-016
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The patent discloses rubber blends comprising functionalized SBR elastomer, silica, and styrene/alpha-methylstyrene resin. After curing at 150°C for 32 minutes, the materials exhibit moderate scorch times, medium modulus and tensile strength, high elongation, and robust rebound from cold to hot conditions. RPA dynamic testing shows moderate storage modulus and low tan delta at 100°C, indicating excellent heat build-up resistance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Static cure and mechanical testing | Cured at 150°C for 32 minutes | M01@PDF_PAGE:7 |
| RPA dynamic strain sweep | Selected temperature (e.g., 100°C), frequency (e.g., 1 or 10 Hz), strain range 1% to 50%, referencing 1% strain to determine storage modulus G' | M03@PDF_PAGE:7, M01@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 66/67/66 | - | Explicit source-table values | M01@PDF_PAGE:7 |
| Tensile strength | - | 18.1/16.2/16.9 | MPa | Explicit source-table values | M01@PDF_PAGE:7 |
| Elongation at break | - | 600/485/525 | % | Explicit source-table values | M01@PDF_PAGE:7 |
| 300% modulus (ring) | - | 8.5–9.7 | MPa | - | M01@PDF_PAGE:7 |
| Ultimate elongation | - | 485–600 | % | - | M01@PDF_PAGE:7 |
| Rebound (cold, O.C.) | - | 9.4–13 | % | - | M01@PDF_PAGE:7 |
| Rebound (23°C) | - | 24–28 | % | - | M01@PDF_PAGE:7 |
| Rebound (hot, 100°C) | - | 54–55 | % | - | M01@PDF_PAGE:7 |
| Storage modulus (G') | - | 3.05–4.09 | MPa | - | M02@PDF_PAGE:7 |
| Tan delta | - | 0.157–0.17 | - | - | M02@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Three unlabeled rubber blend formulations cured at 150°C for 32 minutes demonstrate a balanced processing window and mechanical profile. Tan delta values at 100°C (0.157–0.17) serve as a proxy for rolling resistance and heat build-up, indicating excellent thermal dissipation. The RPA dynamic testing protocol confirms the measurement baseline for storage modulus determination. (M01@PDF_PAGE:7, M02@PDF_PAGE:7, M03@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Patent nature restricts data to three unlabeled example formulations without statistical validation.
- The rebound test condition 'O.C.' is ambiguous, potentially indicating 0°C or room temperature, but is not explicitly defined.
- RPA test frequency is only mentioned as an example (1 or 10 Hz); table data lacks binding frequency parameters.
- Tan delta is reported solely as a proxy for tire rolling resistance/heat build-up, with no direct full-scale tire test data provided.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | 0085. The rubber blends are exemplified in the following Table 1. T90 (minutes) 12.6 19.6 17.1 Stress-Strain, Cure 32 minutes at 150 C. 300% modulus (ring) (MPa) 8.5 9.7 9.1 Ultimate tensile strength (MPa) 18.1 16.2 16.9 Ultimate elongation (%) 6OO 485 525 Shore A hardness (23 C.) 66 67 66 Rebound (cold), Zwick (O. C.) 13 1O 9.4 Rebound, Zwick (23 C.) 28 26 24 Rebound (hot), Zwick (100° C.) 55 54 55 RPA Data | 681ae1b28d78e682c56e3441986eda0bd20e5dc5f7efd23b079744d09be9faae |
| PDF_PAGE:7 | Storage modulus, G', 1% strain, 3.05 4.09 3.4 100° C. (MPa) Tan delta (100° C.) 0.17 O.158 0.157 | a5caaaefd6b77e23fbca9f297c9a6fb16066a2d48590ba85afa11d86d1ccc481 |
| PDF_PAGE:7 | *An RPA (Rubber Process Analyzer) instrument which measures the dynamic strain sweep at a selected temperature (e.g. to 100 C.) at a selected frequency (e.g. one Hertz or ten Hertz) over a range of, for example, 1 to 50 percent strain, with the one percent strain being refer enced in this Example to determine the storage modulus G'. | 088bb15df3fcadf9d83d506035ab3b0fa585df3f1ecb2a7be73ef921eae05d58 |
| PDF_PAGE:7 | 0087 Such method of determining the storage modulus G' is believed to be well known by those having skill in such art. | 185b00903f5796e1a4eeeb32ff3d27bf6afa55a4eb2f36f634e7ddf85260d9dd |
