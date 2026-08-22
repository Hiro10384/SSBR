---
schema_version: 1
visible_id: Journal-027
internal_id: 01d321a9-a9e1-5ede-a132-53e1e87b1ab6
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: e79d393228cf9e93a90c0bcfa17c1362b3a79ae1de762d83aa250b62b79b2a75
full_text_sha256: d192942ed4b4da1668301dea03a4ba13dac7c5a700eed7ea972d42e6bb123380
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-027 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-027
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过添加有机胺改性氧化石墨烯（PPD-GO）可显著提升SSBR复合材料的拉伸强度、断裂伸长率及热氧老化抗性。4 phr为最佳添加量，过量会导致填料团聚。动态力学分析表明，PPD-GO的引入提高了0 °C下的tanδ值（改善湿滑阻力）并降低了60 °C下的tanδ值（降低滚动损失），同时使力学损耗峰向高温移动。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | MTS CMT 6104万能试验机，GB/T528-2009标准，哑铃型试样，厚度2 mm，宽度6 mm，标距25 mm | M06@PDF_PAGE:4 |
| 动态力学分析（DMA） | TA Q800仪器，升温速率3 °C/min，−80 °C至60 °C，振幅15 μm，频率1 Hz，样品尺寸60×12.8×2 mm | M05@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度（老化前） | SSBR/PPD-GO4 | 21.5 | MPa | 较纯SSBR提高29.5% | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| 断裂伸长率（老化前） | SSBR/PPD-GO4 | 350 | % | 较纯SSBR提高16.7% | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| 拉伸强度（老化后） | SSBR/PPD-GO4 | - | MPa | 较纯SSBR高约1.3 MPa | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| 断裂伸长率（老化后） | SSBR/PPD-GO4 | - | % | 与纯SSBR基本相当 | M01@PDF_PAGE:6 |
| 0 °C下tanδ值 | SSBR/PPD-GO1 | 0.153 | - | 较纯SSBR增加5.5% | M04@PDF_PAGE:8 |
| 60 °C下tanδ值趋势 | SSBR/PPD-GO系列 | - | - | 随PPD-GO含量增加而降低 | M04@PDF_PAGE:8 |

## 证据约束下的专业解释

