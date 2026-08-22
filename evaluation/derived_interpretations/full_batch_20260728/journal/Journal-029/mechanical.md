---
schema_version: 1
visible_id: Journal-029
internal_id: dc109e21-961d-553c-af63-6b73aa99500a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 6a399c98934e28761885c2c927bec1cac0cecd521aee7fcf8aaf4d9a81478f5f
full_text_sha256: 8404056ae36e1cc2bc925008c91e5dab811506142e181cad354f084b51374288
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-029 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-029
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文系统评估了七种不同配比的二氧化硅/SSBR复合材料（NC-SSBR、T7-SSBR、B2T5-SSBR至B7-SSBR）的静态与动态力学性能。结果表明，引入偶联剂（尤其是BEP与TESPT复配）显著提升了复合材料的拉伸强度、模量及补强指数，同时降低了高温下的tan δ值，表明滚动阻力降低。BEP有效改善了填料分散并促进交联密度提升，展现出替代传统偶联剂的潜力。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态拉伸测试 | CMT4104拉力机，ISO 37:2005标准样条 | M04@PDF_PAGE:3, M08@PDF_PAGE:3, M12@PDF_PAGE:3 |
| 邵氏A硬度测试 | HPE-II邵氏硬度计 | M08@PDF_PAGE:3, M12@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 邵氏 A 硬度 | - | 65 | - | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 100% 定伸应力 | - | 1.7 | MPa | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 300% 定伸应力 | - | 5.1 | MPa | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 拉伸强度 | - | 12.2 | MPa | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 断裂伸长率 | - | 560 | % | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 补强指数 | NC-SSBR, T7-SSBR, B2T5-SSBR, B3T4-SSBR, B4T3-SSBR, B5T2-SSBR, B7-SSBR | 3 ± 0.2, 4.8 ± 0.2, 5.3 ± 0.1, 5.5 ± 0.2, 5.5 ± 0.1, 5.3 ± 0.3, 5.1 ± 0.1 | - | B3T4-SSBR与B4T3-SSBR最高 | M01@PDF_PAGE:8, M11@PDF_PAGE:7 |
| 7%应变下tan δ | NC-SSBR vs modified composites | NC-SSBR最高，改性复合材料显著降低 | - | 偶联剂改性大幅降低tan δ | M10@PDF_PAGE:7 |

## 证据约束下的专业解释

