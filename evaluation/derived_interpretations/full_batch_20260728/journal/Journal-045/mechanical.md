---
schema_version: 1
visible_id: Journal-045
internal_id: c0f732d5-98c9-5bc7-8b9f-9d155c0a8002
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 31c889b9ff48bf0be0653382ced0ff793c9b8950e8ecab08c8de50f77de4aea9
full_text_sha256: cadb951975820673956bcb9a169f6ab79b9bda553f62670f9df439086c33941d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-045 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-045
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本研究评估了NEVEX 100、LX-3100、PMR-85和PMR-100等烃类树脂在轮胎胎面胶中的相容性。通过未硫化胶的DSR（0.2%应变）和硫化胶的DMA（5%应变）预测滚动阻力与湿抓地力，并结合物理性能测试验证。结果表明添加树脂可显著提高撕裂强度和耐磨性，且DSR测得的Tg顺序与DMA一致，可作为未硫化胶的快速筛选工具。tan delta峰位移被用作相容性指标，但需注意其仅为轮胎性能的代理指标。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态剪切流变仪(DSR) | 未硫化胶，应变0.2% | M02@PDF_PAGE:2, M06@PDF_PAGE:14 |
| 动态热机械分析(DMA) | 硫化胶，应变5%，Metravib仪器 | M02@PDF_PAGE:2, M04@PDF_PAGE:5, M06@PDF_PAGE:14 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 撕裂强度 | 含树脂配方 vs TDAE油对照 | - | - | 含树脂配方显著优于TDAE油对照 | M08@PDF_PAGE:14 |
| 角度磨耗 | NEVEX 100, LX-3100 | - | - | 添加树脂改善耐磨性，NEVEX 100和LX-3100效果尤佳 | M08@PDF_PAGE:14, M12@PDF_PAGE:14 |
| 湿抓地力表现 | 四种树脂配方 | - | - | 四种树脂表现相似，与DSR预测一致 | M12@PDF_PAGE:14 |

## 证据约束下的专业解释

