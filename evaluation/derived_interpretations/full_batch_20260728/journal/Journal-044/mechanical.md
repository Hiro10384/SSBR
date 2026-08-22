---
schema_version: 1
visible_id: Journal-044
internal_id: 6a38dbe0-0e34-5ced-9a83-3c14edb59c16
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3ce1829af1afccb895770b0b466be23d9d9ca50a3c594f737299d6eec4c49a91
full_text_sha256: 633ee4081cb0cf9af3eccd2b09c984e13821c868692471407b44a7986b7b5687
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-044 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-044
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过烯烃复分解反应对溶液聚合SSBR进行改性，引入极性基团显著改善了二氧化硅分散性、结合胶含量及交联密度。改性后SSBR（M-SSBR）的拉伸强度提高38.9%，定伸应力降低，断裂伸长率大幅上升，硬度增加。硫化时间缩短54.5%，Payne效应降低60%，60℃下的tanδ降低约19%，表明滞后损失减少，滚动阻力指标优化。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸性能测试 | AI-7000 S拉力机, ASTM D412-06标准, 夹距速度500 mm/min | M01@PDF_PAGE:3 |
| 填料Payne效应测试 | RPA2000橡胶加工分析仪, 应变扫描0.1%至100% | M01@PDF_PAGE:3, M04@PDF_PAGE:8 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | SSBR | 14.9 ± 1 | MPa | - | M02@PDF_PAGE:7 |
| 拉伸强度 | M-SSBR | 20.7 ± 0.5 | MPa | 较SSBR提升38.9% | M02@PDF_PAGE:7, M09@PDF_PAGE:8 |
| 100%定伸应力 | SSBR | 4.1 ± 0.2 | MPa | - | M02@PDF_PAGE:7 |
| 100%定伸应力 | M-SSBR | 3.7 ± 0.2 | MPa | 较SSBR降低 | M02@PDF_PAGE:7 |
| 断裂伸长率 | SSBR | 255 ± 15 | % | - | M02@PDF_PAGE:7 |
| 断裂伸长率 | M-SSBR | 338 ± 10 | % | 较SSBR显著提升 | M02@PDF_PAGE:7 |
| 结合胶含量 | SSBR | 30.4 | % | - | M03@PDF_PAGE:6 |
| 结合胶含量 | M-SSBR | 48.7 | % | 较SSBR增加18.3个百分点 | M03@PDF_PAGE:6, M11@PDF_PAGE:1 |
| 硫化时间 | M-SSBR | 15.37 | min | 较SSBR缩短54.5% | M05@PDF_PAGE:5, M06@PDF_PAGE:6 |
| 60℃下损耗因子 | M-SSBR | - | - | 较SSBR降低最高19%(滚动阻力代理指标) | M08@PDF_PAGE:8, M09@PDF_PAGE:8 |

## 证据约束下的专业解释