- PPD-GO在4 phr时发挥最佳增强效果；添加量增至5 phr时发生填料团聚，导致力学性能回落。 （M01@PDF_PAGE:6, M03@PDF_PAGE:9）
- tanδ作为轮胎性能的代理指标，其0 °C值升高与60 °C值降低共同表明PPD-GO有效改善了湿滑阻力并降低了滚动损失。 （M02@PDF_PAGE:8, M04@PDF_PAGE:8, M08@PDF_PAGE:1）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 最佳性能仅局限于4 phr添加量，更高用量引发团聚。
- tanδ仅作为轮胎性能的代理指标，未进行直接轮胎路试验证。
- 热氧老化仅在单一条件（90 °C，96 h）下评估。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Tensile tests were conducted to evaluate the mechanical properties of SSBR composites. It can be seen from Figure 5 (a) and Table 3 that SSBR/PPD‐GO composites had better mechanical properties than SSBR without PPD. In particular, the tensile strength and the elongation at break of SSBR/PPD‐GO4 were 21.5 MPa and 350%, respectively. When the amount of PPD‐GO reached 5 phr, the mechanical properties of SSBR/PPD‐GO decreased to the values comparable to those for SSBR. This is due to the fact that PPD‐GO agglomerated in the SSBR matrix when the amount of PPD‐GO increased, resulting in a decrease in mechanical properties. In order to investigate the effect of PPD‐GO on the thermo‐oxidative aging resistance, SSBR composites were selected to conduct the thermal‐oxygen aging test at 90 °C for 96 h. After thermal oxygen aging, mechanical properties of rubber will change significantly. In Figure 5(b) and table 3, the elongation at break of SSBR/PPD‐GO composites was almost equivalent to that of SSBR, which showed a slight trend of increasing first and decreasing later. The tensile strength of SSBR/PPD‐GO composites was about 1.3 MPa higher. It was indicated that PPD‐GO can not only significantly improve the mechanical properties of SSBR, but also effectively enhance the aging resistance of SSBR. | b4807dffb29a4bdd130e32c6e82cc81a360888e890977dc1f0c851645dc34dc3 |
| PDF_PAGE:8 | The tanδ value at 0 °C and 60 °C was the indicator for evaluation of high performance rubber tire materials [44]. It can be considered that the larger the tanδ value at 0 °C, the better wet‐skid resistance, and the smaller the tanδ value at 60 °C, the less the rolling loss. As shown in Table 4, the tanδ value of SSBR/PPD‐GO composites at 0 °C was increased. | b50d60391c3e93791163be2fb03c2b98b1d6024f837179fae216f1bc02dc76da |
| PDF_PAGE:9 | PPD‐GO can be considered the good particle to increase the mechanical properties and aging resistance of SSBR. When the content of PPD‐GO was 4 phr, the tensile strength and elongation at break were 21.5 MPa and 350% respectively, which were 29.5% and 16.7% higher than those of SSBR. After aging, the mechanical properties of SSBR/PPD‐GO composites were also better than that of SSBR, in which the tensile strength was about 1.3 MPa higher. | 3449b27dcc73a410ad91cf90cfa975d5fb846ac001106f43988606ab29e06e83 |
| PDF_PAGE:8 | As shown in Table 4, the tanδ value of SSBR/PPD‐GO composites at 0 °C was increased. The tanδ value of SSBR/PPD‐GO1 was 0.153, an increase of 5.5% over that of SSBR. At 60 °C, the tanδ value of SSBR/PPD‐GO composites was decreased with the content of PPD‐GO. | a453684eb4f1becab06548406278106f22148eed9f8ec354cde68441f12334f5 |
| PDF_PAGE:4 | Materials 2020, 13, 1025 4 of 11 Dynamic mechanical analysis (DMA) was carried out on a TA Q800 apparatus (TA Instruments, New Castle, DE, USA) with heating rate of 3 °C/min from −80 °C to 60 °C. The amplitude was 15 μm, and the frequency was 1 Hz. The size of the sample was 60 mm long, 12.8 mm wide and 2 mm thick. Figure 2. Fourier transform infrared (FTIR) spectra of PPD, GO and PPD‐GO Table 2. The FTIR bands assignments | 549b60e2ac10852385f59257d4f2e6f8b38c58a9b8a96c4d3c33365eb985695f |
| PDF_PAGE:4 | Tensile test was conducted on a MTS CMT 6104 universal tensile testing machine (MTS Systems (China) Co., Ltd., Shanghai, China) according to the standard of GB/ t528‐2009. The samples were cut into a dumbbell shape with thickness of 2 mm, width of 6 mm and the middle standard length of 25 mm. Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) was carried out on a NETZSCH STA449F3 Jupiter instrument (NETZSCH, Bavaria, Germany) with the heating rate of 10 °C /min from 40 °C to 800 °C. | 7b5f60f29c1b6a912c845528e736b5a31ab2b7643684877bdd829c1973d444f8 |
| PDF_PAGE:2 | The wet‐skid resistance of the composites increased, and the rolling loss decreased by about 10% when GO was added with a volume fraction of 0.6%. Chengpeng Li [19] modified natural rubber with graphene and found that the tensile strength of natural rubber increased by 9% when the addition of graphene accounted for only 0.07% of the volume fraction. Song [20] found that the thermal conductivity of styrene‐butadiene rubber composites increased by about 20% when the addition amount of graphene was only 5% of the mass fraction, which far exceeding that of carbon black and other fillers of the same amount. | 64c24383231f4f8f861d7745f489d28d2cc41a69a9cf7b62e1d1875636eb132a |
| PDF_PAGE:1 | The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. The tanδ values of SSBR composites showed that it had a good effect on improving the wet‐skid resistance and reducing the rolling loss of SSBR by adjusting the content of PPD‐GO. In particular, with the addition of 4 phr GO, SSBR was effectively improved in mechanical properties, aging resistance, wet‐skid resistance and low rolling loss. | 7d47b8c197a272208f0082f3d34ff1e20c23b60d0babd46e70fe798cabb49335 |
| PDF_PAGE:10 | Polymer 2008, 49, 5276–5283. Morphology and mechanical properties of rubber toughened amorphous polyamide/mmt nanocomposites. Macromolecules 2009, 43, 615–624. | 8b6577f8c49288e0196cd46fc3e6288ff4e5ebe05a6c2aa3e7e1b0c25d15693a |
| PDF_PAGE:11 | 2016, 74, 1–13. Why tanδ of poly (butyl acrylate) and poly (ethyl acrylate) with little double bonds are becoming asymmetric? Polymer 2014, 55, 4720–4727. | 3bd65d10500fbd2b672a555035aa802d09a614800f1831f5e7d123bd7c51da31 |
| PDF_PAGE:11 | Polymer 2014, 55, 4720–4727. Softening dynamics of polymer blends and composites investigated by differentia spectra of dynamic mechanical analysis. 2017, 37, 2504–2509. | be93b20977f199d278811a0c21fd6c2dc6cf31c08995c10ecd1e5bf05948ba2a |
| PDF_PAGE:1 | Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. | c83276edfbf23b7a8634d6aaa6128b4a2e56291d54c6d1981ed2231fe2b39fff |
