---
schema_version: 1
visible_id: Journal-029
internal_id: dc109e21-961d-553c-af63-6b73aa99500a
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6a399c98934e28761885c2c927bec1cac0cecd521aee7fcf8aaf4d9a81478f5f
full_text_sha256: 8404056ae36e1cc2bc925008c91e5dab811506142e181cad354f084b51374288
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 9
---
# Journal-029 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-029
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

Proton and carbon-13 NMR characterized the chemical structure of the novel epoxy-type coupling agent BEP and volatile organic compounds (VOCs) generated from TESPT decomposition. NMR confirmed complete BEP synthesis without residual epichlorohydrin signals, while VOC collection liquid was primarily ethanol. These findings validate BEP as a viable VOC-free coupling agent precursor and elucidate the chemical nature of traditional silane hydrolysis byproducts.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H and 13C NMR spectroscopy | Bruker AV400 spectrometer, DMSO-d6 solvent, for BEP structural verification | N01@PDF_PAGE:3, N06@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| 1H NMR chemical shift | BEP | Absence of CH2Cl signal at δ 3.74 ppm | ppm | Confirms complete transformation of epichlorohydrin | N02@PDF_PAGE:3 |
| 13C NMR chemical shifts | BEP | δ 50.26 ppm, δ 46.61 ppm, δ 40.66 ppm | ppm | Characteristic signals for synthesized BEP | N02@PDF_PAGE:3 |
| VOC main component | Collected liquid from TESPT reaction | Ethanol | - | Contrasts with VOC-free design goal of BEP | N07@PDF_PAGE:5, N08@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- Absence of CH2Cl proton signal at δ 3.74 ppm in NMR spectra confirms complete conversion of epichlorohydrin to BEP, supporting its foundation as a low-VOC emission material (N02@PDF_PAGE:3, N04@PDF_PAGE:3)
- NMR identification of ethanol clarifies the chemical pathway of VOC generation from TESPT hydrolysis/pyrolysis, highlighting the advantage of BEP molecular design in avoiding harmful volatiles (N07@PDF_PAGE:5, N08@PDF_PAGE:5)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- NMR testing targeted isolated BEP monomers and condensate liquids rather than directly probing chemical bonding states at the cured silica/SSBR interface in situ.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | The chemical structure of the BEP was characterized using proton nuclear magnetic resonance (1H NMR) and carbon-13 nuclear magnetic resonance (13C NMR) measurements, which were recorded by using a Bruker AV400 NMR spectrometer (Bruker, Germany). Dimethyl sulfoxide-d6 was used as a solvent to obtain the NMR spectra for BEP. | 28873b5ef33be51979ba08078a86d262ecc624dc5c3aae87b752db226f19aa33 |
| PDF_PAGE:3 | In addition, the proton of CH2Cl in the epichlorohy­ drin structure at δ 3.74 ppm [44] was not present in the 1H NMR spec­ trum of BEP, further confirming that the epichlorohydrin was completely transformed to BEP. The 13C NMR results are shown in Fig. The signals at δ 50.26 ppm, δ 46.61 ppm, and δ 40.66 ppm are | 4b931e9a30b2a836e851a6326f11e30286252ee6c0f67ee5182867f9f147203c |
| PDF_PAGE:9 | St¨ober silica with natural rubber under the influence of coupling agents, studied by 1H NMR T2 relaxation analysis. Macromolecules 2002;35(27):10026–37. | bf5fdd657e20d5b17f7f1e272dda067ab7c18110d0cad1730faca690d60d7f5c |
| PDF_PAGE:3 | The chemical structure of the synthesized BEP was identified using 1H NMR, 13C NMR, FT-IR, and mass spectroscopy methods. | f049a69d5bb13715097964d653b7c5e732c72716557a0ab6bae52593c4143e18 |
| PDF_PAGE:4 | Chemical characterizations for BEP: (a) 1H NMR, (b) 13C NMR, (c) FT-IR spectrum, and (d) mass spectrum of BEP. | fa816d582a8a8c17c81b7ac73bb33861f87295d1871d1434e25dfb4605e33770 |
| PDF_PAGE:3 | Dimethyl sulfoxide-d6 was used as a solvent to obtain the NMR spectra for BEP. Electrospray ionization mass spectrometric analysis was performed with a Bruker solariX mass spectrometer. Fourier-transform infrared (FT-IR) spectrometer was recorded by a TENSOR27 (Bruker Optic GMBH, Ger­ many) to identify the structure difference between epichlorohydrin and BEP, as well as pure silica and BEP-silica. | 73d1bf56780627804cb71f78a06402b0d9e0cbd186d8c7e93bf4bfd37ba583d0 |
| PDF_PAGE:5 | It can be inferred that one TESPT molecule could generate more than two ethanol molecules, which resulted in VOC emission. The VOC collection was characterized by 1H NMR measurements. The main content of the collected liquid was confirmed to be ethanol. | 4863b1ba15ccb425cfda5558bcd1c1f63ca8cc33d6c116f2c3a4538fb6d07393 |
| PDF_PAGE:5 | The VOC collection was characterized by 1H NMR measurements. The main content of the collected liquid was confirmed to be ethanol. The light yellow color may have come from mercaptan generated by the decomposition of TESPT, which leads to an unpleasant odor. | c1f75b1b9b7d1efb6754fc3c3793ee729a1a1734b399ad5d2e013da703c655ab |
| PDF_PAGE:10 | [44] Reilly CA, Swalen JD. Analysis of complex NMR spectra: epichlorohydrin. | 54b80f33b6565d387fd13e42d599834ec066d12895ef6f1af11d04dc382c2133 |
