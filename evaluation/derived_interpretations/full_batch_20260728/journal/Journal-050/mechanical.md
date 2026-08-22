---
schema_version: 1
visible_id: Journal-050
internal_id: f9f34f16-805d-52b5-9733-22d557848958
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 349ad473eafabf7f5d9cf0b18ab3cdf0d5c5f47c503823e855375e2bb32b5c30
full_text_sha256: 97f6d57d427a1c8a371331ccd9ec30ef85b392c1ee9678b3d3a3b51b29f50352
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-050 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-050
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

三乙氧基硅烷功能化SSBR（FSSBR）显著改善了二氧化硅分散性与填料-橡胶界面相互作用，使FSSBR10/二氧化硅纳米复合材料在湿地抓地力、滚动阻力、生热及耐磨性方面均优于未功能化的SSBR/二氧化硅体系。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械热分析 | 0°C下测定tan δ | M01@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 0°C下的tan δ | FSSBR10/silica vs SSBR/silica | 88% | % | FSSBR10/silica较SSBR/silica增加88% | M01@PDF_PAGE:7 |
| 7%应变下的tan δ | FSSBR10/silica vs SSBR/silica | 30.6% | % | FSSBR10/silica较SSBR/silica降低30.6% | M05@PDF_PAGE:6 |
| 结合胶含量 (BRC) | SSBR/silica, FSSBR5/silica, FSSBR7.5/silica, FSSBR10/silica | 2.0, 1.9, 1.8, 1.6 | - | 随TES摩尔百分比增加而上升 | M02@PDF_PAGE:4 |
| 交联密度 | SSBR/silica, FSSBR5/silica, FSSBR7.5/silica, FSSBR10/silica | 35.7, 37.7, 38.2, 40.9 | - | 随TES摩尔百分比增加而上升 | M02@PDF_PAGE:4 |
| 焦烧时间 (t10) | SSBR/silica | 最短 | - | 初始2分钟内模量增长率最高，导致t10最短 | M04@PDF_PAGE:5 |
| 生热量 | FSSBR10/silica vs SSBR/silica | 38.0% | % | FSSBR10/silica较SSBR/silica降低38.0% | M06@PDF_PAGE:7 |
| 阿克隆磨耗 | FSSBR10/silica vs SSBR/silica | 35.6% | % | FSSBR10/silica较SSBR/silica减少35.6% | M06@PDF_PAGE:7 |
| Payne效应 (ΔG′) | 纳米复合材料 | 最小应变下G′0与最大应变下G′的差值 | - | 量化填料网络破坏程度 | M07@PDF_PAGE:6 |

## 证据约束下的专业解释

