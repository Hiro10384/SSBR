---
schema_version: 1
visible_id: Journal-055
internal_id: 5f8611ed-af8a-57d7-895d-1673ea16657e
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 72b56adf732fa03214bd0b0f783efc2e7cae32ef2c808ce2d215bb4079ad4ae8
full_text_sha256: 935a79ae21717f09e84c546169e4dead6f022a908a5d6c27e29971ce7b41bc05
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-055 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-055
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文评估了含非功能化（N-LqBR）与功能化硅烷封端液体聚丁二烯橡胶（2-Azo-LqBR、4-Azo-LqBR）及TDAE油的二氧化硅填充胶料的力学性能、交联密度、Payne效应及动态粘弹性。功能化改性通过共价键合改善填料-橡胶相互作用与分散性，降低滞后损失，但N-LqBR因消耗硫化剂导致交联密度下降。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械热分析（DMTS）应变扫描 | 0.5%至10%应变，60°C，10 Hz | M06@PDF_PAGE:15, M12@PDF_PAGE:5 |
| 橡胶加工分析仪（RPA）应变扫描 | 0.28%至40.04%应变，60°C，未硫化胶料 | M11@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 60°C下的tan δ（0.2%应变，温度扫描） | TDAE Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 0.177, 0.188, 0.165, 0.170 | - | 2-Azo-LqBR最低 | M07@PDF_PAGE:15 |
| 60°C下的tan δ（5%应变，应变扫描） | TDAE Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 0.196, 0.207, 0.176, 0.190 | - | 2-Azo-LqBR最低 | M07@PDF_PAGE:15 |
| 溶剂萃取后重量损失 | Oil, N-LqBR, 2-Azo-LqBR, 4-Azo-LqBR | 10.23, 79.5, 2.2, 4.8 | wt% | F-LqBR显著抑制迁移 | M10@PDF_PAGE:13 |
| 交联密度趋势 | N-LqBR, F-LqBR vs TDAE Oil, 4-Azo-LqBR vs 2-Azo-LqBR | - | - | N-LqBR < TDAE油；F-LqBR > TDAE油；4-Azo-LqBR < 2-Azo-LqBR | M05@PDF_PAGE:13 |
| Payne效应趋势 | LqBR vs TDAE Oil, F-LqBR vs N-LqBR | - | - | LqBR < TDAE油；F-LqBR显著低于N-LqBR | M03@PDF_PAGE:10 |

## 证据约束下的专业解释

