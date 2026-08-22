---
schema_version: 1
visible_id: Journal-048
internal_id: cda94496-a18f-5377-b278-37efccaf20c2
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 048632cebfbf7051d6c575f8da24330ffd776378f0018873fd22691d658d8eeb
full_text_sha256: 6c2141fb51b6cf357584a066fd338843b35b8c2eab749518da38ec8d321ab2d7
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Journal-048 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-048
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

Solution-polymerized SSBR was characterized via 1H NMR following hydrosilylation with triphenylsilane (TPS) at 50 °C and a 1,2-butadiene:TPS:catalyst molar ratio of 1:1:1‰ over 0.5–5 hours. The spectra show a marked decrease in the 4.93 ppm signal area (1,2-butadiene units) while the 5.33 ppm signal (1,4-butadiene units) remains stable, indicating preferential TPS addition to 1,2-butadiene double bonds. Signals at 7.30–6.75 ppm are assigned to SSBR benzene ring protons.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H NMR Spectroscopy | 400 MHz Bruker Advanced III spectrometer, CDCl3 solvent (δ=7.26 ppm), reaction temperature 50 °C, duration 0.5–5 h, molar ratio 1,2-butadiene:TPS:catalyst=1:1:1‰ | N02@PDF_PAGE:3, N03@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Signal area change at 4.93 ppm | FSSBR | - | - | relative to initial SSBR | N04@PDF_PAGE:4 |
| Signal area change at 5.33 ppm | FSSBR | - | - | across reaction times 0.5–5 h | N03@PDF_PAGE:4, N04@PDF_PAGE:4 |
| Chemical shift range for benzene ring protons | SSBR | 7.30–6.75 | ppm | attributed to SSBR benzene ring (a,b,c) | N05@PDF_PAGE:4 |
| Post-reaction peak area decrease ratio | FSSBR | 1:2 | ratio | ratio of area decrease at 4.93 ppm to 5.53 ppm | N04@PDF_PAGE:4 |

## Evidence-Bounded Professional Interpretation

- TPS preferentially undergoes hydrosilylation with 1,2-butadiene units to form Si–C bonds, while 1,4-butadiene units remain largely unreactive, consistent with the Chalk-Harrod mechanism characteristic of Si–H bond addition to carbon‑carbon double bonds. (N04@PDF_PAGE:4, N07@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- Relies solely on relative peak area trends to assess reaction selectivity without providing absolute grafting yield quantification
- Does not report NMR relaxation-derived Mc or molecular weight distribution parameters
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | (a)1H NMR spectra of SSBR, (b) 1H NMR spectra of TPS, (c) 1H NMR spectra of carbon‑carbon double bonds at different time, (d) 1H NMR spectra of 1,2- butadiene at different time, (e) the grafting percentage versus time, (f) influence of contact time between SSBR and catalyst on the grafting percentage. | 845b6b2d05251656220245c6e7a71ba627eb0315850acf220e8593716b2f336b |
| PDF_PAGE:3 | Nuclear magnetic resonance hydrogen spectra (1H NMR) of SSBR and FSSBR were recorded by a 400 MHz advanced III spectrometer (Bruker, Germany) and CDCl3 (δ = 7.26 ppm) was used as the solvent. Fourier transform infrared (FTIR) spectra of SSBR and FSSBR were recorded by TENSOR-27 infrared spectrometer (Bruker, Germany), scanning in the 4000–400 cm−1 range with a resolution of 4 cm−1 in attenuated total reflection (ATR) mode. | b8c2b65a2f8e0bfcf3756915f57784ff92a4bb520f71b75b3c172c0b0e651764 |
| PDF_PAGE:4 | The hydrosilylation of SSBR was conducted with the molar ratio of 1,2-butadiene: TPS: catalyst = 1: 1: 1 ‰ at 50 ◦C and different reaction time (0.5 h, 1 h, 2 h, 3 h, 4 h and 5 h, respectively). The 1H NMR spectra | efe4ad1b0e193d64b0205e1c8247dfc0b8db8e74bd6ffa33d90ddb3bd5c369a0 |
| PDF_PAGE:4 | With increasing reaction time, the areas at 4.93 ppm and 5.33 ppm corre­ sponding to 1,2-butadiene units and 1,4-butadiene units become broad, because the addition of TPS causes a deviation in the chemical shift. The integral area at 4.93 ppm obviously decreases, moreover, decreasing ratio of the area at 4.93 ppm to at 5.53 ppm is 1: 2 after the reaction, indicating the TPS is preferentially added to the 1,2-butadiene units of SSBR. The integral area at 5.33 ppm is almost unchanged with increasing reaction time, indicating the 1,4-butadiene units are hard to occur hydrosilylation. | b0b06511670cbb51c28d0c355ad603e887794532db64464e70dc807b3718e957 |
| PDF_PAGE:4 | The chemical structures of SSBR, TPS and FSSBR are analyzed through 1H NMR spectra as shown in Fig. S2(Supporting In­ formation). 3(a), the signals at 7.30–6.75 ppm are attributed to benzene ring (a,b,c) of SSBR [3,24]. | d658854680d0ff9c1dd3ba4b99261fdeb29040a99cf026f52472a0cdc69d0142 |
| PDF_PAGE:7 | 604 (2) (2000) 208–210. Sauer, 1H NMR chemical shifts of ammonia, methanol, and water | 9e46ec0f14733e590b1cda97b63bd3ecac6d830ac77c537cdd67abcd3e8c35cc |
| PDF_PAGE:1 | According to the classical Chalk-Harrod mechanism [19,20], the addi­ tion of Si–H bond to carbon‑carbon double bonds of SSBR forms Si–C bond in the presence of catalyst, as shown in Fig. The influence of different reaction conditions on hydrosilylation of SSBR is investigated by nuclear magnetic resonance hydrogen spectrum (1H NMR) and | 79e6c87502729ff2cbe9086e01692414631cdf694cd4d8f134a2f840d5f8c831 |
