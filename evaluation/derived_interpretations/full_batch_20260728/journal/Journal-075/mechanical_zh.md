---
schema_version: 1
visible_id: Journal-075
internal_id: 5c20e3bb-8c3c-5127-8747-dc71b1817554
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b2701b60514f32e2d4c02ce8aaf610763fbdcc683bb06e94a3c679b9d6604ae1
full_text_sha256: 0aae9e9eb26def0c9d894a755380884d1f27575125b1dc0ba842a9e8d4e3f23a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-075 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-075
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

基于环氧化溶聚丁苯橡胶与环氧化天然橡胶的纳米复合材料静态力学与动态热机械性能显著受填料分散状态及界面相互作用调控。随着ENR环氧度增加，二氧化硅相选择性分布由ESSBR相向ENR相转移，两相Tg趋近表明相容性改善。S-ESSBR12/ENR18表现出最优的填料-橡胶相互作用、最高的模量与增强指数，并作为滚动阻力与湿滑性能的代理指标显示出最佳平衡。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态热机械分析 (DMTA) | 拉伸模式，0.1%应变，10 Hz频率，3 °C/min升温速率，−60至80 °C温度范围 | M03@PDF_PAGE:4 |
| 静态拉伸测试 | CMT4104电子拉力试验机，室温，500 mm/min拉伸速率，GB/T528−2009标准 | M12@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 玻璃化转变温度 (Tg) 由DMTA测定 | S-ESSBR12/ENR6 / S-ESSBR12/ENR12 / S-ESSBR12/ENR18 / S-ESSBR12/ENR24 / S-Si75-SSBR/NR | 5.0/−48.8 / 3.5/−45.4 / 2.8/−44.0 / −2.7/* / −10.8/* | °C | 双峰Tg随环氧度增加向彼此靠近；S-ESSBR12/ENR24显示单峰Tg | M01@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 0 °C时的tan δ值 | S-ESSBR12/ENR6 / S-ESSBR12/ENR12 / S-ESSBR12/ENR18 / S-ESSBR12/ENR24 / S-Si75-SSBR/NR | 0.84 / 0.95 / 1.09 / 1.04 / 0.50 | - | 所有S-ESSBR12/ENR样品均高于S-Si75-SSBR/NR | M01@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 100%应变模量 (M100) | S-ESSBR12/ENR系列 | - | - | S-ESSBR12/ENR6最高 | M02@PDF_PAGE:8, M07@PDF_PAGE:8 |
| 280%应变模量 (M280) | S-ESSBR12/ENR系列 | - | - | 随环氧度增加先升后降，S-ESSBR12/ENR18最高 | M02@PDF_PAGE:8, M07@PDF_PAGE:8, M08@PDF_PAGE:8 |
| 增强指数 (RI) | S-ESSBR12/ENR系列 | - | - | S-ESSBR12/ENR18最高 | M02@PDF_PAGE:8, M07@PDF_PAGE:8 |
| 断裂伸长率 | S-Si75-SSBR/NR / S-ESSBR12/ENR24 | - | % | 未提供具体数值，因接近M300导致标准差大 | M02@PDF_PAGE:8 |
| 7%应变下的tan δ值 (滚动阻力代理) | S-ESSBR12/ENR18 vs S-Si75-SSBR/NR | - | - | S-ESSBR12/ENR18最低，较S-Si75-SSBR/NR降低23% | M02@PDF_PAGE:8, M04@PDF_PAGE:7 |
| 0 °C tan δ值 (湿滑性能代理) | S-ESSBR12/ENR18 vs S-Si75-SSBR/NR | - | - | S-ESSBR12/ENR18较S-Si75-SSBR/NR提升118% | M05@PDF_PAGE:9 |

## 证据约束下的专业解释

- 二氧化硅在两相中的选择性分布随ENR环氧度增加从ESSBR相向ENR相转移，两相Tg相互靠近表明相容性改善。 （M06@PDF_PAGE:6, M09@PDF_PAGE:9）
- 强填料-橡胶相互作用限制分子链在二氧化硅表面的滑移，降低能量耗散（tan δ）并在适度环氧度下提高M280；过高环氧度削弱该作用导致模量下降。 （M02@PDF_PAGE:8, M07@PDF_PAGE:8, M08@PDF_PAGE:8）
- S-Si75-SSBR/NR较高的交联密度部分抵消了其较差填料分散对M280的不利影响，使其并非最低。 （M07@PDF_PAGE:8）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- M300因接近断裂伸长率而标准差过大被弃用，改用M280评估拉伸性能。
- tan δ仅作为滚动阻力与湿滑性能的代理指标，非直接轮胎路试数据。
- 模量变化同时受填料网络破坏与交联密度效应耦合影响，难以完全解耦。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | Industrial & Engineering Chemistry Research pubs.acs.org/IECR Article Figure 12. Static mechanical performance: (a) stress−strain curves, (b) modulus and RI value. Figure 13. Temperature dependence of (a) E′, (b) tan δ of all nanocomposites and the region enlargement of tan δ at −60 to −30 °C. Table 2. Tg and tan δ at 0 °C by DMTA Sample Tg (°C) tan δ (0 °C) S-ESSBR12/ENR6 5.0/−48.8 0.84 S-ESSBR12/ENR12 3.5/−45.4 0.95 S-ESSBR12/ENR18 2.8/−44.0 1.09 S-ESSBR12/ENR24 −2.7/* 1.04 S-Si75-SSBR/NR −10.8/* 0.50 | 11cbe277b9d1d328f6fbe6d64eaac8b87ffa8416eb4e380c01cca06028c42776 |
| PDF_PAGE:8 | Figure 10. Cross-linking density of silica-rubber nanocomposites. epoxidation degree, the tan δ values at 7% strain of the S- ESSBR12/ENR nanocomposites gradually decrease and then increase. The S-ESSBR12/ENR18 nanocomposite exhibits the lowest value. The better is the filler dispersion, the lower is the tan δ value. The strong filler−rubber interaction restricts slippage of the rubber molecular chain on the silica surface within the whole strain range, so energy dissipation is lowered. Although the value of the S-ESSBR12/ENR24 increases, it is still lower than that of the S-Si75-SSBR/NR nanocomposite. Compared with that of the S-Si75-SSBR/NR nanocomposite, the rolling resistance of the S-ESSBR12/ENR18 nano- composite reduces by 23%. Stress−strain curves of the S-ESSBR12/ENR and S-Si75- SSBR/NR nanocomposites are shown in Figure 12(a). The modulus at 300% strain (M300) may have a big standard deviation because it is very close to the elongation at break for S-Si75-SSBR/NR and S-ESSBR12/ENR24. Thus, the modulus at 280% strain (M280) is used to measure the tensile property instead of M300. The moduli at 100% strain (M100), M280, and reinforcing indexes (RI) are depicted in the Figure 12(b). The S-ESSBR12/ENR6 nanocomposite has the highest M100 and the lowest M280. At 100% strain, the filler network is sustained, Figure 13 shows the dynamic thermo-mechanical properties of the S-ESSBR12/ENR and S-Si75-SSBR/NR nanocompo- sites. Corresponding data are summarized in Table 2 including the glass transition temperature (Tg), the tan δ at 0 °C. Figure 13(a) shows the storage modulus (E′) dependence on temperature. The E′ at the high-elasticity region is used to evaluate the filler−filler interaction.20 The lower is the E′ value, the weaker is the filler−filler interaction, the bet | 2aee202f316c1765e64ec6b808f3b40f6fa31380e3b40d33b696ae6bdfef8f96 |
| PDF_PAGE:4 | The dynamic thermo-mechanical properties of the nano- composites were tested on a dynamic mechanical thermal analyzer (DMTA; DMA 1, Shanghai Mettler Toledo Instru- ments Co., Ltd., China) under the tension mode. The test condition included 0.1% strain, 10 Hz frequency, and 3 °C/ min heating rate in the temperature range of −60 to 80 °C. | 5f11a6a98b353615a9e77f325195e4b78ed79e25ad75da6c7493935b61f4909f |
| PDF_PAGE:7 | Figure 11(b) illustrates the loss factor (tan δ) dependence of the S-Si75-SSBR/NR and S-ESSBR12/ENR nanocomposites on strain amplitude. Filler−filler friction and filler−rubber interfacial friction contribute to the tan δ value.1 The tan δ at 7% strain is commonly used to evaluate the rolling resistance of the nanocomposites, which is expected to be lower for less vehicle fuel consumption.44 With the increase of ENR’s | 978ef7843b5a454cfbedad0f4464b7b8bd6b5fc4159b6744ca2e8c6181880dbd |
| PDF_PAGE:9 | The S-ESSBR12/ENR nanocomposites show higher tan δ than S−Si75−SSBR/NR nanocomposite, which can be ascribed to improved silica dispersion from weak filler network and strong interfacial interaction. The wet-skid resistance can be estimated by the tan δ at 0 °C,4 and all S-ESSBR12/ENR nano- composites have higher value than the S-Si75-SSBR/NR nanocomposite. Compared with the S-Si75-SSBR/NR nano- composite, the wet-skid resistance of the S-ESSBR12/ENR18 nanocomposite is enhanced by 118%. | baa9b24713d925d22130609c318c57d2d02cdd42aea43bf142bcf6b1f8d125e1 |
| PDF_PAGE:6 | Figure 7 shows the log DMT modulus of the S-ESSBR12/ ENR6 and S-ESSBR12/ENR24 nanocomposites from SiO2 to the rubber matrix along the black arrow. Three distinct modulus regions are seen from the curves. The rubber surrounding silica is the ESSBR phase in the S-ESSBR12/ ENR6 nanocomposite, while it is the ENR phase in the S- ESSBR12/ENR24 nanocomposite, proving the phase selectiv- ity distribution of silica for different ENR’s epoxidation degrees. | dc6679758807a4d396c8d95d08a72cfaff481dc8dbed6c8251d45c1f35547de1 |
| PDF_PAGE:8 | A decrease in the modulus of the S- ESSBR12/ENR24 nanocomposite results from the weakened filler−rubber interaction. In addition, it is worth noting that the M280 of the S-Si75-SSBR/NR nanocomposite is not the lowest, it can be ascribed to its high cross-linking density. RI is calculated by the ratio of M280 to M100 and indicates the reinforcing effect of the filler.14 The S-ESSBR12/ENR18 nanocomposite exhibits the highest RI value because of the strong filler−rubber interfacial interaction and the best filler dispersion. | 50d66998f9ff5ea29a5e330322eda2e9f30745aa6002912cb671360bc2446a69 |
| PDF_PAGE:8 | and the entrapped rubber increases the effective filler volume, leading to a higher M100.45 At 280% strain, the filler network is broken down, and M280 is mainly affected by the filler−rubber interaction.4,45 So M280 increases and then decreases with the increase of ENR’s epoxidation degree, and the S-ESSBR12/ ENR18 nanocomposite has a highest M280, ascribing to the increased filler−rubber interaction restricting the movement of molecular chains. A decrease in the modulus of the S- ESSBR12/ENR24 nanocomposite results from the weakened filler−rubber interaction. | 0c3bf582ef0ce4b905a93c1dd4d0f4fef81e4ae067088a48a5a50df9062d14f4 |
| PDF_PAGE:9 | Table 2. Tg and tan δ at 0 °C by DMTA Sample Tg (°C) tan δ (0 °C) S-ESSBR12/ENR6 5.0/−48.8 0.84 S-ESSBR12/ENR12 3.5/−45.4 0.95 S-ESSBR12/ENR18 2.8/−44.0 1.09 S-ESSBR12/ENR24 −2.7/* 1.04 S-Si75-SSBR/NR −10.8/* 0.50 ESSBR12/ENR18 nanocomposite, the Tg corresponding to ESSBR gradually decreases while the Tg corresponding to ENR gradually increases. The Tg shift of both phases toward each other indicates an improvement in the compatibility between the two phases.46 The Tg (5.0 °C) of the ESSBR phase in the S-ESSBR12/ENR6 nanocomposite is obviously higher than that of the S-ESSBR12 nanocomposite (2.3 °C), demonstrat- ing that more silica nanoparticles stay in the ESSBR phase due to stronger silica−ESSBR interaction. The ESSBR’s Tg in the S-ESSBR12/ENR12 and S-ESSBR12/ENR18 nanocomposites is still higher than that of the ESSBR12 nanocomposite, but gradually decreases, indicating that silica nanoparticles transfer from the ESSBR phase to the ENR phase because the increased ENR’s epoxidation degree enhances silica−ENR interaction. For the S-ESSBR12/ENR18 nanocomposite, the Tg of the ESSBR phase (2.8 °C) is close to that of the S- ESSBR12 nanocomposite, which suggests the distribution of silica is relatively uniform in the two phases. The S-ESSBR12/ ENR24 nanocomposite shows single Tg, indicating good compatibility. Compared with the Si75-SSBR/NR nano- composite (−10.8 °C), the higher Tg (−2.7 °C) of the S- ESSBR12/ENR24 nanocomposite can be ascribed to the stronger interfacial interaction between silica and epoxidized rubber. The peak height in the glass-transition zone results from the mobility of polymer chain segments.1 The improved silica dispersion allows more polymer chains to involve in the relaxation and the tan δ tends to be higher at low temperature.4 The S-ESSBR12/EN | e2881bc6311c4ed6f211540e86be7a3ab0d480a038c722f91973c3ca5e4a1628 |
| PDF_PAGE:6 | AFM images of (a) S-ESSBR12/ENR6, (b) S-ESSBR12/ENR12, (c) S-ESSBR12/ENR18, and (d) S-ESSBR12/ENR24 nanocomposites obtained from log DMT modulus. | 36495987e003cbbd030e951547f9bbd79278edb565de691bc271e717bb6370e5 |
| PDF_PAGE:11 | 2009, 309 (1−2), 89−94. (35) Zhang, X.; Regulation of Mechanical Properties of Diene Rubber Cured by Oxa-Michael Reaction via Manipulating Network Structure. | de465ff30dc53d6b4f2dc4740ff5069c5db3a98b2fbcde5f5766425ef536f609 |
| PDF_PAGE:4 | The static mechanical properties of the nanocomposites were measured by an electronic tensile testing machine (CMT4104, Shenzhen SANS Test Machine Co., Ltd., China) at room temperature at a tensile rate of 500 mm/ min following GB/T528−2009 standard. | 6bf4038fc7348a9ea0864ed46cc0181bff70c1231ac7ca454edc884b925e3f7d |
