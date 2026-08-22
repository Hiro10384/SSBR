---
schema_version: 1
visible_id: Patent-015
internal_id: c862b3d5-3613-5c9a-bd0f-92c3603ee815
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 68d8ea0ccf27d33099de3a2fc8f356e2e821d19c89f79e4a0e086df2215d3cb2
full_text_sha256: 7475d4be487a4310824914dd21b5b5980be3a5deb1a0ac7f1f0a3d61618a6d1d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Patent-015 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-015
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This patent document outlines mechanical testing protocols and target performance ranges for a cross-linked rubber composition used in tyre treads. Methods include Shore A hardness, tensile strength, rebound resilience, and dynamic mechanical analysis (DMA). Quantitative results provided comprise discrete M300% modulus values for reference and experimental examples, alongside claimed ranges for tan delta at 70°C and rebound at 23°C and 70°C. Tan delta and rebound serve as proxies for rolling resistance/hysteresis and wet grip, respectively. Shore A hardness testing procedures are detailed but numerical outcomes are absent from the excerpt.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Shore A Hardness Test | Zwick 3150 Shore A Hardness Tester, DIN 53505 standard, 23°C, 5 determinations spaced ≥6.0 mm apart and ≥12 mm from edges | M01@PDF_PAGE:6 |
| Tensile Strength Test | Zwick Z005 apparatus, speed 500 mm/min, cured at 160°C for 20 minutes, ISO 37 standard specimens | M01@PDF_PAGE:6 |
| Dynamic Mechanical Analysis (DMA) | Metravib DMA+450 double shear mode, cured at 170°C for 10 minutes, cylinders 8 mm diameter × 2 mm thickness, temperature sweep 25°C to 80°C, constant frequency 10 Hz, 6% strain | M01@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A Hardness | Ref 1, Ref 2, Exp 1, Exp 2 | - | - | - | M01@PDF_PAGE:6, M04@PDF_PAGE:7 |
| M300% Modulus (Static Stiffness) | Ref 1 | 12.3 | MPa | - | M04@PDF_PAGE:7 |
| M300% Modulus (Static Stiffness) | Ref 2 | 16.6 | MPa | - | M04@PDF_PAGE:7 |
| M300% Modulus (Static Stiffness) | Exp 1 | 17.1 | MPa | - | M04@PDF_PAGE:7 |
| M300% Modulus (Static Stiffness) | Exp 2 | 15.6 | MPa | - | M04@PDF_PAGE:7 |
| tan delta (70°C) | Claimed Embodiment | ≥0.06 to ≤0.09 | - | - | M02@PDF_PAGE:6, M03@PDF_PAGE:8 |
| Rebound (23°C) | Claimed Embodiment | ≥15% to ≤25% | % | - | M02@PDF_PAGE:6 |
| Rebound (70°C) | Claimed Embodiment | ≥65% to ≤80% | % | - | M02@PDF_PAGE:6 |
| G" (0°C) | - | - | MPa | - | M04@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- The tan delta value at 70°C and rebound data at 70°C collectively serve as proxy indicators for material hysteresis loss and rolling resistance. (M02@PDF_PAGE:6, M04@PDF_PAGE:7)
- Rebound at 23°C and G" at 0°C are correlated to evaluate wet grip performance. (M02@PDF_PAGE:6, M04@PDF_PAGE:7)
- M300% modulus directly reflects the static stiffness characteristics of the cross-linked rubber composition. (M01@PDF_PAGE:6, M04@PDF_PAGE:7)
- The patent text distinguishes between broad claimed performance ranges and specific experimental measurements, indicating that listed ranges represent design targets rather than comprehensive statistical validation. (M02@PDF_PAGE:6, M03@PDF_PAGE:8, M04@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Shore A hardness testing protocols are detailed, but no numerical results are provided in the supplied excerpt.
- DMA conditions (double shear, 6% strain, 10 Hz) differ from standard ISO 4662 rebound test parameters, limiting direct comparability.
- Tan delta and rebound metrics are indirect proxies for tire-level wet grip and rolling resistance; direct tire testing or bench results are not reported.
- The patent document separates claimed performance ranges from specific experimental examples, restricting comprehensive comparative validation across all formulations.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | EP 4 438 327 A1 [0037] The present invention also encompasses a tyre comprising a tyre tread, characterised in that the tyre tread comprises a cross-linked rubber composition according to the invention. [0038] The present invention will be further described with reference to the following examples without wishing to be limited by them. [0039] Hardness Test: A hardness test was performed on a Zwick 3150 Shore A Hardness Tester according to DIN- 53505 at 23°C. The hardness (in Shore A) for a test specimen was measured by making 5 determinations at different positions using a Durometer type A as described in the Hardness Shore A manual from Zwick. The determinations were at least 6.0 mm apart and at least 12 mm from any edge. [0040] Tensile strength: Tensile strength analysis was performed for cured samples on a Zwick Z005 apparatus with a speed of 500 mm/min speed. Samples were cured at 160°C for 20 minutes and standard tensile specimens were cut from rubber sheet according to ISO 37 standard. Measuring tensile strength and force elongation properties via tensile method also determines modulus at various elongations i.e. 25%, 100%, 200% and 300% which indicates static stiffness. [0041] Rebound: Rebound measurements were performed for cured samples on a Zwick/Roell 5109 Rebound Resil- ience Tester according to the standardised ISO4662 method at 23°C and 70°C. [0042] Dynamic mechanical properties by DMA: Dynamic mechanical analysis (DMA) analysis was performed for cured samples by Metravib DMA+450 in double shear mode. Samples were cured at 170°C for 10 minutes shaped as cylinders of 8 mm diameter and 2 mm thickness. DMA was performed by temperature sweep at constant frequency 10 Hz with 6 % strain in a temperature range of 25°C to 80°C. Table 1: Composition of Examples: Co | 162b26063784b190712c71f9edf26b213c202d3e5a30357114bac32b475bed33 |
| PDF_PAGE:6 | ranging from ≥ 65 % to ≤ 75% and has a tan delta value at 70°C (as per DMA double shear - 80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. [0035] In an embodiment, the cross-linked rubber composition has a rebound value at 23°C (as per ISO 4662) ranging from ≥ 15 % to ≤ 25 % and a rebound value at 70°C (as per ISO 4662) ranging from ≥ 65 % to ≤ 80% and/or a tan delta value at 70°C (as per DMA double shear -80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. | 499eeab18f34813d3fbd0f7f50c88e7fd4a82c29c7f2cc835e3bb766e252ecf6 |
| PDF_PAGE:8 | The cross-linked rubber composition according to one of claims 9 or 10, with a tan delta value at 70°C (as per DMA double shear -80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. | d42877803110806a1b7592b5ce69446511d535b587db8dc0466c7b0247ddec41 |
| PDF_PAGE:7 | EP 4 438 327 A1 [0045] SSBR 1 was HPR850 manufactured by JSR Corporation, a solution polymerized styrene-butadiene rubber (SSBR) comprising an alkoxysilane group and a primary amino group with a styrene content of 27.5 wt.% and vinyl content of 59%. Non-oil extended product was used. [0046] SSBR 2 was Trinseo SLR 4602, a functionalised SSBR having a styrene content of 21% and a vinyl content of 50%. [0047] Silica was Highly Dispersable Silica (P type) supplied by PPG Industries. [0048] Carbon black was N339. [0049] Mercaptosilane was Silaan VP Si 363 Degussa supplied by Evonik Industries. [0050] TESPD was (triethoxysilylpropyl) disulfide supplied by Evonik Industries. [0051] TESPT was bis-(3-triethoxysilylpropyl) tetrasulfide supplied by Evonik Industries. [0052] The resin was terpene phenolic resin supplied by Kraton Corporation. [0053] Durometer hardness (shore A) was measured to relate to hardness properties. [0054] M300% (MPa) was measured relating to static stiffness. [0055] Rebound at 70°C was measured relating to hysteresis. [0056] Rebound at 23°C was measured relating to wet grip. [0057] G" (0°C) (MPa) was measured relating to wet grip. [0058] Tan delta (70°C) was measured relating to hysteresis. Table 2: Test results: Result Ref 1 (phr) Ref 2 (phr) Exp 1 (phr) Exp 2 (phr) M300% MPa 12.3 16.6 17.1 15.6 | 532ed8bd49b321fc3feb481f73f670aa8b5b21c5991410046c7cce04d3a6111d |
