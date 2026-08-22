---
schema_version: 1
visible_id: Journal-042
internal_id: 18a5c99c-f823-5da9-b6c7-3e42fef13e8a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 7e75af503c1455a8e3e03c32c5006063a8e4478b624f9ae83c94fdbe28622703
full_text_sha256: cef6d0c6ba8b23723c48b664502aed697c2d5243f3ecaa4673bdbd759334f706
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-042 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-042
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

添加环氧化的SSBR（ESSBR-x）作为相容剂可显著提升SS/二氧化硅复合材料的模量、硬度和撕裂强度，同时通过抑制填料网络动态破坏降低60°C下的tan δ（滚动阻力代理），并提高0°C下的tan δ（湿地抓地力代理）。高环氧水平增加交联密度与网络刚性，但会延长硫化时间并单调降低断裂伸长率。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | Zwick Roell Z005电子拉力机，室温，拉伸速度500 mm/min，标准GB/T 528-2009 | M07@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| SS/ES-5相对SS的增强幅度 | SS/ES-5 | 128% / 25% / 21% | % | 300%模量提升128%，极限应力提升25%，撕裂强度提升21% | M01@PDF_PAGE:7 |
| SS/ES-15相对SS的拉伸强度与模量趋势 | SS/ES-15 | - | - | 拉伸强度与SS基本相同，模量随环氧度增加持续改善 | M01@PDF_PAGE:7, M10@PDF_PAGE:7 |
| 0°C下tan δ变化 | SS/ES-x | - | - | SS/ES-x substantially increased compared to SS | M05@PDF_PAGE:7 |
| 硫化特性变化 | SS/ES-x | - | - | t10和t90较SS延长；ML和MH受橡胶/填料网络及界面相互作用影响 | M12@PDF_PAGE:6 |

## 证据约束下的专业解释

