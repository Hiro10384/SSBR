---
schema_version: 1
visible_id: Journal-010
internal_id: 66ee1155-960c-5815-989d-84c268b88f90
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 8a89dc6c173325c8b9c1fc2969fb58a440fedc17d4bf561d8f132f4af041171e
full_text_sha256: 885aa57981fd6faa946fa54558453da837e6c31239c5811caabeccde5682601a
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-010 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-010
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Comparison of DSC measurements and MD simulations shows that the Tg of silica/SSBR composites first increases then decreases with modifier content. The g4 system exhibits the highest simulated Tg (256 K), star-shaped structures show higher Tg than unmodified linear ones, and DSC measured values (M0-M3) follow the same trend.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential Scanning Calorimetry (DSC) | cooling to glassy state | D01@PDF_PAGE:6, D02@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| DSC Measured Tg | Silica/M0 | 246.0 | K | - | D01@PDF_PAGE:6 |
| DSC Measured Tg | Silica/M1 | 246.5 | K | - | D01@PDF_PAGE:6 |
| DSC Measured Tg | Silica/M2 | 247.8 | K | - | D01@PDF_PAGE:6 |
| DSC Measured Tg | Silica/M3 | 249.3 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g0 | 241 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g1 | 245 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g2 | 248 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g3 | 253 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g4 | 256 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g5 | 249 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/g6 | 247 | K | - | D01@PDF_PAGE:6 |
| MD Simulated Tg | Silica/star-shaped SSBR | 251 | K | - | D01@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- Tg exhibits a peak-valley trend with modifier content, peaking at the g4 system. Star-shaped structures show higher Tg than unmodified linear structures, and DSC experimental results align with simulation trends. (D01@PDF_PAGE:6, D02@PDF_PAGE:4)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- DSC data references prior literature; original DSC curves or heating rates are not provided in this document
- MD simulated Tg is calculated based on density change definition rather than direct calorimetric measurement
- Only partial modified samples (M0-M3) report DSC numerical values
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Table 6 Tg of silica/SSBR composites by MD simulation and DSC measurements MD simulation Tg/K DSC measurements Tg/K Silica/g0 241 Silica/M0 246.0 Silica/g1 245 Silica/M1 246.5 Silica/g2 248 Silica/M2 247.8 Silica/g3 253 Silica/M3 249.3 Silica/g4 256 Silica/g5 249 Silica/g6 247 Silica/star-shaped SSBR 251 Star-shaped SSBR g0 g1 g2 g3 g4 g5 g6 r( A) 13.7 14.1 14.8 15.5 15.7 15.0 14.3 15.0 | 9d5ca22dc5d54421d163a4b9b5ef5769bb88be0cad1b1aab7701d2477236a340 |
| PDF_PAGE:4 | Based on the change, we can use MD simulation to calculate the r as a function of temperature and then gure out Tg from the linear ts to the data. Fig. 5 shows the simulated Tgs of all SSBR systems. The Tg rst increases, reaches a maximum for g4, and then decreases. The silica/g4 composite has the highest Tg of 256 K and the star-shaped structure has a higher Tg than the non-modied SSBR. As can be seen in Table 6, the variation of Tg with the g0, g1, g2, g3, and g4 systems exhibits the same trend as the variation of Tg with the M0, M1, M2, and M3 systems for DSC measurements.2 3.5. Silica dispersion in SSBR matrix In MD simulation, the dispersion of ller can be analyzed by examining the radial distribution function gAB(r).38 The gAB(r) gives a measure of the probability that, given the presence of an atom at the origin of an arbitrary reference frame, there will be an atom with its center located in a spherical shell of inni- tesimal thickness at a distance r from the reference atom.39 The | c9c0abad05e136bbe3517d5334591941d787c2ae124f115aabd9c2db5d03c237 |
| PDF_PAGE:2 | In this study, we elucidated the eﬀect of non-modied, in- chain modied by 3-mercaptopropionic acid, and star-shaped SSBR on silica dispersion and ller–rubber interactions at the molecular level. The reason for the existence of an optimum modier content was investigated. Additionally, the modeling results were compared with the results from our previous experimental analyses including diﬀerential scanning calorim- etry (DSC), static contact angle measurements, rubber process analyzer (RPA) measurements, dynamic mechanical analysis (DMA), and transmission electron microscopy (TEM).2 | ac02437f57d7aaaf34b70d31e30d606b410f40a5a092db1b24e8f230b27e2455 |
| PDF_PAGE:1 | displacement (MSD), binding energy, glass transition temperature (Tg), and radial distribution function g(r) | 1e33931d30ef9cbc736250df183027fe86b1b398ea174fd8599c6bb27e018d67 |
| PDF_PAGE:4 | As a rubber is cooled and turned into the glassy state, an abrupt change in its density r or specic volume v will occur at Tg.37 | e2061f72860092a596d9d7b6d8bc06f0796d9731baa7b90fca06ec19d6c7e8d7 |
