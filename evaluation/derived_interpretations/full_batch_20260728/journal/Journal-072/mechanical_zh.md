---
schema_version: 1
visible_id: Journal-072
internal_id: a1bebf23-eaa8-541e-bedf-d2eb4f496fc1
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 61e58b2fa87c99148b47f8eb99e108c4c2f8e770264c8f1a277701019e0730f3
full_text_sha256: f8b2c0e3e496c0d347bc7df55c9d17b938ad745ee61fcfb2cf6a4f0fef298e5d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-072 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-072
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

鎓盐接枝聚合物（MR）的引入显著提升了二氧化硅填充SSBR复合材料的力学性能，通过氢键作用抑制填料网络并增强界面相互作用。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | Gotech-AI7000S仪器，遵循ISO 37-2005标准 | M01@PDF_PAGE:2, M08@PDF_PAGE:2 |
| 动态机械分析 | TA DMA Q800仪器，拉伸模式，频率3 Hz，升温速率3 °C/min | M01@PDF_PAGE:2, M03@PDF_PAGE:2, M08@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 模量变化（MR-10 vs MR-0） | MR-10 / MR-0 | +214% | % | 与对照样品相比逐渐增加 | M06@PDF_PAGE:4 |
| 模量变化（TESPT改性体系） | 2 phr MR / 10 phr MR vs MR-0-T | +18% / +64% | % | 仅添加2 phr MR时增加18%，增至10 phr时增加64% | M09@PDF_PAGE:8, M12@PDF_PAGE:8 |
| Payne效应（弹性模量G0） | - | - | - | 随MR负载量增加逐渐降低 | M07@PDF_PAGE:4 |

## 证据约束下的专业解释

