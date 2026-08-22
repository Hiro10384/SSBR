---
schema_version: 1
visible_id: Journal-045
internal_id: c0f732d5-98c9-5bc7-8b9f-9d155c0a8002
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 31c889b9ff48bf0be0653382ced0ff793c9b8950e8ecab08c8de50f77de4aea9
full_text_sha256: cadb951975820673956bcb9a169f6ab79b9bda553f62670f9df439086c33941d
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-045 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-045
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

本研究使用差示扫描量热法（DSC，ASTM E1356-08）测定烃类树脂的玻璃化转变温度（Tg）。结合动态力学数据，建立了基于Fox方程的拟合模型，揭示树脂Tg、芳香度、分子量与橡胶共混物Tg位移及tan delta峰高的定量关系。结果表明，较低分子量和较高芳香度/树脂Tg可显著提升共混物的Tg位移，从而增强SSBR-BR体系的相容性。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法(DSC) | 依据ASTM E1356-08标准测定树脂Tg | D03@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 树脂Tg对共混物Tg位移的影响 | SSBR-BR-树脂体系 | - | - | 树脂Tg升高促进Tg位移增大 | D01@PDF_PAGE:1, D12@PDF_PAGE:12 |
| 树脂分子量(Mw)对Tg位移的影响 | SSBR-BR-树脂体系 | - | - | 较低分子量导致共混物Tg位移升高 | D01@PDF_PAGE:1, D05@PDF_PAGE:1, D12@PDF_PAGE:12 |
| 树脂芳香度对Tg位移的影响 | SSBR-BR-树脂体系 | - | - | 芳香度增加提升Tg位移 | D12@PDF_PAGE:12 |
| 树脂分子量(Mz)对tan delta峰高的影响 | SSBR-BR-树脂体系 | - | - | 降低Mz有助于提高tan delta峰高 | D12@PDF_PAGE:12 |

## 证据约束下的专业解释

