---
schema_version: 1
visible_id: Journal-011
internal_id: c634ba32-f237-57cd-ae64-e773421874c4
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: f89b562716090b13dea65dc2a248b15f862c1deb5b87fe410b04a5104fff2452
full_text_sha256: 3cddbac9a3f579c74d445cc634a69c24e096c915c3ced7d70aa2222c6e9e24ad
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-011 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-011
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文通过RPA、DMTA及溶剂萃取等方法，系统评估了硅烷化温度对二氧化硅填充SSBR硫化胶的Payne效应、动态力学性能（tan δ）、结合胶含量（BRC）及加工流变特性的影响。结果表明，提高硅烷化温度可有效破坏填料网络，降低Payne效应幅度，同时提升0°C下的tan δ值（湿抓地力代理指标）和化学结合胶比例。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| Payne效应测试 | RPA, 1.7 Hz, 1008C, 应变0.56%至100.02%, ΔG'=G'(0.56%)-G'(100.02%) | M01@PDF_PAGE:2, M03@PDF_PAGE:2, M11@PDF_PAGE:2 |
| 动态热机械分析 | DMTA Gabo Qualimeter Eplexor 25N, 拉伸模式, 静态应变1%, 动态应变0.15%, 频率10 Hz, 升温速率2 °C/min, 温度扫描范围2608C至[截断] | M06@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| Payne效应幅度 | - | 随硅烷化温度升高而降低 | - | 高硅烷化温度样品低于低硅烷化温度样品 | M09@PDF_PAGE:5 |
| 0°C下tan δ值 | - | 随硅烷化温度升高持续增加 | - | 作为湿抓地力(WG)代理指标呈上升趋势 | M02@PDF_PAGE:7, M04@PDF_PAGE:7 |
| tan δ随动态应变变化趋势 | - | 应变达3%前上升, 之后下降 | - | 反映填料网络在低应变破坏与高应变消失的过程 | M08@PDF_PAGE:7 |
| 总结合胶含量(BRC) | - | 随硅烷化温度升高连续增加 | - | 化学结合胶比例显著高于物理结合胶 | M10@PDF_PAGE:5 |

## 证据约束下的专业解释