- 二氧化硅分散性改善减少了橡胶链在填料团聚体中的包埋，使更多链参与松弛过程，从而提升tan δ峰值。 （M01@PDF_PAGE:7）
- TES摩尔百分比增加抑制了二氧化硅絮凝，提高了结合胶含量与交联密度，强化了填料-橡胶网络。 （M06@PDF_PAGE:7）
- 7%应变下的tan δ作为滚动阻力的代理指标，其降低表明填料-填料/填料-橡胶内摩擦减小，有助于降低油耗与CO2排放。 （M03@PDF_PAGE:6, M05@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ仅作为湿地抓地力和滚动阻力的代理指标，未提供直接轮胎测试数据
- 表1列标题未完全明确，部分参数对应关系需结合上下文推断
- 硫化参数除t10和模量导数外未详细报告
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | Improved dispersion of silica re- duces the entrapment of rubber chains within filler clusters, en- abling more chains to participate in the relaxation process, which leads to an increase in the tan δ peak [51, 57, 58]. At 0°C, tan δ is associated with the wet-­skid resistance of tires, which is crucial for driving safety, and a higher tan δ value correlates with im- proved wet-­skid resistance [59–61]. The tan δ at 0°C of FSSBR10/ silica nanocomposite increases by 88% compared to SSBR/silica, demonstrating superior wet-­skid resistance. | aeb5954a7a461f43ebc3e16df4d4aef76496e6c2c687e85c372dbb43ad293809 |
| PDF_PAGE:4 | FIGURE 4 \| (a) BRC of compounds, (b) crosslinking density of nanocomposites. FIGURE 5 \| (a) Curing curves of the compounds, (b) first derivative of the storage modulus. TABLE 1 \| Curing parameters of the nanocomposites. SSBR/silica 2.0 21.0 19.0 2.7 35.7 FSSBR5/silica 1.9 20.0 18.1 4.8 37.7 FSSBR7.5/silica 1.8 16.6 14.8 5.6 38.2 FSSBR10/silica 1.6 13.4 11.8 7.1 40.9 | 72bdd5e7b4f65da39499fc694d2606730a1d44422b010ab8275869f4ad580c6e |
| PDF_PAGE:6 | As strain increases, the filler networks begin to be broken down, and both filler-­filler and filler-­rubber frictions become the dominant sources of internal friction, leading to a rise in tan δ [7, 18, 50, 51]. Large filler ag- gregates and weak interfacial interactions in SSBR/silica nano- composite promote a pronounced strain-­dependence increase in tan δ. Tan δ at 7% strain serves as a quantitative indicator of roll- ing resistance in tire performance evaluation [52]. | 8f607bc8eb49d4bbe0f5cfc68d55ee6dfaa46cb3bd18702f2dadd94b97272052 |
| PDF_PAGE:5 | Figure 5b depicts the first derivatives of the storage modulus, which correspond to the rate of modulus increase. Scorch time (t10) corresponds to the time required for attaining 10% of the maximum torque. The SSBR/silica compound exhibits the highest increase rate of mod- ulus during the initial 2 min, resulting in the shortest t10 [44]. | a30d39f21e3a5657818fef4d86b80507938bec26e66dd0046e69863af79508f8 |
| PDF_PAGE:6 | Tan δ at 7% strain serves as a quantitative indicator of roll- ing resistance in tire performance evaluation [52]. Reduced roll- ing resistance leads to lower fuel consumption and decreased CO2 emissions [53, 54]. The FSSBR10/silica nanocomposite demonstrates the lowest rolling resistance, with a reduction of 30.6% compared to the SSBR/silica nanocomposite. | 43c60eba269dae9ebeca8a5f60f50c2019171b62146f6dda2b065ede70b52151 |
| PDF_PAGE:7 | This interaction facilitates improved dispersion of silica, with isolated silica nanoparti- cles exhibiting a size of less than 40 nm in the FSSBR10/silica nanocomposite. As the molar percentage of TES increases, the bound rubber content (BRC) and crosslinking density of the FSSBR/silica nanocomposites increase, the silica floccu- lation is suppressed, thereby enhancing overall performance. Compared to SSBR/silica nanocomposite, the FSSBR10/silica nanocomposite demonstrates a 30.6% reduction in rolling re- sistance, a 38.0% decrease in heat build-­up, and a 35.6% reduc- tion in Akron abrasion. | 68eaa3ba16702a3cd6c7e0cacdfb9517d4fc22ac2124b71009f1d4febdf42caf |
| PDF_PAGE:6 | The modulus of a compound represents a combination of the polymer network, filler-­filler network, and filler–rubber inter- action [3]. The “Payne effect” [48] describes the reduction in storage modulus (G′) with increasing strain amplitude. This phenomenon is quantified as the difference (ΔG′) between the storage modulus at minimal strain (G′0) and its value at max- imum strain. | 57dc3531bf890ce6d9ef331d86f6a68c1237b7a1eb548fbdea6399afe3d7618b |
| PDF_PAGE:9 | Liu, et al., “Understanding the Reinforcement Effect of Fumed Silica on Silicone Rubber: Bound Rubber and Its Entan- glement Network,” Macromolecules 56, no. 1 (2023): 323–334, https://​ doi.​org/​10.​1021/​acs.​macro​mol.​2c01969. | fce35f21d44d687cfd87559481acae4a068fb385705f29bb5fb7f1f30fdefd57 |
| PDF_PAGE:9 | Payne and R. Whittaker, “Low Strain Dynamic Properties of Filled Rubbers,” Rubber Chemistry and Technology 44, no. 2 (1971): 440–478, https://​doi.​org/​10.​5254/1.​3547375. | 51caf352dd000f926719b67db8344a9b6664d77f258bde853873b240e3f492b0 |
| PDF_PAGE:9 | Bagheri, and M. Hesami, “Comparison of Cure Characteristics and Mechanical Properties of Nano and Micro Silica-­ Filled CSM Elastomers,” Journal of Applied Polymer Science 132, no. 42 (2015): 42668, https://​doi.​org/​10.​1002/​app.​42668​. | 0f20c0f396f1e2f5d8dac02a95596e7a3456d5c12e51bfaaeae0d6d9be41aab4 |
| PDF_PAGE:9 | He, et al., “Facile Strategies for Green Tire Tread With Enhanced Filler-­Matrix Interfacial Interactions and Dy- namic Mechanical Properties,” Composites Science and Technology 203 (2021): 108601, https://​doi.​org/​10.​1016/j.​comps​citech.​2020.​108601. | 3b39e0f2e17d7e8cb4d764f90ad8b050be64507a243bb9867de28ca481e05089 |
| PDF_PAGE:10 | Chen, “Effect of Microstructural Dam- age on the Mechanical Properties of Silica Nanoparticle-­Reinforced Sil- icone Rubber Composites,” Engineering Fracture Mechanics 235 (2020): 107195, https://​doi.​org/​10.​1016/j.​engfr​acmech.​2020.​107195. | e227cc7490393b6c5f3819eca4565d2d0b61882acc274485745db67c0736307c |