- 交联密度与模量和tan δ趋势密切相关。N-LqBR因消耗硫化剂导致交联密度降低，从而在60°C下表现出更高的tan δ和滞后损失。F-LqBR的端基与硅醇基团发生共价键合，提高了交联密度，改善了二氧化硅分散性，降低了Payne效应和60°C下的tan δ（滚动阻力代理指标）。2-Azo-LqBR在这些方面表现最优。较低的胶料Tg和更强的填料-橡胶相互作用共同提升了耐磨性。 （M01@PDF_PAGE:13, M05@PDF_PAGE:13, M06@PDF_PAGE:15, M09@PDF_PAGE:14）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 60°C下的tan δ仅为滚动阻力的代理指标，未进行直接轮胎测试
- 交联密度趋势为定性描述，缺乏绝对数值
- Payne效应的ΔG'具体数值在文本中未列出
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:13 | The tensile modulus determines rubber stiffness, which is higher for a compound when the crosslink density is high [49]. In Figure 7 and Table 8, the N-LqBR compound exhibited lower M100 (modulus at 100% elongation) and M300 (modulus at 300% elongation) values than the TDAE oil compound due to lower crosslink density resulting from sulfur consumption of N-LqBR. However, the F-LqBR compounds exhibited higher crosslink density than the TDAE oil compound because of improved ﬁller–rubber interactions resulting from chemical bonding with silanol groups, resulting in higher M100 and M300 values. In contrast, the 4-Azo-LqBR compound exhibited a lower modulus due to lower ﬁller–rubber interactions compared to 2-Azo-LqBR. | 72b5b0bf2e68a8a663c3d381749be01ffc22d9b15647f49eca20ef87e1484b40 |
| PDF_PAGE:14 | Figure 8 and Table 9 show tan δ values as a function of temperature, measured in our samples using DMA at 0.2% strain. The results indicate that LqBR compounds exhibit lower E′ at −30 ◦C than the TDAE oil compound. This is due to the effective ﬁller volume fraction being reduced by the improved silica dispersion in the LqBR-containing compounds, as conﬁrmed by the Payne effect results [57]. The N-LqBR compound exhibited a higher tan δ | 63df5a3a38dc69a12060000a7bcf689dc1740db0754ba3f3bb9de64cfcbe6894 |
| PDF_PAGE:10 | Figure 4 and Table 5 exhibit the Payne effect measurements of the compounds. LqBR exhibited better mixing efﬁciency, due to its higher viscosity, than that of TDAE oil [19,30]. The addition of LqBR to compounds led to a reduced Payne effect compared to those containing TDAE oil due to improved silica dispersion. In addition, 2-Azo-LqBR and 4-Azo-LqBR have functional groups which can react with silanol groups and hydrophobize the silica surface. Therefore, the compounds with F-LqBR showed signiﬁcantly lower Payne effect values than the compounds with N-LqBR. | a0d09d38caa537d222ff848638658b60b76df98c4d9f676d4c22fc4c38b579ff |
| PDF_PAGE:10 | Table 4. Characteristics of LqBRs. 3.3. Payne Effect Property Unit N-LqBR 2-Azo-LqBR 4-Azo-LqBR Sample Mn g/mol 4400 4000 5100 Polydispersity index (Ð) - 1.04 1.20 1.32 Vinyl content (% in BD) - 15 19 19 Tg ◦C −95 −86 −78 End functionality (Si per chain) - 0 2.3 4.3 The Payne effect is used to measure the degree of formation of a ﬁller network. When the ﬁller network is destroyed due to increased strain, the smaller difference (∆G′) in G′ indicates weaker ﬁller-ﬁller interaction. Using this test, ﬁller dispersion in the rubber matrix can be determined. Furthermore, the hydrodynamic effect, ﬁller-polymer interaction, polymer network, and rubber structure affect the G′ of the compound under high strain where the ﬁller network breaks [44]. | 693f74315500fae16cf7cf098e4b716620baed2adc7fd4018cf666594f65e3f4 |
| PDF_PAGE:13 | 3.6. Mechanical Properties and DIN Abrasion Loss Table 7 and Figure 6b show the crosslink density of the vulcanizates. The results of crosslink density exhibit a remarkably low relative standard deviation of 0.36–1.88%. The N-LqBR compound exhibited a lower crosslink density than the TDAE oil compound because N-LqBR consumes the sulfur needed for crosslinking with the base rubber in- stead. However, F-LqBR compounds exhibited a higher crosslink density compared to the TDAE oil compound because of the improved ﬁller–rubber interaction resulting from covalent bonding with silanol groups. The lower crosslink density of the 4-Azo-LqBR com- pound compared to the 2-Azo-LqBR compound can be attributed to weaker ﬁller–rubber interaction due to self-condensation of 4-Azo-LqBR. | f4b64c1435a2557b6dde81620a0448d8e3b79a1a8b922b2d9c3ed4d7885402f0 |
| PDF_PAGE:15 | Figure 9 and Table 9 show tan δ values as a function of strain, measured using DMTS at 60 ◦C. In the high-strain region, the ﬁller network is destroyed to a greater degree than in the low-strain region, resulting in a higher degree of hysteresis [58,59]. Therefore, better silica dispersion results in less ﬁller network formation, thus decreasing the tan δ at 60 ◦C in the high-strain region. Moreover, in general, compounds with high crosslink density exhibit low tan δ values at 60 ◦C [48]. Compounds with LqBR formed fewer ﬁller networks due to better silica dispersion compared to the TDAE oil compound. However, the N-LqBR compound exhibited a lower crosslink density due to sulfur consumption, resulting in a higher tan δ at 60 ◦C compared to the TDAE oil compound. In contrast, the F-LqBR compounds exhibited lower tan δ values at 60 ◦C in the high-strain region due to a lower hysteresis loss. This is attributed to their excellent silica dispersion, and the 2-Azo-LqBR compound exhibited the lowest tan δ of all samples. | affcb5f63cc7d13ed5bc421e5d7446db4f7139fe7023c03435add258933e1051 |
| PDF_PAGE:15 | Table 9. Viscoelastic properties of the vulcanizates. Property Unit TDAE Oil N-LqBR 2-Azo- LqBR 4-Azo- LqBR Number end functional groups - N/A 0 2 4 Tg ◦C −43.1 −45.9 −44.6 −44.8 E′ at −30 ◦C MPa 164 163 137 152 Tan δ at 60 ◦C (0.2% strain, temperature sweep) - 0.177 0.188 0.165 0.170 Tan δ at 60 ◦C (5% strain, strain sweep) - 0.196 0.207 0.176 0.190 | c31b32632a18d3a2df19860ff080e9245c253f646bf048e078f7b2acf05fa631 |
| PDF_PAGE:11 | Polymers 2023, 15, 2583 11 of 19 Figure 4. Payne effect in silica masterbatches. Table 5. G′ values (MPa) of compounds. | a518ba7b5f3bb412f1cd59668223c42ed5e9ae39c177545ca054be323a634639 |
| PDF_PAGE:14 | Tan δ at 60 ◦C indicates the hysteresis loss and is a measure of the destruction and reformation of the ﬁller network under strain. A higher tan δ at 60 ◦C is disadvantageous for the rolling resistance of the compound [56]. When the ﬁller is well dispersed and ﬁller–rubber interaction is stronger, it results in a reduced tan δ at 60 ◦C [19,56]. | f193e59adce6373588bc948dac7be0d4912606c84b81077b8cb010a74c2d64f1 |
| PDF_PAGE:13 | oil 10.23 wt% + 2.02 wt%), 79.5% of N-LqBR, 2.2% of 2-Azo-LqBR, and 4.8% of 4-Azo-LqBR were extracted compared to TDAE oil. This indicates that the addition of F-LqBR could prevent migration and maintain the suppleness of the tire to prevent the degradation of its properties. Figure 6. (a) Weight loss after solvent extraction and (b) crosslink density of the vulcanizates. Table 7. Weight loss after solvent extraction and crosslink density of the vulcanizates. Oil N-LqBR 2-Azo-LqBR 4-Azo-LqBR | 2f8cb607d10f226cc6307328bff332f1d3d7c8c158397ba0b8d0213cbba711ec |
| PDF_PAGE:4 | Strain sweep tests (0.28–40.04%) at 60 ◦C were performed using a rubber processing analyzer (RPA 2000, Alpha Technologies, Hudson, Ohio, USA) to analyze the degree of ﬁller network formation in the unvulcanized compound. As the strain increases, the ﬁller network is destroyed and the storage modulus (G′) decreases. Thus, ∆G′ (G′ at 0.28% minus G′ at 40.04%) shows the degree of ﬁller-ﬁller interaction, as described by the Payne effect [38]. | f340d4070d6bc437c0400b716790843e9aa851bcbb11171f91129404540266a0 |
| PDF_PAGE:5 | EPLEXOR 500N, GABO Instruments GmbH, Ahlden, Ger- many). First, the Tg and dynamic viscoelastic properties of the vulcanizates were measured over a temperature range of −80 ◦C to 80 ◦C using DMA. Then, the DMTS was used to measure tan δ through strain sweeps from 0.5% to 10% in tension mode at a temperature of 60 ◦C and a frequency of 10 Hz. | 85868123b7a53b9fc47d4472c62417785f60866c147a5810ba78cc797540b9c3 |