- Payne效应幅度减小表明硅烷化反应消耗了二氧化硅表面的硅醇基团，从而有效削弱了填料网络结构。 （M09@PDF_PAGE:5）
- tan δ在低应变区的初始上升主要归因于填料网络的逐步破坏，而在高应变区下降则源于填料网络的完全解离。 （M08@PDF_PAGE:7）
- 结合胶由物理和化学相互作用共同形成；高温萃取法可特异性分离出化学结合胶，验证了界面交联程度的提升。 （M12@PDF_PAGE:3）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ仅作为湿地抓地力(WG)和滚动阻力(RR)的代理指标，未提供直接轮胎路试数据
- 动态热机械分析(DMTA)的温度扫描范围在源文本中截断，无法确认完整测试区间
- 结合胶含量测定依赖溶剂萃取，可能无法完全区分所有类型的界面相互作用强度
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | Payne effect was determined by the use of a rubber process analyzer (RPA, Alpha Technologies RPA2000, USA) at frequency of 1.7 Hz and temperature of 1008C. The dynamic strain was varied from 0.56% to 100.02%. The difference between storage mod- uli at 0.56% and 100.02% (or DG0) was used to determine the Payne magnitude of the compounds. | e3940b5b6a2391cdf5ec00f52ed87de6cd38c01e88555b9d7d91a7dab9ba9e6a |
| PDF_PAGE:7 | In tire application, tan d values at 0 °C and 608C are usually used to predict WG and RR, respectively.2,7,8 The higher the tan d at 0 °C, the better the WG of vulcanizates. The lower the tan d at 608C, the lower the RR of vulcanizates. The tan d values of the vulcanizates as a function of dynamic strain from 0.03% to 10% at 0 °C are represented in Figure 7. | f55de42271307cf8c891ee700fdfff4d9097d64054beefc5fc583ca81b0dc4dd |
| PDF_PAGE:2 | Measurement of Mooney viscosity (ML(1 1 4)@100 C) was carried out in accordance with ISO 289-1 using a Mooney vis- cometer (TechPro viscTECH1, USA). Cure characteristics were investigated using a moving die rheometer (MDR, Tech- Pro MD1, USA) at 1608C following ISO 6502. Payne effect was determined by the use of a rubber process analyzer (RPA, Alpha Technologies RPA2000, USA) at frequency of 1.7 Hz and temperature of 1008C. | e8b8f9567c0b42252c6667d116ceafc270b0a590b3325a51cc9354f276c4f583 |
| PDF_PAGE:7 | The lower the tan d at 608C, the lower the RR of vulcanizates. The tan d values of the vulcanizates as a function of dynamic strain from 0.03% to 10% at 0 °C are represented in Figure 7. It is found that, at a given strain, WG of the vulcanizates as indicated from the tan d at 0 °C increases continuously with increasing silanization tem- perature. | 060e027542ce63312c5e97a2c90a0b3a7bb6b6ea92af40fe188bf53bb2b46720 |
| PDF_PAGE:3 | Determination of hardness was carried out using a Shore A durometer (Wallace H17A, UK) according to ISO 7619 Part 1. Tensile properties were determined using a universal testing machine (Instron 3366 series, USA) following ISO 37 (die type 1). Abrasion resistance test was performed by Akron abrasion tester (Gotech GT-7012-A, Taiwan) according to BS 903: Part A9, Method B. | 4dc2e723793a2fc60c628fb1135eb8b7ace302f0e2ce4a62f0a9f47423cefef5 |
| PDF_PAGE:3 | Dynamic properties were evaluated in tension mode using a dynamic mechanical thermal analyzer (DMTA: Gabo Qualimeter Eplexor 25N, Germany). For temperature sweep test, the test conditions were as follows: static strain of 1%, dynamic strain of 0.15%, frequency of 10 Hz, and heating rate of 2 °C/min. The temperature was scanned from 2608C to | 9b2b74bed13cefba1863fba49892be3aaa9cc11753b60a998a4634ab2b269f47 |
| PDF_PAGE:7 | 160 212.2 0.862 17.35 212.1 0.864 17.38 Figure 8. Loss factor (tan d) as a function of dynamic strain at 608C of the vulcanizates. | 744e65534171f7b55a0ac6b05468ade106b6e2a9c83619f5769601737ffff230 |
| PDF_PAGE:7 | Results in Figure 7 also show that the tan d value increases with increasing dynamic strain up to 3% strain and, then decreases afterwards. The initial increase of tan d is caused mainly by the increased destruction of filler network whereas the reduced tand at high strain results from the disappearance of filler network. | 91b62d8342daf18653b7e029847de69c5b31050d354206ccb8d00ab1e548e109 |
| PDF_PAGE:5 | Figure 3 depicts Payne effect of the compounds as a function of silanization temperature. Generally, the greater the Payne effect magnitude, the larger the amount of filler network. As expected, with increasing silanization temperature, the Payne magnitude tends to decrease revealing a reduction in filler network caused by the silanization reaction between ethoxysilyl groups of TESPT and silanol groups on silica surfaces. | e777786b2bb223a369b132aeabbda8d21781ba6767477552efcab99de79ef2f3 |
| PDF_PAGE:5 | The relationship between BRC and silanization temperature is given in Figure 2. With increasing silanization temperature, both total BRC and chemically bound rubber consecutively increase. Moreover, the portion of chemically bound rubber is obviously higher than that of physically bound rubber. | 2a1a87829fbd5ba1b0a3b6c7ac07fec2953ad15abffb45bd195a61c11c2a70d0 |
| PDF_PAGE:2 | The difference between storage mod- uli at 0.56% and 100.02% (or DG0) was used to determine the Payne magnitude of the compounds. Measurement of bound rubber content (BRC) was carried out by extracting the unbound rubber with toluene. Approximately 0.5 g of rubber test piece was extracted by 100 mL of toluene for 168 h at room temperature. | be34f5becee1d160c37e7a46a6be551b4c7c19b5c502e26b1eb5899bbdcd633b |
| PDF_PAGE:3 | It is generally accepted that BRC measured at room temperature is formed by both physical and chemical interactions.21 As physi- cally bound rubber could be destroyed at high temperature,22 the amount of chemically bound rubber could therefore be deter- mined by the above procedure, except that, the extraction was carried out at 858C for 36 h. Determination of molecular weight of the rubber matrix was carried out using gel permeation chro- matography technique (GPC, WatersTM 150-CV plus, USA). | e398d46545cf336f45d19a1e9a87df4a2fe1605804b15e2acd3fc195680faf25 |
