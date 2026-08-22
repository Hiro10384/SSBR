---
schema_version: 1
visible_id: Journal-075
internal_id: 5c20e3bb-8c3c-5127-8747-dc71b1817554
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: b2701b60514f32e2d4c02ce8aaf610763fbdcc683bb06e94a3c679b9d6604ae1
full_text_sha256: 0aae9e9eb26def0c9d894a755380884d1f27575125b1dc0ba842a9e8d4e3f23a
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Journal-075 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-075
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR spectroscopy quantitatively integrates peak areas of epoxy groups, unsaturated 1,2-vinyl units, and 1,4-butadiene units to precisely calculate the epoxidation degree of ENR. This method provides direct chemical structural characterization for material formulation design.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Hydrogen Nuclear Magnetic Resonance (1H NMR) | Bruker AV400 spectrometer | N04@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Integrated area of epoxy groups (Aepoxy) | ENR | - | - | Used in epoxidation degree calculation formula | N01@PDF_PAGE:4, N06@PDF_PAGE:4 |
| Integrated areas of unsaturated 1,2-vinyl and 1,4-butadiene units | ENR | A(1,2) / A(1,4) | - | Used in epoxidation degree calculation formula | N01@PDF_PAGE:4 |
| Integrated area of double bonds (Adouble bond) | ENR | - | - | Substitute parameter used for epoxidation degree calculation | N06@PDF_PAGE:4 |

## Evidence-Bounded Professional Interpretation

- Quantitative integration of peak areas in specific chemical shift regions, combined with preset equations, accurately derives the epoxidation degree of ENR, verifying the reaction extent. (N01@PDF_PAGE:4, N06@PDF_PAGE:4)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | where Aepoxy, A(1,2), and A(1,4) are the integrated areas of epoxy groups, unsaturated 1,2-vinyl units, and 1,4-butadiene units by 1H NMR, respectively. The epoxidation degree of ENR was calculated by eq 2,28 | 334a3447104b77e4f14749917ba1f3f1ba6b65ae7d2822d1fdfe1bb527c2f898 |
| PDF_PAGE:11 | Kawahara, S.; Quantitative Analysis for Reaction between Epoxidized Natural Rubber and Poly (L-lactide) through 1H-NMR Spectroscopy. 2010, 115 (6), 3598−3604. | 7b41227aac50c1d9083bd0100e47133388758baee4b1fd9d79d9a647cd2460df |
| PDF_PAGE:9 | Table 2. Tg and tan δ at 0 °C by DMTA Sample Tg (°C) tan δ (0 °C) S-ESSBR12/ENR6 5.0/−48.8 0.84 S-ESSBR12/ENR12 3.5/−45.4 0.95 S-ESSBR12/ENR18 2.8/−44.0 1.09 S-ESSBR12/ENR24 −2.7/* 1.04 S-Si75-SSBR/NR −10.8/* 0.50 ESSBR12/ENR18 nanocomposite, the Tg corresponding to ESSBR gradually decreases while the Tg corresponding to ENR gradually increases. The Tg shift of both phases toward each other indicates an improvement in the compatibility between the two phases.46 The Tg (5.0 °C) of the ESSBR phase in the S-ESSBR12/ENR6 nanocomposite is obviously higher than that of the S-ESSBR12 nanocomposite (2.3 °C), demonstrat- ing that more silica nanoparticles stay in the ESSBR phase due to stronger silica−ESSBR interaction. The ESSBR’s Tg in the S-ESSBR12/ENR12 and S-ESSBR12/ENR18 nanocomposites is still higher than that of the ESSBR12 nanocomposite, but gradually decreases, indicating that silica nanoparticles transfer from the ESSBR phase to the ENR phase because the increased ENR’s epoxidation degree enhances silica−ENR interaction. For the S-ESSBR12/ENR18 nanocomposite, the Tg of the ESSBR phase (2.8 °C) is close to that of the S- ESSBR12 nanocomposite, which suggests the distribution of silica is relatively uniform in the two phases. The S-ESSBR12/ ENR24 nanocomposite shows single Tg, indicating good compatibility. Compared with the Si75-SSBR/NR nano- composite (−10.8 °C), the higher Tg (−2.7 °C) of the S- ESSBR12/ENR24 nanocomposite can be ascribed to the stronger interfacial interaction between silica and epoxidized rubber. The peak height in the glass-transition zone results from the mobility of polymer chain segments.1 The improved silica dispersion allows more polymer chains to involve in the relaxation and the tan δ tends to be higher at low temperature.4 The S-ESSBR12/EN | e2881bc6311c4ed6f211540e86be7a3ab0d480a038c722f91973c3ca5e4a1628 |
| PDF_PAGE:4 | Characterization. The hydrogen nuclear magnetic resonance (1H NMR) spectra of ESSBR and ENR were obtained by using a Bruker AV400 spectrometer. | e784b61cfe7827e852145f47a3baa075942832accf90e1fae4084f14a4ba999c |
| PDF_PAGE:4 | 1H NMR spectra of (a) SSBR and ESSBR12, (b) NR and ENR. | a86369f94cfe19a00497229d2fb3b93c9c74006c9c7ad1851854e1a93759a563 |
| PDF_PAGE:4 | where Aepoxy and Adouble bond are the integrated areas of epoxy groups and double bonds by 1H NMR, respectively. | acab53b30d5cc31cc725d6ad7cc01b204e25cf41adedbdaf977c5adebd43f5d2 |
