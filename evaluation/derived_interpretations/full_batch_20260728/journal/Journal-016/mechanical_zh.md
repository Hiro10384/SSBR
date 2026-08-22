---
schema_version: 1
visible_id: Journal-016
internal_id: 0e458016-fdd8-5486-bee4-ec20271fb729
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 94a67d5209c5d8f13342006abc45a8b47ac87a76b44725c1f4d9ea101d935fd3
full_text_sha256: 03810c6b6e893b37d134ee2fd6e5a7889feb7ded6b7622014546abe3704d68a6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-016 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-016
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过固体熔融态原位接枝3-巯基丙酸改性SSBR，极性增强提高了橡胶与二氧化硅的相互作用及结合胶含量。动态力学分析显示，随着改性剂用量增加（至0.8 phr），结合胶含量逐步上升，Tg弛豫强度增加；过量添加导致凝胶含量升高、分散变差，结合胶含量下降。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态力学分析(DMA) | 测量tan δ曲线，Tg取tan δ最大值对应温度 | M03@PDF_PAGE:9, M05@PDF_PAGE:9, M06@PDF_PAGE:9 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 结合胶含量变化 | Sample 4 vs Sample 1 | 27.6 | % | 较未改性样品(Sample 1)增加 | M01@PDF_PAGE:5, M04@PDF_PAGE:5 |
| 结合胶含量趋势 | Samples 1–4 | - | - | 随3-巯基丙酸负载量(0.2–0.8 phr)增加而逐渐升高 | M02@PDF_PAGE:4, M11@PDF_PAGE:4 |
| 结合胶含量下降 | Sample 5 | - | - | 负载量>0.8 phr时因高凝胶含量和分散变差而下降 | M01@PDF_PAGE:5, M12@PDF_PAGE:5 |
| Tg弛豫强度 | - | - | - | 随改性剂负载量增加而增强 | M05@PDF_PAGE:9, M06@PDF_PAGE:9 |

## 证据约束下的专业解释

