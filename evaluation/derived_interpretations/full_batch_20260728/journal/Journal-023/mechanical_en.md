---
schema_version: 1
visible_id: Journal-023
internal_id: a0a877fc-71a8-56c3-aceb-6f371a66da78
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: e33de10a4c9c7b1208aa3ac127e7b9cba0c4c021a00fcf1a2f3c1f55866a16a6
full_text_sha256: c2a5579d5d1a6b3f3c0f9344b311451fc5c89ccbc39ecd23f82bf6588109c5da
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-023 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-023
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluates the mechanical properties and dynamic mechanical behavior of functionalized SSBR/CNR and conventional SSBR/NR blends. Results indicate that functionalized rubbers significantly enhance modulus, tensile strength, and tear strength while reducing elongation at break through stronger filler-rubber interactions. DMA data show that F-SSBR exhibits a ~13.2% lower tan δ at 60 C compared to SSBR, indicating reduced rolling resistance. Conversely, higher tan δ at 0 C and a broader/higher-temperature-shifted tan δ peak for F-SSBR and CNR suggest improved wet grip. All properties were measured via standardized laboratory protocols, with tan δ serving solely as an indirect proxy for tire performance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Hardness test | Shore A durometer (Digi-Test II) following ISO 7619-1 | M04@PDF_PAGE:3, M05@PDF_PAGE:3 |
| Tensile test | Universal testing machine (Instron 3366) as per ISO 37 (die type 1) | M04@PDF_PAGE:3, M05@PDF_PAGE:3 |
| Tear test | Universal testing machine (Instron 3366) as per ISO 34 (method C) | M04@PDF_PAGE:3, M05@PDF_PAGE:3 |
| Dynamic mechanical analysis (WG efficiency proxy) | Static strain 1%, dynamic strain 0.15%, frequency 10 Hz | M07@PDF_PAGE:3 |
| Dynamic mechanical analysis (rolling resistance proxy) | Constant temperature 60 C, frequency 10 Hz, static strain 12%, dynamic strain 0.03 to 10% | M08@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| 300% Modulus | F-SSBR/CNR, F-SSBR/NR, SSBR/CNR, SSBR/NR | 19.2, 16.0, 15.2, 13.9 | MPa | F-SSBR/CNR highest, followed by F-SSBR/NR, SSBR/CNR, and SSBR/NR | M01@PDF_PAGE:6 |
| Tensile Strength | Blends | 18.5–20.0 | MPa | Slightly lower than NR and CNR; F-SSBR-based slightly higher than SSBR-based | M01@PDF_PAGE:6 |
| Elongation at Break | F-SSBR, SSBR, CNR, NR | - | - | F-SSBR lower than SSBR; CNR lower than NR | M06@PDF_PAGE:6, M09@PDF_PAGE:6 |
| Hardness | All compounds | 65 - 3 | Shore A | Falls in the normal hardness range generally found in passenger car tire treads | M06@PDF_PAGE:6 |
| Tan δ at 60 C (5% dynamic strain) | F-SSBR, SSBR | ~13.2% | % | F-SSBR approximately 13.2% lower than SSBR | M02@PDF_PAGE:7 |
| Tan δ at 0 C | CNR, NR | - | - | CNR considerably higher than NR | M12@PDF_PAGE:7 |
| Tan δ Peak Area | F-SSBR, SSBR | - | - | F-SSBR greater than SSBR | M12@PDF_PAGE:7 |
| Tear Strength | F-SSBR, SSBR, CNR, NR | - | - | F-SSBR superior to SSBR; CNR inferior to NR; F-SSBR-based slightly higher than SSBR-based | M10@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- Stronger filler-rubber interaction in F-SSBR/CNR promotes effective stress transfer to bound rubber molecules at high strains, thereby increasing modulus and tensile strength. (M01@PDF_PAGE:6, M06@PDF_PAGE:6, M09@PDF_PAGE:6)
- Lower tan δ at 60 C indicates better fuel-saving efficiency (FSE) proxy for F-SSBR compared to SSBR due to reduced rolling resistance. (M02@PDF_PAGE:7, M08@PDF_PAGE:3)
- Higher tan δ at 0 C and a broader/higher-temperature-shifted tan δ peak reflect improved wet grip (WG) proxy performance for F-SSBR and CNR. (M03@PDF_PAGE:7, M11@PDF_PAGE:1, M12@PDF_PAGE:7)
- Tan δ is used strictly as an indirect proxy for rolling resistance and wet grip efficiency in this study, without direct tire road test validation. (M02@PDF_PAGE:7, M03@PDF_PAGE:7, M08@PDF_PAGE:3, M11@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tan δ serves solely as an indirect proxy from laboratory DMA testing and cannot fully replace actual tire road tests
- Hardness is reported as “65 - 3” without explicit uncertainty notation or detailed measurement conditions in the source
- Comparisons are restricted to the specific blend formulations tested, excluding other filler loadings or curing systems
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Among the rubber blends, F- SSBR/CNR blend reveals the highest 300% modulus value (19.2 MPa), followed by F-SSBR/NR (16.0 MPa), SSBR/CNR (15.2 MPa), and SSBR/NR (13.9 MPa), respectively, possibly due to the stronger interaction between ﬁller and F-SSBR and/or CNR. The tensile strength values of the blends are not signiﬁ- cantly different (in the range of 18.5–20.0 MPa) which is slightly lower than those of NR and CNR. It is also evident that F-SSBR- based blends give slightly higher tensile strength than SSBR-based | 77027de0ba37fe6925bb327d536448228363e0c599e3e849f491685b2b0bce3e |
| PDF_PAGE:7 | Figure 11 displays the relationship between tan δ at 60 C and dynamic strain. It is known that the value of tan δ at 60 C at high strain (say 5%) is closely related to rolling resistance and, thus, can be used to predict the FSE. Results reveal that the tan δ at 60 C of F-SSBR is approximately 13.2% lower than that of SSBR indicating the better FSE of F-SSBR, which is in good agreement with the results previously reported.21 This may be attributed to the greater F-SSBR-ﬁller interaction. | 7da66ec9301609b7d44701af97e83e3fdd6c8e2b3e73dae319aa2f248dae1da7 |
| PDF_PAGE:7 | When tested at relatively low dynamic strain (say 0.1%), the high value of tan δ at 0 C reﬂects high WG efﬁciency. On the contrary, when tested at relatively high dynamic strain (say 5%), the low value of tan δ at 60 C is preferable because it manifests low rolling resistance and, thus, high FSE. Figure 10 shows the DMA results obtained from the temperature sweep test at low dynamic strain (0.1%) and 10 Hz. | 58c0a457c4da99d263ace2fc4b2c32c8dadd39e3c8af97ba367dfe0366b2301c |
| PDF_PAGE:3 | Hardness test was carried out using a Shore A durometer (Digi-Test II, Bareiss, Germany) following ISO 7619-1. Tensile and tear tests were per- formed on a universal testing machine (Instron 3366) as per ISO 37 (die type 1) and ISO 34 (method C), respectively. Evaluation of abrasion resistance, represented in terms of volume loss, was con- ducted using Akron-type abrasion tester (Gotech Model GT-7012-A, Taiwan) based on the procedures described in BS903 Part A9 (method B). | f03ec8aff62af6cfe693f6db3ef9dc2ad5a90de4ff0db9864830583c3ecb08aa |
| PDF_PAGE:3 | Optimum cure times (tc90) of the compounds were determined using a moving die rhe- ometer (TechPro MD+) at 160 C as per ISO 6502. Hardness test was carried out using a Shore A durometer (Digi-Test II, Bareiss, Germany) following ISO 7619-1. Tensile and tear tests were per- formed on a universal testing machine (Instron 3366) as per ISO 37 (die type 1) and ISO 34 (method C), respectively. | 04a58f59ca6786f73e470bac3b61ff32e30b9b278feb3aecc417e47984c61ca3 |
| PDF_PAGE:6 | Hardness values of all compounds fall in the range of 65 - 3 Shore A which is the normal hardness range generally found in passenger car tire treads. As mentioned previously, F- SSBR offers a stronger interaction with ﬁllers and, thus, higher modulus than SSBR which is more pronounced at relatively high strains where the rubber molecules in the matrix are fully stretched and tightened. Consequently, the applied stress will be transferred more effectively to the bound rubber molecules through the rubber-ﬁller interface.19 In addition to the modulus, F-SSBR shows a higher tensile strength with lower elongation at break than SSBR. | 1cdf91e8ca21902c629be3a8e778f446aafb05c6e86a835141b44ddfa747d175 |
| PDF_PAGE:3 | dynamic mechanical analyzer (DMA; Gabo, Eplexor 25 N, Ger- many). To indirectly measure the WG efﬁciency, the specimens were deformed at static strain, dynamic strain, and frequency of 1, 0.15%, and 10 Hz, respectively, while the temperature was scanned from −60 to 80 C at 2 C/min. | 01c0d2cd394b36ca815adafeabaf4bea0ca0045bfc0d631b86f239d8bfe34043 |
| PDF_PAGE:3 | For measurement of rolling resistance, the specimens were dynamically deformed under a constant temperature of 60 C at a frequency of 10 Hz. The static strain was kept constant at 12% while the dynamic strain was varied from 0.03 to 10%. Value of tan δ at 60 C and 5% dynamic strain was employed to represent the rolling resistance, which is inversely proportional to the FSE. | 7dedb79cc7fcafc8e873d1c8bd3fa6c02462f91bbd57892056a6fbd58c04fd23 |
| PDF_PAGE:6 | Consequently, the applied stress will be transferred more effectively to the bound rubber molecules through the rubber-ﬁller interface.19 In addition to the modulus, F-SSBR shows a higher tensile strength with lower elongation at break than SSBR. The same explanation is applied. Similarly, CNR capable of interacting with ﬁller more strongly than NR shows higher modulus, especially at high strains, and lower elon- gation at break. | ee6c0bf54ef56b00cbe2c1ce174b72707551cd1187cf4997b1ae7852f862aaeb |
| PDF_PAGE:6 | blends, which might be caused by the higher level of interaction with ﬁllers of F-SSBR as compared to SSBR.20 Similar to tensile strength, tear strength of F-SSBR is superior to that of SSBR whereas tear strength of CNR is inferior to that of NR. Also, F-SSBR-based blends give a slightly higher tear strength than SSBR-based blends. | fadd92145d2e7cad3b9d34c84beee8e1675a527599ce35c9f4894345c09afd1f |
| PDF_PAGE:1 | WG index, indicating the handling ability of a tire on a wet road, is closely related to the dynamic modulus of the tread vulcanizate and often represented by the ratio of loss modulus to storage modulus (tan δ) at low temperature (~0 C).1,2 Rolling resistance of a tire is known to be inversely proportional to fuel-saving efﬁ- ciency (FSE). Recently great attempts have been made to reduce rolling resistance and, thus, the fuel consumption of a tire due to the signiﬁcant concerns of the environment.2–4 Referring to pre- vious works, the rolling resistance can be predicted by the tan δ at high temperature (~60 C).2,5 Many published works have investigated the parameters affecting the tire performance such as mixing condition,6 silane coupling agents,2 ﬁller type,7–9 and rub- ber type.10–12 | ee2736e2354b830422fd2e7493e8db94a159a8068d19dc804068e07c83bca7e4 |
| PDF_PAGE:7 | This is also true for the tan δ peak area results, that is, the greater peak area of F-SSBR. The shift to the higher temperature of tan δ peak and the broader peak of F-SSBR are the reasons for the WG improvement (an increase of tan δ at 0 C). Since Tg of CNR is signiﬁcantly higher than NR due to the presence of chloroacetate group, the value of tan δ at 0 C of CNR is considerably higher than that of NR, and thus the superior WG of CNR. | 54a863ae1141e061e396fb038834afe42362db30281dfde6dd2e1702827a970c |
