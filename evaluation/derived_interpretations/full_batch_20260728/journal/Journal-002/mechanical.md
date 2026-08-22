---
schema_version: 1
visible_id: Journal-002
internal_id: 03feb04f-2a86-5be1-a02d-0fdebcdd88bb
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: ed0f0ec72e7270860851dac1dbe693a3989a96020887e9aaecd36d52ffc99989
full_text_sha256: 61ce7a294d3a309b584ca53cb0a4a4c629481995744a8b80cd6248638577e8d6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-002 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-002
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文研究了二氧化硅填充溶液聚合SBR在非线性粘弹性区域的应力松弛行为。结果表明，非线性剪切松弛模量随时间和应变增加而降低；超出特征可分离时间后满足时间-应变可分离性，但该时间随填料浓度增加而缩短，且阻尼函数的应变依赖性随之增强。Payne效应主要源于基体缠结网络与填料网络破坏-重组的协同作用。不可变形填料引发的应变放大效应解释了基体局部应变，且硬颗粒对聚合物本体动力学影响微弱。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 应变扫描测试 | 频率 1 s⁻¹，应变振幅 γ 0.01–100%，温度 150°C | M02@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 非线性剪切松弛模量变化趋势 | - | 随时间 t 和应变 γ 增加而降低 | - | - | M10@PDF_PAGE:2 |
| 特征可分离时间 k_k 与填料浓度关系 | - | 随填料浓度增加而减小 | - | - | M09@PDF_PAGE:5, M12@PDF_PAGE:5 |
| 阻尼函数 h(γ) 应变依赖性强度 | - | 随 SiO₂ 体积分数 φ 增加而增强 | - | - | M04@PDF_PAGE:1, M09@PDF_PAGE:5, M12@PDF_PAGE:5 |
| 结合橡胶有效体积分数参数 κ 拟合值 | - | 1.17 | - | - | M11@PDF_PAGE:5 |

## 证据约束下的专业解释

