---
schema_version: 1
visible_id: Journal-015
internal_id: 0adf1144-c8ee-573a-9df9-5ac37737122d
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: d1395a824050204d87409dffe4ea92ea1084536c8cef6869d590d42bb24c38b8
full_text_sha256: 5a92392090467c89d5d4d11655bd5ffc7a34f9e12355976fa1454f875afbbac1
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-015 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-015
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文通过DMTA、RPA和静态拉伸测试评估了改性二氧化硅/SSBR复合材料的动态力学与静态机械性能。结果表明，SiO2-g-MC/SSBR复合材料在0 °C和60 °C的tan δ值之间取得了良好平衡，适合绿色轮胎应用；改性填料显著提高了复合材料的拉伸强度、模量和补强指数（RI），优于未改性SiO2和CB填料。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态热机械分析 (DMTA) | VA3000仪器，拉伸模式，10 Hz，应变振幅0.1%，温度范围-80至80 °C，升温速率3 °C/min | M10@PDF_PAGE:6, M11@PDF_PAGE:6 |
| 静态拉伸测试 | CMT4104仪器，25 °C，拉伸速率500 mm/min，5个平行样品取平均 | M05@PDF_PAGE:6, M08@PDF_PAGE:20 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 0 °C时的tan δ | SiO2-g-MC | 1.033 | - | - | M02@PDF_PAGE:14 |
| 60 °C时的tan δ | SiO2-g-MC | 0.084 | - | - | M02@PDF_PAGE:14 |
| 0 °C时的tan δ | CB | 1.032 | - | - | M02@PDF_PAGE:14 |
| 60 °C时的tan δ | CB | 0.105 | - | - | M02@PDF_PAGE:14 |
| 拉伸强度 | SiO2-g-MC | 20.6±1.5 | MPa | - | M03@PDF_PAGE:16 |
| 拉伸强度 | SiO2 | 14.7±1.5 | MPa | - | M03@PDF_PAGE:16 |
| 断裂伸长率 | SiO2-g-MC | 415±18 | % | - | M03@PDF_PAGE:16 |
| 断裂伸长率 | SiO2 | 399±23 | % | - | M03@PDF_PAGE:16 |
| 100%应变模量 | SiO2-g-MC | 1.8±0.03 | MPa | - | M03@PDF_PAGE:16 |
| 300%应变模量 | SiO2-g-MC | 10.9±0.2 | MPa | - | M03@PDF_PAGE:16 |
| 补强指数 (RI) | SiO2-g-MC | 6.1 | - | - | M03@PDF_PAGE:16 |
| 补强指数 (RI) | SiO2 | 4.4 | - | - | M03@PDF_PAGE:16 |

## 证据约束下的专业解释

