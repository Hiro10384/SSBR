---
schema_version: 1
visible_id: Journal-011
internal_id: c634ba32-f237-57cd-ae64-e773421874c4
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: f89b562716090b13dea65dc2a248b15f862c1deb5b87fe410b04a5104fff2452
full_text_sha256: 3cddbac9a3f579c74d445cc634a69c24e096c915c3ced7d70aa2222c6e9e24ad
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-011 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-011
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluated the effects of silanization temperature on the Payne effect, dynamic mechanical properties (tan δ), bound rubber content (BRC), and processing rheology of silica-filled SSBR vulcanizates using RPA, DMTA, and solvent extraction. Results indicate that increasing silanization temperature effectively disrupts the filler network, reduces Payne magnitude, and enhances the tan δ value at 0 °C (proxy for wet grip) alongside a higher proportion of chemically bound rubber.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Payne effect determination | RPA, 1.7 Hz, 1008C, strain 0.56% to 100.02%, ΔG'=G'(0.56%)-G'(100.02%) | M01@PDF_PAGE:2, M03@PDF_PAGE:2, M11@PDF_PAGE:2 |
| Dynamic mechanical thermal analysis | DMTA Gabo Qualimeter Eplexor 25N, tension mode, static strain 1%, dynamic strain 0.15%, frequency 10 Hz, heating rate 2 °C/min, temperature scan range 2608C to [truncated] | M06@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Payne magnitude | - | - | - | Higher silanization temperature samples lower than lower temperature samples | M09@PDF_PAGE:5 |
| tan δ value at 0°C | - | - | - | Increases continuously with silanization temperature as a proxy for wet grip (WG) | M02@PDF_PAGE:7, M04@PDF_PAGE:7 |
| tan δ trend vs dynamic strain | - | - | - | Reflects filler network destruction at low strain and disappearance at high strain | M08@PDF_PAGE:7 |
| Total BRC | - | - | - | Chemically bound rubber portion obviously higher than physically bound rubber | M10@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- Reduced Payne magnitude indicates the silanization reaction consumes silanol groups on silica surfaces, effectively weakening the filler network structure. (M09@PDF_PAGE:5)
- Initial tan δ increase at low strain is mainly attributed to progressive destruction of the filler network, while the decrease at high strain results from complete network disappearance. (M08@PDF_PAGE:7)
- Bound rubber forms via both physical and chemical interactions; high-temperature extraction specifically isolates chemically bound rubber, verifying enhanced interfacial crosslinking. (M12@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tan δ is used solely as a proxy for wet grip (WG) and rolling resistance (RR), with no direct tire road test data provided
- Dynamic mechanical thermal analysis (DMTA) temperature scan range is truncated in the source text, preventing confirmation of the full test interval
- Bound rubber content determination relies on solvent extraction, which may not fully differentiate all types of interfacial interaction strengths
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | Payne effect was determined by the use of a rubber process analyzer (RPA, Alpha Technologies RPA2000, USA) at frequency of 1.7 Hz and temperature of 1008C. The dynamic strain was varied from 0.56% to 100.02%. The difference between storage mod- uli at 0.56% and 100.02% (or DG0) was used to determine the Payne magnitude of the compounds. | e3940b5b6a2391cdf5ec00f52ed87de6cd38c01e88555b9d7d91a7dab9ba9e6a |
| PDF_PAGE:7 | In tire application, tan d values at 0 °C and 608C are usually used to predict WG and RR, respectively.2,7,8 The higher the tan d at 0 °C, the better the WG of vulcanizates. The lower the tan d at 608C, the lower the RR of vulcanizates. The tan d values of the vulcanizates as a function of dynamic strain from 0.03% to 10% at 0 °C are represented in Figure 7. | f55de42271307cf8c891ee700fdfff4d9097d64054beefc5fc583ca81b0dc4dd |
| PDF_PAGE:2 | Measurement of Mooney viscosity (ML(1 1 4)@100 C) was carried out in accordance with ISO 289-1 using a Mooney vis- cometer (TechPro viscTECH1, USA). Cure characteristics were investigated using a moving die rheometer (MDR, Tech- Pro MD1, USA) at 1608C following ISO 6502. Payne effect was determined by the use of a rubber process analyzer (RPA, Alpha Technologies RPA2000, USA) at frequency of 1.7 Hz and temperature of 1008C. | e8b8f9567c0b42252c6667d116ceafc270b0a590b3325a51cc9354f276c4f583 |
| PDF_PAGE:7 | The lower the tan d at 608C, the lower the RR of vulcanizates. The tan d values of the vulcanizates as a function of dynamic strain from 0.03% to 10% at 0 °C are represented in Figure 7. It is found that, at a given strain, WG of the vulcanizates as indicated from the tan d at 0 °C increases continuously with increasing silanization tem- perature. | 060e027542ce63312c5e97a2c90a0b3a7bb6b6ea92af40fe188bf53bb2b46720 |
| PDF_PAGE:3 | Determination of hardness was carried out using a Shore A durometer (Wallace H17A, UK) according to ISO 7619 Part 1. Tensile properties were determined using a universal testing machine (Instron 3366 series, USA) following ISO 37 (die type 1). Abrasion resistance test was performed by Akron abrasion tester (Gotech GT-7012-A, Taiwan) according to BS 903: Part A9, Method B. | 4dc2e723793a2fc60c628fb1135eb8b7ace302f0e2ce4a62f0a9f47423cefef5 |
| PDF_PAGE:3 | Dynamic properties were evaluated in tension mode using a dynamic mechanical thermal analyzer (DMTA: Gabo Qualimeter Eplexor 25N, Germany). For temperature sweep test, the test conditions were as follows: static strain of 1%, dynamic strain of 0.15%, frequency of 10 Hz, and heating rate of 2 °C/min. The temperature was scanned from 2608C to | 9b2b74bed13cefba1863fba49892be3aaa9cc11753b60a998a4634ab2b269f47 |
| PDF_PAGE:7 | 160 212.2 0.862 17.35 212.1 0.864 17.38 Figure 8. Loss factor (tan d) as a function of dynamic strain at 608C of the vulcanizates. | 744e65534171f7b55a0ac6b05468ade106b6e2a9c83619f5769601737ffff230 |
| PDF_PAGE:7 | Results in Figure 7 also show that the tan d value increases with increasing dynamic strain up to 3% strain and, then decreases afterwards. The initial increase of tan d is caused mainly by the increased destruction of filler network whereas the reduced tand at high strain results from the disappearance of filler network. | 91b62d8342daf18653b7e029847de69c5b31050d354206ccb8d00ab1e548e109 |
| PDF_PAGE:5 | Figure 3 depicts Payne effect of the compounds as a function of silanization temperature. Generally, the greater the Payne effect magnitude, the larger the amount of filler network. As expected, with increasing silanization temperature, the Payne magnitude tends to decrease revealing a reduction in filler network caused by the silanization reaction between ethoxysilyl groups of TESPT and silanol groups on silica surfaces. | e777786b2bb223a369b132aeabbda8d21781ba6767477552efcab99de79ef2f3 |
| PDF_PAGE:5 | The relationship between BRC and silanization temperature is given in Figure 2. With increasing silanization temperature, both total BRC and chemically bound rubber consecutively increase. Moreover, the portion of chemically bound rubber is obviously higher than that of physically bound rubber. | 2a1a87829fbd5ba1b0a3b6c7ac07fec2953ad15abffb45bd195a61c11c2a70d0 |
| PDF_PAGE:2 | The difference between storage mod- uli at 0.56% and 100.02% (or DG0) was used to determine the Payne magnitude of the compounds. Measurement of bound rubber content (BRC) was carried out by extracting the unbound rubber with toluene. Approximately 0.5 g of rubber test piece was extracted by 100 mL of toluene for 168 h at room temperature. | be34f5becee1d160c37e7a46a6be551b4c7c19b5c502e26b1eb5899bbdcd633b |
| PDF_PAGE:3 | It is generally accepted that BRC measured at room temperature is formed by both physical and chemical interactions.21 As physi- cally bound rubber could be destroyed at high temperature,22 the amount of chemically bound rubber could therefore be deter- mined by the above procedure, except that, the extraction was carried out at 858C for 36 h. Determination of molecular weight of the rubber matrix was carried out using gel permeation chro- matography technique (GPC, WatersTM 150-CV plus, USA). | e398d46545cf336f45d19a1e9a87df4a2fe1605804b15e2acd3fc195680faf25 |