- 极性基团引入增强了橡胶与二氧化硅的共价键合，削弱了填料对促进剂的吸附，从而提高交联密度并改善力学性能。 （M03@PDF_PAGE:6, M06@PDF_PAGE:6）
- 极性基团有效改善二氧化硅分散性，破坏填料网络，使Payne效应降低60%，表明滞后损失减少。 （M04@PDF_PAGE:8, M11@PDF_PAGE:1, M12@PDF_PAGE:1）
- 硅烷化反应减少二氧化硅团聚，加速硫化动力学并降低最低扭矩(ML)，提升加工流动性。 （M05@PDF_PAGE:5, M06@PDF_PAGE:6）
- 60℃下tanδ降低表明动态生热减少，该指标作为滚动阻力代理参数反映轮胎能效优化。 （M08@PDF_PAGE:8, M09@PDF_PAGE:8, M10@PDF_PAGE:8）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 部分原始数据对齐模糊（如SSBR硬度需推算）
- tanδ仅作为滚动阻力代理指标，非直接轮胎路试
- 仅基于单一配方体系评估，缺乏多变量正交实验
- 未提供全温区动态粘弹性定量对比数据
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Mechanical properties The modulus, tensile strength, and elongation at break of vulcanized rubber were researched by an AI-7000 S tensile tester(GoTech Testing Machines Inc.) according to ASTM D412-06 at a jaw separation speed of 500 mm/min. Payne effect The Payne effect of the compounds was measured by a rub- ber processing analyzer (RPA2000, Alpha, American) at Table 1 Formulation of the compounds Ingredients Function Loading (phr) Loading (phr) SSBR Matrix 100 0 M-SSBR Matrix 0 100 ZnO Activator 3 3 SA Activator 1 1 SiO2 Reinforcement 60 60 Si69 Coupling agent 7 0 4020NA antioxidant 1.5 1.5 PW antioxidant 1 1 S Crosslinking 1.5 1.5 CZ Promoter 1.5 1.5 D Promoter 1.5 1.5 | 38f40c48d77012fcee494271974afdd38f9eb6f4984389131d384c1a4fa4a2c8 |
| PDF_PAGE:7 | Table 4 Mechanical properties of the rubber compounds Sample Tensile strength (MPa) Modulus at 100% strain (MPa) SSBR 14.9 ± 1 4.1 ± 0.2 N/Aa) 255 ± 15 70 M-SSBR 20.7 ± 0.5 3.7 ± 0.2 17.5 ± 0.6 338 ± 10 79 Modulus at 300% strain (MPa) Elongation at Break (%) Hardness | 737a572fa3e0b76fbbd2ea88103304327373e60dfaa16d8b3d82a676d6cb8226 |
| PDF_PAGE:6 | Table 2 Bound rubber of rubber compounds Sample Mn Bound rubber SSBR 403,000 30.4% M-SSBR 275,000 48.7% of the rubber at the early stage of curing becomes better, which showed a positive effect on the rubber vulcanization of the rubber compounds. The ­MH-ML is usually used to indicate the cross-linking degree of rubber demonstrated the cross-linking density of the compounds increases as the rubber after modification. Vulcanized rubber will have better mechanical properties if it had a higher cross-linking degree [62]. | 13a71ec536f4829be04ec85582e5d39c77512355e9065caceeab4f7109efa131 |
| PDF_PAGE:8 | Table 5 Dynamic viscoelastic properties of the rubber compounds Payne effects of rubber compounds The Changes in the storage moduli of the silica-rubber com- pounds as shown in Fig. 4. Difference between the initial G’(0.1% strain) and final G’(100% strain) value is called the Payne effect. The storage modulus G’ value of the SSBR com- pounds is increased compared to that of the M-SSBR compounds at low strain. This strong enhancement in the SSBR case was mainly attributed to the surface of silica-containing hydrophilic silanol groups which have a very strong filler-filler interaction through hydrogen bonding by Van Der Waals force and produces large sizes agglomeration of silica. Under mild strain, there is no harm to the filler network which contributes significantly to the storage modulus as a “hard phase”. According to the increase of the strain, the G’values of compounds rapidly decreased, with the G’ values becoming more similar to each other at a rate of 100%. In particular, the filler network has been broken at high strain, hydrodynamic effect and filler polymer interfaction will predomi- nate which storage modulus is no longer strain-dependent and is relatively stable. We also find that the ∆G’ of the M-SSBR compounds exhibits lower than that of the SSBR compounds owing to the improved silica dispersibility, just 40% of the lat- ter. Furthermore, the loss factor(tanδ) of the rubber compounds depending on the strain as shown in Fig. 5. The loss factor of rub- ber compounds increased steadily with an increase in the strain, and the SSBR compounds show values greater than M-SSBR compounds. This phenomenon occurred due to the increased friction between the rubber chains and the fillers with large defor- mation. Specifically, with the increase of strain, filler netwo | e4ea9f571509d209d9b4efba2bb622af1b705c90123a91c6a6211d33d1d1a7c9 |
| PDF_PAGE:5 | Page 5 of 9 90 Cure characteristics Bound rubber influences the properties of a filled rubber compound such as green strength, viscosity, and vulcani- zation characteristics. As shown in Fig. 3, the vulcani- zation curves show that M-SSBR vulcanizes faster than SSBR, and the ­MH was higher than before modifica- tion. The hydroxyl group on the surface of silica has the function of delaying vulcanization. Due to the silylation reaction between the silyloxy group of M-SSBR and the hydroxyl group of silica, the reduction of silica aggre- gates will help to hence accelerate vulcanization speed and reduce vulcanization time. As shown in Table 3, one can note that, for SSBR, the vulcanization process was yet not completed in 30 min, while the process was completed 1 3 | b6baeca2be5a0043776f9f50c84f2404ff9295b78394a61834e36530b4a7828c |
| PDF_PAGE:6 | Fig. 1 1H NMR of rubber compounds in 15.37 min for M-SSBR, and the time was reduced by 54.5%, this had a positive impact on the efficiency of the rubber vulcanization production process. At the prelimi- nary phase, the sample enters the rheometer chamber and is heated under pressure, the viscosity initially dropping, and the torque exerted on the rotor decreases. The lowest torque is usually labeled as ­ML and it is usually intended as processing properties of rubber vulcanization. The ­ML of M-SSBR is significantly reduced, and the flowability The mechanical properties of the vulcanized rubber are listed in Table 4. However, because silica has a hydrophilic group, it does not mix well with rubber, resulting in some agglomeration phenomena in silica-rubber compounds. This silica aggregation reduces the mechanical proper- ties of the vulcanized rubber. Tensile strength, ­M300%, and Elongation at break also increase because the siloxane of rubber after motivation with hydroxyl produces more covalent bonding, weakening the ability of silica to adsorb vulcanization accelerator, thereby increasing the crosslink density of the silica-rubber compounds. The hardness of the rubber is increased in the presence of the polar group which shoreA value of SSBR is decreased by 9 compared to that of M-SSBR. | 5bbc157d371440f2eea8a984b5fbf59ada1fdb73b0ae9d416a50abf822f716ca |
| PDF_PAGE:3 | The glass transition temperature(Tg) and dynamic viscoe- lasticity of vulcanized rubber were measured by dynamic mechanical analyzer (Q800, TA, American). The condition of temperature sweep were set from − 50℃ to 100℃ with a heating rate of 3℃ ­min−1 under nitrogen atmosphere along with 10 Hz frequency. | 2c08372040c0f10f8376a5e5d38f2af81aeeece645b7962c67007e803ae92306 |
| PDF_PAGE:8 | However, SSBR after modifi- cation shows favorable results in terms of the rolling resistance index(tanδ at 60℃). These results exhibit that polar groups on rubber molecular chains improve the silica dispersion in the composites so that silica is present in them as small particles, which results in lowering the loss modulus value by reducing the hysteresis effect. The value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. | 0425112eba88354a4d4a1a20503978ebed8f90d912ec39a764d62d31f8fa4054 |
| PDF_PAGE:8 | The rubber after modifi- cation composites containing silica as a filler material show a remarkable improvement in their mechanical properties, dynamic viscoelastic properties. The tensile strength increased 38.9% and the value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. These improvements were attributed to the uniform dispersion of silica, siloxane enhanced interfa- cial bonding between the matrix and silica. | facf3420cac8180c52413e5f003f663d1572beb8f79a580d6e6256328d60355a |
| PDF_PAGE:8 | The tensile strength increased 38.9% and the value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. These improvements were attributed to the uniform dispersion of silica, siloxane enhanced interfa- cial bonding between the matrix and silica. The incorporation of polar groups also greatly improved the storage modulus via the evolution of the filler network and the creation of a crossing network in the composites. | f69bd0696202535543944a7f665445c8fc1d6779253bae75d40f458e18a66319 |
| PDF_PAGE:1 | The modified rubber /silica composites were compared with the compositions where silane coupling agent was separately added in rubber before modification during mixing. Bound rubber content increased 18.3% demonstrated strong polymer-filler interaction after modification of the rubber. Payne effect was measured by rubber process analyzer, which decreased 60% compared with silica/rubber composites before modification showed that polar groups of rubber after modification improved the dispersity of silica effectively. | d77b124edb31428ca28eb42963a3bfa09afebce0116306f6d86c64679e8981fb |
| PDF_PAGE:1 | Bound rubber content increased 18.3% demonstrated strong polymer-filler interaction after modification of the rubber. Payne effect was measured by rubber process analyzer, which decreased 60% compared with silica/rubber composites before modification showed that polar groups of rubber after modification improved the dispersity of silica effectively. In addition, with the agglomeration of silica was reduced which help to accelerate the cure rate and improve the cross-link density in sulfur-cured system. | c53ccc60a1f30e128f5354da447b308f8c7bc3a856f9ca093e28da51750692a8 |
