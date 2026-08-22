---
schema_version: 1
visible_id: Journal-056
internal_id: 62a2e47a-7d2d-5ef0-9d56-d7bc98dd2f90
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 9f203568b2956079179118578e03da467cadd6b765f08f03da649f916c696ab1
full_text_sha256: 99f390da2a30ef088f8f38e7a63c958d09d9efc5e0013a80cd9e149f62d8531f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-056 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-056
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文系统评估了四种二氧化硅增强溶液SSBR（STY、STYR、VIN、VINR）的拉伸性能、交联密度、结合胶含量及在不同磨耗试验机（CC、Lambourn、DIN、LAT100）下的磨耗行为与磨屑粒径分布。结果表明，拉伸强度主要受断裂伸长率影响；DCPD树脂的加入降低了结合胶含量与交联密度，但在Lambourn和LAT100测试中显著提升了抗磨耗性。不同试验机的磨耗速率排序与材料本征参数（交联密度、结合胶）的相关性各异，且实验室磨耗产生的大颗粒磨屑（>500 µm）与实际道路轮胎磨损颗粒（<200 µm）存在显著差异。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸性能测试 | 测定100%至500%定伸应力、断裂伸长率及拉伸强度 | M01@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 100% 定伸应力 | - | 1.55/1.29/1.27/0.99 | MPa | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 300% 定伸应力 | - | 5.59/4.39/4.06/2.94 | MPa | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 拉伸强度 | - | 22.23/22.55/18.13/14.57 | MPa | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 断裂伸长率 | - | 648/702/538/472 | % | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 100%定伸应力 (MPa) | STY | 1.55 | MPa | - | M01@PDF_PAGE:5 |
| 交联密度 (10−5 mol cm−3) | STY | 6.63 | 10−5 mol cm−3 | - | M03@PDF_PAGE:4 |
| CC磨耗速率 (mg min−1) | VINR | 15 | mg min−1 | - | M05@PDF_PAGE:5 |
| Lambourn磨耗速率 (mg min−1) | STY | 59 | mg min−1 | - | M05@PDF_PAGE:5 |
| DIN磨耗速率 (mg min−1) | STYR | 182 | mg min−1 | - | M05@PDF_PAGE:5 |
| LAT100磨耗速率 (mg min−1) | VIN | 69 | mg min−1 | - | M05@PDF_PAGE:5 |
| >1000 µm磨屑占比 (CC) | STYR | 99.5 | % | - | M06@PDF_PAGE:6 |
| >1000 µm磨屑占比 (LAT100) | VINR | 37.5 | % | - | M04@PDF_PAGE:10 |

## 证据约束下的专业解释

