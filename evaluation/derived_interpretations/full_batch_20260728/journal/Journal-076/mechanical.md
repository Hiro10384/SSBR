---
schema_version: 1
visible_id: Journal-076
internal_id: 65423efc-4fcd-524d-8918-40fc1bf0652b
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 5117de15b9739b869e005c0ca5a9a41792722568769d69f28701a31411ac4ad4
full_text_sha256: cc07e5c4acc545d5e2dbf198b3b938070099a7d3f8ef15464ec54906d4a3679a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-076 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-076
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文系统评估了官能化溶聚丁苯橡胶（S-SBR）对白炭黑填充胶料力学与流变性能的影响。通过RPA与动态力学测试发现，支链结构结合胺或烷氧基硅烷官能化可显著提升聚合物-填料相互作用，增加结合胶含量，降低Payne效应（ΔG’）与70 °C下的tan δ（滚动阻力代理指标）。高应变储能模量随官能团类型与分子拓扑结构变化，其中烷氧基硅烷官能化SBR 4表现出最高的交联网络贡献。由于伸长率限制，采用S200替代300%定伸应力；Payne效应与SAXS因检测尺寸范围差异呈现不同趋势。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态流变与储能模量测试 | 160 °C, 100 bar, t90 + 5 min硫化后冷却至70 °C保持10 min，随后在70 °C、0.56% − 400%应变、10 Hz下测量 | M08@PDF_PAGE:5 |
| 生胶Payne效应测试 | 100 °C, 0.56% − 400%应变, 1 Hz, 使用RPA 2000仪器 | M09@PDF_PAGE:3 |
| 拉伸性能测试 | 测定S200（200%应变应力）、TS和EB，因伸长率未达300%故未测300%定伸应力 | M03@PDF_PAGE:11 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| S200 (MPa) | SBR1-SBR8 | 11.1, 10.7, 9.5, 11.6, 12.3, 13.2, 11.9, 13.5 | MPa | - | M01@PDF_PAGE:12, M03@PDF_PAGE:11 |
| TS (MPa) | SBR1-SBR8 | 16.2, 15.5, 16.4, 17.7, 16.8, 16.5, 15.5, 18.1 | MPa | - | M01@PDF_PAGE:12 |
| EB (%) | SBR1-SBR8 | 276, 262, 297, 272, 263, 242, 241, 250 | % | - | M01@PDF_PAGE:12 |
| G’ at 0.56% strain (kPa) | SBR1-SBR8 | 2291, 1619, 1301, 1322, 1909, 1618, 910, 1281 | kPa | - | M06@PDF_PAGE:8 |
| G’ at 100% strain (kPa) | SBR1-SBR8 | 66, 88, 145, 178, 148, 208, 115, 196 | kPa | - | M06@PDF_PAGE:8 |
| ΔG’ (kPa) | SBR1-SBR8 | 2226, 1531, 1155, 1144, 1760, 1411, 795, 1085 | kPa | - | M06@PDF_PAGE:8 |
| tan δ (70 °C) | SBR1-SBR8 | - | - | 支链型SBR的tan δ普遍低于线性型；烷氧基硅烷官能化SBR 3/4显著降低tan δ；支链胺官能化SBR 7低于非官能化SBR 6 | M01@PDF_PAGE:12, M08@PDF_PAGE:5, M11@PDF_PAGE:1 |
| 高应变储能模量 (100%) | SBR4 | 178 | kPa | 烷氧基硅烷官能化SBR 4获得最高值 | M04@PDF_PAGE:8, M06@PDF_PAGE:8 |
| 高应变储能模量 (100%) | SBR6 vs SBR5 | 208 vs 148 | kPa | 支链胺官能化SBR 6高于非官能化SBR 5 | M02@PDF_PAGE:8, M06@PDF_PAGE:8 |

## 证据约束下的专业解释

