---
schema_version: 1
visible_id: Journal-066
internal_id: db9d2949-a5f5-5046-919a-54626b57b0ca
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 4c4aed5945942506c08d4a20c4ba12e9908b9f7536ee48015a6e5c43d2d505a6
full_text_sha256: f495eb97e2eedd66ff7d4ecd38507ac44f568a9d139c9f8b415b366e4332ea77
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-066 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-066
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

基于分子动力学模拟研究弹性体与树脂的力学参数、界面剪切行为及相容性。通过小应变计算杨氏模量等参数，利用拉出过程分析界面相互作用，并结合溶解度参数与相互作用参数R评估F-SSBR和充油SSBR与不同树脂的相容性顺序。模拟力学参数主要用于定性优化，热力学与相容性趋势与实验结果基本一致。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 小应变分子动力学模拟 | 对模拟晶胞施加小应变，进行充分能量最小化，利用应力与应变张量计算杨氏模量E、体积模量B、剪切模量G和泊松比y | M01@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 5#树脂溶解度参数随链数变化 | 5# resin | Chain 5: 18.77; Chain 10: 19.25; Chain 20: 19.01; Chain 30: 18.88; Chain 40: 18.82 | (J cm-3)0.5 | 随链数增加先升后降，在链数为10时达到峰值 | M02@PDF_PAGE:9 |
| 5#树脂构建密度与平衡密度 | 5# resin | Construction: 1.0; Equilibrium: 1.010, 1.013, 1.009, 1.009, 1.010 | g cm-3 | 对应链数5至40的平衡密度略高于恒定的构建密度 | M02@PDF_PAGE:9 |
| 树脂与F-SSBR相容性顺序 | F-SSBR/resin blends | 1# ± 4# > 2# > 5# > 3# | - | 1#与4#相容性最佳且相当，3#最差 | M03@PDF_PAGE:10 |
| 树脂与充油SSBR相容性顺序 | Oil sucked SSBR/resin blends | 1# > 4# > 2# ± 5# > 3# | - | 1#相容性最好，2#与5#相当，3#最差 | M03@PDF_PAGE:10 |

## 证据约束下的专业解释