- 橡胶极性程度越高，橡胶与二氧化硅相互作用越强，结合胶含量越高。 （M01@PDF_PAGE:5, M04@PDF_PAGE:5）
- 强相互作用使Tg弛豫强度增加，填料分散越好，tan δmax值越高。 （M05@PDF_PAGE:9, M06@PDF_PAGE:9）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 当3-巯基丙酸负载量超过0.8 phr时，高凝胶含量导致二氧化硅分散变差，反而降低结合胶含量。
- 结合胶测定依赖甲苯溶剂萃取，可能无法完全区分强吸附与弱吸附链。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Therefore, the higher the polarity degree of rubber, the stronger the interaction between rubber and silica, the higher the bound rubber content. Compared with the sample 1, the bound rubber content of sample 4 increased by 27.6%. As for sample 5, when the loading of 3-mercaptopropionic acid is more than 0.8 phr, the bound rubber content dropped. | 344b129fd519546a4a5ba5804f5a9a1d7a9f3fcda139bad17f7f2f7cadfd2069 |
| PDF_PAGE:4 | Bound Rubber Content of SSBR/Silica Compounds of SPGiS Bound rubber content of SSBR/silica compounds with the increasing loading of 3-mercaptopropionic acid is plotted in Table IV. The unmodified SSBR/silica compound denoted as sample 1 was given for comparison and the loading of 3- mercaptopropionic acid for MSSBR/silica compounds denoted as 2–5 were 0.2, 0.4, 0.8, and 1.6 phr. It shows that for samples 1–4 with the increasing loading of 3-mercaptopropionic acid, the bound rubber content increased gradually. | ff3c6342529071a1e77cb8acbee4a5fa5a3e438e65c0417cbe8400a8b8186e52 |
| PDF_PAGE:9 | Viscoelastic Behaviors of SSBR/Silica Compounds of SPGiS It is well known that temperature has special significance for tread tires.48,49 A higher hysteresis at 0 8C and lower hysteresis at 60 8C would be favorable for higher wet skid resistance and lower rolling resistance, respectively. Figure 12 presents tan d curves obtained for SSBR/silica compounds of SPGiS. Tg, taken as the temperature of maximum tan d, together with maximum tan d (tan dmax) are collected in Table VII. | 4bfc9c18c77aaaa5bc5aaedbdba724087a714d5a130ca66814b82e0ece6f39ea |
| PDF_PAGE:5 | firmly confined to the surface of filler, which is similar to the glass-like polymer.33 Once the macromolecular chains polarized were strongly adsorbed on the surface of silica, it was hard to extract the macromolecules from the surface of filler by solvent toluene. Therefore, the higher the polarity degree of rubber, the stronger the interaction between rubber and silica, the higher the bound rubber content. Compared with the sample 1, the bound rubber content of sample 4 increased by 27.6%. | 4d3b6a176c7f48624e808769b0ab27d83307f6d937ed6916a616f41f3526ba0b |
| PDF_PAGE:9 | Tg, taken as the temperature of maximum tan d, together with maximum tan d (tan dmax) are collected in Table VII. From the DMA measurements, we detected the changes in relaxation behaviors with the increasing loading of the modification agent. Due to the strong interactions between rubber and filler, the intensity of Tg relaxation increased. | b9be62dc3a0fff8dc819c01b72cb1de43ff9c1bea72c8bdda787295cdade2572 |
| PDF_PAGE:9 | Figure 12 presents tan d curves obtained for SSBR/silica compounds of SPGiS. Tg, taken as the temperature of maximum tan d, together with maximum tan d (tan dmax) are collected in Table VII. From the DMA measurements, we detected the changes in relaxation behaviors with the increasing loading of the modification agent. | 6c210eaf7534ceaee57ae42439510b1cb5a59003b8da431fd15b51e3fbb7d1d7 |
| PDF_PAGE:2 | Bound rubber content was determined by extracting the unbound materials, such as nonrubber ingredients and free | b24a9c6c69c4841f72941f56cfa3d15f3b68ed8f8caac9eba090f25c9369b893 |
| PDF_PAGE:1 | and the development of new highly dispersed silica22–24 have also been subjects of interest. In addition, the polarity modifica- tion of rubber is also an effective method to improve the dis- persion of silica and enhance the interaction between filler and rubber. Some functional groups, such as ACOOH, AOH, and ANH2 have been introduced into rubber molecules and some exciting results have been obtained in dynamic mechanical properties.25–28 In the literature, such research work has mostly focused on the preparation of modified rubbers and characteri- zation of macroscopical properties. | 4f41fb5490e9cf2499872374b126a7631a94ac5a118cdd76644ad4f182ad9c85 |
| PDF_PAGE:2 | In this article, because of the existence of the double bonds in the molecular chain of SSBR, we investigated the possibility of a grafting reaction in situ between 3-mercaptopropionic acid and SSBR in solid melting state and investigated the performance of SSBR/silica compounds obtained from SPGiS, including silica dispersion, filler-filler interactions, filler-rubber interactions and the dynamic mechanical property, etc. Grafting effect between 3-mercaptopropionic acid and SSBR was verified in this article through 1H-nuclear magnetic resonance (NMR) and Fourier transform infrared (FTIR) spectroscopy. The influence of differ- ent amounts of 3-mercaptopropionic acid on the performance of SSBR/silica compounds was discussed, which would reveal the relationship between different polarity degree of SSBR and the application performance of SSBR/silica compounds. | 7276f29d2c420fe82cc7f5d0fa7f44e7a19cb8700a9d643f74b35fca6170fcc7 |
| PDF_PAGE:1 | In 1990s, the so-called “Green tire” by Michelin was introduced in a United States Patent1 and the patent disclosed a filling technology of precipitated silica for the manufacturing of high- performance tires. Silica as a reinforcement agent provides a combination of good mechanical properties, high resilience, excellent rolling resistance, and low heat build-up. Since then, the successful application of silica in high-performance tires has attracted considerable interest from both industry and academic fields.2–4 | 0e0e6ff8fc638c64a9edd2bd485ef62594de06cc5129f7508f28226df0974137 |
| PDF_PAGE:4 | It shows that for samples 1–4 with the increasing loading of 3-mercaptopropionic acid, the bound rubber content increased gradually. The bound rub- ber is a layer of rubber that is adsorbed on the surface of filler, and the thickness is about a few nanometers. The rubber is | a03c13a420dc1aaae047674a79c3fa51799c74502c89ee28eaa2de7113132bfa |
| PDF_PAGE:5 | As for sample 5, when the loading of 3-mercaptopropionic acid is more than 0.8 phr, the bound rubber content dropped. Because of the high gel content, the dispersion of silica in rubber was poor, which affected the interaction between silica and rubber. | ee9bb6546e5dbb2338b7a42ca57e173b9b5cca63e1cc7b3013a2a09ae5dc9d9a |