- 根据Flory-Huggins理论，较低分子量的聚合物相容性更好；DCPD树脂能在较低分子量下实现高Tg，配合适当芳香改性可提供良好相容性。 （D09@PDF_PAGE:1）
- 通过Fox方程量化橡胶-树脂相容性，拟合模型显示树脂特性与Tg位移及tan delta峰高存在明确关联。 （D01@PDF_PAGE:1, D11@PDF_PAGE:7）
- 当NR比例下降时，BR相中的树脂比例相应增加，表现为丁苯橡胶Tg的明显位移；未被Tg位移解释的树脂部分被假设为共混物中的不相容组分。 （D10@PDF_PAGE:11）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- DSC仅用于测定纯树脂的基准Tg，共混体系的相容性评估主要依赖DSR/DMA的动态力学数据。
- 相容性拟合模型基于曲线拟合假设，未考虑复杂的多相相互作用细节。
- 将未被Tg位移解释的树脂直接定义为不相容组分属于简化假设。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:1 | In addi- tion, the DSR is applied to assess the Tg shift and tangent delta peak height, providing insight into the compatibility between rubbers and resin. A curve-ﬁtting model was developed for the SSBR–BR–resin system to depict the rela- tionship between these two parameters and the physical and chemical properties of resins, with the selection of res- ins featuring different degrees of aromaticity, Tg, and molecular weight. The ﬁndings indicated that higher Tg increased aromaticity and that lower molecular weight of the resin resulted in an elevated Tg shift in the blend, while lower molecular weight led to an increase in the tangent delta peak height. | 5746f5c74b41ca3020c5ee1f0193944c7089e7e65a66a5d7befe6f1cf7b3de63 |
| PDF_PAGE:11 | Tg shift Aromaticity 30 ¼ a 3 %  ð Þ2 þ þ b 3 %Aromaticity c T 3 g þ þ d 3 Mw f (2) | 6fbfcca6baf10473001548f5d60080172d6cf31d22e84cac246ae10b95025f38 |
| PDF_PAGE:6 | Hydrocarbon resins were obtained from different suppliers and characterized by their molecular weight with gel permeation chromatography, Ring and Ball softening point (ASTM D6493), glass transition temperature (Tg) with differential scanning calorimetry (ASTM E1356-08), and aromaticity, unsaturation, and saturation with an internal proton–nuclear magnetic resonance test (ASTM D5292 except carbon tetrachloride is used as a solvent). The characterization details of polymers and resins used in the study are listed in Table I and Table II. | 6eee184886d119473336f424adb0bad22c49c9499572b5182edd270840f7d7f2 |
| PDF_PAGE:11 | When mixed with SSBR–BR rubber, LX-2600 gave a larger Tg shift and a higher tangent delta peak height than PMR-140 did. This shows that LX-2600 is more compatible with SSBR–BR rubber than PMR-140 is. The two resins have similar Tg values, but they have different molecular weights and percentage aromaticity. | ced0a5eada2f5f4376a1fde78bddca0c6a5b8b496a22d1e9fef755c1ba10400d |
| PDF_PAGE:1 | The ﬁndings indicated that higher Tg increased aromaticity and that lower molecular weight of the resin resulted in an elevated Tg shift in the blend, while lower molecular weight led to an increase in the tangent delta peak height. Our ﬁndings supply insight into the performance of rubber–resin blends and introduce a new screening tool for characterizing these blends in their green state. [doi:10.5254/RCT-D-23-00043] | 2c1b75de43697de0109b6baf73b83f888589589eac115942aab6318bfba0e0f8 |
| PDF_PAGE:10 | Figure 1 As described above, DCPD resins can achieve low molecular weight and high softening point (high Tg). Here, LX-2600 and terpene resin had similar molecular weights, but LX-2600 had a higher Tg, which supplies more impact for wet traction. | 959932101210d8c009a9b2aeccfcdf80a6d47c0727f86afa88fb97c9925304db |
| PDF_PAGE:11 | In this study, two resins with a high softening point (PMR-140 and LX-2600) were used. The DSR measurements (Figure 5) showed that unlike the NR–BR system, SSBR and BR had a certain degree of compatibility, and the addition of resin further increased the compatibility of the two rubber phases, as evidenced by the merging of the two Tg peaks into a single Tg peak after the addition of resin. | c24616523cbb8ae0c248af0749a88429b9282531694e4efd16a8880efb3f2620 |
| PDF_PAGE:13 | In general, the order of the Tg stayed the same for both sets of curves, indicating that DSR can be used for quick screening of uncured compounds to identify the right resins. Another notable difference is that the values of tangent delta gradually increased in the region above Tg by 30–40 C for uncured compounds, as expected. | 6b8fd775c3f37dd399ca29947ac25182e63e0d0d54aa7d8d1f18c018608e8ad0 |
| PDF_PAGE:1 | These materials have been used for a long time at low levels as processing aids, but in the past 15 years, larger amounts have been added to improve performance.1–10 DCPD resins are of particular interest because the structure is more rigid than many other hydrocarbon resins, and thus, a very high Tg can be obtained at lower molecular weights. The Flory–Huggins theory teaches that polymer compatibility will improve at lower molecular weight11; thus, DCPD resins with appropriate aromatic modiﬁcation should provide good compatibility compared with higher-molecular-weight hydrocarbon resins. | ef263475143edd8286da1d65bdb383ebae4e3a47a3253a114fa5886acf2da428 |
| PDF_PAGE:11 | As the ratio of NR to BR changed, the content of resin in each rubber also changed. Most notably, as the proportion of NR decreased, the proportion of resin in BR also increased, as shown by the clear shift in the Tg of butadiene rubber in . It should be noted that in this analysis, there is the assumption that resin that cannot be Figure 2 accounted for by Tg shift occurs as an incompatible portion in the blend. | 0152e16446e7b913b9bad46a9324b557eadcac1f49efd12c52f6e650585cbb3b |
| PDF_PAGE:7 | The quantiﬁcation of rubber–resin compatibility was studied according to the Fox equation, and a ﬁtting model using SAS JMP was developed to show the relationship between resin properties, Tg shift, and tangent delta peak height, derived from the DSR test data. It is important to note that in DSR, Tg can be determined using either the temperature corresponding to the peak of the tangent delta curve or the temperature corresponding to the peak of the loss modulus curve. The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. | ea655680175a92912baa5655ee7a79d47ca25dc0bac3b6899bab1e6c80ef6e24 |
| PDF_PAGE:12 | It was seen that increasing aromatic content, resin Table VI Tg, and lowering Mw all contributed to increasing the Tg shift. Meanwhile, decreasing Mz helped to increase the height of the tangent delta peak. These two points also provide the direction for resin development. | 606409501dcff5292057874efe131038878b3c9db9537c0552c482abf692f3e9 |
