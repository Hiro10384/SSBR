---
schema_version: 1
visible_id: Journal-040
internal_id: 392c96b3-6270-5a68-938c-387e739a949a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 7a5ef94c9ef9026c7df1a30c97831a2bdfdd8fd65ef5c7e150bd7bad668935f3
full_text_sha256: 2cee39757ca95439329d2950d007962b8a05a4187e9d81f5ed4f4d1b8608c799
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-040 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-040
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Tensile, dynamic mechanical thermal analysis (DMTA), rubber process analyzer (RPA), and Akron abrasion tests evaluated silica/SSBR, silica/ESSBR, and silica/SSBR-Si69 nanocomposites. Increasing epoxidation degree strengthened interfacial interactions and improved filler dispersion, enhancing modulus, tensile strength, and abrasion resistance. Wet-skid resistance (tan δ at 0 °C) significantly improved, while Tg shifted to higher temperatures.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile test | SANS CMT 4104 machine, room temperature, ASTM D412 standard, cross-head speed 500 mm/min | M09@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength (MPa) | silica/SSBR | 12.2 ± 0.8 | MPa | - | M02@PDF_PAGE:9 |
| Tensile strength (MPa) | silica/ESSBR13.8 | 16.7 ± 0.2 | MPa | - | M02@PDF_PAGE:9 |
| Elongation at break (%) | silica/SSBR | 793 ± 18 | % | - | M02@PDF_PAGE:9 |
| Elongation at break (%) | silica/ESSBR13.8 | 377 ± 19 | % | - | M02@PDF_PAGE:9 |
| Modulus at 300% strain (MPa) | silica/ESSBR13.8 | 11.3 ± 0.1 | MPa | Enhanced by 46.8% compared to silica/SSBR-Si69 | M02@PDF_PAGE:9, M01@PDF_PAGE:8 |
| Reinforcing index (RI) | silica/ESSBR13.8 | 7.1 | - | Enhanced by 29.1% relative to silica/SSBR-Si69 | M02@PDF_PAGE:9, M11@PDF_PAGE:8 |
| tan δ at 0 °C | silica/ESSBR13.8 | 1.41 | - | Increased by 80.8% compared to silica/SSBR-Si69 | M04@PDF_PAGE:9, M05@PDF_PAGE:8 |
| tan δ at 60 °C | silica/ESSBR13.8 | 0.097 | - | Slightly higher than 0.094 for silica/SSBR-Si69 | M04@PDF_PAGE:9 |
| Abrasion loss reduction | silica/ESSBR13.8 | 32.8 | % | Decreased by 32.8% compared to silica/SSBR-Si69 | M07@PDF_PAGE:1, M08@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- Reaction between epoxy groups and silica surface silanols strengthens interfacial interaction and restricts rubber chain motion, elevating Tg and moduli. (M01@PDF_PAGE:8)
- Stronger filler-rubber interaction improves silica dispersion, reduces filler network breakdown, and enhances reinforcing index and abrasion resistance. (M08@PDF_PAGE:9, M11@PDF_PAGE:8)
- tan δ at 0 °C serves as a proxy for wet-skid resistance and increases significantly; tan δ at 60 °C remains low, indicating rolling resistance is not substantially worsened. (M04@PDF_PAGE:9, M05@PDF_PAGE:8)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tan δ serves only as a proxy for tire wet-skid and rolling resistance without direct tire road test data
- DMTA low strain condition (0.1%) differs from high-strain real-world tire operating conditions
- Cross-link density and bound rubber content are referenced but lack quantitative reporting in the results
- Silica specific surface area, filler loading, and curing system details are not specified in the provided text
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | The stress−strain curves corresponding to the silica/SSBR, silica/ESSBR, and silica/SSBR-Si69 nanocomposites are depicted in Figure 10, and the corresponding data are shown in Table 2. The silica/SSBR nanocomposite manifests the lowest tensile strength and the highest elongation at break due to the lack of eﬀective reinforcement. Compared to the silica/ SSBR nanocomposites, the silica/ESSBR nanocomposites exhibit better mechanical properties. With increasing the epoxidation degree to 13.8%, moduli at 100% and 300% strain and tensile strength increase, and the elongation at break decreases. This is ascribed to the fact that the reaction between the silanol group on the surface of silica and the epoxy group increases the interfacial interaction and restricts the motion of the rubber chains. Compared with silica/SSBR-Si69, the moduli at 100% and 300% strain of silica/ESSBR13.8 are enhanced by 14.3% and 46.8%, respectively. A slight decrease for silica/ESSBR16.9 in the modulus and tensile strength is owing to reduced interfacial interaction. However, the modulus at 300% strain of silica/ESSBR16.9 (9.8 MPa) is still higher than that of silica/SSBR-Si69 (7.7 MPa), reﬂecting uniform dispersion of silica nanoparticles and stronger ﬁller−rubber interaction. The reinforcing eﬀect of ﬁllers in nanocomposites As shown in Figure 11b, the peak position of tan δ corresponds to Tg of rubber. With increasing epoxidation degree, Tg of silica/ESSBR gradually increases. The introduc- tion of epoxy groups and potent interfacial interaction between ESSBR and silica hinder the motion of polymer chains, so Tg transfers to a higher temperature.5,79 The wet-skid resistance of the tire is generally determined by the loss factor at 0 °C tested at relatively low dynamic strain.37 The tan δ value of | 7e4a31f1a6b367384408ca700b029aaacfd7be9127d5fe76ab404927c13381e2 |
| PDF_PAGE:9 | Table 2. Tensile Properties of All Nanocomposites silica/SSBR 12.2 ± 0.8 793 ± 18 0.9 ± 0.1 2.4 ± 0.1 2.7 silica/ESSBR5.1 14.8 ± 0.2 628 ± 31 1.2 ± 0.1 4.3 ± 0.2 3.6 silica/ESSBR8.5 14.9 ± 0.2 524 ± 19 1.5 ± 0.1 6.5 ± 0.1 4.3 silica/ESSBR13.8 16.7 ± 0.2 377 ± 19 1.6 ± 0.2 11.3 ± 0.1 7.1 silica/ESSBR16.9 16.5 ± 0.2 406 ± 12 1.4 ± 0.1 9.8 ± 0.1 7.0 silica/SSBR-Si69 16.8 ± 0.3 484 ± 16 1.4 ± 0.1 7.7 ± 0.2 5.5 materials tensile strength (MPa) elongation at break (%) M100% (MPa) M300% (MPa) RI (M300%/M100%) | e24f5b7ad88d22f7afecfc72036c2dfb7ca3e76800d7b9e8271c97b5bf5e719d |
| PDF_PAGE:3 | The dynamic mechanical feature was obtained from a dynamic mechanical thermal analyzer (DMTA, VA3000, 01 dB-Metravib Co., Ltd., France) in tension mode. The rectangular vulcanizate was tested at a heating rate of 3 °C/min in the range of temperature from −80 to 80 °C, strain amplitude of 0.1%, and frequency of 10 Hz. The bound rubber content of the compound was estimated through the extraction of the unbound rubber by toluene as the solvent49 (Supporting Information). | a66755cd6399591c6a4c4ea1257c022b9e0c90f508abc3826d9cd1fd3db02958 |
| PDF_PAGE:9 | Table 3. Tg and tan δ Values at 0 and 60 °C of All Nanocomposites materials Tg (°C) tan δ (0 °C) tan δ (60 °C) silica/SSBR −12.45 0.48 0.089 silica/ESSBR5.1 −11.45 0.59 0.116 silica/ESSBR8.5 −9.18 0.79 0.115 silica/ESSBR13.8 −4.78 1.41 0.097 silica/ESSBR16.9 −0.92 1.42 0.105 silica/SSBR-Si69 −9.15 0.78 0.094 consistent with the tan δ result of RPA. The silica/SSBR nanocomposite shows the lowest tan δ at 60 °C because the breakdown of the ﬁller−ﬁller network is disregarded at a relatively low strain (0.1%) in the DMTA experiment.31,37 The silica/ESSBR13.8 with the highest loss factor at 0 °C gives the low tan δ at 60 °C, although the value (0.097) is slightly higher than that of silica/SSBR-Si69 (0.094). The lower value of the silica/SSBR-Si69 nanocomposite comes from higher cross-link density. The results show that the introduction of epoxy groups can signiﬁcantly improve the wet-skid resistance and provide potential applications in green tire treads. | 8d1b78bb791b17552990409e580d16c95805e0be70ae11cf86743422e099868e |
| PDF_PAGE:8 | Both higher Tg and increased fraction of rubber chain involved in the energy dissipation lead to higher loss at 0 °C. The silica/ ESSBR8.5, silica/ESSBR13.8, and silica/ESSBR16.9 have higher tan δ than silica/SSBR-Si69 and increase by 1.3%, 80.8%, and 82.1%, respectively. The tire’s rolling resistance is related to the tan δ value at 60 °C,24 and the variation is | 00c008e41a3a4979cffb487caa318e8580fa474062915a5f484e05bbfa615516 |
| PDF_PAGE:8 | Figure 11 illustrates the dynamic mechanical characteristics of the nanocomposites, and the data is shown in Table 3. The ﬁller−ﬁller interaction can be evaluated by the storage modulus (E′) of the nanocomposite at the high-elasticity region.81,82 | ee729220b103e9a17d9592da3902a3f0b995b1897405d2bf7363b3ea842617dd |
| PDF_PAGE:1 | Compared with the silica/SSBR nanocomposite using Si69 as the SCA (silica/SSBR-Si69), silica/ESSBR13.8 enhances the modulus at 300% strain by 46.8%, reinforcing index by 29.1%, wet-skid resistance by 80.8%, and abrasion resistance by 32.8%. The silica/ESSBR nanocomposites are environmentally friendly and have potential applications in green tires. | fd28a9c99458e39b2c05df4050044a5dfc360e2028fa0679bc20ec48d7a13422 |
| PDF_PAGE:9 | Silica/SSBR has the highest abrasion loss while silica/ESSBR shows superior abrasion resistance, especially for silica/ESSBR13.8. Compared to the silica/SSBR- Si69, the abrasion loss of silica/ESSBR13.8 is decreased by 32.8%, which agrees well with its higher modulus, higher reinforcement index, and stronger rubber−ﬁller interaction. Although the value of silica/ESSBR16.9 slightly increases resulting from the reduction of the interfacial interaction, it is still lower than that of silica/SSBR-Si69. | c3626e4545aa11223f1b0e4f430442222c640b84959520f60009916b0d142342 |
| PDF_PAGE:3 | (Supporting Information). Five dumbbell-shaped specimens with about 2 mm thickness and 6 mm width were prepared for each nanocomposite. The tensile test was performed on a SANS CMT 4104 machine at room temperature according to ASTM D412 with a cross-head speed of 500 mm/min.24 The abrasion performance of the nanocomposites was measured using an Akron abrasion tester (MZ-4061, Jiangsu Mingzhu Testing Machinery Co., Ltd.) conforming to GB/T1689- 201451 (Supporting Information). | ed462b2d53e7dbf155de48720250e06a3dd752f3eecef8cea30f62dea3e273f9 |
| PDF_PAGE:7 | The storage modulus (G′) of the compounds decreases with the increase in strain amplitude, and this phenomenon is referred to as the “Payne eﬀect”.2,76 The Payne eﬀect is represented through the diﬀerence (ΔG′) between the initial G0′ and G′ at the largest strain. The eﬀect of strain amplitude on G′ is presented in Figure 9a. The silica/SSBR has an exceptionally high ΔG′, and the ﬁller network is easily broken down upon strain, indicating poor dispersion resulting from silica aggregation. | 17ec0f9fe187d74e72b4eeb667d604cda50ffdb764830bdaf1477d4da5cadd05 |
| PDF_PAGE:8 | can be expressed as the reinforcing index (RI, the ratio of the modulus at 300% strain to that at 100% strain).4 A higher value of RI results from stronger ﬁller−rubber interaction and a better reinforcing eﬀect. The RI values of silica/ESSBR13.8 and silica/ESSBR16.9 are enhanced by 29.1% and 27.3% relative to silica/SSBR-Si69, respectively. | 983286c5f36228cbcd3aceeddb0b2e7bb59b3905447c3aec9389c48f440b617a |
| PDF_PAGE:3 | The rectangular vulcanizate was tested at a heating rate of 3 °C/min in the range of temperature from −80 to 80 °C, strain amplitude of 0.1%, and frequency of 10 Hz. The bound rubber content of the compound was estimated through the extraction of the unbound rubber by toluene as the solvent49 (Supporting Information). The total cross-link density of the cured sample was ascertained through the swelling equilibrium approach with toluene as the solvent according to the ISO 181750 | 06472e885612f7e1e12aacf817513e57c37e14def8d5d5a4d1d8ea7fdbc5325b |
