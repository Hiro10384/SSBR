---
schema_version: 1
visible_id: Journal-045
internal_id: c0f732d5-98c9-5bc7-8b9f-9d155c0a8002
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 31c889b9ff48bf0be0653382ced0ff793c9b8950e8ecab08c8de50f77de4aea9
full_text_sha256: cadb951975820673956bcb9a169f6ab79b9bda553f62670f9df439086c33941d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-045 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-045
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluated the compatibility of hydrocarbon resins (NEVEX 100, LX-3100, PMR-85, PMR-100) in tire tread compounds. Uncured compound DSR (0.2% strain) and cured compound DMA (5% strain) were used to predict rolling resistance and wet traction, alongside physical property testing. Results show resin addition significantly improves tear strength and abrasion resistance. The Tg order from DSR matches DMA, supporting DSR as a rapid screening tool for uncured compounds. Tan delta peak shift serves as a compatibility indicator, though it remains a proxy for actual tire performance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Shear Rheometer (DSR) | Uncured compounds, 0.2% strain | M02@PDF_PAGE:2, M06@PDF_PAGE:14 |
| Dynamic Mechanical Analysis (DMA) | Cured compounds, 5% strain, Metravib instrument | M02@PDF_PAGE:2, M04@PDF_PAGE:5, M06@PDF_PAGE:14 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tear strength | - | - | - | Resin-containing compounds significantly better than TDAE oil control | M08@PDF_PAGE:14 |
| Angle abrasion | NEVEX 100, LX-3100 | - | - | Addition of resins improves abrasion resistance, especially NEVEX 100 and LX-3100 | M08@PDF_PAGE:14, M12@PDF_PAGE:14 |
| Wet-grip performance | - | - | - | Four resins showed very similar performance, aligned with DSR predictions | M12@PDF_PAGE:14 |

## Evidence-Bounded Professional Interpretation