- 模量与硬度提升归因于二氧化硅硅醇与ESSBR-x环氧基反应形成巨型交联点，增加了交联密度。 （M09@PDF_PAGE:7, M10@PDF_PAGE:7）
- 随着环氧度增加，网络结构更受限且刚性更强，导致断裂应变单调下降。 （M10@PDF_PAGE:7）
- 60°C下的tan δ是滚动阻力的代理指标，其降低主要源于动态应变下填料网络破裂与重建的滞后损失减少。 （M03@PDF_PAGE:7, M04@PDF_PAGE:7）
- 0°C下的tan δ是湿地抓地力与安全性的代理指标，其升高表明抗湿滑性能显著改善。 （M05@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ值仅为轮胎滚动阻力与湿地抓地力的流变学代理指标，未提供直接道路或轮胎台架测试结果。
- 模量、硬度与撕裂强度的提升以断裂伸长率的单调下降为代价，存在力学性能权衡。
- 高环氧水平（如SS/ES-30）导致相分离加剧，可能限制进一步添加ESSBR-x的界面改性效益。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | There- fore, the tensile strength of SS/ES-15 is nearly the same with SS, though the modulus is consistently improved with the increase of epoxidation of ESSBR-x. And for SS/ES-5, the modulus at 300%, ultimate stress and tear strength of the rubber composites are increased by 128%, 25%, and 21% respectively when compared to those of SS. From DMA measurements, the storage modulus of the composites at around 25°C exhibits same tendency with tensile modulus (Figure S8). | 8b4420b51257efe88b8f6455790a36d08e49f626fa91e6edcf288c342b2dad98 |
| PDF_PAGE:4 | Dynamic mechanical analysis (DMA) was conducted on a TA DMA Q800 instrument under a tensile mode with a dynamic strain of 0.1%. The samples were scanned from °80 to 80°C with a heating rate of 3°C/min, and the frequency was 10 Hz. | c7f1d022f1b44fc56a49f7540197be5e553374b3518aaeafd4d8716c5e3dac25 |
| PDF_PAGE:7 | It has been reported that a 20% decrease in the rolling resistance of tire would lead to a 3%–5% reduction in fuel consumption and CO2 emis- sions.[45] In essence, the hysteresis loss is mainly due to the breakdown and reformation of the filler network under the dynamic strain, which generally can be charac- terized by the value of tan δ at around 60°C. And a lower tan δ means a lower rolling resistance. As shown in Figure 6B, the tan δ at around 60°C is decreased signifi- cantly for SS/ES-x compared to that of SS. | 0c2250bfaceaabdd23e7c9e9d23e16e616da353e7ca8ca17ad3ce7ef52b5db72 |
| PDF_PAGE:7 | As shown in Figure 6B, the tan δ at around 60°C is decreased signifi- cantly for SS/ES-x compared to that of SS. Particularly, tan δ for SS/ES-15 at around 60°C is decreased by about 21% with respect to SS. Tan δ value is determined by the ratio between the filler network that are broken down/ reconstituted and that remain unchanged during dynamic deformation.[46] As revealed above, the silica agglomerates are prominently suppressed by the addition of ESSBR-x. | 2c8e7aff568b590daaefe7d21b93d9b96859e861e095330dd40c8ddc839ac05d |
| PDF_PAGE:7 | The dynamic mechanical property is of great impor- tance for tire engineering in terms of safety and energy conservation. And in fact, the safety and energy conserva- tion of the tires are closely related to the viscoelasticity of the rubber, and they can be evaluated by the tan δ at around 0 and 60°C, respectively.[43,44] As shown in Figure 6B (detailed data in Table S6), the tan δ for SS/ES-x at around 0°C is substantially increased compared to that of SS, meaning the remarkable improvement of wet grip. | a035395150d5c7c9b949c405e6fe04b23e45138814491eb50760a0499a736240 |
| PDF_PAGE:7 | The stress–strain curves, tear strength and Shore A hardness of SS and SS/ES-x are shown in Figure 5, and the detailed mechanical properties are tabulated in Table S5. The SS has an ultimate strength of 22.7 MPa and elongation at break of 899%. With the increase of epoxy level for ESSBR-x, the modulus and hardness are significantly improved, and the elongation at break is monotonically decreased. | da7bbb5e5120a6708c541fc4fc6fe7a6e13e16f87eb381b99b054379a1402373 |
| PDF_PAGE:4 | The physical and mechanical properties of vulcani- zates were obtained by the following methods. Tensile test was performed on a Zwick Roell Z005 electronic ten- sion testing machine at ambient with an extension speed of 500 mm/min, according to GB/T 528-2009. Resilience of SS and SS/ES-x samples were measured by the RB 3000 type rebound machine based on GB/T 1681-2009. | f95cf87cf9e8aa69683dc6c66afa6ea483ab910c513c3d4d8344b9ea8f229df2 |
| PDF_PAGE:7 | From DMA measurements, the storage modulus of the composites at around 25°C exhibits same tendency with tensile modulus (Figure S8). In addition, the depen- dence of loss factor (tan δ) on temperature for SS and SS/ES-x are displayed in Figure 6A, which can demon- strate the compatibility between the SSBR and ESSBR-x. The peak of tan δ for SS occur at a temperature of around °41°C, due to the bulk segmental relaxation of SSBR. | afce1a178a68ed5d39566c49ee3f3cddfee4e1548fcf9e9a797488a88790d4e2 |
| PDF_PAGE:7 | The SS has an ultimate strength of 22.7 MPa and elongation at break of 899%. With the increase of epoxy level for ESSBR-x, the modulus and hardness are significantly improved, and the elongation at break is monotonically decreased. The enhanced modulus and hardness are associated with the increased crosslinking density (Figure S7), since the reaction between silanol of silica and epoxy of ESSBR-x allows silica to be giant crosslinks in the composites. | 5f31842fe46b0eefdc8bf3fc26880ac973e4f5b042bac2e176df7e829508641a |
| PDF_PAGE:7 | The enhanced modulus and hardness are associated with the increased crosslinking density (Figure S7), since the reaction between silanol of silica and epoxy of ESSBR-x allows silica to be giant crosslinks in the composites. Besides, with the increasing of epoxidation level of ESSBR-x, the network structure of SS/ES-x would become more constrained and rigid due to the reaction between silanol of silica and epoxy of ESSBR-x, resulting in a decreased breaking strain. There- fore, the tensile strength of SS/ES-15 is nearly the same with SS, though the modulus is consistently improved with the increase of epoxidation of ESSBR-x. | 1051d3c7a15fb3aab54bed9d327964728fe986cde411353ae04b9ab45795e0e1 |
| PDF_PAGE:8 | As a result, remarkable decrease in rolling resis- tance, together with largely increased abrasion resistance and wet traction are realized in the rubber composites containing ESSBR. By incorporation of 20 phr of ESSBR- 15, the wet grip is improved by 40%, and DIN abrasion and rolling resistance are reduced by 38% and 21% respectively without obvious sacrifice of the mechanical properties. We envisage that this study provides an | 6f4fc5d1e3861d6b276914170aba2d653cb1c99e57febf9002e36384bbe36246 |
| PDF_PAGE:6 | When compared to those of SS, the t10 and t90 of SS/ES-x are pronged, which maybe because the little epoxy would react with the accelerator during the compounding process. ML and MH, relating to the shear modulus of the compounds and vulcanizates respectively, are mainly dependent on the rubber network, filler net- work and filler/rubber interaction. ESSBR-x functions as interfacial compatibilizer to promote the silica dispersion | c8aa35f61046619ed3ae726d1891c0dc8a5de543d32d7e6ab83c990ab409df36 |
