---
schema_version: 1
visible_id: Journal-063
internal_id: e906e13d-c925-5ad6-8029-14262a83cdef
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 2c878cb47eb3c0b9e694babc3f3d05ce616d271b082121e61e6dcfa3d36b1423
full_text_sha256: c034f25f5cefe269eb7176c4f8d9aedede5161ac3a4d7c0e7e37e8af61764fa4
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-063 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-063
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

基于DSC数据报告了四种聚合物的本体玻璃化转变温度，并结合动态剪切结果分析了温度对填料网络承载能力（ΔG’）的影响。指出在接近SSBR Tg时本体Tg差异的重要性降低，而高温下填料连接度起主导作用。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法玻璃化转变温度测定 | 依据文献表1数据报告 | D01@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 聚合物Tg (DSC) | SPRINTAN® 4601 / SPRINTAN® 4602 / SPRINTAN® 3402 / BUNA CB24 | −25 / −25 / −62 / −107 | °C | 随苯乙烯/乙烯基含量降低及BR结构变化而下降 | D01@PDF_PAGE:3 |

## 证据约束下的专业解释

- 随着温度升高，填料从聚合物表面的解吸速率加快，可能是导致ΔG’降低的机制之一。当温度升至0 °C附近（SSBR 4602和4601接近其Tg）时，微观结构和本体Tg的差异对承载能力的影响减弱。 （D02@PDF_PAGE:16, D04@PDF_PAGE:16）
- 在60 °C时，BR化合物仍保持较高的ΔG’值，表明此时填料的连接度是决定因素，而非本体Tg差异。 （D03@PDF_PAGE:16）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- DSC仅反映本体聚合物的玻璃化转变，无法直接表征填料-聚合物界面动力学或结合橡胶层的行为。原始分析未充分考虑ΔG’的温度-频率依赖性。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Table 1. Selection of polymers and their properties. Polymer SPRINTAN® Functionalization Yes, for carbon ML1 + 4 (100 4601 SPRINTAN® 4602 SPRINTAN® 3402 BUNA CB24 black Yes, for silica Yes, for silica No °C)/MU 50 63 70 44 Density/g/cm3 0.934 0.935 0.925 0.91 Styrene/% 21 21 15 - Vinyl/% 63 63 30 - 1,4-cis/% - - - 98 Molecular Weight Low Low High High Tg (DSC)/°C −25 −25 −62 −107 | 2d28ed3fe8be92d91576d81429986ef97545fcf095efad0662137ff8ce3eac74 |
| PDF_PAGE:16 | The temperature-frequency dependence of 𝛥𝐺′ is not considered in the original picture, assuming that filler-filler interactions control the filler network. Along this line, another possible mechanism contributing to the decrease in Δ𝐺’ might be the faster rate of desorption of the filler from the polymer surface as the temperature increases [60]. Note that, with an increasing temperature, the load- bearing capacities Δ𝐺’ amount to nearly equal levels for the SSBRs, possibly indicating that differences in microstructure and bulk Tg become less important. | 1ee458f96d71fe406ac88b1ec064aff6290441e570d38ad3b9c9cc336c316ba0 |
| PDF_PAGE:16 | Note that, with an increasing temperature, the load- bearing capacities Δ𝐺’ amount to nearly equal levels for the SSBRs, possibly indicating that differences in microstructure and bulk Tg become less important. However, there are still higher Δ𝐺’ values for BR compounds at 60 °C, supporting the explanation that the higher connectivity of filler is most relevant in this case. | c42a0a9cc970fbe20723427e4459e0b8699ac9c1d328841322812f3c24ff705a |
| PDF_PAGE:16 | 𝐷 at 0 °C, where the SSBR samples 4602 and 4601 approach their Tg. This finding is probably related to the fact that the filler network in BR is really strong, resulting in a filler network with many bridges in Buna CB24 composites. | 05e261531219bac35776853342686a19359c1f1190941f058daaaf3807356f16 |