- DSR测得的Tg顺序与DMA基本一致，表明DSR可用于未硫化胶的快速树脂筛选。 （M07@PDF_PAGE:13, M08@PDF_PAGE:14）
- tan delta峰位移越大表示相容性越好；不相容树脂会导致峰过度展宽并损害物理性能。 （M02@PDF_PAGE:2, M09@PDF_PAGE:7）
- 未硫化胶在Tg以上30–40℃区域的tan delta值逐渐升高，符合预期。 （M07@PDF_PAGE:13, M08@PDF_PAGE:14）
- 尽管DSR与DMA原理相似，但DSR用于未硫化胶动态测试在轮胎工业中并不常见。 （M02@PDF_PAGE:2）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- DSR用于未硫化胶动态测试并非轮胎行业常规方法。
- tan delta仅作为湿抓地力和滚动阻力的代理指标，非直接轮胎路试数据。
- DSR与DMA测试应变不同（0.2% vs 5%），可能影响数据的直接可比性。
- 为简化分析统一采用tan delta峰值温度定义Tg，而非物理上更合理的损耗模量峰值位置。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | In this study, we used our understanding of the relationship between resin properties and compatibility to select two resins, NEVEX 100 and LX-3100, which have DSR curves very close to PMR-85 and PMR-100, considering the aromatic content, molecular weight, and Tg. These four resins were incorporated into tire tread compounds (see ), and the DSR of uncured Table III compounds and DMA of cured compounds were compared in detail. The results are shown in Figure 6 and Figure 7, and a comparison is made in Table VII. | a124eee5e510d1dc76d6b5944ecc67636484eae5ba6d642ec8362818e18b90ba |
| PDF_PAGE:2 | Performance characteristics such as wet traction (tangent delta at 0 C) and rolling resistance (tangent delta at 50–70 C) are predicted by DMA and used in preliminary evaluations of compounds.5–11 The addition of resins broadens the tangent delta peak and shifts the peak to higher temperatures. The compatibility between the resin and the rubber is critical for achieving the desired properties (larger Tg shift per unit of resin added and narrow tangent delta peak). Incompatible resins can cause excessive broadening, leading to poor physical properties.2 It is worth noting that, despite the similarity between dynamic shear rheometer (DSR) analysis and DMA, both being dynamic mechanical tests, DSR analysis, speciﬁcally for dynamic testing of uncured compounds, is not commonly used in the tire industry. | 49a1bb06a9901c48f2e85cd02d7e0ca1c6b39bcd01f0c8940b7d15bc96d925e3 |
| PDF_PAGE:5 | 0 Add all polymers 30 Add two-thirds silica, two-thirds silane 90 Add two-thirds resin, remaining silica, carbon black, and oil 210 Sweep 240 Temperature to 150 C and hold for 3 min 420 Dump Sheet out batch and allow to cool and stand for at least 8 h before second pass | 356d94ec77d4c81ad964a16db7b77616afb10d257c15437865a17e4291df6f85 |
| PDF_PAGE:5 | Moving die rheometer ASTM D5289 Mooney viscosity ASTM D1646 Mooney scorch ASTM D 1646 Curing/molding ASTM D3182 Physical properties ASTM D412, D2240 DMA Metravib ASTM D5992 Die B tear ASTM D624 ARDL angle abrasion Passenger tire settings: Position 2 has 6slip angle and 38.0 N load; position 6 has | e510de3b1f7af3c399f6a8f7166ab99cffab2d0ee33d1246b8652c66c469659d |
| PDF_PAGE:10 | Tg–DMA (cured) 57.3 51.25 49.65 50.25 46.1      Tg–DSR (uncured) 59.67 44.13 43.18 43.16 44.16      Delta, C 2.37 7.12 6.47 7.09 1.94 | 1b6381290a3a55c6f353a5a7260cc12677532a98aa8bffb7b8a5c9d17a63238a |
| PDF_PAGE:14 | A comparison of the DSR and DMA data for the typical tire predictors is shown in Figures 15 19 – . All DSR data were obtained at 0.2% strain, and the DMA data were at 5% strain. | 74be2b425e6493e13d57c943b728e28b4c79fdec7fa7142be66ced3a10ca6deb |
| PDF_PAGE:13 | On the contrary, the Tg values obtained by DMA were signiﬁcantly lower than those of DSR, except for TDAE oil and LX-3100, for which the values almost exactly matched. In general, the order of the Tg stayed the same for both sets of curves, indicating that DSR can be used for quick screening of uncured compounds to identify the right resins. Another notable difference is that the values of tangent delta gradually increased in the region above Tg by 30–40 C for uncured compounds, as expected. | 5a50dbd8b03196d2558a275358f004a416b557afdf24ca341dff12389b02b066 |
| PDF_PAGE:14 | All resin-containing compounds had signiﬁcantly better tear strength than the TDAE oil control, as shown in Figure 11 Figure 12 . We also evaluated the angle abrasion resistance, and the results are shown in . The addition of resins improves the abrasion resistance, especially for NEVEX 100 and LX- 3100. | af6d50584e3a814115502dcd54697ff372cb437b2a5c093189af55aa87d62732 |
| PDF_PAGE:7 | The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. The tangent delta signal represents the tangent of the phase angle between stress and strain waves in the oscillation, and its peak indicates the point in the transition region where the material exhibits the most viscous response to deformation. From a physical standpoint, it is more reasonable to determine Tg from the position of the loss modulus peak.13 However, considering that tangent delta peak shift indicates better compatibility, we have opted for simplicity in our analysis by uniformly using the temperature associated with the tangent delta peak to represent Tg. | 544b2643075f1bbfd94ad0a599f0144538f8d6e95d9f8715d7f3359d30320812 |
| PDF_PAGE:7 | The quantiﬁcation of rubber–resin compatibility was studied according to the Fox equation, and a ﬁtting model using SAS JMP was developed to show the relationship between resin properties, Tg shift, and tangent delta peak height, derived from the DSR test data. It is important to note that in DSR, Tg can be determined using either the temperature corresponding to the peak of the tangent delta curve or the temperature corresponding to the peak of the loss modulus curve. The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. | ea655680175a92912baa5655ee7a79d47ca25dc0bac3b6899bab1e6c80ef6e24 |
| PDF_PAGE:8 | The PMR-85, PMR-100, NEVEX 100, and LX-3100 were selected for a tread compound study to further compare the DSR and DMA. The rubber compounds containing hydrocarbon resin were mixed in a Brabender mixer using the recipe in and the mixing conditions Table III shown in . The samples were cured for testing at 160 Table IV C. | d16f4fc11b92ba42a238cf7f5560de8c52b7effe00770275843b3652e5174d4e |
| PDF_PAGE:14 | The addition of resins improves the abrasion resistance, especially for NEVEX 100 and LX- 3100. The DMA data (5 strain) are shown in , and the tire predictor properties are % Figure 13 shown in . It is seen that the four resins showed very similar wet-grip performance, in Figure 14 line with DSR predictions. | 17fb69bd0241cb5eb171fd7de2fd3a2210725d23a02e1ae727e6fae0e77457a2 |
