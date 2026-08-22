---
schema_version: 1
visible_id: Journal-028
internal_id: d5e88fc0-081a-5e5d-985a-d1377a1ddbca
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3b4972092507ee44afd66e613472d86360c37abfa6ac08a1c1f58dea3cf90b74
full_text_sha256: b9cec9e1d4232966cdb8f00d32ff8c21debacf9290814a553c33e5a21f301692
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-028 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-028
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

饱和脂肪酸苄酯增塑剂降低模量且随链长增加而下降；不饱和油酸苄酯因交联密度最低，拉伸、撕裂强度和断裂伸长率优于标准TDAE。填料分散性改善导致Payne效应减弱。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与撕裂测试 | 哑铃型试样(75 mm × 4 mm × 2 mm)与未切口角形试样，依据ISO 37:1994和ISO 34-3:1994 | M03@PDF_PAGE:3 |
| Payne效应测试 | RPA2000应变扫描，频率60 cpm，应变范围0至400%，温度100 C | M05@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | 12-0 | 13.3 | MPa | - | M01@PDF_PAGE:8 |
| 100%定伸应力 | 12-0 | 2.18 | MPa | - | M01@PDF_PAGE:8 |
| 300%定伸应力 | 12-0 | 8.71 | MPa | - | M01@PDF_PAGE:8 |
| 断裂伸长率 | 12-0 | 380 | % | - | M01@PDF_PAGE:8 |
| 撕裂强度 | 12-0 | 46 | kN/m | - | M01@PDF_PAGE:8 |
| 硬度 | 12-0 | 62 | Shore A | - | M01@PDF_PAGE:8 |
| 拉伸强度 | 18-1 | 17.0 | MPa | 高于标准TDAE | M01@PDF_PAGE:8 |
| 断裂伸长率 | 18-1 | 585 | % | 明显高于标准TDAE | M01@PDF_PAGE:8 |
| Payne效应 | 所有增塑样品 | - | - | 储能模量随应变下降较标准更缓慢，效应减弱 | M07@PDF_PAGE:5 |

## 证据约束下的专业解释

