---
schema_version: 1
visible_id: Journal-009
internal_id: 6c019fc8-3b3b-583a-aaa9-26fcfc21513a
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 8fd2eeb939553bde43789d839f880076064fd79a9d731a8fe4d779f115758a44
full_text_sha256: 856b2575564a392c6b5c39c03ab99761ec5f4cad00dabe38fcf8869aff20e60d
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Journal-009 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-009
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

1H NMR谱图积分分析显示单体含量与投料比一致，且6.6 ppm处的嵌段St特征峰消失，证明三种单体定量引入SBDR链且St与DPES呈无规共聚。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 核磁共振氢谱 | ARX400谱仪(400 MHz)，5 wt%浓度，CDCl3溶剂，四甲基硅烷内标 | N02@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 单体含量一致性 | SBDR | - | - | 与单体投料比一致 | N04@PDF_PAGE:8 |
| 嵌段St特征峰 | SBDR | - | - | 6.6 ppm处峰消失 | N03@PDF_PAGE:8, N04@PDF_PAGE:8 |
| 反应过程组成稳定性 | SBDR-5 | - | - | 整个反应过程中组成保持不变 | N03@PDF_PAGE:8 |

## 证据约束下的专业解释

- 6.6 ppm处嵌段St峰的消失及稳定的组成比例证实St与DPES在SBDR链上呈无规分布，且三种单体单元被定量引入。 （N03@PDF_PAGE:8, N04@PDF_PAGE:8）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 定量单体比例基于峰面积积分推导，但证据中未提供具体数值。
- 凝胶渗透色谱(GPC)衍生的分子量参数已按协议排除，未纳入本报告。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | where NBd1,2, NBd1,4, NSt, and NDPES represent the molar numbers of 1,2-Bd, 1,4-Bd, St, and DPES in SBDR, respectively, and A5–5.6, A4.9–5, A4–4.3, and A6.5–7.26 correspond to the ratios of the areas of peaks in the 1H NMR spectra in ranges of δ=5–5.6, 4.9–5, 4–4.3, and 6.5–7.26 ppm, respectively. The contents of monomers in SBDR are calculated using eqs (1)–(5) and summarized in Table 1. | bd719f0b4d05dc3fc4838893699c2a91eea648c38497208a5e1b03a662724031 |
| PDF_PAGE:5 | 1H NMR (5 wt%, CDCl3) spectra were recorded on anARX400 (400MHz) spectrometer (Bruker Corporation, USA) with CDCl3 and tetramethylsilane as the solvent and internal reference, respectively. Gel-permeation chromatography (GPC) was performed using a Waters gel permeation chromatograph 515 HPLC component system (2140 refractive index detector). All samples were run in THF at 30°C at a rate of 1.0 mL/min and linear polystyrene standards were used for calibration. | 24653acff92756accda58aff0feb0bcc30a381fbd25d8a58a17fe819c3e00192 |
| PDF_PAGE:8 | By contrast, the peaks of the block St sequences at 6.6 ppm disappeared in the 1H NMR spectra, indicating the random distribution of St and DPES in SBDR. Additionally, the composition of SBDR-5 shown in Figure 2 remained unchanged throughout the entire reaction process and the DSC curves of SBDR displayed in Figure 3 show only one glass transition temperature, providing further evidence of the random distribution of monomers along the SBDR chain. | f62ca2389d12c47d71ed5d6850f1b4eaeaa55696c09624a5d9989f9800effc4a |
| PDF_PAGE:8 | The contents of monomers in SBDR appear to be consistent with the monomer feed. Combining the conversion data of monomers and the results of this analysis, we conclude that the three monomer units were quantitatively introduced to the SBDR chain. By contrast, the peaks of the block St sequences at 6.6 ppm disappeared in the 1H NMR spectra, indicating the random distribution of St and DPES in SBDR. | 654cee159ec06c72e15b34940221bbaeb5ccb065072938774dcf46249742fc2d |
| PDF_PAGE:7 | Typical 1H NMR spectra of SBDR-0, SBDR-2, SBDR-5. | a748e7d2d871c947d664d272f32c09183588fc2ebea7754861f48b361a0d009f |
| PDF_PAGE:8 | The composition of SBDR can be estimated from the 1H NMR spectra by using eqs (1)–(5): | 828a6ed2fab0a862c5269e011cf02e9aaf2250293dabdfa68ad631d98211c2b1 |
