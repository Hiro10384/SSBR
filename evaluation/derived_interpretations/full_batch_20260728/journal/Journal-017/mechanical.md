---
schema_version: 1
visible_id: Journal-017
internal_id: fc759143-e8f6-5685-8574-49b322b8f251
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b029f86270d9d92921ec6ba6c301eb18e7c83f0b9f06412863c6a49f3f7cd6a1
full_text_sha256: 03e466d6858e716d74c7e6dd9b4c0d8349203632f88cdc7b42fbd188d10c056f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-017 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-017
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过DMA与静态力学测试对比HTSSBR-PU超弹性体与传统SSBR复合材料，HTSSBR-PU在拉伸强度、断裂伸长率、抗撕裂性及耐磨性上均显著优于SSBR，同时压缩生热与60°C tan δ大幅降低，表明其具有更低的滚动阻力与更优的湿滑性能。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械分析(DMA) | 应变7%，频率10 Hz，60°C | M03@PDF_PAGE:7, M06@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 撕裂强度 | - | 40.6/45.8 | kN·m−1 | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 压缩生热 | - | 20.9/16.2 | ◦C | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 300%定伸应力 | HTSSBR-PU | 15.1 | MPa | 较SSBR复合材料(12.9 MPa)增加17.1% | M01@PDF_PAGE:5 |
| 摆式摩擦系数 | HTSSBR-PU | 29 | - | 较SSBR复合材料(24)增加20.8% | M01@PDF_PAGE:5 |
| 滞后损失 | HTSSBR-PU | 0.85 | J/r | 较SSBR复合材料(4.89 J/r)显著降低 | M12@PDF_PAGE:7 |

## 证据约束下的专业解释

