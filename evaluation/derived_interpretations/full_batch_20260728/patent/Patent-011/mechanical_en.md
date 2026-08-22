---
schema_version: 1
visible_id: Patent-011
internal_id: ac83ddfe-3bf9-5264-be85-89e0a006b185
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 06833a37910bcc47d98075048a8c6ff653f7025ae911bd7d409fd651bfef4acb
full_text_sha256: 6448e504934fce9e0783f6f45eee3bad978a744e71c69f2c49a2eaae2c14a6a2
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Patent-011 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-011
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The patent evaluates dynamic mechanical properties of crosslinked rubber compositions via tan δ indices at 0°C and 50°C using an ARES-RDA rheometer. Testing was performed at 50°C with 5.0% shear strain and 100 radians/second angular velocity. Results are reported as normalized indices relative to Comparative Example 1 set at 100.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Analysis (DMA) | 50°C, shear strain 5.0%, angular velocity 100 radians/second | M01@PDF_PAGE:10 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| 0°C tanδ index | - | 100, 144, 127, 142, 147, 151, 130, 145, 144, 140, 148 | - | Relative to Comparative Example 1 (100) | M03@PDF_PAGE:12, M01@PDF_PAGE:10 |
| 50°C tanδ index | - | 100, 124, 95, 122, 120, 118, 125, 124, 122, 117, 110 | - | Relative to Comparative Example 1 (100) | M04@PDF_PAGE:12, M01@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Tan δ indices serve as proxies for wet grip (0°C) and rolling resistance/fuel efficiency (50°C); patent claims specify that weight-average molecular weight and 1,2-vinyl bond content must fall within defined ranges to balance tensile strength, processability, and wear resistance. (M01@PDF_PAGE:10, M02@PDF_PAGE:4, M03@PDF_PAGE:12, M04@PDF_PAGE:12)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tan δ data provided only as relative indices without absolute loss factor values
- Extracted text lacks explicit mapping between specific example sample labels and numerical values
- No direct tire road test data provided to validate dynamic mechanical performance
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:10 | [0060] The 50°C tanδ was determined by means of ARES-RDA (manufactured by TA Instruments) at 50°C (shear strain: 5.0%, angular velocity: 100 radians/second). The results were indicated by an index relative to that of Comparative Example 1 as 100. | 6a82431d06b286b254402d03361e877b861ce047212d047e0d95fc0bbab34902 |
| PDF_PAGE:4 | The Mw of less than 1.0 3 104 tends to lead to a reduction in the tensile strength, fuel efficiency, and wear resistance of the resultant crosslinked product, whereas the Mw exceeding 2.0 3 106 tends to lead to impairment of the processability of the resultant rubber composition. The Mw is more preferably 1.2 3 104 to 1.5 3 106, still more preferably 1.5 3 104 to 1.0 3 106. [0024] The 1,2-vinyl bond content of the modified conjugated diene-based polymer is preferably 20 mass% or more, | 4d6458b38d27d801063f078801a8c91bde4edaf4495746a8ec5bafe85deb5a4a |
| PDF_PAGE:12 | 0°C tanδ 100 144 127 142 147 151 130 145 144 140 148 | b72ac13ec74bdb2d1d5d7863b98895d9ae69f8ed6b95b7d3a4f0d46619c1c577 |
| PDF_PAGE:12 | 50°C tanδ 100 124 95 122 120 118 125 124 122 117 110 | 0df12ab3c49de5da1aabacc7c29852c258c5fdab3d8a0f4a2dea5c02220e558c |
| PDF_PAGE:10 | (3) 50°C tanδ | 5264e9d51926b59e3132e399c92c8cdaad69aea1757048f7584e7363fbba9704 |
| PDF_PAGE:10 | (4) 0°C tanδ | 23d0c6e65cda8a0a402ccc8c0d8655cfdd4ddf7ff047c783a594521f7773bd5b |