- 模拟计算的力学参数尚未与实验结果进行定量对比，仅用于在模拟体系内定性决定最优结果。 （M01@PDF_PAGE:2）
- 模拟得到的相容性顺序与实验结果基本一致（除2#与5#树脂顺序外），由于实验测试高度依赖溶剂性质而模拟聚焦于聚合物本身特性，推断分子动力学模拟的相容性顺序更可靠。 （M03@PDF_PAGE:10）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 模拟力学参数缺乏与实验数据的定量对比，仅适用于模拟体系内的定性优化。
- 实验相容性测试高度依赖于所用溶剂的物理化学性质。
- 溶解度参数计算依赖于特定力场（COMPASS）及经验公式，未考虑所有非键相互作用的复杂修正。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | The most commonly used method to simulate the Young's modulus E, bulk modulus B, shear modulus G, and Poisson ratio y of polymers is to rst apply a small strain to the simu- lation cell, then carry out enough minimization, and nally with the obtained stress and strain tensors, these four mechanical parameters can be calculated. Another approach to investigate the shear properties is to perform a pull-out process and by recording the force distribution, interfacial shear stress, and deformation morphology, the interfacial interaction can also be easily studied. One thing that needs to be claried is that the simulated mechanical properties have not yet been quantita- tively compared with experimental results, which means that these mechanical parameters can only be used to qualitatively decide the most optimum results within simulative systems.6–10 | 9ad0dce4d6c5c17afc28553717320672499c21eace080a36bb44f0457c879262 |
| PDF_PAGE:9 | Table 9 Simulated solubility parameters of 5# resin with the increase of chain number d-simu/ (J cm-3)0.5 Construction density/(g cm-3) Equilibrium density/(g cm-3) Chain number 5 1.0 1.010 18.77 10 1.0 1.013 19.25 20 1.0 1.009 19.01 30 1.0 1.009 18.88 40 1.0 1.010 18.82 understand: solubility parameter represents the square root value of cohesive energy density (CED); when the distance between molecules becomes farther, the macroscopic density and CED value will drop accordingly. Hildebrand also put forward an empirical expression which is more convenient in real use: DHmix z ðdT;A dT;BÞ2Øð1 ØÞ (9) Comparing eqn (8) and (9), we can obtain a formula repre- senting the parameter c which plays a signicant role in mixing: c z V0 kTðdT;A dT;BÞ2 z V0 ðdD;A dD;BÞ2 þ ðdP;A dP;BÞ2 kT þ ðdH;A dH;BÞ2i (10) As mentioned before, in COMPASS force eld, the non- bonding interaction includes the van der Waals force energy Evdw and the electrostatic force energy Eele, then the CED can be represented as: | 25fbf6068c6bd17dedd9428beaec74e9a4650234f1774e920dfceb0ccbf7a681 |
| PDF_PAGE:10 | The smaller the R value, the more compatible will be the two components. The total solubility parameter dtol, van der Waals component dvdw, and electrostatic component dele of the two rubbers and ve resins are listed in Table 10, and the R values between resins and rubbers are also illustrated in Fig. 9. According to these results, we nd that the compatibility order of resins with F-SSBR is: 1# ± 4# > 2# > 5# > 3#, and the compatibility order of resins with oil sucked SSBR is: 1# > 4# > 2# ± 5# > 3#. Comparing the simulative results with experimental ones, we nd these two compatibility orders are in good agreement except for the order of the 2# resin and 5# resin. Considering the fact that the experi- mental test depends highly on the properties of solvents, while the simulative calculation focuses on the nature of the polymers themselves. Therefore, we infer that the compatibility order ob- tained from molecular dynamics simulation is more reliable. Here we also point out that there exists a relatively large diﬀerence between simulative absolute solubility parameters and 3.5. Non-bond interactions between resin chains and rubber units To further understand which repeating unit on a rubber chain has the strongest interaction with resins, we nd the elementary units that make up the rubber chain and then build a series of simulation cells to study the interaction between those resin chains and rubber units. The four elementary units of rubber chain are illustrated in Fig. 10. In all simulation cells, a single resin chain and a certain number of rubber units with the same | 7157c79d5323f493c61b7497e65024cc8f2721645d7f8f8966df6f378335800a |
| PDF_PAGE:2 | The simulation results always show great consistency with experimental ones.6,11 Here, we indicate that nearly all atomistic molecular simulations mentioned above were carried out by Materials Studio on account of the fact that precise atomistic force eld parameters are diﬃcult to nd and using other soware to compute all-atom systems will require much more time and eﬀort. explored a novel approach to generate atomistic models of cross-linked phenolic resin with LAMMPS (large scale atomic molecular massively parallel simulator) soware and the resulting glass transition temperature, thermal conductivity, coeﬃcient of thermal expansion, and elastic modulus are in good agreement with experimental values.12 By using multi-scale simulations with LAMMPS soware, Gokhan Kacar et al. found similar results.13 According to previous studies, there are two methods to get the glass transition temperatures of polymers: one is to | e167fc1cdb3a42b069b941240d7a7e70578769a249978b4f04fcaa41a7a4f0d8 |
| PDF_PAGE:2 | the other is by tting the non-bond energy (Enon-bond)–T curve. The Tg results obtained from both means t well with the experimental data.7,14,15 From the elaboration above, we found that diﬀerent from mechanical properties, thermal properties calculated from the simulation are well in line with experimental ones. | d4c1b0aad811cccead8d942d85f5e9bfeab8b56ce0f4c026f67691551e4da885 |
| PDF_PAGE:2 | During the past few years, Materials Studio has been widely used in the polymer materials eld and many atomistic molecular dynamics simulations have been carried out to study cross-linked epoxy resin systems and nanoparticle lled rubber composites. There are four aspects that researchers mainly focus on: mechanical properties and thermal properties of a polymer, diﬀusion behavior of gas in a polymer matrix, and compatibility between blend components. Apart from those studies, previous researchers used one structure parameter, radial distribution function (RDF), to characterize a great many properties and the obtained ndings are satisfying.4–6 In addi- tion, Materials Studio can perform some quantum-mechanical simulations, which contributes greatly to the judgment of reactivity between diﬀerent reactants. | b1543c5a29f90cae310b3ee47f5c77d1fca62165d8cf0065d3ec8b3198703766 |
| PDF_PAGE:4 | 2 Construction process of the F-SSBR/2# resin cell. Pink and gray atoms stand for carbon and hydrogen, respectively. | 14b39b6e6a031704eba4391b95fe11ddb3423e321d6c40c2f97f65cfe8d4336c |
| PDF_PAGE:5 | where hsp, hr, k0, and b stand for specic viscosity, relative viscosity, Huggins parameter, and Kraemer parameter, respec- tively. For one specic polymer, at a certain temperature and a determined concentration, both k0 and b are constants. | f8591671117bc515f4f1bd8f7d30abd167bb9fd52a02dfcc3351dddf8f6ea215 |
