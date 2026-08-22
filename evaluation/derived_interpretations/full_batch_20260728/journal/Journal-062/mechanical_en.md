---
schema_version: 1
visible_id: Journal-062
internal_id: 176ddece-cea8-5225-81dd-9a57a77ff2f2
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: ba1477270a8674352d93320eaee1608eae2e5e9d0cf65bee42758463830ffb12
full_text_sha256: 22b5794807cc2934bb2fc29a01dfd41dff9d9940c365455eeb1bba8257e9d691
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-062 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-062
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluated the impact of varying styrene content in SSBR (6270M, C 6450SL, 6431H) on the mechanical properties and dynamic viscoelasticity of silica-filled tire tread compounds. Results indicate that increasing styrene content enhances crosslink density and silica dispersion, strengthening filler-rubber interactions. Consequently, Shore A hardness, 300% modulus, tensile strength, and tear strength all improved, while the Payne effect magnitude (ΔG') decreased significantly. Dynamic mechanical analysis revealed that tan δ at 0 °C and 60 °C, serving as proxies for wet grip and rolling resistance respectively, both optimized with higher styrene content, confirming high-styrene SSBR as a suitable candidate for advanced tread applications.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Shore A Hardness Test | Room temperature, ASTM D 2240, JIS K 6253, overlapping specimen thickness 6 mm | M06@PDF_PAGE:5 |
| Tensile and Tear Testing | Dumbbell specimens per ASTM D 412, crosshead speed 500 mm/min, 500 N load cell | M06@PDF_PAGE:5, M11@PDF_PAGE:5 |
| Payne Effect Analysis | Strain range 0.1% to 100%, frequency 1.0 Hz, temperature 60 °C | M10@PDF_PAGE:5, M12@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 74/75/76 | - | Explicit source-table values | M03@PDF_PAGE:9 |
| Modulus at 300% elongation | - | 111/148/144 | kgf cm−2 | Explicit source-table values | M03@PDF_PAGE:9 |
| Tensile strength | - | 187/208/239 | kgf cm−2 | Explicit source-table values | M03@PDF_PAGE:9 |
| Elongation at break | - | 440/410/450 | % | Explicit source-table values | M03@PDF_PAGE:9 |
| Tear strength | - | 62.0/80.7/81.5 | kgf cm−1 | Explicit source-table values | M03@PDF_PAGE:9 |
| 300% modulus | 6270M, C 6450SL, 6431H | 111, 148, 144 | kgf cm⁻² | Enhanced with higher styrene content | M02@PDF_PAGE:8, M03@PDF_PAGE:9 |
| Storage modulus (G') initial point | 6270M, C 6450SL, 6431H | 2585, 2400, 1871 | kPa | Indicates filler-filler interaction; decreases with higher styrene content | M07@PDF_PAGE:6, M09@PDF_PAGE:6 |
| ΔG' (Payne effect magnitude) | 6270M, C 6450SL, 6431H | 2442, 2276, 1712 | kPa | Decreases with higher styrene content, indicating better filler-rubber interaction | M07@PDF_PAGE:6, M09@PDF_PAGE:6 |
| Peak tan δ | 6270M, C 6450SL, 6431H | 0.7704, 0.7494, 0.6057 | - | Declines with higher styrene content due to increased crosslink density | M04@PDF_PAGE:10, M05@PDF_PAGE:10 |
| Tan δ at 0 °C | 6270M, C 6450SL, 6431H | 0.4068, 0.3300, 0.3883 | - | Proxy for wet grip; lowest for C 6450SL | M04@PDF_PAGE:10, M05@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Higher styrene content in SSBR introduces rigid, electron-rich segments that enhance crosslink density, improve silica dispersion, and strengthen filler-rubber interactions, leading to superior mechanical properties and reduced Payne effect magnitude. (M02@PDF_PAGE:8, M05@PDF_PAGE:10, M08@PDF_PAGE:8, M09@PDF_PAGE:6)
- Tan δ at 0 °C serves as a proxy for wet grip performance and correlates more closely with Tg than styrene content, whereas tan δ at 60 °C acts as a proxy for rolling resistance and shows a direct inverse relationship with styrene content due to augmented crosslinking and dispersion. (M05@PDF_PAGE:10)
- The reduction in ΔG' and initial G' for the 6431H compound indicates suppressed silica agglomeration and optimized filler network structure compared to 6270M, attributable to the steric and electronic effects of the styrene aromatic groups. (M09@PDF_PAGE:6)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- The study relies on indirect proxies (tan δ at 0 °C/60 °C) for tire performance metrics rather than direct full-scale tire testing.
- Mechanical property trends are inferred from three specific commercial SSBR grades (6270M, C 6450SL, 6431H); generalization to other styrene-butadiene architectures requires further validation.
- Crosslink density is estimated indirectly via torque difference (ΔT) and tan δ peak height without direct chemical titration or swelling measurements.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Polymers 2023, 15, 4288 6 of 12 The dynamic viscoelastic characteristics of the compounds were investigated using a temperature sweep test conducted with a dynamic mechanical analyzer (DMA; ARES-G2, TA Instruments, New Castle, DE, USA). The glass transition temperature (Tg), peak tan δ, and tan δ at 0 °C and 60 ℃ of the vulcanizates were ascertained by gradually increasing the temperature from −80 °C to 80 °C at a rate of 3 °C min−1 and a strain of 0.2%, all while maintaining temperature sweep conditions and employing a frequency of 10 Hz. Figure 1. Payne eﬀect in the tire tread compounds before vulcanization. Table 4. Storage modulus (G′) values of the tire tread compounds. | 36b19a2852efed052f808aaef78dd13edb1b3e4162521abe72cb803817edfaf9 |
| PDF_PAGE:8 | The mechanical properties of the three tire tread compounds are illustrated in Figure 5 and detailed in Table 7. The Shore A hardness values of the 6270M-, C 6450SL-, and 6431H-based compounds are 74, 75, and 76, respectively. Hardness exhibited a slight in- crease in styrene content within the SSBR. This outcome can be attributed to the presence of the rigid styrene segment within the SSBR main chain [31]. Moreover, noteworthy en- hancements were observed in the 300% modulus (111, 148, and 144 kgf cm−2, respectively), tensile strength (187, 208, and 239, respectively), and tear strength (62.0, 80.7, and 81.5 kgf cm−1, respectively) of the compounds. These improvements in mechanical properties can | cdd72baea1a325f88096dd74b14b5e71ecc3c2d66ac23d14fe8d5639b7c17092 |
| PDF_PAGE:9 | Table 7. Mechanical properties of the tire tread compounds. Hardness (Shore A) 74 75 76 300% modulus (kgf cm−2) 111 148 144 Elongation at the break (%) 440 410 450 Tensile strength (kgf cm−2) 187 208 239 Tear strength (kgf cm−1) 62.0 80.7 81.5 6270M C 6450SL 6431H | bab734e343ea8391da5811297b4926ae671c49a41e26400db5488048548695fc |
| PDF_PAGE:10 | Table 9. Viscoelastic properties of the tire tread compounds. 4. Conclusions 6270M C 6450SL 6431H Tg (°C) −12.08 −16.20 −12.91 Peak tan δ 0.7704 0.7494 0.6057 Tan δ at 0 °C 0.4068 0.3300 0.3883 Tan δ at 60 °C 0.0823 0.0818 0.0805 In summary, this study investigated the impact of styrene content within SSBR on silica-ﬁlled tire tread applications. The presence of higher styrene content within SSBR led to marked improvements in both silica dispersion and ﬁller–rubber interaction. These en- hancements were attributed to the rigid and electron-rich styrene segment within the | 5c1b40189e806478647d17051d6b2874d7d8274dafae8083fe5653df6e042512 |
| PDF_PAGE:10 | Figure 6 and Table 9 show the dynamic viscoelastic properties of the three SSBR com- pounds. The peak tan δ values at Tg of the three compounds (−12.08, −16.20, and −12.91 °C, respectively) exhibited a decline with the increase in styrene content within the SSBR. This trend can be ascribed to the heightened crosslink density stemming from the pres- ence of the electron-rich styrene group [35]. The tan δ value at 0 °C is typically considered an indicator of wet grip performance within tire tread compounds [36,37]. The tan δ values at 0 °C of the three compounds are 0.4068, 0.3300, and 0.3883, respectively. The outcomes revealed that the tan δ values at 0 °C are more closely linked to the Tg of tire tread com- pounds rather than the styrene content within the SSBR. Consequently, wet grip perfor- mance is relatively similar between the 6270M-based and 6431H-based compounds, while distinctly lower values are observed in the compound utilizing C 6450SL SSBR. Con- versely, a lower tan δ value at 60 °C is indicative of superior rolling resistance performance within tire tread compounds [38,39]. The tan δ values at 60 °C of the three compounds are 0.0823, 0.0818, and 0.0805, respectively. The tan δ values of the three compounds at 60 °C exhibit a decrease with the increase in styrene content. This outcome is attributed to the augmented crosslink density and improved silica dispersion within the compound fea- turing higher styrene content in the SSBR. As a result, the SSBR characterized by a higher styrene content emerges as a suitable candidate for tire tread applications, oﬀering im- proved performance. | 9337809066b6ca1a8c7a1b48c574512d8f82b7878b9282e48f2a16b9237a3d1c |
| PDF_PAGE:5 | 3345, Instron, Norwood, MA, USA) with a 500 N load cell, mechanical tests were conducted at room temperature using a crosshead speed of 500 mm/min. The hardness of the vulcanizate was determined by employing a Shore A durometer (JIS K 6253, Asker, Kyoto, Japan) following ASTM D 2240 guidelines. The measurement involved pressing the specimen after overlapping it to a thickness of 6 mm. | f5a1a339d372067284d6d5ad9726688f0cec48adc31a5d9779447ef0443adca7 |
| PDF_PAGE:6 | Table 4. Storage modulus (G′) values of the tire tread compounds. 6270M C 6450SL 6431H G′ at initial point (kPa) 2585 2400 1871 G′ at final point (kPa) 143.0 123.7 159.3 ∆G′ (kPa) 2442 2276 1712 | cab87105163597bd255aab29fe763a320fb19e84cff732a941fa47ce611b7fbc |
| PDF_PAGE:8 | The cure characteristics of the three SSBR compounds during vulcanization are de- picted in Figure 4 and detailed in Table 6. The diﬀerences in torque between the maximum (Tmax) and minimum (Tmin) values (∆T) in the compounds based on 6270M, C 6450SL, and 6431H SBR are 1.78, 2.26 and 2.53 N-m, respectively. ∆T is found to be lowest in the com- pound based on 6270M and highest in the compound based on 6431H. It is established that ∆T correlates with both crosslink density and the dispersion of silica [27–30]. Further- more, the Tmax and ∆T values exhibit a consistent pattern with the Mooney viscosity of the respective SSBR compounds, as outlined in Table 1. Consequently, the styrene content within the SSBR is evidently inﬂuential in enhancing crosslink density, thereby leading to improved mechanical properties. | 4de91e489116c6c6755561edeb1e56d42bbf04172760a970a342d25cc6d18550 |
| PDF_PAGE:6 | In the silica-ﬁlled tire tread compound, the dispersity of silica particles and the ﬁller– rubber interaction are pivotal factors inﬂuencing both the physical/mechanical properties and the tire tread performance. These factors can be conﬁrmed indirectly through the analysis of the Payne eﬀect. Storage modulus (G′) vs. strain curves and precise values of three tire tread compounds are presented in Figure 1 and Table 4. The storage modulus at the initial point serves as an indicator of ﬁller–ﬁller interaction, while the diﬀerence in storage modulus (∆G′) between the starting and ending points provides insight into the ﬁller–rubber interaction. A smaller ∆G′ value signiﬁes a more favorable ﬁller–rubber in- teraction [24–26]. The ∆G′ values of the tire tread compounds based on 6270M, C 6450SL, and 6431H are 2442, 2276 and 1712 kPa, respectively. The compound featuring SSBR 6270M exhibits increased ﬁller–ﬁller interaction, possibly due to the agglomeration of sil- ica particles, along with a reduced ﬁller–rubber interaction. In contrast, the SSBR 6431H- based compound displays reduced ﬁller–ﬁller interaction, attributed to lower agglomera- tion, coupled with increased ﬁller–rubber interaction. This behavior may be attributed to the rigid and electron-rich aromatic styrene group present in SSBR, which hinders the agglomeration of silica particles. Therefore, it is plausible to conjecture that a higher sty- rene content within the SSBR contributes to improved dispersity of silica particles and consequent ﬁller–rubber interaction within the tire tread compound. | c20290d26a2686fb9aacf75ea1c4cf4daecaa885c5386a53a094ebe37aa46d2c |
| PDF_PAGE:5 | S4800, Hi- tachi, Tokyo, Japan). Payne eﬀect analysis was executed utilizing the rubber process ana- lyzer with a strain range spanning from 0.1% to 100% and a frequency of 1.0 Hz at a tem- perature of 60 °C. The assessment involved calculating the diﬀerence in storage modulus between the initial and ﬁnal points to quantify the Payne eﬀect exhibited by the samples. | c156b21fbc069c524610ee3bb3557b435b4c6caf656e7b029349bbf91610e9b2 |
| PDF_PAGE:5 | The mechanical properties of the vulcanized rubber compounds were evaluated through the creation of dumbbell-shaped specimens, adhering to the guidelines speciﬁed by ASTM D 412. The evaluation encompassed the determination of the modulus, tensile strength, and elongation at the point of fracture. | f6eefe398262ad6bb20885ca52d08d84ca322c6e7b1dcd65d9349807b38f4cd6 |
| PDF_PAGE:5 | The dispersion of the silica ﬁller within the SSBR compounds was ascertained through a combination of Payne eﬀect analysis and the observation of morphology on the fractured surfaces using ﬁeld-emission scanning electron microscopy (FE-SEM; S4800, Hi- tachi, Tokyo, Japan). Payne eﬀect analysis was executed utilizing the rubber process ana- lyzer with a strain range spanning from 0.1% to 100% and a frequency of 1.0 Hz at a tem- perature of 60 °C. | 0a177f8e27ace8b567005a814ff919123f806dc6a835360e86464ab7104f493d |
