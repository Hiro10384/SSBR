---
schema_version: 1
visible_id: Journal-036
internal_id: ffe8a73f-8228-57bc-a64d-87f44954a8f6
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 4b4b90a1204ea5f8fd761d7d5795f7a03f3bbeeb1aad52e11b1f86f7d1e741bc
full_text_sha256: 2d637db39c10384c1e087f6c844fdee4f920f335182e1ee6d561db7441dd1b9d
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-036 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-036
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR spectroscopy was used for qualitative structural verification of VTEOS, TMDS, and the intermediate TTED. The vinyl proton signal of VTEOS disappeared after reaction, the silane proton signal of TMDS persisted, and new ethoxy proton signals appeared in TTED, confirming the successful hydrosilylation reaction and incorporation of triethoxysilyl groups.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H NMR Spectroscopy | Solution-state NMR for structural verification of VTEOS, TMDS, and TTED | N01@PDF_PAGE:3, N02@PDF_PAGE:3, N03@PDF_PAGE:3, N04@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Vinyl proton signal (CH=CH) in VTEOS | VTEOS | 6.00 ppm | ppm | Present in VTEOS, absent in TTED | N02@PDF_PAGE:3, N03@PDF_PAGE:3 |
| Silane proton signal (-Si-H) in TMDS | TMDS | 4.71 ppm | ppm | Present in both TMDS and TTED | N02@PDF_PAGE:3, N03@PDF_PAGE:3 |
| Ethoxy proton signals (O-CH2-CH3) in TTED | TTED | 3.82 ppm, 1.24 ppm | ppm | New peaks appearing in TTED spectrum | N03@PDF_PAGE:3, N04@PDF_PAGE:3 |

## Evidence-Bounded Professional Interpretation

- Disappearance of the 6.00 ppm vinyl peak and retention of the 4.71 ppm silane peak confirm the successful hydrosilylation reaction between VTEOS and TMDS to form TTED. (N02@PDF_PAGE:3, N03@PDF_PAGE:3, N04@PDF_PAGE:3)
- Appearance of new peaks at 3.82 ppm and 1.24 ppm verifies the incorporation of triethoxysilyl groups, corroborating FT-IR structural findings. (N03@PDF_PAGE:3, N04@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- Analysis is restricted to low-molecular-weight precursors and intermediates (VTEOS, TMDS, TTED), providing no direct insight into the final SSBR copolymer microstructure or grafting density.
- Spectral data are presented qualitatively without integration values, limiting the assessment of reaction conversion or product purity.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | FIGURE 1 (A) FT-IR and (B) 1H NMR spectra for VTEOS, TMDS and TTED (C) The mass spectrum of TTED. TMDS, 1,1,3,3-tetramethyldisiloxane; TTED, 1,1,3,3-tetramethyl-1 [(2-triethoxysilyl)ethyl]-disiloxane; | 3b42bbd303289675337eef435abb3d6f485c669663fd807d0a0c1dfa058ff77d |
| PDF_PAGE:3 | Additionally, TTED is synthesized with VTEOS and TMDS, which was confirmed by 1H NMR spectroscopy, as shown in Figure 1B. Clearly, the broad proton peak for CH CH in VTEOS at 6.00 ppm vanishes in the 1H NMR spectrum for TTED. TMDS shows one chemical shift at 4.71 ppm for the proton of -Si-H that appears in TTED. | eecf4d83ebe05fac1cd6278a9c799d85ee4ca5f4c11ea3ed62abed1510fc97e5 |
| PDF_PAGE:3 | Clearly, the broad proton peak for CH CH in VTEOS at 6.00 ppm vanishes in the 1H NMR spectrum for TTED. TMDS shows one chemical shift at 4.71 ppm for the proton of -Si-H that appears in TTED. Also, two new chemical shifts are observed at 3.82 ppm and 1.24 ppm for the protons of | 7696c9390e598adb444203edd5337253db3e9d878f036585dceb64cc1888cb7a |
| PDF_PAGE:3 | O CH2 CH3 in TTED. The 1H NMR spectra show that TTED is produced and verify the FT-IR results. | b18a5c4bdc018408e3f1cc70d48b7148ed6e4493f6b7d424f5a8c5a483978ce9 |
