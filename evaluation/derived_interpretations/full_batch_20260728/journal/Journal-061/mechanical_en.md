---
schema_version: 1
visible_id: Journal-061
internal_id: 90f6bf95-a1ee-5783-b1b1-8ee94987b0e4
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: f492fe003f56716b3ad217650f4b4e6faca85fdeb3a7461cba4e5ca9efaede64
full_text_sha256: c30ee4a8a23d220608bbb94bf8796cec86c4ece5ffcf9ec4a2b6eba0be84b1c0
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-061 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-061
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Investigated the influence of end-chain amine-functionalized arm numbers in star-shaped SBR on cured rubber mechanical properties, Payne effect, and tanδ. Increasing amine content enhances filler-polymer interactions and tensile strength but increases the Payne effect due to reduced silica dispersion during mixing. Within a ±5% measurement error, arm number does not significantly affect tanδ at 60 °C. A 150 °C mixing temperature achieves sufficient silanization to reduce filler-filler interactions.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic storage modulus and Payne effect testing | Uncured: 100 °C, 0.5 Hz, strain 0.56–100%; Cured: 100 °C, 0.5 Hz, strain 0.56–100%, mixing temperatures 140/150/160 °C | M02@PDF_PAGE:7, M04@PDF_PAGE:16 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Factors influencing storage modulus at 100% strain (G') | - | - | - | Entanglement density increases with arm number; amine-silica interactions enhance filler-polymer bonding | M06@PDF_PAGE:12 |
| Payne effect trend | F-SBR/BF-SBR | - | - | Decreases from 140 to 150 °C, plateaus at 160 °C; BF-SBR shows higher values than F-SBR at 150 and 160 °C | M07@PDF_PAGE:16, M11@PDF_PAGE:16 |
| tanδ at 60 °C | F-SBR/BF-SBR | - | - | Higher amine content in branched structures decreases tanδ; arm number variation has no significant effect within ±5% measurement error | M01@PDF_PAGE:25, M08@PDF_PAGE:2 |

## Evidence-Bounded Professional Interpretation

- Amine-silica interactions in BF-SBR are stronger and visible in uncured storage modulus, but not prominent in cured Payne effect because these interactions are relatively weak and overshadowed by dominant curing reactions. (M01@PDF_PAGE:25, M09@PDF_PAGE:24)
- Increased amine groups enhance filler-polymer interactions (lowering tanδ) but hinder silica dispersion during mixing (raising Payne effect), resulting in a compensatory balance that keeps tanδ relatively constant across arm numbers. (M01@PDF_PAGE:25)
- A 150 °C mixing temperature is sufficient to achieve a high degree of silanization, effectively reducing filler-filler interactions, with no additional benefit at 160 °C. (M07@PDF_PAGE:16)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tanδ measurements have a ±5% error margin, limiting the ability to detect minor differences in arm numbers.
- Amine-silica interactions are relatively weak and cannot be isolated from other dominant chemical reactions during vulcanization.
- Elongation at break did not reach 300%, necessitating the use of modulus at 200% strain (M200) instead of the standard M300.
- Payne effect and tanδ trends are inconsistent (BF-SBR shows higher Payne effect but lower tanδ), indicating these are indirect proxy metrics without direct tire road testing validation.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:25 | In order to understand this, the possible polymer interactions in the BF-SBR compounds compared to the F-SBR are summarized in Table 12. The indicator of polymer–filler interactions (G′ at 100% strain) and the Payne effect are also depicted in the same table. As discussed before, the polymer–filler interactions in BF-SBR are considered to be higher than those in the F-SBR compound due to the presence of the amine groups. However, the influence of these interactions is only visible in the uncured compound but not visible in the cured compound. This might be explained by the assumption that the interactions between the amine groups and silica are relatively weak, and that they cannot be separated from the other dominant reactions. Assuming that the polymer–filler interactions are higher in the cured compound with BF-SBR, these interactions are the cause of the lower tanδ of BF-SBR compounds. The number of arms does not influence tanδ, considering the measurement error of ± 5%. It was reported that the higher amount of amine groups in the branched SBRs decreases the tanδ compared to that of the linear type SBR [20]. However, the higher number of the amine groups does not decrease tanδ in this study. As discussed, the higher amount of the amine groups can prevent the silica dispersion during the mixing and results in the higher Payne effect (Fig. 14). At the same time, there should be higher polymer–filler interactions in the BF-SBR compound with a higher number of arms. The combination of these effects results in a more or less constant value of tanδ. | a511d58d005af95667fe8001b10ee453b8505181beca5a15e7b20b9cf52a2487 |
| PDF_PAGE:7 | The storage modulus of the uncured rubber was measured at a temperature of 100 °C, a frequency of 0.5 Hz, and varying strains in the range of 0.56–100%. The storage modulus of the cured rubber was measured at a temperature of 100 °C, a frequency of 0.5 Hz, and varying strains in the range of 0.56–100% after curing the rubber compounds at 160 °C. The Payne effects were calculated from the difference in storage modulus at low strain (0.56%) and high strain (100%). | 08cb859460ed7f483a3d54da4c1658090394e219dee786c45040337b0cebf7dd |
| PDF_PAGE:23 | 0.12 0.11 tan at 60 C 0.10 0.09 0.08 The tensile properties of each compound are depicted in Table 11. Since the elon- gation did not reach 300%, the modulus at 200% strain (M200) is used instead of M300. M200 of the compound as the function of the investigated mixing tem- perature is depicted in Fig. 15. The blue and green color bars represent the data of F-SBR compounds, and those of pink and yellow color represent the data of BF-SBR compounds. | adfa7b90e7c5cfb3ee0e740cd51cf1cba4187d3970afa2683fabbaafef1eb6d8 |
| PDF_PAGE:16 | The Payne effect and the storage modulus at 100% strain as a function of the com- pound temperature are presented in Fig. As shown in Table 4, the mixing tem- perature of the mixer chamber was changed between 140, 150, and 160 °C. | 658e62731f399f8e42c410bcd511c863b24e8e65bd80f88fbd75fa73a9a9ec9d |
| PDF_PAGE:21 | Table 11 Tensile properties Mix. Temp SBR M200 (MPa) TB (MPa) EB (%) 160 F4 10.1 15.7 275 BF4 10.9 16.2 260 F6 10.0 13.5 259 BF6 11.3 15.4 254 F8 10.3 13.4 248 BF8 11.4 14.8 255 150 F4 10.1 16.2 284 BF4 10.1 15.3 265 F6 10.0 14.4 266 BF6 10.6 14.5 252 F8 10.2 13.7 247 BF8 10.8 15.7 262 140 F4 10.0 13.3 291 BF4 10.3 16.4 290 | 8b0144ffae80b331f7725ebca843d55ffa6c9b685629ce30c87e4a0d1d7f9b2c |
| PDF_PAGE:12 | The storage modulus at 100% is influenced by several factors in the case of the functionalized SBRs with branched structure. The possible factors which influence G’ at 100% strain are depicted in Table 7. The reaction between the alkoxy silyl groups and silanized silica via sulfur derived from TESPT (silica–silane–polymer coupling) is affected by the mixing temperature. It is assumed to be constant in all compounds because the mixing temperature was kept constant for all compounds. The amount of entanglements is assumed to increase as the number of arms increases. This influences the strain at 100% positively. An interaction between the amine groups and silica can increase the polymer–filler interaction. This interaction can be influenced by the number of the amine groups in one polymer molecule. The | 9d8e8176766c64d9ac9720410212e5f7e2d28f8f4222bb8c276cfa2966c95144 |
| PDF_PAGE:16 | The Payne effect of all compounds decreases when the compound temperature is increased from 140 to 150 °C. However, the Payne effect of the compound with the mixing temperature of 160 °C is not further decreased compared to that at 150 °C. This tendency indicates that the mixing temperature of 150 °C is high enough for this compound in order to achieve the higher degree of silanization which results in the lower filler–filler interactions [33]. | e10a285168877646c60e8e2fe557bf97de8966addccb0333a968fe44ada69a5a |
| PDF_PAGE:2 | In a previous study [20], it was reported that an amine-functionalized linear SBR did not show any significant improvement neither in Payne effect, the polymer–filler interactions, nor in tanδ. In contrast to this, an alkoxy silyl functionalization of SBR leads to increased polymer–filler interactions, reduced Payne effect, and decreased tanδ at 60 °C, an indicator of rolling resistance. However, the amine groups could increase the polymer–filler interactions resulting in a lower tanδ, when the amount of the amine groups in SBR was increased in a branched structure. | ee2e968640649ea2ea0f6de6d48239614f1e7d7f0155552dc39988c0d2cdb576 |
| PDF_PAGE:24 | The tensile strength of all BF-SBR compounds is higher than that of F-SBR compounds mixed at 150 °C and 160 °C. This is because of the higher filler–polymer interactions in the compound of BF-SBR than that of the corresponding F-SBR compounds which was observed in the storage modulus of the uncured samples. Although the influence of the amine groups on the polymer–filler interactions is not visible in the Payne effect results of the cured compound, it affects the tensile properties. | 6821461baeedd037e35fae38d5a27a40c7ae8d159efc4287a0e2e66c8da8c68a |
| PDF_PAGE:25 | Therefore, the compound with the lowest Payne effect value should show the lowest tanδ. However, the Payne effect of the BF-SBR compounds is higher than that of the F-SBR compounds (Fig. 14) which is not consistent with the result where the tanδ of BF-SBR is lower. | fd722a4b77c27a1b95e3c314f326e9a2ec2c5ba418757b61b8d49a174883f9a3 |
| PDF_PAGE:16 | The difference between F-SBR and BF-SBR compounds with regard to the resulting Payne effects becomes significant at the highest investigated mixing tem- perature. For the compound mixed at 140 °C, the Payne effect of all compounds is almost the same. However, the BF-SBR compounds show higher Payne effects compared to the F-SBR compounds in the case of investigated mixing tempera- tures at 150 and 160 °C. | 37673eb7df6a925a1ee6da5b50560fac6a6792e5c25ac58ef3f3689dbe7f1432 |
| PDF_PAGE:26 | Rubber Chem Technol 49:1250–1258. https://​doi.​org/​10.​5254/1.​35350​12 12. Sierra CA, GaláN C, GóMez Fatou JM, Quiteria VRS (1995) Dynamic-mechanical properties of | 210e419e93a2c7edb02c626f5b84e3f2fee1ff7d0b62574fc178b2a093ecab55 |