- 较高扭矩差值反映更高交联密度，有利于获得优异力学性能；BEP用量增加可提升交联密度 （M09@PDF_PAGE:7）
- BEP与TESPT协同作用改善二氧化硅分散，进而提升静态力学性能 （M09@PDF_PAGE:7）
- 轮胎工业中高模量是重要指标，改性复合材料满足该需求 （M09@PDF_PAGE:7）
- 无偶联剂的NC-SSBR因填料间强烈摩擦导致tan δ最高，偶联剂有效抑制此现象 （M10@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- NC-SSBR硬度与T7-SSBR相近，尽管其填料分散较差，但归因于交联密度较低，说明分散性与交联网络对硬度的影响存在复杂耦合
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Table 3 Static mechanical performances of seven kinds of silica/SSBR composites. NC-SSBR T7-SSBR B2T5-SSBR B3T4-SSBR B4T3-SSBR B5T2-SSBR B7-SSBR Shore A hardness 65 ± 3 64 ± 2 60 ± 1 59 ± 1 60 ± 2 60 ± 2 64 ± 3 Elongation at break (%) 560 ± 30 422 ± 27 410 ± 25 394 ± 31 358 ± 27 356 ± 29 334 ± 19 Modulus at 100% (MPa) 1.7 ± 0.2 2.4 ± 0.1 2.4 ± 0.1 2.4 ± 0.1 2.6 ± 0.1 2.5 ± 0.2 2.6 ± 0.1 Modulus at 300% (MPa) 5.1 ± 0.2 11.4 ± 0.2 12.8 ± 0.2 13.2 ± 0.1 14.4 ± 0.1 13.3 ± 0.2 13.2 ± 0.2 Reinforcement index 3 ± 0.2 4.8 ± 0.2 5.3 ± 0.1 5.5 ± 0.2 5.5 ± 0.1 5.3 ± 0.3 5.1 ± 0.1 Tensile strength (MPa) 12.2 ± 2.1 17.8 ± 1.7 19.8 ± 0.9 19.8 ± 2.3 18.8 ± 1.5 17.4 ± 1.1 15.6 ± 1.0 | 3d77e7fb14afd37287882d369ec1ea8aaf76fa82bb1c6989539996cc9771e96b |
| PDF_PAGE:7 | Static mechanical performance The static mechanical performances of all silica/SSBR composites were tested using an electrical tensile tester, and the stress-strain curves, the summarized moduli at 100% and 300% and the calculated rein­ forcement indices, and other parameters are shown in Fig. 7b, and Table 3, respectively. Compared with the NC-SSBR composite, other composites with coupling agents had higher tensile strengths, moduli, and reinforcement indices. | 0ba2d83b35712048275e951d36a7226f35bcd9e9ff38d50d53811b38f2b3b302 |
| PDF_PAGE:3 | For the test con­ dition of the G′ of the silica/SSBR compounds, the strain ranged from 0.28% to 100% at 60 ◦C, while the frequency was set as 1 Hz. After vulcanization, the tan δ of the silica/SSBR composites was tested. For the test condition of tan δ, the strain ranged from 0.28% to 42% at 60 ◦C, while the frequency was set as 10 Hz. | 16be77d20a8163e412370ba95a5dfafe40e36b91eb02f504863507f0e802c207 |
| PDF_PAGE:3 | The silica/SSBR composites were observed using a Tecnai G2 20 transmission electron microscope (FEI Co., Hillsboro, USA) at 200 kV, and the thin samples were prepared by ultramicrotomy at −100 ◦C. The stress-strain curves of silica/SSBR composites were characterized using a CMT4104 tensile machine (SANS Test Machine Inc., Shenzhen, China). Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. | cf29bd1c8eb64653b14eedb0536b38f7eaa1f693b71c881d3403d91257383d0d |
| PDF_PAGE:7 | Composites Part B 202 (2020) 108301 Table 2 Vulcanization data of silica/SSBR compounds. The highest torque (MH) The lowest torque (ML) | 5b6db27a2c51f6f194cc025fcc77b7e7daecb685f4c7700c773f7e8180afd732 |
| PDF_PAGE:1 | In the tire industry, nano-silica is widely used as fillers in the rubber matrix of the treads of “green tires” [1–3]; this is because it can enhance mechanical properties [4–6], reduce the rolling resistance to improve the energy efficiency [7–9], and improve the wet skid resistance [10–12]. | f374eb2905bf288dcf3d3360731c1389f377752311ba6403a4e9fc1c53606e42 |
| PDF_PAGE:3 | For the test condition of tan δ, the strain ranged from 0.28% to 42% at 60 ◦C, while the frequency was set as 10 Hz. An RH-2000 N Goodrich flex­ ometer (Gotech Testing Machines Inc., Dongguan, China) was used to measure the heat build-up of the samples. The columnar samples were regularly pressed on a load of 25 kg at 55 ◦C, and the frequency of pressing was 30 Hz. | 49858de8dd9a0d4284578eb256db821390719729c06f2c757c5b56bb61903caa |
| PDF_PAGE:3 | The stress-strain curves of silica/SSBR composites were characterized using a CMT4104 tensile machine (SANS Test Machine Inc., Shenzhen, China). Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. The shore A hardness of the silica/SSBR com­ posites was characterized by an HPE-II shore A hardness tester (Bareiss Co., Frankfurt, Germany). | 92bf24fc10ed0870a5246d897644e5e69558d8a947151bcecac9444007a566f0 |
| PDF_PAGE:7 | 3.3.3. Vulcanization characteristics An optimal crosslink density is very important to achieve good me­ chanical properties for rubber. The vulcanization characteristics of the silica/SSBR compounds were measured by a vulcameter to obtain the best vulcanization time. Herein, the time (tc,90) at 90% of the torque difference (MH−ML) was used for the vulcanization of the silica/SSBR compound. The tc,90 time (Fig. 6) of NC-SSBR was the longest because the silanol groups on silica could absorb the accelerator that delayed the crosslinking speed. The T7-SSBR had the shortest tc,90 time, and the tc,90 time became longer with increasing BEP amount. We assume that the reaction between the epoxy group of the BEP and the silanol group of silica would generate a new hydroxyl group, which would also hinder the crosslinking speed. The crosslinking density could also be reflected from the torque difference of the vulcanization curve. A higher torque difference generally means a higher crosslink density. From Table 2, we can see that the torque difference of the silica/SSBR composite enhanced with increasing BEP quantity, which may indicate that BEP is beneficial for high crosslink density. SSBR B3T4- 40 12 28 26:42 SSBR B4T3- 41 12 29 33:01 SSBR B5T2- 42 11 31 35:59 SSBR B7-SSBR 50 14 36 39:33 A hardness. The Shore A hardness values of the SSBR composites with mixed BEP and TESPT were lower than those of T7-SSBR and B7-SSBR, which is consistent with the trend of the Payne effect. The NC-SSBR with the worst filler dispersion had similar hardness with T7-SSBR, because its crosslink density was lower. Moreover, the synergistic effect of BEP and TESPT, which allows for better silica dispersion, seemed to also improve the static mechanical performances. In the tire industry, a high modulus | 39a0bd6e7b4fd1c892492c21a1635dbb4505db3f0df42e2b3f4f3f674d65e95b |
| PDF_PAGE:7 | Because the deformation of running tires is more than 5%, the tan δ at 7% strain is accepted for the rolling resistant reflection. The NC-SSBR composite has the highest tan δ due to the absence of a coupling agent, and this certainly causes strong mutual friction between silica nanoparticles when the composite is under ample deformation. Compared with the NC-SSBR composite, the coupling agent–modified composite has a much lower tan δ. | 8c136e0ca0e06783e24515345d7e203b33633ef50bdbd4db93bfdca3c1a6a2a8 |
| PDF_PAGE:7 | Compared with the NC-SSBR composite, other composites with coupling agents had higher tensile strengths, moduli, and reinforcement indices. Among them, the B4T3-SSBR composite had the highest modulus at 300%, while the B3T4-SSBR and B4T3-SSBR composites had the highest reinforcement indices; the B2T5-SSBR and B3T4-SSBR composites had the largest tensile strengths. | d005b2fc71c0ebbbdbbc9a85deeadfe407737666fb60deb3fd669375ee21fc16 |
| PDF_PAGE:3 | Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. The shore A hardness of the silica/SSBR com­ posites was characterized by an HPE-II shore A hardness tester (Bareiss Co., Frankfurt, Germany). The storage moduli (G′) of silica/SSBR com­ pounds and loss factors (tan δ) of the silica/SSBR composites were measured with the rubber process analyzer RPA 2000 (Alpha Technol­ ogies Co., Akron, USA) in the sinusoidal shear mode. | 9c98f7df1fc7aaed194b73f432dfea85aa572d03965ade502e31243781fc33c5 |