- 支链SBR分子内官能团数量更多，与白炭黑或硅烷反应可形成更多结合胶，增强聚合物-填料相互作用。 （M01@PDF_PAGE:12, M11@PDF_PAGE:1）
- 烷氧基硅烷官能化对降低tan δ的影响大于胺官能化；支链结构中更高的胺官能团数量加速了硅烷化进程，从而进一步降低tan δ。 （M01@PDF_PAGE:12, M11@PDF_PAGE:1）
- 高应变（100%）下的储能模量反映橡胶基体中的交联密度，包括硫交联、二氧化硅-硅烷-聚合物耦合及官能化聚合物-二氧化硅耦合。 （M04@PDF_PAGE:8）
- 功能化SBR 3和4在低应变区出现平台期，表明强填料-聚合物相互作用使填料团聚体难以被变形破坏，导致ΔG’显著降低。 （M05@PDF_PAGE:8）
- Payne效应与SAXS检测的尺寸范围存在差异（前者针对<2 μm填料分散，后者为nm至数百nm），且确切影响Payne效应的二氧化硅粒径不明确，导致两者趋势不同。 （M12@PDF_PAGE:9）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 试样断裂伸长率未达到300%，因此采用S200（200%应变应力）替代300%定伸应力进行表征。
- tan δ仅作为滚动阻力的代理指标，并非直接轮胎路试结果。
- 影响Payne效应的确切二氧化硅粒径尚不明确，且Payne效应与SAXS的检测尺寸范围存在差异，限制了微观分散度与宏观流变性能的精确对应。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | Table 6 Tensile properties No 1 2 3 4 5 6 7 8 S200 MPa 11.1 10.7 9.5 11.6 12.3 13.2 11.9 13.5 TS MPa 16.2 15.5 16.4 17.7 16.8 16.5 15.5 18.1 EB % 276 262 297 272 263 242 241 250 Fig. 19 Stress–strain curve of each compound B in one polymer molecule is higher in the branched SBR compared to the linear type. Therefore, the poly- mer–filler interaction is increased by the presence of the functional group B only in the branched type resulting in higher strain curves and higher S200 values. Tan δ (indicator of rolling resistance) It is described in the literature that tan δ between 50 and 70 °C can be used for the indicator of rolling resistance [28]. The tan δ of vulcanized compounds with different types of SBRs is depicted in Fig. 20. In the linear types of SBR, the tan δ of the SBR 1 and SBR 2 compounds is nearly at the same level. This indicates that there is no significant influence of the amine functional group on tan δ. The same tendency can be seen in the result of SBR 3 and 4. But there is a significant decrease of tan δ of the compounds with SBR 3 and 4 compared to those of SBR 1 and 2. This result indicates that the effect of the alkoxy silane functional group is much larger than the amine group. In the branched SBR types, there is a significant difference in the tan δ between amine functionalized SBR 7 and non–functionalized SBR 6. In branched SBR, there is a higher number of amine functional groups in one molecule, therefore, the silanization was accelerated to a higher degree resulting in a reduced tan δ. Comparing the branched SBR and linear SBR, the use of all branched SBRs lead to a lower tan δ. This can be explained by the fact that more bound rubber is formed in branched SBRs. | 7ec3fd024a17068d25d9415a7272d9fd3e115063301f73f69cbd00e1a0d6d09e |
| PDF_PAGE:8 | Fig. 10 Storage moduli at varying strains of silica–reinforced SBR compounds (linear type) The strain sweep data of the compounds with the branched SBRs is depicted in Fig. 11. The same tendency was obtained as for the linear SBRs. The functionalized SBRs 6, 7 and 8 show a lower storage modulus at 0.56% compared to the non–functionalized branched SBR 5. This tendency is seen in ΔG’ as depicted in Table 4. The storage modulus at high strain (100%) of SBR 6, which has an amine–functionalization at the polymer chain ends, is clearly higher than that of SBR 5, which was not observed in the comparison of the linear type SBRs. The amount of amine in one polymer molecule is higher in the branched SBR than that in the linear SBR, therefore, a higher filler–polymer interaction is obtained in the branched SBR resulting in a higher storage modulus at high strain. | b51a161f6899a4a01135ec120178c7ae5b04aa36f4a1451deae45e381b0a4977 |
| PDF_PAGE:11 | Tensile properties Tensile properties are depicted in Fig. 18 and Table 6. S200 (the stress at 200% strain) is depicted instead of the stress at 300% elongation because the elongation did not reach 300%. For the linear SBR-based compounds, there is no clear tendency in S200. However, S200 of SBR 6 and SBR 8 is higher than those of SBR 5 and SBR 7, respectively. ––This phenomenon is also seen in the stress–strain curves depicted in Fig. 19. The stress–strain curve of SBR 6 and SBR 8 are slightly higher than SBR 5 and SBR 7, respectively, which indicates the stronger pol- ymer–filler interaction due to the presence of the func- tional group B in SBR. This tendency is observed only in branched SBRs. The number of the functional group | 3ff14270833c1b6dde22650f2c5e61b128c12e155d9825700e000c6cd42fe69e |
| PDF_PAGE:8 | The storage modulus at high strain (100%) is an indicator for crosslinks in the rubber matrix, because the filler–filler network is already broken down at this strain. These cross–links consist of the sul- fur–crosslinking of the polymer chains, the silica– silane–polymer coupling and the functionalized polymer–silica coupling. As shown in Table 4, the highest storage modulus at 100% was obtained in the compound of alkoxy silane functionalized SBR 4. Comparison with non–functionalized SBR 1, amine Fig. 11 Storage moduli at varying strains of silica–reinforced SBR compounds (branched type) | 715fe98339546070caf3db7b6ad03c2774acf65a7f6cb7207f6ff472a3ea16ac |
| PDF_PAGE:8 | There is a plateau part at the lower strain region of functionalized SBR 3 and 4.This also indicates that the filler clusters cannot be easily broken by the deformation due to the strong filler–polymer interaction. The indica- tor of the filler–filler interaction (ΔG’, the gap of the stor- age moduli at 0.56% strain and that of 100% strain) is summarized in Table 4. The value of ΔG’ is significantly reduced by using functionalized SBR. | 4f5b56772237430d3fb929193c42b9d828058c5ac123d461d318697d534346de |
| PDF_PAGE:8 | Table 4 Storage moduli at low strain and high strain G’ at 0.56% strain kPa 2291 1619 1301 1322 1909 1618 910 1281 G’ at 100% strain kPa 66 88 145 178 148 208 115 196 ΔG’ kPa 2226 1531 1155 1144 1760 1411 795 1085 unit SBR1 SBR2 SBR3 SBR4 SBR5 SBR6 SBR7 SBR8 | 960e44d516f0e4b45ac579da849879ff13ab9e816c96699ca800a3f0bb2e931c |
| PDF_PAGE:7 | Payne effect of the green compounds The Payne effect in filled rubber is the phenomenon of a strain dependent dynamic modulus which decreases with increasing strain [21]. The Payne effect value (the gap of the storage modulus at lower strain and that of higher strain) is known as an indicator for the degree of filler– filler interactions of the filled rubber compounds and it correlates the micro–dispersion [22, 23]. Especially, sil- ica filled compounds show a high Payne effect, because the hydroxy groups at the silica surface create hydrogen bonds between silica particles. | ddce5cbdd25651f7bad7e0de0c1468970bea65c520776bda46aa54244ed2a748 |
| PDF_PAGE:5 | The sam- ples were cured in this device at 100 bar and 160 °C, according to their t90 + 5 min optimum vulcanization time, then the temperature was decreased to 70 °C and kept for 10 min. After that, the measurement was per- formed with at 70 °C, at 0.56% − 400% and at 10 Hz. Tan δ measured at 70 °C at 6% strain and at 10 Hz was used as the indicator of rolling resistance. | 849179f371a63612e522ed3bafed0ad68336e3020d3b760ed0adfeddd72311f8 |
| PDF_PAGE:3 | Green compound properties The Payne effect of the 1st masterbatch was measured by a Rubber Process Analyzer, RPA 2000 of Alpha Technolo- gies, the test condition was 100 °C, 0.56% − 400%, 1 Hz. | df850bdb92f41d0884d45ee101ac52db6dfb6f2007608ea9db10f50ce3e90c89 |
| PDF_PAGE:5 | Bound rubber measurement Bound rubber measurements were done for all green compounds. Physical bound rubber and chemical bound rubber were measured in the following way [16]: 0.2 g of each green compound was immersed in toluene at room temperature for 7 days. After that, the sample was removed from the toluene and dried at 70 °C in the vac- uum oven for 24 h. | 5b62d06f27e49e004e85216e34cc594b4c0d78a91beefa04019f19fe1128e60f |
| PDF_PAGE:1 | Therefore, when one branched polymer chain reacts with silica or creates a silica–silane– polymer bond, more bound rubber can be obtained for the branched than for the linear type. The compound of the SBR with the alkoxy–silane functional group shows lower tan δ compared to the non–functionalized SBR and the amine functionalized SBR compounds. The influence of the type of functionalization of the SBR on tan δ at 70 °C was more significant in branched SBRs than in linear SBRs, due to the before–mentioned effect of the functional group on silanization and bound rubber. | cae94bafeab48a699d87802aebeaff59951648e22cffe540fc75727d32c714d6 |
| PDF_PAGE:9 | The Payne effect of non–functionalized SBR is higher than that of the amine–functionalized SBR. On the one hand, the Payne effect is used as an indicator of micro–disper- sion where the filler size is smaller than 2 μm [23, 26], on the other hand, the resolution limit of SAXS con- tains few nm to hundreds nm [27]. As the exact par- ticle size of silica which influences the Payne effect is not clear, it can be concluded that these two measure- ments detect slightly different size ranges, resulting in different trends. | 50638f3e525e08f3244d34868dec68dfc79c97bb34eb87d63fae2c71ea2d89b7 |
