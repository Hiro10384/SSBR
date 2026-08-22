---
schema_version: 1
visible_id: Journal-067
internal_id: fc8805dd-8801-5531-bad5-1577513d03f9
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3c1c5f22ae7b7ada08aacbeeee4a7a1a5b0330de421b050143664de6486f82a7
full_text_sha256: 61c1b18fe07260f485a614dcef90583e2d31fa9c5840f82f914b5585b2acef5a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-067 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-067
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The addition of treated distillate aromatic extract (TDAE) significantly influences the mechanical properties and filler network of silica-filled SBR/BR blends. Increasing TDAE content reduces storage modulus, tensile stress at set elongations, tensile strength, and hardness, while increasing elongation at break. The 5 phr TDAE blend added at 1.5 min exhibits the lowest tan δ at 60 °C, indicating minimal hysteresis, whereas 20 phr leads to higher energy dissipation due to interfacial slippage and reduced filler-filler networking. DMA and tensile testing confirm the plasticizing effect of the oil and alterations in rubber-filler interactions.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Analysis (DMA) | Tension mode, 150 N force head, DIN 53513 standard; strain sweep 0.01% to 11%, frequency 10 Hz, test temperature 60 °C | M04@PDF_PAGE:5 |
| Tensile Properties Evaluation | DIN 53504 standard, S2 type specimens, test speed 200 mm/min, five specimens per blend tested with average values recorded | M04@PDF_PAGE:5, M07@PDF_PAGE:5, M01@PDF_PAGE:12 |
| Shore A Hardness Determination | DIN ISO 7619-1 standard | M07@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 73.7 | - | Explicit source-table values | M03@PDF_PAGE:11 |
| Rubber Layer (LP) | 0 phr / 5 phr(0 min) / 5 phr(1.5 min) / 5 phr(3 min) / 20 phr(1.5 min) | 0.45 / 0.47 / 0.46 / 0.43 / 0.42 | - | Slight initial increase at 5 phr, decreases at 20 phr | M03@PDF_PAGE:11, M06@PDF_PAGE:1 |
| Storage Tensile Modulus (E') at small strains | 0 phr / 20 phr / 5 phr | 13.97 / 13.57 / 8.28 | MPa | Highest without oil, significantly reduced with 5 phr | M02@PDF_PAGE:10, M06@PDF_PAGE:1, M08@PDF_PAGE:1, M03@PDF_PAGE:11 |
| Storage Tensile Modulus (E') at high amplitudes | 20 phr | 4.49 | MPa | Pronounced reduction among low oil content vulcanizates | M02@PDF_PAGE:10, M06@PDF_PAGE:1, M09@PDF_PAGE:1 |
| Tensile Stress at 100% Elongation (σ100%) | 5 phr(0 min) / 5 phr(1.5 min) / 5 phr(3 min) / 20 phr(1.5 min) / 20 phr(other) | 5.83±0.11 / 5.22±0.18 / 5.06±0.28 / 5.21±0.22 / 3.27±0.05 | MPa | No consequential change at 5 phr, decreased at 20 phr | M03@PDF_PAGE:11 |
| Tensile Stress at 200% Elongation (σ200%) | - | 13.6±0.16 / 12.4±0.12 / 11.4±0.96 / 12.2±0.13 / 7.55±0.09 | MPa | Similar trend to σ100% | M03@PDF_PAGE:11 |
| tan δ at 60 °C | 5 phr(1.5 min) / 0 phr & 5 phr(0,3 min) / 20 phr | - | - | As a proxy for hysteresis and energy dissipation, lowest for 5 phr(1.5 min); highest for 20 phr | M03@PDF_PAGE:11 |
| Payne Effect (∆G′0.1%–100%) and G′100% | - | - | - | Reduced with increasing TDAE content | M10@PDF_PAGE:9, M11@PDF_PAGE:9, M12@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- The plasticization effect of TDAE increases polymer chain flexibility, improving elongation at break. (M01@PDF_PAGE:12)
- High 20 phr content dilutes polymer chain contact points, reducing bounded rubber structure and rubber-filler interactions, leading to lower tensile strength and hardness. (M01@PDF_PAGE:12)
- Reduction in Payne effect and slight LP increase indicate better silica dispersion and less flocculation. (M11@PDF_PAGE:9)
- Lowest tan δ at 60 °C for 5 phr added at 1.5 min is attributed to a less developed filler-filler network; higher tan δ at 20 phr stems from high loss modulus contribution and energy dissipation via interfacial slippage. (M03@PDF_PAGE:11)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Hysteresis and energy dissipation are assessed solely via tan δ without direct tire rolling resistance or wet grip testing.
- The study is limited to binary SBR/BR blends, restricting generalizability to more complex multi-component rubber systems.
- Different addition times for 5 phr TDAE caused no remarkable difference in mechanical properties, preventing clear structure-property relationships for this condition.
- Ambiguity in extracted table column alignment necessitates cross-referencing with original figures for precise metric-to-condition mapping.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | Good compatibility and homogeneous dispersion and distribution of ﬁller in rubber blends affect the mechanical properties of materials [33–36]. The results of the mechanical property analysis of silica-ﬁlled SBR/BR blends with different TDAE content and addition time are presented in Table 2. It can be seen that increasing oil concentration caused an increase in elongation at break (εR) which indicates an improvement in elasticity. This behavior can be explained simply by plasticization effect of oil and the increasing ﬂexibility of polymer chains [36]. Tensile stress of silica-ﬁlled SBR/BR binary blends with different oil contents showed a directly proportional relationship with LP. Tensile strength (σM), tensile stress at 100% elongation (σ100%) and 200% elongation (σ200%) did not show any consequential change after 5 phr oil addition to the blend; however, it decreased with 20 phr oil content. Considering low LP values of 20 phr oil content, it can be claimed that presence of less bounded rubber structure and less rubber–ﬁller interactions resulted in low tensile strength. Similar tensile behavior of high TDAE content was observed in the previous studies [32] and it can be explained by the dilution of the contact points between polymer chains with the presence of oil, which causes less resistance of ﬁller aggregates and materials to the deformation. Shore A hardness showed a decreasing trend with increasing oil content. Due to the mechanical property analysis, TDAE addition time did not cause a remarkable difference in mechanical properties of materials and any structural relation to the mechanical properties could not be stated for 5 phr oil added blends. | a5475c5f2905160961c292597950a139281589bdadde4be0ffd6ad24758c4071 |
| PDF_PAGE:10 | In Figure 8, storage tensile modulus (E′) and loss tensile modulus (E”) of silica-ﬁlled SBR/BR vulcanizates are shown for different TDAE contents and addition time. It can be seen in Figure 8a that the absence of TDAE resulted in the highest E′, 13.97 MPa, and was followed by 20 and 5 phr TDAE addition, 13.57 and 8.28 MPa, respectively. Reduction in storage modulus is expected with increasing oil contents due to their viscous nature and a certain softening effect, nevertheless 20 phr oil addition to vulcanizate caused a small reduction in E′ and more pronounced storage modulus decrease with increasing strains, 4.49 MPa. | 67c117f9d425e664d34e87d56866b150415c8f55100aec6741e7999edf0f70e8 |
| PDF_PAGE:11 | Properties without TDAE Table 2. Rubber layer LP values of silica-ﬁlled SBR/BR binary blends and mechanical parameters of the binary vulcanizates. TDAE Content & Addition Time 5 phr, 0 min 5 phr, 1.5 min 5 phr, 3 min 20 phr, 1.5 min LP 0.45 0.47 0.46 0.43 0.42 σ100%(MPa) 5.83 ± 0.11 5.22 ± 0.18 5.06 ± 0.28 5.21 ± 0.22 3.27 ± 0.05 σ200%(MPa) 13.6 ± 0.16 12.4 ± 0.12 11.4 ± 0.96 12.2 ± 0.13 7.55 ± 0.09 σM(MPa) 12.9 ± 2.57 12.4 ± 1.25 12.7 ± 1.14 13.2 ± 1.37 12.3 ± 0.96 εR(%) 191 ± 31.6 200 ± 14.0 218 ± 16.7 210 ± 17.5 281 ± 14.8 Hardness (Shore A) 73.7 ± 1.1 71.6 ± 0.6 70.6 ± 0.5 68.8 ± 0.4 65.2 ± 0.6 The loss factor tan δ at 60 ◦C was calculated as the ratio of loss modulus (E”) to storage modulus (E′). It is known that lower values of tan δ indicate lower hysteresis, which results in less energy dissipation [53]. Figure 9 shows the tan δ at 60 ◦C values of the silica-ﬁlled SBR/BR vulcanizates depending on TDAE content and addition time. It can be seen that the SBR/BR blends without TDAE and with 5 phr TDAE added at 0 and 3 min of mixing, show quite close hysteresis and the value is lower than the blend with 20 phr oil content. The highest hysteresis belongs to 20 phr TDAE content due the contribution of its high E” to tan δ, shown in Figure 8b. In addition, the interfacial slippage between rubber and ﬁller, which is a source of energy dissipation [63] may be another reason. With the presence of high oil content in blends, the slippage of entanglements can be more and result in higher energy dissipation. On the other hand, the presence of 5 phr TDAE which was added at 1.5′ resulted in the lowest tan δ at 60 ◦C. This decrease in the hysteresis may be attributed to a less developed ﬁller–ﬁller network [53]. | bbaa318bc02643187c4ca9ba3b07fbc860c25c654d6ab9417cf3af21aeafca18 |
| PDF_PAGE:5 | Dynamic mechanical analysis (DMA) of SBR/BR vulcanizates was performed in tension mode by DMA GABO EXPLEXOR (Netzsch Gerätebau GmbH, Selb, Germany) with a force head of 150 N according to DIN 53513 [43]. The specimens were tested by strain sweeps between 0.01% and 11%, with 10 Hz frequency and at 60 ◦C test tempera- ture. Evaluation of the tensile properties of the vulcanizates was performed by following DIN 53504 standard by using S2 type specimens and the test speed of 200 mm/min [44]. | 337f2e447d0e8fcef5098659a136e6ac6977a578d339c6db72d4f78909132adb |
| PDF_PAGE:2 | Bound rubber is deﬁned as the structure formed by the attachment of polymer chains to the silica surface and this concept is commonly used to investigate polymer–ﬁller interactions in ﬁlled rubber systems [13–17]. In the previous studies, bound rubber mechanisms and the factors affecting the bound rubber formation were extensively investigated [18–22]. Increase in bound rubber content with the presence of silane, increasing ﬁller content and mixing time was observed [21,22], when it decreased at high extraction temperatures [20]. | b2b3be8f7581ceaa64621a4ef3e564f5923a2ad2a268be092869cf189ca2de25 |
| PDF_PAGE:1 | The storage tensile modulus of vulcanizates at small strains decreased from 13.97 to 8.28 MPa after oil addition. Twenty parts per hundred rubber (phr) oil addition to binary blends caused rubber layer L to decrease from 0.45 to 0.42. The storage tensile modulus of the vulcanizates and its reduction with higher amplitudes were incontrovertibly high among the vulcanizates with lower oil content, which were 13.57 and 4.49 MPa, respectively. | fc652d7b7dbfd93e0024280e1042d2a353b1954bd17c79423d0fb429085e9c12 |
| PDF_PAGE:5 | Evaluation of the tensile properties of the vulcanizates was performed by following DIN 53504 standard by using S2 type specimens and the test speed of 200 mm/min [44]. Five specimens from each blend were tested for tensile test, and the average values were taken as the indication of tensile properties. Shore A hardness of silica-ﬁlled SBR/BR vulcanizates was determined according to DIN ISO 7619-1 [45]. | 080599c7db609ae2aab82db150d21bd2441ed21103b65c850773b80e535bf7ea |
| PDF_PAGE:1 | The inﬂuence of oil content on rubber–ﬁller and ﬁller–ﬁller interactions were investigated for the binary blends without oil, with 5 and 20 phr TDAE content. The addition of 5 phr oil resulted in a slight increase in rubber layer and 0.05 MPa reduction in Payne effect of uncured blends. The storage tensile modulus of vulcanizates at small strains decreased from 13.97 to 8.28 MPa after oil addition. | 550df4410485c65b22e76793661a5673c10366247838ca72994dec76ceac71fa |
| PDF_PAGE:1 | The storage tensile modulus of the vulcanizates and its reduction with higher amplitudes were incontrovertibly high among the vulcanizates with lower oil content, which were 13.57 and 4.49 MPa, respectively. When any consequential change in mechanical properties of styrene–butadiene rubber (SBR)/butadiene rubber (BR) blends could not be observed at different TDAE addition time, increasing amount of oil in blends enhanced elongation at break, and decreased Shore A hardness and tensile strength. | 8e6fefdeee439090f9e4a85e5b5ad4376a389f05ec45604a76450750c73a9363 |
| PDF_PAGE:9 | For this purpose, the storage modulus at 100% strain (G′100%) in which the ﬁller–ﬁller network was completely broken, was examined additionally in this study. In Figure 6, ∆G′0.1%–100%, G′100% and the rubber layer LP, dependence on TDAE content were shown for silica-ﬁlled SBR/BR blends. Reduction in Payne effect and G′100% were observed with increasing TDAE content in blends. | 81efed3d585004cfc92f8a855ae9c55fa931f6dfd94b0cbbc3121383838c39e0 |
| PDF_PAGE:9 | In Figure 6, ∆G′0.1%–100%, G′100% and the rubber layer LP, dependence on TDAE content were shown for silica-ﬁlled SBR/BR blends. Reduction in Payne effect and G′100% were observed with increasing TDAE content in blends. Decrease in Payne effect and slight increase in LP may be an indication of better silica dispersion [57,58] and less ﬂocculation. | e210b1711fe37a321db718590c06436a2ed20b543e31bed26e66c68b00a4b17a |
| PDF_PAGE:9 | Difference between storage shear modulus at 0.1% and 100% strain amplitudes (∆G′0.1%–100%), the storage shear modulus at 100% strain amplitude (G′100%) and the plateau value of rubber layer (LP) relation of uncured silica-ﬁlled SBR/BR blends depending on TDAE content. | cfa3371f62e060f890f3f5453698ef4ccf4024508b7e5439880a6625e6f9e867 |