- 短时范围内时间-应变叠加原理失效，超出特征可分离时间后非线性剪切松弛模量可分解为独立的应变和时间依赖函数。 （M08@PDF_PAGE:2, M09@PDF_PAGE:5）
- 填料网络破坏-重组与基体分子解缠结协同作用增强了Payne效应并改善了高应变下的机械滞后。 （M05@PDF_PAGE:2）
- 不可变形SiO₂颗粒相关的应变放大因子可用于解释橡胶基体的局部应变，硬颗粒的存在几乎不改变聚合物动力学，h(γ)仅与聚合物链的局部变形相关。 （M07@PDF_PAGE:1, M12@PDF_PAGE:5）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 研究仅限于非线性粘弹性区域（最高300%应变），未涵盖更宽应变范围或动态循环加载条件。
- 短时区域内时间-应变可分离性失效，限制了该模型在全时间尺度上的适用性。
- 结合橡胶参数κ通过经验拟合获得，缺乏对结合橡胶实际体积分数的直接测量验证。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | SSBR (PR1205) with a styrene content of 25% and a glass-transition temperature of 67 C (based on dynamic mechanical analysis measurements taken with a TA Q800 dynamic mechanical analyzer at 5 C/min) was obtained from Chimei Co. Precipitated SiO2 (Ultrasil VN3 GR) with a speciﬁc surface area of 175 m2/g was obtained from Degussa Co. The average particle size of SiO2 was calculated with a statistical Ferret diameter and was found to be about 27 nm.25 3-Octanoylthio-1-propyltriethoxyl silane, provided by Crompton Co., was used as a coupling agent to facilitate ﬁller dispersion. | 5ee28e9d98b09261a47dde97e8c8f7eca3a241f9b015c7223b002d0b015b4abe |
| PDF_PAGE:2 | To ascertain the linear viscoelastic region of the compounds, the strain sweep test was conducted at a frequency of 1 s 1 with the variation of strain amplitude c from 0.01 to 100%. The stress relaxation experiment was performed in the c range of 1–300%. All rheological properties were measured at 150 C, which was much higher than the glass-transition temperature of SSBR. | ca103b1d571b18fc94f38b9a95abff71d8950dbbd9a7893f1746500d5acdae9c |
| PDF_PAGE:2 | Toothed clamps were used to enhance the friction between the metal plate and the polymeric compos- ite melt. To ascertain the linear viscoelastic region of the compounds, the strain sweep test was conducted at a frequency of 1 s 1 with the variation of strain amplitude c from 0.01 to 100%. The stress relaxation experiment was performed in the c range of 1–300%. | aa4ff9be8bb7ef0f99346cfc54e9a7473c22b986bc89c49351352fb3eff9dd73 |
| PDF_PAGE:1 | ABSTRACT: The stress relaxation of silica (SiO2) ﬁlled solution-polymerized styrene–butadiene rubber (SSBR) has been investigated at shear strains located in the nonlinear viscoelastic regions. When the characteristic separability times are exceeded, the nonlinear shear relaxation modulus can be factorized into separate strain- and time-dependent functions. Moreover, the shear strain dependence of the damping function becomes strong with an increase in the SiO2 volume fraction. | 9baa4cfbef504f6fbf45839eb83b00e347781cb068016ba588a81186b572e115 |
| PDF_PAGE:2 | The Payne effect in ﬁlled elastomers refers to the reduction of the dynamic storage modu- lus with increasing strain amplitude above a critical value. It was found that the Payne effect was pri- marily involved in the entanglement network in the rubbery matrix, and the cooperation between the breakdown-reformation of the ﬁller network and the molecular disentanglement of the matrix resulted in an enhancement of the Payne effect and improved the mechanical hysteresis at high strain amplitudes. In this article, we further probe the shear stress relaxation behavior of SiO2-ﬁlled SSBR in the nonlin- ear viscoelastic regions to examine the applicability of the strain ampliﬁcation concept to the relaxation dynamics of ﬁlled rubbers. | ce32324e6441fd7e9d7a883173821291ee363ca2b18623c1f16723bcd434834b |
| PDF_PAGE:1 | In our previous article,24 we used the concept of strain ampliﬁcation to interpret the Payne effect of JournalofAppliedPolymerScience,Vol.112,3569–3574(2009) V C 2009 Wiley Periodicals, Inc. | ab0d8d64e04c2553a230371f8082df29199fe771c189b9babe072d876256dd63 |
| PDF_PAGE:1 | When the characteristic separability times are exceeded, the nonlinear shear relaxation modulus can be factorized into separate strain- and time-dependent functions. Moreover, the shear strain dependence of the damping function becomes strong with an increase in the SiO2 volume fraction. On the other hand, a strain ampliﬁca- tion factor related to nondeformable SiO2 particles can be applied to account for the local strain of the rubbery matrix. | ce99c927b48ab1ecee43ede27b47c985bce6b7f240e664142b3b5dedb63bdc2c |
| PDF_PAGE:2 | 0) is the linear stress relaxation mod- ulus and kk is the separability time. Figure 2 pro- vides the G(t,c) data, which have been shifted vertically to be superposed on the reference curve at the smallest value of c (1%) located in the linear viscoelastic region. There is a breakdown of time– strain superpositioning at short times. | cb8d8b0d21f7a0bb14dec92f81e513c46087d70daf5033daf182afd4fe367d8b |
| PDF_PAGE:5 | The stress relaxation behavior of SiO2 ﬁlled SSBR compounds has been studied in the nonlinear visco- elastic regions. The time–strain separability of the relaxation modulus beyond kk has been veriﬁed in the medium time region. kk decreases with increases in the ﬁller concentration, and the strain dependence of h(c) become stronger with increasing /. | 218392fa074c90abb442ddbd31f48d58a702475f59f5f279f0a6e0b0d4ec7ff0 |
| PDF_PAGE:2 | Figure 1 shows the nonlinear shear relaxation modu- lus [G(t,c)] at various c values for the compounds with various ﬁller concentrations. It is clear that G(t,c) decreases with increasing time t and c. The nonlinear relaxation of homopolymers generally obeys the principle of time–strain factorability, and h(c) can be determined by the vertical shifting of G(t,c) in the long relaxation time region:26,27 | d9a5dcc006813ed49a80882750442dccfeb0600bf1567970569910bcedb162f3 |
| PDF_PAGE:5 | Here, the parameter k takes into account the effec- tive volume fraction for the particles surrounded by bound rubber. Moreover, eq. (4) can be applied to ﬁt A(/) in Figure 5, and the satisfactory ﬁtting result with k ¼ 1.17 is presented as a solid curve. | 17a08ed83d4428db74237ad1f0af102af9451d97ac0df27933ac928b04bfb164 |
| PDF_PAGE:5 | kk decreases with increases in the ﬁller concentration, and the strain dependence of h(c) become stronger with increasing /. The strain ampliﬁcation effect can also be applied to demon- strate the effect of the SiO2 ﬁller on the nonlinear stress relaxation behavior, and this implies that the presence of the hard particles can hardly modify the dynamics of the polymer. On the other hand, h(c) of the ﬁlled compound is exclusively related to local deformation of polymer chains. | bae621f25576248dbdf163e126c55148da225e49cb28460a68db7a0160d0a05f |
