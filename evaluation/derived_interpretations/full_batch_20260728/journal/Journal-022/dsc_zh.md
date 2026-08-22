---
schema_version: 1
visible_id: Journal-022
internal_id: 93191a56-9e7e-586d-ae57-2c5da51f735c
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 10aa7c17ec469c978c536f247a81c31badd353ed8cfc51bfe341a8ff514292dc
full_text_sha256: fdb2ab1734a703dbb14bca424e6d71e086a6ba4d07b4289139ba26aa4b507690
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Journal-022 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-022
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

DSC热分析显示，不同官能团接枝显著影响SSBR的玻璃化转变温度（Tg）。极性羟基接枝导致Tg大幅上升，柔性烷基链部分抵消了分子间作用力使Tg温和升高，而低极性硅氧烷基团对Tg影响不显著。硫化后复合材料Tg的显著提升归因于界面“玻璃聚合物层”对橡胶链运动的限制。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法 | Mettler-Toledo仪器，氮气气氛，升温速率10 °C min⁻¹，温度范围80至160 °C | D01@PDF_PAGE:2, D02@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| SSBR-g-MPL70 Tg变化 | SSBR-g-MPL70 | - | - | 较纯SSBR显著升高 | D03@PDF_PAGE:3, D04@PDF_PAGE:3 |
| SSBR-g-MUA70 Tg变化 | SSBR-g-MUA70 | - | - | 略高于纯SSBR，增幅低于MPL70 | D04@PDF_PAGE:3, D06@PDF_PAGE:3 |
| SSBR-g-MPTES70 Tg变化 | SSBR-g-MPTES70 | - | - | 与纯SSBR相比无显著变化 | D06@PDF_PAGE:3 |
| 硫化胶Tg变化 | Silica/F-SSBR vulcanizates | - | - | 较silica/SSBR硫化胶显著升高 | D05@PDF_PAGE:8 |

## 证据约束下的专业解释

- SSBR-g-MPL70的Tg显著升高归因于接枝的极性羟基增强了分子间相互作用。 （D03@PDF_PAGE:3, D04@PDF_PAGE:3）
- SSBR-g-MUA70中引入的柔性烷基侧链部分抵消了分子间作用力，从而缓和了Tg的上升幅度。 （D06@PDF_PAGE:3）
- 硅氧烷基团极性较低，导致SSBR-g-MPTES70的Tg未发生显著偏移。 （D06@PDF_PAGE:3）
- 硫化复合材料Tg的大幅提升源于二氧化硅界面处形成的“玻璃聚合物层”对橡胶链运动的物理限制。 （D05@PDF_PAGE:8）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- DSC测试温度范围（80至160 °C）可能无法捕获与低温耐寒性相关的关键低温转变。
- 源文献仅说明基于DSC热图测定Tg，未明确指定采用 onset、midpoint 或 inflection point 定义。
- 测量对象为纯聚合物或硫化胶，可能掩盖填充复合材料中复杂的界面动力学效应。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | All polymers were run in tetrahydrofuran at 30 °C with a rate of 1.0 mL min 1. Linear polystyrene standards were used for calibration. Diﬀerential scanning calorimetry (DSC) was carried out on a Mettler-Toledo DSC instrument at a heating rate of 10 °C min 1 from 80 to 160 °C. | 984663a68c3ce47772649e4289bc22d8823c3f2b5ec4530fd0ef02b90b2fb75e |
| PDF_PAGE:2 | Diﬀerential scanning calorimetry (DSC) was carried out on a Mettler-Toledo DSC instrument at a heating rate of 10 °C min 1 from 80 to 160 °C. All the samples were measured under nitrogen atmo- sphere. The weight loss values of silica/F-SSBR compounds were measured using a Q5000-TA instrument from 40 to 750 °C under nitrogen atmosphere. | 7f1fba838871c40ec55295801031b2c3c23875ed39956d6a5e647ac072f5e232 |
| PDF_PAGE:3 | The glass transition temperature values of SSBR and F-SSBRs were measured using DSC thermograms, and the results are shown in Fig. The Tg values of F-SSBRs with diﬀerent func- tional groups exhibited diﬀerent variation trends. The Tg of SSBR-g-MPL70 increased signicantly owing to the graed polar hydroxyl groups. | 32ef8210130761d2d08f7a70eea9b77321cdb56e17517e28439cdb7bc643eec9 |
| PDF_PAGE:3 | The Tg of SSBR-g-MPL70 increased signicantly owing to the graed polar hydroxyl groups. The Tg of SSBR-g-MUA70 was slightly higher than that of SSBR; its increased range was lower than that of SSBR-g-MPL70. | 968f994fc0a87b9a36dcd721345c0c4f2e036b08c0cdad4eff3358b2fbdc783c |
| PDF_PAGE:8 | 8(C) and Table S6†). As listed in Table S6,† the Tg values of the silica/F-SSBR vulcanizates increased signicantly compared with that of the silica/SSBR vulcanizate owing to the restriction on movement of the rubber chains by the “glass polymer layer”.53,54 | 5c995bc9acbae7c372d33ecbd7e2901dbbd20824f479dd5655926e0f828f9072 |
| PDF_PAGE:3 | its increased range was lower than that of SSBR-g-MPL70. This was because the introduction of exible alkyl side chains partially oﬀset the intermolecular interactions within SSBR-g-MUA. Moreover, because of the low polar of siloxane groups, the Tg of SSBR-g-MPTES70 did not change signicantly compared with that of SSBR. | a608c0c5c289f13358fb2f82cda8b3d2dd6b676d307b826b0a296235cdb07541 |
| PDF_PAGE:3 | 2 DSC curves of SSBR and F-SSBRs. | 4e62ac81a6fa5bf5aa0e9d3931139c54e542cc693245c87b72c95be7dcea4ffd |