- 60°C tan δ较低表明滚动阻力更低，有利于节能。 （M03@PDF_PAGE:7, M07@PDF_PAGE:3, M08@PDF_PAGE:3）
- 0°C tan δ较高表明湿地抓地力（湿滑阻力）更优。 （M06@PDF_PAGE:6, M07@PDF_PAGE:3, M08@PDF_PAGE:3, M11@PDF_PAGE:3）
- 硬段化学交联形成均匀纳米增强网络，最小化纳米级摩擦，从而降低动态能耗与生热。 （M07@PDF_PAGE:3, M08@PDF_PAGE:3）
- 优异的耐磨性意味着工作磨损少、寿命长，可降低成本并保护环境。 （M05@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 宏观性能受硬段相交联影响轻微，导致硬度略有上升。
- tan δ为轮胎性能的代理指标，非直接轮胎路试数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | TABLE 1 \| The comparison between SSBR composites and our prepared super elastomer material on mechanical properties. SSBR compositesa) HTSSBR-PU Tensile strength /MPa 16.1 22.3 (+38.5%) Elongation at break/% 365 481 (+31.8%) Tensile stress at 300%/MPa 12.9 15.1 (+17.1%) Tear strength /kN·m−1 40.6 45.8 (+12.8%) Compression heat build-up/◦C 20.9 16.2 (−22.5%) Akron abrasion loss /mm3 74.0 10.8 (−85.4%) 60◦C tan δ(strain 7%, frequency 10 Hz) 0.130 0.075 (−42.3%) Pendulum-type friction coefﬁcient 24 29 (+20.8%) a) Formulas of contrast sample SSBR composites are shown as follows: SSBR 96.3, BR 30.0, Silica 70.0, Bis [3-(triethoxysilyl)propyl] tetrasulﬁde (TESPT) 6.3, Stearic acid (SA) 2.0, ZnO 3.5, N-tert-Butyl-2-benzothiazolesulfenamide (TBBS) 2.0, diphenyl guanidine(DPG) 2.0, N-1,3-dimethylbutyl-N′-phenyl-p-phenylenediamine (Antioxidant 4020) 1.0, S 1.7. | 0970153f41e274a71585170aae4f04e58874f080760b69921dafd6be8280d9cb |
| PDF_PAGE:6 | The general mechanical properties comparison are given in Table 1. The tensile strength is 22.3 MPa, compared with SSBR composites (16.1 MPa), an increase of 38.5%. The elongation at break is 481%, while the elongation of SSBR composites is 365%. | dfd0dc916d6ca667ac774fc6014f0efc35479684563f3a86cf560f235e9a3e68 |
| PDF_PAGE:7 | Due to the heat accumulation caused by the dynamic energy loss, the temperature rise of HTSSBR- PU is 30.2◦C, but the temperature rise of SSBR composites incredibly reached 88.3◦C. To simulate the reality viscoelastic response relation with alternating stress of the materials under the working conditions, DMA with the strain ε at 7% and the frequency at 10 Hz was performed. The 60◦C tan δ of the SSBR composites (0.130) is larger than the 60◦C tan δ of HTSSBR-PU, which could further prove that the latter have | 07fca2b10e169167fa1c0671315739179f3ba82f6981feb99aece45a71254fe9 |
| PDF_PAGE:6 | The tensile strength is 22.3 MPa, compared with SSBR composites (16.1 MPa), an increase of 38.5%. The elongation at break is 481%, while the elongation of SSBR composites is 365%. Moreover, the wear resistance of HTSSBR is much better, with Akron abrasion loss at 10.8 mm−3, while the Akron abrasion loss of SSBR composites is 74 mm−3, which is much larger than Akron abrasion loss of HTSSBR. | 7baceacaa2213bf1efca39bccacc6b9f96a843dd9f72ecf9e9e6365ed3aebf73 |
| PDF_PAGE:6 | The elongation at break is 481%, while the elongation of SSBR composites is 365%. Moreover, the wear resistance of HTSSBR is much better, with Akron abrasion loss at 10.8 mm−3, while the Akron abrasion loss of SSBR composites is 74 mm−3, which is much larger than Akron abrasion loss of HTSSBR. Tires with better wear resistance means less weight loss at work and longer service life, which can not only save the cost but also protect the environment. | 0f823fa2bad4aa8b33a651df89c025c4837cf3b8dd0955318e1207cd172787a1 |
| PDF_PAGE:6 | Dynamic mechanical analyzer (Figure 4B) was used to test the mechanical properties of the elastomer (Dong and Cooper, 1971). The area of loss peaks is reduced as the ratio of chain extender to cross- linking agent decreases. The tan δ 0◦C, which is also known as the wet-skid resistance, is inﬂuenced by change of cross-linking density. | 471203355e19334cf37a80d1ae47c7a985b174da074817c01da02d74cd28dedc |
| PDF_PAGE:3 | HTSSBR exhibits a glass transition temperature that can be easily adjusted in a wide temperature range, and HTSSBR with relatively high levels of 1,2-butadiene and low levels of styrene possessed glass transition temperature of–25∼–15◦C measured by DSC. The polyurethane elastomer material with this structural designed HTSSBR acting as soft segments reveals a higher tan δ at 0◦C than those of traditional materials, which means a better wet-skid resistance. Hard segments chemically link the end of equal length HTSSBR molecular chains to form a network of uniform and tunable distribution of nano- reinforcing units in the polymer matrix, which minimizes the nano-scale frictions, and the tan δ at 60◦C is unusually low which means a lower rolling resistance. | 895d3daaf10270248af1dce37272d14b49299085919e9abf8b6c0e228a44e1a2 |
| PDF_PAGE:3 | The polyurethane elastomer material with this structural designed HTSSBR acting as soft segments reveals a higher tan δ at 0◦C than those of traditional materials, which means a better wet-skid resistance. Hard segments chemically link the end of equal length HTSSBR molecular chains to form a network of uniform and tunable distribution of nano- reinforcing units in the polymer matrix, which minimizes the nano-scale frictions, and the tan δ at 60◦C is unusually low which means a lower rolling resistance. Meanwhile, in order to ensure the stability at very high temperature, high heat- resistant 1,5-naphthalene diisocyanate (NDI) is programmed to synthesize the innovative polyurethane elastomer material, because the low thermal conductivity of polymer may cause heat accumulation. | e627e6f9243a5f6a06e51126914e21f30d74ab41c76f90f346f83c63e6e183b1 |
| PDF_PAGE:6 | macro properties are mildly aﬀected by the cross-link in hard segment phase, so there is a slight increase in hardness. Dynamic mechanical analyzer (Figure 4B) was used to test the mechanical properties of the elastomer (Dong and Cooper, 1971). | e34dfb180d37cf0635ca96f62f3c31a1c0cbc36964119a7b83875661f7d4db03 |
| PDF_PAGE:2 | the macromolecular chain with a more or less frequency (Cooper and Tobolsky, 1967), which is a versatile copolymer consisting of alternating ﬂexible soft segments and rigid hard segments (Liﬀet al., 2007; Jiang et al., 2015). Compared to traditional rubber composite materials, polyurethane has better wear resistance, relatively high tear strength and elongation, wide hardness range, low rolling resistance, large carrying capacity, and excellent oil and chemical resistance (Fu et al., 2016). | af13851f0664500c7ade3056872049eac4196f2f6908e21a6a92e98646079548 |
| PDF_PAGE:3 | To address this challenge, we put forward a new thought (Qin et al., 2018): we replace polyester polyols and polyether polyols of the soft segments of existing polyurethane materials with hydroxyl-terminated solution-polymerized styrene-butadiene rubber (HTSSBR) of designed and optimized molecule structure. HTSSBR exhibits a glass transition temperature that can be easily adjusted in a wide temperature range, and HTSSBR with relatively high levels of 1,2-butadiene and low levels of styrene possessed glass transition temperature of–25∼–15◦C measured by DSC. The polyurethane elastomer material with this structural designed HTSSBR acting as soft segments reveals a higher tan δ at 0◦C than those of traditional materials, which means a better wet-skid resistance. | db94043e207a48e93e68f465e93136b5585d73971ddfc9aae5281c9a6787e465 |
| PDF_PAGE:7 | where ω is the frequency, εa is the amplitude of strain, σa is the amplitude of stress, δ is the phase diﬀerence between stress and strain, and tanδ is the loss factor. After the test cycling (Figure 6), the hysteresis loss of HTSSBR-PU is measured to be 0.85 J/r, which is signiﬁcantly lower than the hysteresis loss of the SSBR composites (4.89 J/r). Due to the heat accumulation caused by the dynamic energy loss, the temperature rise of HTSSBR- PU is 30.2◦C, but the temperature rise of SSBR composites incredibly reached 88.3◦C. | 1c754f99b3cf05dd99ef0bbe77ec7e5de9ec7609857d95e8c33df72cfc5309e2 |
