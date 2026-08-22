---
schema_version: 1
visible_id: Journal-042
internal_id: 18a5c99c-f823-5da9-b6c7-3e42fef13e8a
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 7e75af503c1455a8e3e03c32c5006063a8e4478b624f9ae83c94fdbe28622703
full_text_sha256: cef6d0c6ba8b23723c48b664502aed697c2d5243f3ecaa4673bdbd759334f706
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-042 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-042
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

DSC measurements show that the glass transition temperature (Tg) of the composite system consistently elevates with increasing epoxy ratio, reflecting enlarged chain polarity. At higher epoxy levels, two distinct Tg peaks emerge with widening discrepancies (22.8°C for SS/ES-15 up to 48.6°C for SS/ES-30), indicating deteriorating compatibility between SSBR and ESSBR-x as epoxidation increases.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| - | - | - |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tg trend with increasing epoxy ratio | ESSBR-x blends | - | - | Glass transition temperature consistently elevated | D02@PDF_PAGE:4 |
| Discrepancy between dual Tg peaks | SS/ES-15 / SS/ES-30 | 22.8°C / 48.6°C | °C | Discrepancy is 22.8°C for SS/ES-15 and widens to 48.6°C for SS/ES-30 | D04@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Tg elevation correlates directly with enlarged polarity of SSBR chains caused by epoxidation. (D02@PDF_PAGE:4)
- The widening Tg discrepancy confirms that compatibility between SSBR and ESSBR-x deteriorates with higher epoxy levels. (D04@PDF_PAGE:7)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- A single heating rate (10°C/min) may limit resolution of overlapping thermal transitions, preventing full distinction between interfacial constrained layers and bulk phase relaxations.
- DSC reflects only macroscopic bulk thermal behavior and does not quantify interfacial layer thickness or local segmental dynamics near silica.
- The source reports only relative trends and extreme discrepancy values, without tabulating absolute Tg values for individual components within the blends.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. DSC operated on the NETZSCH DSC204F1 under nitrogen atmosphere, the temperature range was °90 to 40°C with a heating rate of 10°C/min. | f4f3b245886abe1494cc088f65d611fde42bd9f44a163e9ca438b4e76c3241d2 |
| PDF_PAGE:4 | Additionally, when compared with the 1H NMR spectrum of SSBR, ESSBR-30 exhibits new resonance at 2.92 and 2.68 ppm assigned to the CH protons in epoxy.[4] Based on the integration of peak areas, the epoxy percent of ESSBR-x is calculated and tabulated in Table S1. It should be noted that the resonance at around 3.72 ppm is corresponding to the protons in methylene because of the ring-opening for epoxy.[37] Moreover, the glass transition temperature by DSC measurement is con- sistently elevated with the increase of epoxy ratio (Figure S3), as the polarity of the SSBR chains is enlarged. Collectively, all the FT-IR, 1H NMR and DSC results indicate the successful synthesis of ESSBR-x. | 2cf9e25615dd2668b706fabd688700c324630989dc2c57ba53c2a4ee20a3e881 |
| PDF_PAGE:3 | To verify the successful epoxidation of the double bonds in SSBR, Fourier infrared spectroscopy (FT-IR), 1H NMR spectroscopy, and differential scanning calorimetry (DSC) of ESSBR-x were performed. FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. | 435ad9ff4d43bb419f38d780bc3be005ca0e3cdaa95bec6953a94e1498eefb87 |
| PDF_PAGE:7 | However, with the increase of epoxy level for ESSBR-x, two Tg peaks are gradually appeared for SSBR and ESSBR-x respectively, and the discrepancy between the two Tgs are getting larger with a value from 22.8°C for SS/ES-15 to 48.6°C for SS/ES-30. These results indicate that the compatibility of SSBR and ESSBR-x is getting worse, which is caused by the increased polarity of ESSBR-x with higher epoxy level. | 805a4b506a0a534c9334b8a48994183e6616cdd10d20f49f310d20ac858cd5a6 |