- MR的引入显著改善复合材料力学性能，其效果优于部分文献报道的苯乙烯-异戊二烯共聚物或季鏻离子液体改性体系。 （M02@PDF_PAGE:5, M11@PDF_PAGE:5）
- MR与二氧化硅之间的氢键作用削弱了颗粒间相互作用，从而抑制填料网络形成并缓解Payne效应。 （M07@PDF_PAGE:4）
- 接枝物对硅烷化具有催化作用，可改善与双[3-(三乙氧基甲硅烷基)丙基]四硫化物的界面相互作用。 （M10@PDF_PAGE:1）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 共价改性可能产生比MR改性更优的结果。
- 仅报告了特定添加量下的相对提升百分比，缺乏绝对模量基准值对比。
- 未评估材料在长期使用或老化条件下的性能演变。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | Tensile test is determined using a Gotech-AI7000S Testing Machine following ISO 37-2005. Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. The frequency and heating rate are set as 3 Hz and 3 C min−1, respectively. | 41ec77a0a20126447da66b2cfb3ac90a01d04902472e83e78d01cc7e98b2d147 |
| PDF_PAGE:5 | 1-methylimidazolium methacrylate are increased by 55 and 94%, respectively.30,38 Besides these results, the silica-ﬁlled SSBR with functionalized alkoxysilane groups exhibited good mechanical properties, the modulus is increased by 74%.20 It can be seen from this that the mechanical properties of composites modiﬁed by MR are signiﬁcantly improved, although the covalent modiﬁcation may have even better results.39 | 4e623c215aa49a0da6cd4ee51d30755d93b030e58fd3a3c4e2b53bcd560b5762 |
| PDF_PAGE:2 | Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. The frequency and heating rate are set as 3 Hz and 3 C min−1, respectively. Crosslink density (Ve) of the vulcanizates is determined by an equi- librium swelling experiment based on the Flory–Rehner equation, as described elsewhere.31 Differential scanning calorimetry (DSC) measurement is performed on a NETZSCH Instruments DSC 204 F1 to determine the heat capacity increment (ΔCp) of the com- posite at the glass-transition temperature. | af58548fe3e5b7d54729be24e11c6139e39ce8813480f41290e8d3159fb350ca |
| PDF_PAGE:1 | The previously reported methods include surfactant adsorption,9–12 and the utili- zation of silanes.13–15 Rangsunvigit et al. have modiﬁed silica sur- face by mixing the surfactant cetyltrimethylammonium bromide with silica to improve the mechanical properties.11 An et al. modi- ﬁed silica with long-chain alcohols relied on hydrogen bonding interaction to obtain hydrophobic surface.12 Beside these methods, electron beam or plasma treatment also can improve hydrophobic or hydrophilic nature of silica.16,17 But the aggregation caused by | 71812913ad0cfa134217a5309d94ef2563546894413e6f1b15df4b4209693358 |
| PDF_PAGE:1 | on due to a high density of hydrophilic silanol groups on the surfaces, which hinders the application of silica.6–8 In order to reduce the ﬁller–ﬁller interaction and improve the compatibility between silica and rubber, the surface modiﬁcation of silica has been demonstrated as a practical and effective approach to overcome these problems. The previously reported methods include surfactant adsorption,9–12 and the utili- zation of silanes.13–15 Rangsunvigit et al. have modiﬁed silica sur- face by mixing the surfactant cetyltrimethylammonium bromide with silica to improve the mechanical properties.11 An et al. | 6fc1a4649cbc8bf72c7fc669219f572692b986c75ed71c0e8e1ef6312a112003 |
| PDF_PAGE:4 | As expected, the incorporation of MR leads to remarkably improved mechanical properties. Compared with the control sample (MR-0), the modulus (strain at 300%, sim- ilarly hereinafter) shows gradually increase with the MR adding. For example, the modulus of MR-10 is increased by 214% com- pared with MR-0. | 977e15743fbcc277365fd3a0e116bb63fade08a4955efe875ed9d929e4b483d5 |
| PDF_PAGE:4 | Generally speaking, the silica network structure can exert signiﬁ- cant inﬂuences on the Payne effect. Figure 4 shows the depen- dence of the elastic modulus (G0) on strain, which is employed in monitoring the ﬁller network in the uncured rubber compounds. With increasing loading of MR, G0 gradually decreases, which indicates that the Payne effect is gradually restrained and that the silica networking is suppressed.36 The alleviated Payne effect is due to the weakened interaction among silica particles because of the hydrogen bonding between silica and MR. | 18355e0d0182de2523f7bc7fa7813fb31d5b287638b4d7fe90096732d08930e3 |
| PDF_PAGE:2 | SEM images of the cryogenically fractured surface of the composites are collected on a Hitachi S- 4800 ﬁeld emission scanning electron microscope. Tensile test is determined using a Gotech-AI7000S Testing Machine following ISO 37-2005. Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. | 64896c7bc9a19fe84436b37235f739b4867fdfc395cafdd5223087d16ac24688 |
| PDF_PAGE:8 | Compared with MR-0-T, the properties of the composites with MR are obviously improved. With only 2 phr MR, the modulus of the composite is increased by 18%. When MR content increases to 10 phr, the modulus is increased by 64%. | 1adcdf44a61ef47376a4f8bdd892c6e4eee9ef4a6df6514c187607e501174e43 |
| PDF_PAGE:1 | Moreover, the graft exhibits catalytic effect toward the silanization, which can improve interfacial interaction in the composites with bis [3-(triethoxysilyl) propyl] tetrasulﬁde. With 2 phr of the graft, the tensile modulus (stress at 300% strain) is increased by 18% and the abrasion loss is decreased by 31%. This study opens a new attempt to improve the ﬁller dispersion and ﬁller–rubber interaction in the composites with onium-bearing polymers. | 4396aa9853302ec0b6b477b0955718802c30a7e89b07261eecd259a01accc678 |
| PDF_PAGE:5 | In addition, the interfacial interaction between ﬁller and matrix is concurrently enhanced. Compared with some previous researches, such that the silica is modiﬁed using the copolymer of styrene and isoprene, the modulus of silica/rubber composites is only increased by 95%.37 The ionic liquids modiﬁed silica could improve the modulus of rubber composites, the moduli of rubber/silica modiﬁed by phosphonium ionic liquid and | ddde007ddf5115fb7e8f036492b89175506288f2d6639637b861f66bf4bbaabf |
| PDF_PAGE:8 | Performance of TESPT-Modiﬁed SBR/Silica Composite by MR The stress–strain curves of the TESPT-modiﬁed composites with different MR loading are compared in Figure 11 and the proper- ties are summarized in Table V. Compared with MR-0-T, the properties of the composites with MR are obviously improved. With only 2 phr MR, the modulus of the composite is increased by 18%. | 0f96212fd241885cd3a644ed074699830b88a05e59e0ea08e3a3ff51620e831b |