- 较低交联密度有利于橡胶链排列取向并降低应力集中，从而提升拉伸、撕裂强度和伸长率。饱和酯因交联密度较高导致力学性能劣于TDAE，而不饱和油酸苄酯表现最佳。Payne效应减弱表明填料分散性改善。 （M06@PDF_PAGE:8, M08@PDF_PAGE:8）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 交联密度为推论值而非直接测量结果。力学测试仅限静态指标，未评估动态轮胎相关性能。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | TABLE 5 Mechanical properties of the silica-filled SSRB/BR vulcanizates Tensile strength (MPa) 100% modulus (MPa) 300% modulus (MPa) Samples 12-0 13.3 2.18 8.71 380 46 62 14-0 13.9 2.03 8.21 426 49 62 16-0 14.7 2.05 8.17 459 51 62 18-0 15.3 1.95 8.18 458 54 62 18-1 17.0 1.68 6.12 585 56 60 TDAE 16.9 1.88 8.37 444 55 60 Abbreviations: SSBR/BR, solution-polymerized styrene-butadiene rubber/butadiene rubber; TDAE, treated distillate aromatic extract. Elongation at break (%) Tear strength (kN/m) Hardness (shore A) | 3833f7d8a0b86e770f6d0e4e0faf66575ff7452d8d44bbbfa9fa4c5d1819c754 |
| PDF_PAGE:8 | 3.7 \| Mechanical properties of silica- filled SSBR/BR vulcanizates Mechanical properties of the vulcanizates are summa- rized in Table 5. For composites plasticized with satu- rated esters, the 100% modulus and 300% modulus decrease with increasing aliphatic hydrocarbon chain ΔHc* (KJ/mol) ΔHc/φ (KJ/mol) | 58fa71bf2732ef086f30a85e27353c57e381eacfbcbdf91a3f4c501e1d8c4897 |
| PDF_PAGE:3 | Modulus, tensile strength, elongation at break, and tear strength were determined using a tensile tester (UT-2080; Youken Polytron Technologies Inc. China) according to ISO 37:1994 and ISO 34-3:1994 using dumb-bell-shaped specimens (75 mm × 4 mm × 2 mm) and unnicked angle specimens cut from the vulcanized rubber sheets, respectively. | d1704ad50f7c95078de52a68e5749553aaecc0606e8c20e421a9c4e9738e7b2c |
| PDF_PAGE:3 | A 5 g of uncured sample was placed on the moving die rheometer at 160 C, and the generated tor- que against time was measured. Hardness of SSBR/BR vulcanizates was measured by XY-1 type rubber hard- ness tester according to ISO 868:2003. Modulus, tensile strength, elongation at break, and tear strength were determined using a tensile tester (UT-2080; | 63b0d1429d256cf47cd15bd235008ef83f00353fe516d6664f8f9d1f758dc94e |
| PDF_PAGE:4 | Strain sweep was measured to reflect the Payne effect of uncured rubber composites by rubber processing anal- ysis (RPA2000; Alpha Technologies , Hudson, Ohio ) under the frequency of 60 cpm over the strain range from 0 to 400% at 100 C. 3 \| RESULTS AND DISCUSSION rings. Signal at 5.34 ppm (peak e) in benzyl oleate is assigned to protons in CH CH. The chemical shifts at around 5.04 ppm (peak b) correspond to the CH2 OOC , indicating the ester formation between fatty acid and benzyl alcohol. These results are in accor- dance with the FTIR experiments, showing the successful preparation of fatty acid benzyl esters in high purity. Yields are above 97% (Table 2). | 08cfa4d5b2f46f76f12d408635362dfc85924b0145b2686d84df0229c06af206 |
| PDF_PAGE:8 | Their tensile strength, tear strength, and elonga- tion at break increase with the decrease of cross-linking density, since relatively lower cross-linking density is favorable for the arrangement and orientation of rubber chains and reducing stress concentration.[42] Compared with TDAE, saturated fatty acid benzyl eaters deteriorate the tensile strength and elongation at break of the com- posites probably due to their higher cross-linking densi- ties. The vulcanizate plasticized with benzyl oleate, which has the lowest cross-linking density, shows slightly higher tear and tensile strength than the standard, while its elongation at break is obviously enhanced. | 5ac1c436531a5018cc7a3d3ec16bcf4967baf15d0f00c9226f8380c0b3acde90 |
| PDF_PAGE:5 | TABLE 2 Physico-chemical properties of the fatty acid benzyl esters Fatty acid benzyl ester Melting point ( C) Iodine value (g I2/100 g) 12-0 −2.0 0 191.2 98 201.3 14-0 12.3 0 166.8 98 208.6 16-0 23.8 0 163.7 98 224.1 18-0 29.8 0 153.7 97 240.2 18-1 −8.6 96 151.5 97 214.9 3.3 \| Payne effect in the silica-filled SSBR/BR composites Dispersion of silica in the composites, which corresponds to the mechanical and dynamic properties of the final products, could be manifested by the so-called Payne effect that infers the decline of the viscoelastic storage Saponification value (g KOH/100 g) Yield of fatty acid benzyl ester (%) Boiling point ( C) modulus with the increased amplitude of the applied strain attributed to the reduced obstruction on molecular motion.[35-37] In Figure 5, the storage modulus of the composites plasticized with fatty acid benzyl esters decreases less rapidly with increasing amplitude of the applied strain than that of the standard, indicating that the Payne effect are all weaker than that of the standard. | 342debf74e8bfcc561e63531cdaa56d385f19fae08f264270317c7afb3fa7d1e |
| PDF_PAGE:8 | TABLE 4 Compatibility of the fatty acid benzyl esters with the vulcanizates ΔHc* (KJ/mol) ΔHc/φ (KJ/mol) Crystallinity in vulcanizate (%) Samples 12-0 36.0 0 0 14-0 41.7 24.8 59 16-0 53.1 39.7 74.7 18-0 57.0 42.4 74.5 18-1 2.7 0 0 4 \| CONCLUSIONS In this work, fatty acid benzyl esters were synthesized from fatty acids and benzyl alcohol in high yield, and then applied as bio-based plasticizers in silica-filled SSBR/BR composites. The fatty acid benzyl esters improved the mixing torque, Mooney viscosity, filler dis- persion, and processing properties of the composites when compared with TDAE. They also extended the scorch time and shortened the cure time of the compos- ites. However, all the saturated esters deteriorated the mechanical properties of the vulcanizates, while the unsaturated ester, benzyl oleate, slightly improved the tensile and tear strength of the vulcanizate with obvi- ously enhanced elongation at break compared with the standard. Benzyl laurate with suitable hydrocarbon chain length and benzyl oleate with a carbon-carbon double bone showed better compatibility with the rubber matrix, which leaded to lower Tg of the corresponding vulcani- zates, indicating their comparatively improved plasticiz- ing ability. Since the vegetable oils are mixtures of fatty acid esters, this work can shine some lights on vegetable | 8d03fbc061e812d71a14f17daca4226879107fffdc52f9fefcda414d14ae8553 |
| PDF_PAGE:3 | Dynamic mechanical analysis (DMA 242C; NETZCH, Germany) was used to measure the dynamic mechanical properties of the silica-filled SSBR/BR vulcanizates. The linear sweep from −100 C to 80 C of the vulcanizate was carried out at a frequency of 10 Hz and a heating rate of 3 C/min. | 934df1a11a1dc9159ca30a44d5839060c280fd476eb35f0acba736996c03df8e |
| PDF_PAGE:2 | Norbornylized soybean oil improves the fatigue life and the rolling resistance of SSBR.[29] Palm oil shows the compara- ble processing properties, polymer-filler interaction, filler dispersion, and mechanical properties of the EPDM com- pounds in contrast to petro-based paraffin oil.[30] Benzyl esters from coconut oil, palm oil, and soybean oil have been demonstrated to be effective processing oils.[31-34] Further- more, benzyl ester oils show similar carbon black dispersion in SSBR compounds compared with the mineral oils. | bbb627c59bd158e06148e9ddb29d1d16f39a3e008d8087e694b436db7eed469f |
| PDF_PAGE:7 | The loss tangent (tanδ) around glass transition region gradually decreases as the increase of hydrocarbon chain length of the saturated esters. Saturated plasticizers with longer aliphatic hydrocarbon chain, that is benzyl myristate, benzyl palmitate and benzyl stearate, cannot even uni- formly dissolve in the composites in case of crystallization taking place at low temperature, let alone improving the mobility of the rubber chains. The corresponding vulcani- zates therefore display higher Tg and lower tanδ. | 5ed43c652e1ee7f693cf514352bffb4914e53e53053925d1df221ff7034ef65f |
| PDF_PAGE:1 | segment movement.[9-10] They are also called processing oils.[11] Plasticizers improve physical and mechanical properties of the rubber compounds, such as lower glass transition temperatures (Tg), reduced hardness, and enhanced elongation. High aromatic oils were traditional plasticizers in rubber composites because of their good compatibility with rubbers and low cost.[12] However, the Swedish National Chemical Inspectorate (KEMI) pointed out that they showed harmful effects on human being and environment due to high content of polycyclic aro- matic hydrocarbons (PAH). | f0f115710ce387a1ec46fdab535851f121ecf95d9c4a3523786aabb6a95b5ffd |
