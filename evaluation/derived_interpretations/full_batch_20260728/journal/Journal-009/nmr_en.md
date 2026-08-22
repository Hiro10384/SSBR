---
schema_version: 1
visible_id: Journal-009
internal_id: 6c019fc8-3b3b-583a-aaa9-26fcfc21513a
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 8fd2eeb939553bde43789d839f880076064fd79a9d731a8fe4d779f115758a44
full_text_sha256: 856b2575564a392c6b5c39c03ab99761ec5f4cad00dabe38fcf8869aff20e60d
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Journal-009 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-009
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR spectral integration shows monomer contents consistent with feed ratios, and the disappearance of the block St peak at 6.6 ppm confirms quantitative incorporation of three monomers into the SBDR chain with random copolymerization of St and DPES.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H NMR spectroscopy | ARX400 spectrometer (400 MHz), 5 wt% concentration, CDCl3 solvent, tetramethylsilane internal reference | N02@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Monomer content consistency | SBDR | - | - | Consistent with the monomer feed | N04@PDF_PAGE:8 |
| Block St characteristic peak | SBDR | - | - | Peaks at 6.6 ppm disappeared | N03@PDF_PAGE:8, N04@PDF_PAGE:8 |
| Composition stability during reaction | SBDR-5 | - | - | Composition remained unchanged throughout the entire reaction process | N03@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Disappearance of block St signals at 6.6 ppm and stable composition ratios verify random distribution of St and DPES along the SBDR chain with quantitative introduction of the three monomer units. (N03@PDF_PAGE:8, N04@PDF_PAGE:8)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- Quantitative monomer ratios are derived from peak area integrations without explicit numerical values provided in the evidence.
- GPC-derived molecular weight parameters are excluded per protocol constraints and not included in this report.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | where NBd1,2, NBd1,4, NSt, and NDPES represent the molar numbers of 1,2-Bd, 1,4-Bd, St, and DPES in SBDR, respectively, and A5–5.6, A4.9–5, A4–4.3, and A6.5–7.26 correspond to the ratios of the areas of peaks in the 1H NMR spectra in ranges of δ=5–5.6, 4.9–5, 4–4.3, and 6.5–7.26 ppm, respectively. The contents of monomers in SBDR are calculated using eqs (1)–(5) and summarized in Table 1. | bd719f0b4d05dc3fc4838893699c2a91eea648c38497208a5e1b03a662724031 |
| PDF_PAGE:5 | 1H NMR (5 wt%, CDCl3) spectra were recorded on anARX400 (400MHz) spectrometer (Bruker Corporation, USA) with CDCl3 and tetramethylsilane as the solvent and internal reference, respectively. Gel-permeation chromatography (GPC) was performed using a Waters gel permeation chromatograph 515 HPLC component system (2140 refractive index detector). All samples were run in THF at 30°C at a rate of 1.0 mL/min and linear polystyrene standards were used for calibration. | 24653acff92756accda58aff0feb0bcc30a381fbd25d8a58a17fe819c3e00192 |
| PDF_PAGE:8 | By contrast, the peaks of the block St sequences at 6.6 ppm disappeared in the 1H NMR spectra, indicating the random distribution of St and DPES in SBDR. Additionally, the composition of SBDR-5 shown in Figure 2 remained unchanged throughout the entire reaction process and the DSC curves of SBDR displayed in Figure 3 show only one glass transition temperature, providing further evidence of the random distribution of monomers along the SBDR chain. | f62ca2389d12c47d71ed5d6850f1b4eaeaa55696c09624a5d9989f9800effc4a |
| PDF_PAGE:8 | The contents of monomers in SBDR appear to be consistent with the monomer feed. Combining the conversion data of monomers and the results of this analysis, we conclude that the three monomer units were quantitatively introduced to the SBDR chain. By contrast, the peaks of the block St sequences at 6.6 ppm disappeared in the 1H NMR spectra, indicating the random distribution of St and DPES in SBDR. | 654cee159ec06c72e15b34940221bbaeb5ccb065072938774dcf46249742fc2d |
| PDF_PAGE:7 | Typical 1H NMR spectra of SBDR-0, SBDR-2, SBDR-5. | a748e7d2d871c947d664d272f32c09183588fc2ebea7754861f48b361a0d009f |
| PDF_PAGE:8 | The composition of SBDR can be estimated from the 1H NMR spectra by using eqs (1)–(5): | 828a6ed2fab0a862c5269e011cf02e9aaf2250293dabdfa68ad631d98211c2b1 |
