---
schema_version: 1
visible_id: Patent-020
internal_id: 659eed99-e943-52be-bb74-66e39368f0ea
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: d9feb1807a01dd2effa5dfba00f0ca9e12f1f9f42a9a2c498d3cb3e66cecc1e2
full_text_sha256: e94fdc923e15e85f3146df9eb9afa3a175b7a1e2c6481d559ab042402eff9c3e
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Patent-020 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-020
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This patent example reports a tire tread compound containing precipitated silica and a functionalized SBR/polybutadiene blend. Experimental measurements cover uncured and cured dynamic properties, tensile strength, modulus, rebound, hardness, and abrasion loss, indicating a balance of high stiffness/strength with expected low rolling resistance and wet traction characteristics.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic rheometry (RPA) | Uncured G': 0.83 Hz, 100°C, 15% strain; Cured G': 11 Hz, 40°C, 1% strain; tan delta: 11 Hz, 40°C, 1% strain | M01@PDF_PAGE:5, M05@PDF_PAGE:5 |
| Static mechanics and rebound testing | Instron system for tensile/modulus; Zwick instrument for rebound at 0°C, 23°C, 100°C; ASTM/DIN abrasion tester for relative volume loss | M02@PDF_PAGE:5, M03@PDF_PAGE:5, M05@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | - | 18.3 | MPa | Explicit source-table values | M01@PDF_PAGE:5 |
| Elongation at break | - | 335 | % | Explicit source-table values | M01@PDF_PAGE:5 |
| Shore A hardness | 23° C./100° C. | 64/63 | - | Explicit source-table values | M03@PDF_PAGE:5 |
| Cured storage modulus (G') | Experimental | 5.2 | MPa | - | M01@PDF_PAGE:5 |
| 300% modulus | Experimental | 15.8 | MPa | - | M01@PDF_PAGE:5 |
| Rebound value (0°C) | Experimental | 15 | - | Lower is better for predictive beneficial wet traction | M03@PDF_PAGE:5 |
| Rebound value (23°C) | Experimental | 40.1 | - | - | M03@PDF_PAGE:5 |
| Rebound value (100°C) | Experimental | 70.3 | - | Higher is better for predictive lower tire rolling resistance | M03@PDF_PAGE:5, M04@PDF_PAGE:5 |
| DIN abrasion relative volume loss | Experimental | 108 | - | - | M03@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- No additional mechanistic claim beyond the structured results was made.

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Curing conditions are truncated in the text, preventing verification of specific cure curves or optimum cure time.
- Abrasion test unit is not explicitly stated in the evidence, only the value 108 is recorded.
- Rebound and tan delta values are labeled in the source as predictive proxies rather than direct full-scale tire road test data.
- Only a single experimental dataset is provided without statistical variance or comparative baseline formulations.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | TABLE 2 Properties Experimental RPA Uncured G', 0.83 Hz, 100° C., 15% strain (MPa) O.34 Cured G', 11 Hz, 40°C., 1% strain (Mpa) 5.2 Tan delta, 11 Hz, 40°C., 1% strain O. 114 ATS’, stress-strain Tensile strength (MPa) 18.3 Elongation at break (%) 335 300% modulus, ring, (MPa) 15.8 a microstructure comprised of about 93 to about 98 percent cis 1.4-isomeric units, about 1 to about 3 percent trans 1,4-isomeric units and about 0.3 to about 1 percent vinyl 12-content; a number average molecular weight (Mn) in a range of from about 200,000 to about 400,000 with a heterogeneity index (Mw/Mn) in a range of from about 1.5 to about 2, and a Tg in a range of from about -100 to about -109° C.; | fc8458fcf500527f82f5b8e5c33f16eafd9162a7a4e4e1b3f00bd63b8e137542 |
| PDF_PAGE:5 | TABLE 1. Material Parts by Weight (phr) Non-productive mixing Functionalized SBR rubber 82 Specialized cis 1,4-butadiene rubber 18 Microcrystalline wax 1.5 Fatty acid 3 Naphthenic rubber processing oil 25 Zinc oxide O.S Rubber reinforcing carbon black (N330) 4 Precipitated silica 8O Silica coupling agent 8 Antidegradant 2 Productive mixing Sulfur 1.6 Accelerators' 4.5 Zinc oxide 1.25 Antidegradant 0.75 Functionalized SBR as a solution polymerization prepared styrenebutadiene rubber func tionalized with an alkoxysilane group and functional group comprised of a thiol group and having a Tg in a range of from about -30° to about -10°C, as SLRSE4602 TM. 'Polybutadiene rubber having a microstructure comprised of about 93 to about 98 percent cis 14-isomeric units, about 1 to about 3 percent trans 14-isomeric units and about 0.3 to about 1 percent vinyl 12-content; a number average molecular weight (Mn) in a range of from about 230,000 to about 250,000 with a heterogeneity index (MwMn) in a range of from about 1.5/1 to about 2.1, and a Tg in a range of from about -104°C. to about -109°C., as CB25 TM from Lanxess, Rel. Vol. Loss 108 'Rubber process analyzer instrument (e.g. Rubber Process Analyzer RPA2000) 'Automated Testing System instrument by Instron for determining ultimate tensile strength, ultimate elongation, modulii, etc., of rubber samples 0049. While certain representative embodiments and details have been shown for the purpose of illustrating the invention, it will be apparent to those skilled in this art that various changes and modifications may be made therein with out departing from the spirit or scope of the invention. What is claimed is: 1. A pneumatic tire circumferential tread of a rubber com position comprised of based upon parts by weight per 100 parts by we | b79a3be0c767da1c29d29f17602fa628659040330500e1a5bc6b3e4f107158eb |
| PDF_PAGE:5 | non-productive mixing stage (NP-2) in an internal rubber mixer for about 5 minutes to a temperature of about 160° C. with further addition of ingredients. The rubber mixture was then mixed in a third non-productive mixing stage (NP-3) in an internal rubber mixer for about 4 minutes to a temperature of about 150°C. without further addition of ingredients. The resulting rubber mixture was then mixed in a productive mixing stage (PR) in an internal rubber mixer with sulfur and sulfur cure accelerator(s) being added for about 3 minutes to a temperature of about 110°C. The rubber composition was dumped from each mixer and sheeted out and cooled to below 50° C. between each of the non-productive mixing steps and prior to the productive mixing step. TABLE 2-continued Properties Experimental Rebound value(Zwick) 0° C. (lower is better for predictive beneficial wet traction 15 for a tire tread) 23° C. 40.1 100° C. (higher is better for predictive lower tire rolling 70.3 resistance contributed by a tire component, for example a tire tread) Shore A Hardness 23° C. 64 100° C. 63 DIN Abrasion Rel. Vol. Loss 108 | 08ec559fe32d3d549180252f8be083d1b3a47b3ee2176f6dcdfd3ecc9bc43539 |
| PDF_PAGE:5 | (lower is better for predictive beneficial wet traction 15 for a tire tread) 23° C. 40.1 100° C. (higher is better for predictive lower tire rolling 70.3 resistance contributed by a tire component, for example a tire tread) Shore A Hardness | 85120fe86dc5ac907d3c17ee6f1b7fd63e4883fcc7ada0376c2910b8dc991200 |
| PDF_PAGE:5 | 'Rubber process analyzer instrument (e.g. Rubber Process Analyzer RPA2000) 'Automated Testing System instrument by Instron for determining ultimate tensile strength, ultimate elongation, modulii, etc., of rubber samples | 44642bfb891d176e6f6f9764b67a0b11182fbfb097effee35dd289bff1169916 |
