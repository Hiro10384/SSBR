---
schema_version: 1
visible_id: Journal-032
internal_id: 35442f40-8b23-549c-a1d8-d4b857a26b8c
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: ec3a94a4989167ff89cb35f7e16ac37ce6e9d68d51ffb1b50d28e80a15823a2d
full_text_sha256: 8c362a77550e48b46081c55c607f7cffa7b64a179eee7cff95e1d7fbdee6a8cb
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-032 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-032
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Replacing part of SSBR with ESSBR as a coupling agent enhances silica-rubber matrix interaction. Increasing epoxy degree and replacement ratio raises modulus and tensile strength while reducing elongation at break. Dynamic mechanical analysis shows tanδ at 0°C and 60°C serve as proxies for wet-skid resistance and rolling resistance, respectively, with ESSBR outperforming TESPD at epoxy degrees ≥20%.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Thermal Analysis (DMTA) | 10 Hz frequency, tension mode, strain amplitude 0.1%, temperature range −80 to 80°C, heating rate 5°C/min | M09@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Elongation at Break (%) | A1 | 437 ± 39 | % | - | M03@PDF_PAGE:12 |
| Modulus at 100% Strain (MPa) | A1 | 2.6 ± 0.1 | MPa | - | M03@PDF_PAGE:12 |
| Modulus at 300% Strain (MPa) | A1 | 8.2 ± 0.3 | MPa | - | M03@PDF_PAGE:12 |
| Tensile Stress (MPa) | A1 | 16.5 ± 1.4 | MPa | - | M03@PDF_PAGE:12 |
| Shore A Hardness | A1 | 64 | - | - | M03@PDF_PAGE:12 |
| tanδ@0°C | PS-SSBR/BR | 0.213 | - | - | M02@PDF_PAGE:10 |
| tanδ@0°C | TS-SSBR/BR | 0.246 | - | - | M02@PDF_PAGE:10 |
| tanδ@0°C | E20-SSBR/BR (E3) | 0.366 | - | - | M02@PDF_PAGE:10 |
| tanδ@0°C | E25-SSBR/BR (F3) | 0.467 | - | - | M02@PDF_PAGE:10 |
| tanδ@60°C | PS-SSBR/BR | 0.167 | - | - | M02@PDF_PAGE:10 |
| tanδ@60°C | TS-SSBR/BR | 0.127 | - | - | M02@PDF_PAGE:10 |
| tanδ@60°C | E20-SSBR/BR (E3) | 0.108 | - | - | M02@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Higher epoxy degree strengthens silica-molecular chain binding, restricting chain mobility, which increases modulus and tensile strength while decreasing elongation at break. (M01@PDF_PAGE:11)
- tanδ at 0°C serves as a proxy for wet-skid resistance (higher is better), while tanδ at 60°C serves as a proxy for rolling resistance (lower is better). (M07@PDF_PAGE:9)
- When epoxy degree reaches 20% or higher, ESSBR improves wet-skid resistance and lowers rolling resistance more effectively than TESPD. (M02@PDF_PAGE:10, M05@PDF_PAGE:10)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tanδ values are proxies for tire performance and lack direct tire road testing validation.
- Mechanical trends are based on specific formulations; different filler loadings or curing systems may yield variations.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:11 | When the ratio of SSBR replaced by ESSBR is 40%, it can be seen from Figure 9 and Table 6 that with the increase of the epoxy degree of ESSBR, the modulus at 100% and 300% strain, the tensile stress of vulcanized rubber increases, and the elongation at break decreases. The tensile strength is related to the crosslinking density and the interaction between ﬁller and rubber matrix. The higher the epoxy degree is, the better the binding force of silica with the molecular chain is. This binding force limits the movement of the molecular chain, thereby the tensile strength and the modulus of constant elongation increases, and the elongation at break decreases. | 249b7698e929beb0ed1e5e7ad276b981c1f0570ffc4decf65a18f4220cbcd68b |
| PDF_PAGE:10 | Polymers 2020, 12, 1257 10 of 15 value at 0 ◦C increases, indicating that the anti-wet skid performance increases. The tanδ values at 0 ◦C of E20-SSBR/BR (E3) and E25-SSBR/BR (F3) exceeds that of TS-SSBR/BR. This result indicates that ESSBR is very useful to improve the wet-skid resistance performance of the tire tread and its eﬀect is better than TESPD when the epoxy degree is up to 20%. Figure 7. Dynamic properties of PS-SSBR/BR, ESSBR-SSBR/BR and TS-SSBR/BR composites: (a) the relation of the tanδ with temperature and (b) the relation of the tanδ with strain amplitude. Table 3. tanδ at 0 ◦C, 60 ◦C and Tg (glass transition temperature) of PS-SSBR/BR, ESSBR-SSBR/BR and TS-SSBR/BR composites. tanδ@0 ◦C 0.213 0.433 0.246 0.324 0.366 0.467 0.605 tanδ@60 ◦C 0.167 0.105 0.127 0.119 0.108 0.103 0.079 | 6a9f947e6890e907bcfb67da882fd74e7f8dffd346d4e2cbaf37e8ecaed432ee |
| PDF_PAGE:12 | Table 6. Mechanical properties of silica/SSBR/BR composites. Sample Elongationat Break (%) A1 437 ± 39 2.6 ± 0.1 8.2 ± 0.3 16.5 ± 1.4 64 A2 386 ± 3 4.8 ± 0.1 13.6 ± 0.3 21.2 ± 0.3 63 B3 377 ± 7 3.9 ± 0.2 13.1 ± 0.4 18.2 ± 2.4 63 C3 355 ± 11 4.7 ± 0.1 13.8 ± 0.1 19.7 ± 2.5 62 D3 336 ± 27 4.9 ± 0.2 16.5 ± 0.4 20.3 ± 0.8 61 E3 338 ± 34 5.8 ± 0.4 17.4 ± 0.7 21.6 ± 2.5 64 F1 346 ± 29 5.5 ± 0.4 16.5 ± 0.4 21.9 ± 2.6 61 F2 309 ± 16 6.1 ± 0.5 20.3 ± 0.5 20.6 ± 1.5 64 F3 317 ± 26 6.6 ± 0.1 22.6 ± 0.3 23.9 ± 1.2 65 Modulus at 100% (MPa) Modulus at 300% (MPa) Tensile Stress Shore A Hardness (MPa) | 5dd77f1bd18c54bca06ebf685c2bc54aa9ea8a26858fbc8afe39acd61b34ad18 |
| PDF_PAGE:10 | Table 4. tanδ at 0 ◦C and 60 ◦C of E25-SSBR/BR composites with diﬀerent ratio of ESSBR/SSBR. tanδ@0 ◦C 0.537 0.568 0.627 tanδ@60 ◦C 0.096 0.088 0.083 F1 F2 F3 | 0e77b409026d35c1825012ffa3ed94f2fcd84dae9e46c5c9fff433f8629ab972 |
| PDF_PAGE:10 | It can be seen from Table 3 that with the increase of epoxy degree of ESSBR, tanδ values at 60 ◦C decreases, indicating that the rolling resistance of tires decreases. The tanδ values at 60 ◦C of E25-SSBR/BR (F3) is lower than that of TS-SSBR/BR and tanδ values at 60 ◦C of E20-SSBR/BR (E3) is similar to that of TS-SSBR/BR. This result indicates that ESSBR is beneﬁcial for lowering the rolling resistance of tire tread and its eﬀect is better than TESPD when the epoxy degree is up to 20%. | 1e50c0d96e77160fb05e0c9ef74b269e863699a778d233f3995998ceea50c652 |
| PDF_PAGE:10 | In contrast, for ESSBR-SSBR/BR and TS-SSBR/BR composites, this friction loss between silica particles decreased due to the chemical interaction between silica and rubber molecular and less silica-silica interaction. It can be seen from Table 3 that with the increase of epoxy degree of ESSBR, tanδ values at 60 ◦C decreases, indicating that the rolling resistance of tires decreases. The tanδ values at 60 ◦C of E25-SSBR/BR (F3) is lower than that of TS-SSBR/BR and tanδ values at 60 ◦C of E20-SSBR/BR (E3) is similar to that of TS-SSBR/BR. | aa18f0ce21ca4f08432c227b5768ce935a61b7937d744f5a82257b7a00417be2 |
| PDF_PAGE:9 | When rubber nanocomposite is applied to tire treads, the anti-wet skid performance is generally correlated with the tanδ values at 0 ◦C [46,47]. The higher the tanδ value at 0 ◦C is, the better the anti-skid performance is. Additionally, the rolling resistance of tires is correlated with the tanδ values at 60 ◦C [48,49], the lower the tanδ value at 60 ◦C is, the lower the rolling resistance is. | 9c7aae4051e6a294b3ccbd6526c60cf22b29be3c12cba46aab6cb0d66a392ef2 |
| PDF_PAGE:12 | 3.3.7. Abrasion Loss Properties of Silica/SSBR/BR Composites It also can be seen from Figure 9 and Table 6 that when the epoxy degree of ESSBR used remains up to 25%, with the increase of ratio of ESSBR/SSBR, the Modulus at 100% and 300% strain of vulcanized rubber increases, the elongation at break decreases. When the ratio of SSBR replaced by ESSBR is 40%, it can be seen from Figure 10, with the increase of the epoxy degree of ESSBR, the abrasion volume decreases gradually, due to more epoxy groups reacting with silica and creating more rubber–ﬁller chemical interaction, which may be helpful to improve wear-resisting properties. It also can be seen that when the epoxy degree of ESSBR used remains up to 25%, with the increase of ratio of ESSBR/SSBR, the abrasion volume decreases. | 07d38362e5443106037bb332de8c5034a00838823215c05dab24f58c40ac2522 |
| PDF_PAGE:5 | The thermo-mechanical properties of the nanocomposites were analyzed by a 01dB-Metravib VA 3000 dynamic mechanical thermal analyzer (DMTA) at 10 Hz in the tension mode with a strain amplitude of 0.1%. The test temperature ranged from −80 to 80 ◦C with a heating rate of 5 ◦C min−1. (mainly to get tanδ@0 ◦C). | 9c6f0d823dae308add8d78f71eeee4c51d0251bbb69a7d725e5250a98c91512b |
| PDF_PAGE:7 | Table 2. Compositions and molecular weights of SSBR2557, SSBR4526, CB24, and ESSBRs. Sample Composition (%) Mn × 10−5 SSBR2557 27 44 56 3.96 9.06 2.28 SSBR4526 26 55 45 1.75 5.4 3.09 CB24 - - 1.45 4.05 2.79 ESSBR7% - - 4.35 10.11 2.32 ESSBR10% - - 4.48 10.53 2.35 ESSBR15% - - 4.58 10.68 2.33 ESSBR20% - - 4.31 10.42 2.42 ESSBR25% - - 4.46 10.71 2.40 3.3. Application of ESSBR in Rubber Composites 3.3.1. Payne Eﬀect of Silica/SSBR/BR Compounds Mw × 10−5 (Da) PDI Bound Styrene 1,4-unit 1,2-unit (Da) | af2ad471df2547d00ca4cf2d665eedd54f6de641a1ac67960f3652d7379e8665 |
| PDF_PAGE:11 | Table 5. Curing behavior of silica/SSBR/BR composites. A1 1.5 53.4 38.9 56.3 17.4 1.12 A2 3.1 29.0 28.4 65.4 37 1.54 B3 3.7 53.0 34.6 66.3 31.7 1.53 C3 4.4 53.5 33.1 68.1 35 1.55 D3 4.8 51.2 31.7 65.6 33.9 1.58 E3 4.5 46.7 30.9 74.8 43.9 1.62 F1 6.6 47.3 31.2 76.1 44.9 1.59 F2 6.7 43.4 28.6 72.3 43.7 1.58 F3 6.2 44.6 26.7 69.7 43 1.61 3.3.6. Static Mechanical Properties of Silica/SSBR/BR Composites T10 (min) T90 (min) ML (dNm) MH (dNm) ∆M (dNm) Crosslink Density (10−4 mol/cm3) | ba756cafe130a99110bc254d2fcb98c92c94c56d9ddb39a4319abac153ade2ec |
| PDF_PAGE:10 | Table 4 and Figure 8a are the dynamic properties of E25-SSBR/BR composites with diﬀerent ratios of ESSBR/SSBR. It can be seen that when the epoxy degree of ESSBR used remains up to 25%, with the increase of ratio of ESSBR/SSBR, the glass transition temperature of rubber increases. The tanδ values at 60 ◦C of E25-SSBR/BR composites decreases with the increase of ratio of ESSBR/SSBR, indicating that the rolling resistance of tires decreases. | 46942062eb762661c44d8191177c6455d69d4a3d918cfb4c50e05906166473c6 |