- CB/SSBR复合材料在60 °C时具有最高的tan δ值，表明其滚动阻力较高。 （M01@PDF_PAGE:13, M06@PDF_PAGE:13）
- SiO2-KH590/SSBR复合材料在0 °C时tan δ最低，表明其湿地抓地力表现不佳。 （M06@PDF_PAGE:13）
- SiO2-g-MC/SSBR复合材料在0 °C和60 °C的tan δ值之间取得良好平衡，更适合绿色轮胎生产。 （M06@PDF_PAGE:13）
- SiO2/SSBR复合材料拉伸强度最低，原因是存在大尺寸二氧化硅团聚体作为应力集中区。 （M04@PDF_PAGE:15, M03@PDF_PAGE:16）
- 改性二氧化硅/SSBR复合材料分散均匀且粒径较小，表现出优异的拉伸强度和高于CB/SSBR的补强指数。 （M03@PDF_PAGE:16, M09@PDF_PAGE:16）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- DMTA tan δ仅作为滚动阻力和湿地抓地力的代理指标，未提供直接轮胎测试结果。
- 静态拉伸测试仅在老化前进行，缺乏长期热氧老化后的性能衰减数据对比。
- 补强指数（RI）为经验比值，不能完全反映复杂应力状态下的实际增强机制。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:13 | Dynamic mechanical properties of SSBR composites In the tire industry, it is widely accepted that loss factor (Tan δ) value at 0 °C and 60 °C from DMTA measurements can be used to evaluate wet skid resistance and rolling resistance of tire materials, respectively [28]. Figure 9 shows the temperature dependence of Tan δ for SSBR composites, and the Tan δ at 0 °C and the Tan δ at 60 °C were summarized in Table 3. It can be found that CB/SSBR composite had the highest tan δ value at 60 °C among SSBR composites, indicating that CB/SSBR composite was of high rolling resistance. | 4015d509910bd5fda9c77503a371393a457522e0b474f5b22c140b959cc3c9bb |
| PDF_PAGE:14 | Figure 9. Temperature dependence of loss factor (Tan δ) for SSBR composites. Table 3. Tan δ at 0 °C and Tan δ at 60 °C for SSBR composites. Samples Tan δ at 0 °C Tan δ at 60 °C SiO2 0.997 0.065 SiO2-KH590 0.821 0.075 SiO2-KH590/MC 1.075 0.086 SiO2-g-MC 1.033 0.084 CB 1.032 0.105 In addition, the Tg values of SSBR composites were measured with DSC in Figure 10. From the view of the microstructure, the mole content of 1,2-butadiene structure in SSBR 2466 is comparatively high (59.5%), and these SSBR composites do not contain rubber filling oil, thus all the SSBR composites have relatively high the Tg values. However, CB/SSBR or the modified silica/SSBR composites have slight higher Tg values than the neat silica/SSBR composite on the whole due to the relatively high cross-linking densities and strong filler-rubber interfacial in CB/SSBR or the modified silica/SSBR composites. | f40a86e7e4875efd6b6884f9d19d6436566b742170e079da0f5877843ad8baea |
| PDF_PAGE:16 | Table 4. The mechanical properties of SSBR composites before aging. Tensile strength Elongation Sample at break (MPa) (%) SiO2-KH590 19.9±1.0 356±12 2.0±0.09 14.3±0.4 7.2 SiO2-KH590/MC 19.3±0.6 398±15 1.8±0.10 10.7±0.3 5.9 Modulus Modulus at 100% at 300% Reinforcing strain (MPa) strain (MPa) index (RI) SiO2 14.7±1.5 399±23 1.9±0.03 8.4±0.1 4.4 SiO2-g-MC 20.6±1.5 415±18 1.8±0.03 10.9±0.2 6.1 | 4261cb65af349f508919cdf8b740f8f983950f5503d74ec83b1baab244b03909 |
| PDF_PAGE:15 | Static mechanical properties of SSBR composites 4.4.1. Experimental analyses Figure 11 presents the stress-strain curves of SSBR composites, and their mechanical properties were listed in Table 4. The results showed that the tensile strength of SiO2/SSBR composite was the lowest in all SSBR composites. | 23c575e5aebb115e7a9bb2e2e4007f58bb60420ea490b0eff1a287a5d7360e70 |
| PDF_PAGE:6 | Then the fracture surface was coated with a thin layer of gold before observation. Mechanical properties test The static mechanical properties of the SSBR composites were performed on electrical tensile instrument (CMT4104, Shenzhen SANS Testing Machine Co., Ltd., China) at 25 °C with a tensile rate of 500 mm/min, and the measurements of five parallel samples were averaged for each data. Rubber Processing Analysis (RPA) The dynamic rheological properties of the SSBR compounds were tested on a RPA 2000 (Alpha Technologies Co., USA), and the strain amplitude was range from 0.1 to 400% at 1 Hz and 60 °C. | 0bfbcbf31040f0a61ed80d12c9302e8eb8197affa0c570aa2a65b29522f583ce |
| PDF_PAGE:13 | It can be found that CB/SSBR composite had the highest tan δ value at 60 °C among SSBR composites, indicating that CB/SSBR composite was of high rolling resistance. For all silica/SSBR composites, SiO2-KH590/SSBR composite had the lowest Tan δ value at 0 °C, meaning that the wet skid resistance of SiO2-KH590/SSBR composite is not very good. While SiO2-g-MC/SSBR composite showed a good balance between wet skid resistance and rolling resistance because of high Tan δ value at 0 °C and low Tan δ value at 60 °C, which means this composite is more suitable for the production of green tire. | 11f5d4a6cf6c3e56ed5d120d26a32fb379d3fb5d9f838b439ed04a946b5235bf |
| PDF_PAGE:19 | To gain a better understanding of protective mechanism of MC in SSBR matrix from the perspective of energy (see Figure 2), the free energies of dissociation reaction for active hydrogens in MC and SSBR were calculated by QM simulation [56]. The energies of different structures at 298 K were listed in Table 6, and the free energy at 298 K (ΔG298 K) determined by equation (4) were collected in Table 7. | 62a1656dcf90a6b808c466957c6c59b47b37c5abd70b4084fb7d2685e5af2a14 |
| PDF_PAGE:20 | Dissociation position 1 2 3 4 5 6 7 8 9 1The symbol “•” stands for radical. St, 1,4-BD, and 1,2-BD represent styrene unit, 1,4-butadiene unit, and 1,2-butadiene unit in SSBR, respectively. Table 7. The free energy of dissociation position for MC and SSBR at 298 K. ΔG298K (kJ·mol-1) 416.53 349.29 355.31 440.09 411.80 338.37 431.63 452.03 333.05 | 876088aa32ac9542e956263aa6d2d8d0656a4e76956958f67ab86ac6bd3fd714 |
| PDF_PAGE:16 | Some researchers consider that the ratio of the tensile stress at 300% elongation to that at 100% elongation, called reinforcing index (RI), could be used to evaluate the reinforcement ability of filler in rubber matrix [28, 71, 72]. A high RI value means that the filler has high reinforcement effect for rubber matrix. As shown in Table 4, the RI values for all the modified silica/SSBR composites were higher than that of SiO2/SSBR composite and superior to that of CB/SSBR | aa31a51f12fdcab9249192843df2b453dc389da315e53633a5d6d62cf1241c7f |
| PDF_PAGE:6 | Dynamic Mechanical Thermal Analysis (DMTA) The dynamic mechanical thermal properties of the SSBR composites were analyzed by a VA3000 DMTA (01 dB Metravib, France) at 10 Hz in the tension mode with the strain amplitude of 0.1%. The test temperature ranged from -80 to 80 °C with the heating rate 3 °C/min. Thermo-Oxidative accelerated aging test The dumb-bell shaped SSBR composites samples were hung in the air-circulating cabinet oven GT-7017-E (Gotech Testing Machines Co., Ltd., China) at 100 ℃ for 48 h and 120 h. | a2ed7cbb0aecd1cb90f60332b44cc9d100c5a6723a8d05587ad462b2e2f70143 |
| PDF_PAGE:6 | Rubber Processing Analysis (RPA) The dynamic rheological properties of the SSBR compounds were tested on a RPA 2000 (Alpha Technologies Co., USA), and the strain amplitude was range from 0.1 to 400% at 1 Hz and 60 °C. Dynamic Mechanical Thermal Analysis (DMTA) The dynamic mechanical thermal properties of the SSBR composites were analyzed by a VA3000 DMTA (01 dB Metravib, France) at 10 Hz in the tension mode with the strain amplitude of 0.1%. The test temperature ranged from -80 to 80 °C with the heating rate 3 °C/min. | e6464e3971354531e48b02408d10543cb0f22a8e53d5a3e62047ef103360b01e |
| PDF_PAGE:20 | Figure 17. The dissociation positions of SSBR and MC. Table 6. The energies of different structures for MC and SSBR. Structures1 E (Hartree) Gcorr 298 K (kcal·mol-1) Gcorr298 K H• -0.496380 0 0 -0.49638 St -310.578928 76.190 0.121416 -310.457512 St• 1 -309.909491 67.082 0.106902 -309.802589 St• 2 -309.936684 68.088 0.108505 -309.828179 1,4-Bd -157.060268 47.610 0.075871 -156.984397 1,4-Bd• 3 -156.417694 40.737 0.064918 -156.352776 1,4-Bd• 4 -156.3846085 40.222 0.064098 -156.3205105 1,2-Bd -157.0544193 49.106 0.078255 -156.9761643 1,2-Bd• 5 -156.385159 38.979 0.062117 -156.323042 1,2-Bd• 6 -156.416442 41.069 0.065448 -156.350994 1,2-Bd• 7 -156.379501 40.170 0.064015 -156.315486 1,2-Bd• 8 -156.372043 40.383 0.064354 -156.307689 MC -876.200161 123.133 0.196225 -876.003936 MC• 9 -875.561338 113.261 0.180493 -875.380845 ACCEPTED MANUSCRIPT Dissociation position 1 2 3 4 5 6 7 8 9 | de661b4f41d1f1d792c7deb9c2c9d1aad64061a12b3410679f54bb51ab011006 |