- The Tg order from DSR remained consistent with DMA, indicating DSR can serve as a quick screening tool for uncured compounds to identify suitable resins. (M07@PDF_PAGE:13, M08@PDF_PAGE:14)
- A larger tan delta peak shift per unit of resin added indicates better compatibility; incompatible resins cause excessive broadening leading to poor physical properties. (M02@PDF_PAGE:2, M09@PDF_PAGE:7)
- Tan delta values gradually increased in the region above Tg by 30–40℃ for uncured compounds, as expected. (M07@PDF_PAGE:13, M08@PDF_PAGE:14)
- Despite similarities between DSR and DMA, DSR analysis specifically for dynamic testing of uncured compounds is not commonly used in the tire industry. (M02@PDF_PAGE:2)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- DSR for dynamic testing of uncured compounds is not a standard practice in the tire industry.
- Tan delta serves only as a proxy for wet traction and rolling resistance, not direct tire road test data.
- Different test strains between DSR (0.2%) and DMA (5%) may affect direct comparability of the data.
- Tg was uniformly defined by the tan delta peak temperature for simplicity rather than the physically more representative loss modulus peak position.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | In this study, we used our understanding of the relationship between resin properties and compatibility to select two resins, NEVEX 100 and LX-3100, which have DSR curves very close to PMR-85 and PMR-100, considering the aromatic content, molecular weight, and Tg. These four resins were incorporated into tire tread compounds (see ), and the DSR of uncured Table III compounds and DMA of cured compounds were compared in detail. The results are shown in Figure 6 and Figure 7, and a comparison is made in Table VII. | a124eee5e510d1dc76d6b5944ecc67636484eae5ba6d642ec8362818e18b90ba |
| PDF_PAGE:2 | Performance characteristics such as wet traction (tangent delta at 0 C) and rolling resistance (tangent delta at 50–70 C) are predicted by DMA and used in preliminary evaluations of compounds.5–11 The addition of resins broadens the tangent delta peak and shifts the peak to higher temperatures. The compatibility between the resin and the rubber is critical for achieving the desired properties (larger Tg shift per unit of resin added and narrow tangent delta peak). Incompatible resins can cause excessive broadening, leading to poor physical properties.2 It is worth noting that, despite the similarity between dynamic shear rheometer (DSR) analysis and DMA, both being dynamic mechanical tests, DSR analysis, speciﬁcally for dynamic testing of uncured compounds, is not commonly used in the tire industry. | 49a1bb06a9901c48f2e85cd02d7e0ca1c6b39bcd01f0c8940b7d15bc96d925e3 |
| PDF_PAGE:5 | 0 Add all polymers 30 Add two-thirds silica, two-thirds silane 90 Add two-thirds resin, remaining silica, carbon black, and oil 210 Sweep 240 Temperature to 150 C and hold for 3 min 420 Dump Sheet out batch and allow to cool and stand for at least 8 h before second pass | 356d94ec77d4c81ad964a16db7b77616afb10d257c15437865a17e4291df6f85 |
| PDF_PAGE:5 | Moving die rheometer ASTM D5289 Mooney viscosity ASTM D1646 Mooney scorch ASTM D 1646 Curing/molding ASTM D3182 Physical properties ASTM D412, D2240 DMA Metravib ASTM D5992 Die B tear ASTM D624 ARDL angle abrasion Passenger tire settings: Position 2 has 6slip angle and 38.0 N load; position 6 has | e510de3b1f7af3c399f6a8f7166ab99cffab2d0ee33d1246b8652c66c469659d |
| PDF_PAGE:10 | Tg–DMA (cured) 57.3 51.25 49.65 50.25 46.1      Tg–DSR (uncured) 59.67 44.13 43.18 43.16 44.16      Delta, C 2.37 7.12 6.47 7.09 1.94 | 1b6381290a3a55c6f353a5a7260cc12677532a98aa8bffb7b8a5c9d17a63238a |
| PDF_PAGE:14 | A comparison of the DSR and DMA data for the typical tire predictors is shown in Figures 15 19 – . All DSR data were obtained at 0.2% strain, and the DMA data were at 5% strain. | 74be2b425e6493e13d57c943b728e28b4c79fdec7fa7142be66ced3a10ca6deb |
| PDF_PAGE:13 | On the contrary, the Tg values obtained by DMA were signiﬁcantly lower than those of DSR, except for TDAE oil and LX-3100, for which the values almost exactly matched. In general, the order of the Tg stayed the same for both sets of curves, indicating that DSR can be used for quick screening of uncured compounds to identify the right resins. Another notable difference is that the values of tangent delta gradually increased in the region above Tg by 30–40 C for uncured compounds, as expected. | 5a50dbd8b03196d2558a275358f004a416b557afdf24ca341dff12389b02b066 |
| PDF_PAGE:14 | All resin-containing compounds had signiﬁcantly better tear strength than the TDAE oil control, as shown in Figure 11 Figure 12 . We also evaluated the angle abrasion resistance, and the results are shown in . The addition of resins improves the abrasion resistance, especially for NEVEX 100 and LX- 3100. | af6d50584e3a814115502dcd54697ff372cb437b2a5c093189af55aa87d62732 |
| PDF_PAGE:7 | The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. The tangent delta signal represents the tangent of the phase angle between stress and strain waves in the oscillation, and its peak indicates the point in the transition region where the material exhibits the most viscous response to deformation. From a physical standpoint, it is more reasonable to determine Tg from the position of the loss modulus peak.13 However, considering that tangent delta peak shift indicates better compatibility, we have opted for simplicity in our analysis by uniformly using the temperature associated with the tangent delta peak to represent Tg. | 544b2643075f1bbfd94ad0a599f0144538f8d6e95d9f8715d7f3359d30320812 |
| PDF_PAGE:7 | The quantiﬁcation of rubber–resin compatibility was studied according to the Fox equation, and a ﬁtting model using SAS JMP was developed to show the relationship between resin properties, Tg shift, and tangent delta peak height, derived from the DSR test data. It is important to note that in DSR, Tg can be determined using either the temperature corresponding to the peak of the tangent delta curve or the temperature corresponding to the peak of the loss modulus curve. The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. | ea655680175a92912baa5655ee7a79d47ca25dc0bac3b6899bab1e6c80ef6e24 |
| PDF_PAGE:8 | The PMR-85, PMR-100, NEVEX 100, and LX-3100 were selected for a tread compound study to further compare the DSR and DMA. The rubber compounds containing hydrocarbon resin were mixed in a Brabender mixer using the recipe in and the mixing conditions Table III shown in . The samples were cured for testing at 160 Table IV C. | d16f4fc11b92ba42a238cf7f5560de8c52b7effe00770275843b3652e5174d4e |
| PDF_PAGE:14 | The addition of resins improves the abrasion resistance, especially for NEVEX 100 and LX- 3100. The DMA data (5 strain) are shown in , and the tire predictor properties are % Figure 13 shown in . It is seen that the four resins showed very similar wet-grip performance, in Figure 14 line with DSR predictions. | 17fb69bd0241cb5eb171fd7de2fd3a2210725d23a02e1ae727e6fae0e77457a2 |
