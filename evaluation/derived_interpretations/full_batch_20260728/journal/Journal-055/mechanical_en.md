---
schema_version: 1
visible_id: Journal-055
internal_id: 5f8611ed-af8a-57d7-895d-1673ea16657e
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 72b56adf732fa03214bd0b0f783efc2e7cae32ef2c808ce2d215bb4079ad4ae8
full_text_sha256: 935a79ae21717f09e84c546169e4dead6f022a908a5d6c27e29971ce7b41bc05
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-055 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-055
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluates the mechanical properties, crosslink density, Payne effect, and dynamic viscoelasticity of silica-filled compounds containing non-functionalized (N-LqBR) and functionalized silane-terminated liquid polybutadiene rubbers (2-Azo-LqBR, 4-Azo-LqBR) versus TDAE oil. Functionalization improves filler-rubber interactions and dispersion via covalent bonding, reducing hysteresis, whereas N-LqBR exhibits lower crosslink density due to sulfur consumption.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Thermal Analysis (DMTS) Strain Sweep | 0.5% to 10% strain, 60°C, 10 Hz | M06@PDF_PAGE:15, M12@PDF_PAGE:5 |
| Rubber Processing Analyzer (RPA) Strain Sweep | 0.28% to 40.04% strain, 60°C, unvulcanized compound | M11@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tan δ at 60°C (0.2% strain, temperature sweep) | TDAE Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 0.177, 0.188, 0.165, 0.170 | - | 2-Azo-LqBR lowest | M07@PDF_PAGE:15 |
| Tan δ at 60°C (5% strain, strain sweep) | TDAE Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 0.196, 0.207, 0.176, 0.190 | - | 2-Azo-LqBR lowest | M07@PDF_PAGE:15 |
| Weight loss after solvent extraction | Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 10.23, 79.5, 2.2, 4.8 | wt% | F-LqBR significantly inhibits migration | M10@PDF_PAGE:13 |
| Crosslink density trend | N-LqBR, F-LqBR vs TDAE Oil, 4-Azo-LqBR vs 2-Azo-LqBR | - | - | N-LqBR < TDAE oil; F-LqBR > TDAE oil; 4-Azo-LqBR < 2-Azo-LqBR | M05@PDF_PAGE:13 |
| Payne effect trend | LqBR vs TDAE Oil, F-LqBR vs N-LqBR | - | - | LqBR < TDAE oil; F-LqBR significantly lower than N-LqBR | M03@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Crosslink density strongly correlates with modulus and tan δ trends. Sulfur consumption by N-LqBR reduces crosslink density, resulting in higher tan δ and hysteresis at 60°C. Covalent bonding of F-LqBR end-groups to silanol groups increases crosslink density, improves silica dispersion, reduces the Payne effect, and lowers tan δ at 60°C (proxy for rolling resistance). 2-Azo-LqBR optimizes these effects. Lower compound Tg combined with stronger filler-rubber interactions enhances abrasion resistance. (M01@PDF_PAGE:13, M05@PDF_PAGE:13, M06@PDF_PAGE:15, M09@PDF_PAGE:14)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tan δ at 60°C serves only as a proxy for rolling resistance without direct tire testing
- Crosslink density trends are qualitative without absolute numerical values
- Specific ΔG' values for the Payne effect are referenced but not numerically provided in the text
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:13 | The tensile modulus determines rubber stiffness, which is higher for a compound when the crosslink density is high [49]. In Figure 7 and Table 8, the N-LqBR compound exhibited lower M100 (modulus at 100% elongation) and M300 (modulus at 300% elongation) values than the TDAE oil compound due to lower crosslink density resulting from sulfur consumption of N-LqBR. However, the F-LqBR compounds exhibited higher crosslink density than the TDAE oil compound because of improved ﬁller–rubber interactions resulting from chemical bonding with silanol groups, resulting in higher M100 and M300 values. In contrast, the 4-Azo-LqBR compound exhibited a lower modulus due to lower ﬁller–rubber interactions compared to 2-Azo-LqBR. | 72b5b0bf2e68a8a663c3d381749be01ffc22d9b15647f49eca20ef87e1484b40 |
| PDF_PAGE:14 | Figure 8 and Table 9 show tan δ values as a function of temperature, measured in our samples using DMA at 0.2% strain. The results indicate that LqBR compounds exhibit lower E′ at −30 ◦C than the TDAE oil compound. This is due to the effective ﬁller volume fraction being reduced by the improved silica dispersion in the LqBR-containing compounds, as conﬁrmed by the Payne effect results [57]. The N-LqBR compound exhibited a higher tan δ | 63df5a3a38dc69a12060000a7bcf689dc1740db0754ba3f3bb9de64cfcbe6894 |
| PDF_PAGE:10 | Figure 4 and Table 5 exhibit the Payne effect measurements of the compounds. LqBR exhibited better mixing efﬁciency, due to its higher viscosity, than that of TDAE oil [19,30]. The addition of LqBR to compounds led to a reduced Payne effect compared to those containing TDAE oil due to improved silica dispersion. In addition, 2-Azo-LqBR and 4-Azo-LqBR have functional groups which can react with silanol groups and hydrophobize the silica surface. Therefore, the compounds with F-LqBR showed signiﬁcantly lower Payne effect values than the compounds with N-LqBR. | a0d09d38caa537d222ff848638658b60b76df98c4d9f676d4c22fc4c38b579ff |
| PDF_PAGE:10 | Table 4. Characteristics of LqBRs. 3.3. Payne Effect Property Unit N-LqBR 2-Azo-LqBR 4-Azo-LqBR Sample Mn g/mol 4400 4000 5100 Polydispersity index (Ð) - 1.04 1.20 1.32 Vinyl content (% in BD) - 15 19 19 Tg ◦C −95 −86 −78 End functionality (Si per chain) - 0 2.3 4.3 The Payne effect is used to measure the degree of formation of a ﬁller network. When the ﬁller network is destroyed due to increased strain, the smaller difference (∆G′) in G′ indicates weaker ﬁller-ﬁller interaction. Using this test, ﬁller dispersion in the rubber matrix can be determined. Furthermore, the hydrodynamic effect, ﬁller-polymer interaction, polymer network, and rubber structure affect the G′ of the compound under high strain where the ﬁller network breaks [44]. | 693f74315500fae16cf7cf098e4b716620baed2adc7fd4018cf666594f65e3f4 |
| PDF_PAGE:13 | 3.6. Mechanical Properties and DIN Abrasion Loss Table 7 and Figure 6b show the crosslink density of the vulcanizates. The results of crosslink density exhibit a remarkably low relative standard deviation of 0.36–1.88%. The N-LqBR compound exhibited a lower crosslink density than the TDAE oil compound because N-LqBR consumes the sulfur needed for crosslinking with the base rubber in- stead. However, F-LqBR compounds exhibited a higher crosslink density compared to the TDAE oil compound because of the improved ﬁller–rubber interaction resulting from covalent bonding with silanol groups. The lower crosslink density of the 4-Azo-LqBR com- pound compared to the 2-Azo-LqBR compound can be attributed to weaker ﬁller–rubber interaction due to self-condensation of 4-Azo-LqBR. | f4b64c1435a2557b6dde81620a0448d8e3b79a1a8b922b2d9c3ed4d7885402f0 |
| PDF_PAGE:15 | Figure 9 and Table 9 show tan δ values as a function of strain, measured using DMTS at 60 ◦C. In the high-strain region, the ﬁller network is destroyed to a greater degree than in the low-strain region, resulting in a higher degree of hysteresis [58,59]. Therefore, better silica dispersion results in less ﬁller network formation, thus decreasing the tan δ at 60 ◦C in the high-strain region. Moreover, in general, compounds with high crosslink density exhibit low tan δ values at 60 ◦C [48]. Compounds with LqBR formed fewer ﬁller networks due to better silica dispersion compared to the TDAE oil compound. However, the N-LqBR compound exhibited a lower crosslink density due to sulfur consumption, resulting in a higher tan δ at 60 ◦C compared to the TDAE oil compound. In contrast, the F-LqBR compounds exhibited lower tan δ values at 60 ◦C in the high-strain region due to a lower hysteresis loss. This is attributed to their excellent silica dispersion, and the 2-Azo-LqBR compound exhibited the lowest tan δ of all samples. | affcb5f63cc7d13ed5bc421e5d7446db4f7139fe7023c03435add258933e1051 |
| PDF_PAGE:15 | Table 9. Viscoelastic properties of the vulcanizates. Property Unit TDAE Oil N-LqBR 2-Azo- LqBR 4-Azo- LqBR Number end functional groups - N/A 0 2 4 Tg ◦C −43.1 −45.9 −44.6 −44.8 E′ at −30 ◦C MPa 164 163 137 152 Tan δ at 60 ◦C (0.2% strain, temperature sweep) - 0.177 0.188 0.165 0.170 Tan δ at 60 ◦C (5% strain, strain sweep) - 0.196 0.207 0.176 0.190 | c31b32632a18d3a2df19860ff080e9245c253f646bf048e078f7b2acf05fa631 |
| PDF_PAGE:11 | Polymers 2023, 15, 2583 11 of 19 Figure 4. Payne effect in silica masterbatches. Table 5. G′ values (MPa) of compounds. | a518ba7b5f3bb412f1cd59668223c42ed5e9ae39c177545ca054be323a634639 |
| PDF_PAGE:14 | Tan δ at 60 ◦C indicates the hysteresis loss and is a measure of the destruction and reformation of the ﬁller network under strain. A higher tan δ at 60 ◦C is disadvantageous for the rolling resistance of the compound [56]. When the ﬁller is well dispersed and ﬁller–rubber interaction is stronger, it results in a reduced tan δ at 60 ◦C [19,56]. | f193e59adce6373588bc948dac7be0d4912606c84b81077b8cb010a74c2d64f1 |
| PDF_PAGE:13 | oil 10.23 wt% + 2.02 wt%), 79.5% of N-LqBR, 2.2% of 2-Azo-LqBR, and 4.8% of 4-Azo-LqBR were extracted compared to TDAE oil. This indicates that the addition of F-LqBR could prevent migration and maintain the suppleness of the tire to prevent the degradation of its properties. Figure 6. (a) Weight loss after solvent extraction and (b) crosslink density of the vulcanizates. Table 7. Weight loss after solvent extraction and crosslink density of the vulcanizates. Oil N-LqBR 2-Azo-LqBR 4-Azo-LqBR | 2f8cb607d10f226cc6307328bff332f1d3d7c8c158397ba0b8d0213cbba711ec |
| PDF_PAGE:4 | Strain sweep tests (0.28–40.04%) at 60 ◦C were performed using a rubber processing analyzer (RPA 2000, Alpha Technologies, Hudson, Ohio, USA) to analyze the degree of ﬁller network formation in the unvulcanized compound. As the strain increases, the ﬁller network is destroyed and the storage modulus (G′) decreases. Thus, ∆G′ (G′ at 0.28% minus G′ at 40.04%) shows the degree of ﬁller-ﬁller interaction, as described by the Payne effect [38]. | f340d4070d6bc437c0400b716790843e9aa851bcbb11171f91129404540266a0 |
| PDF_PAGE:5 | EPLEXOR 500N, GABO Instruments GmbH, Ahlden, Ger- many). First, the Tg and dynamic viscoelastic properties of the vulcanizates were measured over a temperature range of −80 ◦C to 80 ◦C using DMA. Then, the DMTS was used to measure tan δ through strain sweeps from 0.5% to 10% in tension mode at a temperature of 60 ◦C and a frequency of 10 Hz. | 85868123b7a53b9fc47d4472c62417785f60866c147a5810ba78cc797540b9c3 |