- 拉伸强度主要受断裂伸长率影响而非定伸模量；STY样品虽交联密度更高，但因SSBR1分子量更大，其断裂伸长率优于VIN样品。 （M01@PDF_PAGE:5）
- CC磨耗速率与交联密度正相关，高交联密度导致损耗模量降低，削弱了材料吸收刀片冲击的能力；而DIN磨耗速率与结合胶含量负相关，高结合胶有助于减少磨耗。 （M05@PDF_PAGE:5）
- 在Lambourn和LAT100测试中，尽管含DCPD样品（STYR/VINR）的结合胶与交联密度较低，但其磨耗速率仍更低，表明DCPD能显著提升这两种测试条件下的抗磨耗性。 （M05@PDF_PAGE:5）
- CC测试中>1000 µm的大颗粒磨屑占比与断裂伸长率和拉伸强度一致；较低的结合胶含量与较高的交联密度倾向于产生更大磨屑，且结合胶含量的影响超过交联密度。 （M04@PDF_PAGE:10, M06@PDF_PAGE:6, M11@PDF_PAGE:6）
- 实验室磨耗试验机主要产生>500 µm的大颗粒磨屑，这与实际道路上绝大多数<200 µm的轮胎磨损颗粒（TRWPs）形态存在显著差异。 （M04@PDF_PAGE:10, M09@PDF_PAGE:10）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 实验室磨耗试验机（CC、Lambourn、DIN、LAT100）产生的磨屑粒径分布（以>500 µm为主）与实际道路轮胎磨损颗粒（TRWPs，通常<200 µm）存在根本性差异，限制了实验室数据向真实路况的直接外推。
- 部分磨耗测试（如Lambourn和LAT100）的速率排序与常规力学性能、结合胶或交联密度趋势不一致，且VINR在DIN测试中的磨耗速率数据缺失（标记为“---”），影响了全参数对比的完整性。
- 研究未直接测量动态力学损耗因子（tan delta）或进行实车/实路轮胎滚动阻力与磨耗关联测试，仅通过静态拉伸与结合胶/交联密度间接推断能量耗散机制。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Table 3 summarizes the tensile properties of the four samples. Typically, the tensile properties of cured rubbers are related to their crosslink densities [57–60]. The moduli of samples followed the order of the crosslink density: STY > STYR > VIN > VINR. However, the orders of the elongation at break and tensile strength were the same or slightly different from those of the moduli and crosslink density: STYR > STY > VIN > VINR, with STY and STYR samples swapping orders for the crosslink density. This result indicates that the tensile strength is more influenced by the elongation at break than by the modulus. The elongation at break of the STY samples was greater than that of VIN samples, despite the STY samples having higher crosslink densities. This may be due to the higher molecular weight of SSBR1 than SSBR2. Physical Property STY STYR VIN VINR 100% modulus (MPa) 1.55 1.29 1.27 0.99 200% modulus (MPa) 3.16 2.55 2.34 1.79 300% modulus (MPa) 5.59 4.39 4.06 2.94 400% modulus (MPa) 8.65 6.74 6.54 4.62 500% modulus (MPa) 12.01 9.36 9.52 6.76 Elongation at break (%) 648 702 538 472 Tensile strength (MPa) 22.23 22.55 18.13 14.57 | 62f7eaa7d8917770540c74e9c44a01705c8b8106fe2b55b854722285b1818f3d |
| PDF_PAGE:4 | Table 2 presents the bound rubber contents and crosslink densities of the samples. The bound rubber contents of STY samples (STY and STYR) were approximately 40% lower than those of VIN samples (VIN and VINR), even though SSBR1, used for the STY samples, has a three times higher molecular weight than SSBR2, used for the VIN samples. This discrepancy may be attributable to the higher 1,2-unit contents of SSBR2, known to interact better with silica than styrene and 1,4-unit [54,55]. The bound rubber contents of samples containing DCPD (STYR and VINR) were slightly lower than those of samples without DCPD (STY and VIN), indicating that DCPD prevents the formation of bound rubber. DCPD molecules can interact with the filler and prevent the contact between rubber and filler to reduce the bound rubber formation. | acdf56d91e6859d8138596feec896ba80dcf9c6a4b081796ec3265babdc69e24 |
| PDF_PAGE:4 | Table 2. Bound rubber contents and crosslink densities of the samples. Compound STY STYR VIN VINR Bound rubber content (%) 47.1 46.7 76.0 75.4 Crosslink density (10−5 mol cm−3) 6.63 6.22 5.41 4.85 The crosslink densities of STY samples were higher than those of VIN samples, even though SSBR1 has lower 1,4-unit content (46 wt%) compared with SSBR2 (60 wt%), likely because of the higher molecular weight of SSBR1. In general, the crosslink density of an SBR compound is influenced by the molecular weight and 1,4-unit content [56]. The crosslink densities of samples containing DCPD were 6% and 10% lower than those of samples without DCPD for the STY and VIN samples, respectively, suggesting that DCPD inhibits sulfur-crosslinking reactions. | 6e49ee16212d071f837fc62d84f7d991c4a46b9b68e3f7a93dc76bdf4fc2b43b |
| PDF_PAGE:10 | The size distribution order of wear particles > 1000 µm was STYR (83.0%) > STY (68.4%) > VIN (42.3%) > VINR (37.5%), corresponding to the orders of elongation at break and tensile strength. This suggests that the size distribution of wear particles > 1000 µm generated from the LAT100 abrasion test is related to the elongation at break and tensile strength. Predominant productions of large wear particles > 500 µm from the abrasion testers are very different from the TRWPs on actual roads. | a29e7d1a4a6de610ee81077d1622effce2c60b78e296b040a6d8ddec6938260e |
| PDF_PAGE:5 | Compound Table 4. Abrasion rates depending on the abrasion testers (mg min−1). Abrasion Tester Cut and Chip Lambourn DIN LAT100 STY 92 59 106 7 STYR 78 51 182 3 VIN 70 77 61 69 VINR 15 52 --- 4 The order of the abrasion rate for the CC abrasion test was consistent with that of the crosslink density. This result indicates that a higher crosslink density can result in a higher abrasion rate in the CC abrasion test, attributable to the lower loss modulus associated with higher crosslink density, reducing the ability of the material to absorb shock from the blade impact. However, the order of the abrasion rate for the DIN abrasion test was opposite to that of the bound rubber content. This result implies that higher bound rubber content may lead to reduced abrasion in the DIN abrasion test. The abrasion rate orders for the Lambourn and LAT100 abrasion tests were not consistent with the orders of the bound rubber content, crosslink density, or tensile properties. The abrasion rates of samples containing DCPD (STYR and VINR) in the Lambourn and LAT100 abrasion tests were lower than those of samples without DCPD (STY and VIN), even though the STYR and VINR specimens had lower bound rubber contents and crosslink densities than the STY and VIN samples, respectively. This result indicates that DCPD enhances abrasion resistance in the Lambourn and LAT100 abrasion tests. | 60ce6b5d65aedca8e7a182c47c3931acbc2020338db43725830eedc0789f2770 |
| PDF_PAGE:6 | The size distributions of wear particles of 500–1000 µm for the VIN samples were 4 and 29 times greater than those for the STY samples without and with the resin, respectively. The size distribution of wear particles > 1000 µm exhibited the following order: STYR (99.5%) > STY (93.6%) > VINR (85.6%) > VIN (74.0%), opposite to that of the bound rubber content. Given that the VIN samples had higher bound rubber contents and lower crosslink densities than the STY samples, it can be inferred that lower bound rubber content and higher crosslink density may result in the production of larger wear particles in the CC abrasion test. | 50abdd46f77bda6cff5ea89954254924cd187fdfeb6056940c6970214e28363d |
| PDF_PAGE:1 | The size distributions of wear particles > 1000 µm were 74.0–99.5%, 65.9–93.4%, 7.2–95.1%, and 37.5–83.0% in the CC, Lambourn, DIN, and LAT100 abrasion tests, respectively. The size distributions of wear particles in the Lambourn and LAT100 abrasion tests were broader than those in the other tests, whereas the distributions in the CC abrasion test were narrower. The abrasion patterns and the morphologies and size distributions of wear particles generated by the four abrasion tests varied significantly, attributable to differences in the bound rubber contents, crosslink densities, and tensile properties. | 83f28135b9f16f6aa594b642bbef127a3961db74199b9a0c0fc0ecad49d1a9a5 |
| PDF_PAGE:8 | The wear particles for the STY and STYR samples were mainly distributed in the >1000 µm range (91.1% and 95.1%, respectively), whereas the VIN sample exhibited most wear particles in the 212–500 µm (56.0%) range, followed by the 500–1000 µm range (36.1%). The size distribution of wear particles > 1000 µm for the VIN sample was only 7.2%. This may be due to the low elongation at break and tensile strength. | 72cc6d03ff2d563f132f3baec598a9903beda2c8a5b460e6892c505cde3d2ae9 |
| PDF_PAGE:10 | This suggests that the size distribution of wear particles > 1000 µm generated from the LAT100 abrasion test is related to the elongation at break and tensile strength. Predominant productions of large wear particles > 500 µm from the abrasion testers are very different from the TRWPs on actual roads. In general, most TRWPs present on real roads are smaller than 200 µm, with large TRWPs > 500 µm rarely detected [14–19,61]. | d5757180be8781b9a5b26ac638c73ed9839c81203d53c8ebc94cea38f3f22cdc |
| PDF_PAGE:8 | The size distribution of wear particles > 1000 µm for the VIN sample was only 7.2%. This may be due to the low elongation at break and tensile strength. In general, high friction is applied between the abrasion specimen and drum during the DIN abrasion test, causing rubber chains in the specimen with low elongation at break and tensile strength to break at low strain. | 8d22e556cf1daeed0a81b60bdfd415330786d91b989c5f7f234ad82c31d4aac2 |
| PDF_PAGE:6 | Given that the VIN samples had higher bound rubber contents and lower crosslink densities than the STY samples, it can be inferred that lower bound rubber content and higher crosslink density may result in the production of larger wear particles in the CC abrasion test. However, the size distributions of wear particles > 1000 µm for samples containing the resin were greater than those for the samples without the resin, regardless of the sample type, despite the crosslink densities of samples containing the resin being lower than those of samples without the resin. Hence, the influence of bound rubber content on the wear particle size distribution likely surpasses that of the crosslink density, causing the distribution to shift toward larger particle sizes as the bound rubber content decreases. | 0c9fad94002a09b5e94dd02737cc7dcd6f0eeaa0fb0c1101a4e9e6bd66e9574c |
| PDF_PAGE:14 | 2019, 54, 209–219. Influence of crosslink density on mechanical properties of natural rubber vulcanizates. B 2011, 50, 1460–1469. | b3cbc229f1073992c9db053f6abdbd42bb444f064cec69003dd15d39f0a28e73 |
