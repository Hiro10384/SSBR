---
schema_version: 1
visible_id: Journal-058
internal_id: 717ed182-2687-55db-982a-9f850346b22c
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: d238843ef65e23754c6494231eb161d7855a056912ac02d72b29fdf8645c9ff8
full_text_sha256: 75bb7ee80e7d55330d541888b9f686b580b11f94b1732cfdf122e782a8116af2
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-058 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-058
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

针对原位与外源二氧化硅填充的SSBR复合材料，采用WLF修正的线性摩擦测试、旋转鼓式磨耗测试及纯剪切撕裂疲劳分析评估其摩擦、耐磨与裂纹扩展行为。结合DMA测定玻璃化转变温度与交联密度，阐明硅烷偶联剂改性、填料类型及硫化状态对分散性、表面形貌及抗撕裂性能的调控机制。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 撕裂疲劳分析仪/纯剪切测试 | 无缺口试样宽度W1=80 mm与W2=60 mm，从应力-应变曲线卸载循环测量弹性纯剪切应变能密度w以消除边缘效应 | M10@PDF_PAGE:6 |
| 动态机械分析(DMA) | 温度扫描模式，频率10 Hz，用于测定未填充橡胶及二氧化硅复合材料的Tg | M03@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 硬度 | i-30s | 59 | Shore A | 原位硅烷改性 | M01@PDF_PAGE:5 |
| 交联密度 | Gum | 1.463 | 10−4 g/cm3 | 未填充基准 | M01@PDF_PAGE:5 |
| 交联密度 | i-30s | 2.718 | 10−4 g/cm3 | 原位硅烷改性 | M01@PDF_PAGE:5 |
| 交联密度 | SSBR-Gum | 1.463 | 10−4 g/cm3 | 未填充基准 | M02@PDF_PAGE:12, M01@PDF_PAGE:5 |
| 交联密度 | i-30s_TC50 | 2.232 | 10−4 g/cm3 | TC50硫化状态 | M02@PDF_PAGE:12, M01@PDF_PAGE:5 |
| 撕裂疲劳指标 | SSBR-Gum | 2.9 | - | 未填充基准 | M02@PDF_PAGE:12 |
| 撕裂疲劳指标 | i-30s_TC50 | 5.4 | - | TC50硫化状态 | M02@PDF_PAGE:12 |
| 滚动阻力代理指标(tan δ) | - | - | - | 约60°C温区较低滞后与较小tan δ指示更低滚动阻力 | M06@PDF_PAGE:8 |

## 证据约束下的专业解释

- 硅烷偶联剂改善纳米/微米级分散性，使磨耗表面较未改性沉淀或原位二氧化硅样品更平滑（M12）。 （M12@PDF_PAGE:9, M02@PDF_PAGE:12）
- 通过调整硫化状态(TC90至TC50)匹配交联密度后，原位二氧化硅未改性化合物表现出优于外源二氧化硅的裂纹扩展性能；但引入硅烷会略微降低裂纹扩展特性（M12）。 （M12@PDF_PAGE:9, M02@PDF_PAGE:12）
- 约60°C附近的tan δ被用作滚动阻力与燃油效率的代理指标，而非直接轮胎测试（M06）。 （M06@PDF_PAGE:8, M09@PDF_PAGE:2）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 摩擦测试仪速度上限低于1 m/s，需依赖WLF原理外推计算10 mm/s条件下的测试温度，存在模型假设误差（M03）。
- 滚动阻力评估仅基于60°C附近的tan δ作为代理参数，未进行直接轮胎路试验证（M06）。
- SSBR本身不具备机械变形诱导结晶能力，限制了本征自增强效果，性能提升完全依赖填料体系选择（M08, M09, M11）。
- 磨耗表面形貌仅通过SEM定性观察粗糙度差异，缺乏定量表面粗糙度参数（M12）。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Table 1. Glass transition temperatures of elastomer compounds and the calculated temperatures for the friction measurement by using the WLF principle. Gum −27.8 14.96 42 1.463 i-30 −27.8 14.96 56 2.128 i-30s −26.0 15.63 59 2.718 x-30 −28.2 14.81 56 1.571 x-30s −26.8 15.33 57 2.202 2.3.5. Abrasion Test Sample Tg/◦C Tcalc Calculated Temperature/◦C Hardness Shore A Crosslink Density/ 10−4 g/cm3 The abrasion experiments were conducted in a rotary drum abrasion tester (Bareiss Prüfgerätebau GmbH, Oberdischingen, Germany, DIN ISO 4649 [24]) using 10 N static load. Circular samples with dimensions ∅16.1 mm × 4.2 mm were tested. The abrasion resistance index (ARI) was calculated by the standard given formula in Equation (1). | fd58b047f6af3d0d3050c6e7dcd5756c2373976863e5b8dbcc266340db146c59 |
| PDF_PAGE:12 | Materials 2020, 13, 270 12 of 14 Table 2. Tear fatigue behavior of SSBR compounds ﬁlled with diﬀerent silica systems with a reference to crosslinking density. SSBR-Gum 1.463 2.9 i-30s_TC50 2.232 5.4 | 0815c7209a1d45100c4d57ed8014b50fb48c16a55b3fb1cfce204144e370047f |
| PDF_PAGE:5 | Materials 2020, 13, 270 5 of 14 The friction tester in our experiments is limited to velocities lower than 1 m/s. For this, we used the time-temperature superposition principle (Williams–Landel–Ferry (WLF) equation) to calculate the correct temperature for 10 mm/s (the measurable velocity of the machine). Therefore, the test temperature was determined using the universal WLF constants (C1 = 17.44 and C2 = 51.6 K) with help of the glass transition temperature of composites (Tg). The Tg values of the unﬁlled rubber as well as the silica-ﬁlled composites were determined by dynamic mechanical measurements (temperature sweep mode at a frequency of 10 Hz) [20]. Figure 1. (a) Setup of the friction tester (schematically) reprinted from Reference [22] with permission from Elsevier and (b) an example test specimen. Derived from the Tg of the elastomer compounds and the WLF principle, the temperature Tcalc was calculated to be ca. 15 ◦C for a velocity of 10 mm/s (see Table 1). This temperature Tcalc was further used in our experimental measurements. Table 1. Glass transition temperatures of elastomer compounds and the calculated temperatures for the friction measurement by using the WLF principle. | 39bb571d471f94b32ba6b5f3d7284f272c7e12a41f3873d9caa390ffac7d2cb3 |
| PDF_PAGE:2 | Carbon blacks are the major class of reinforcing materials for rubbers fulﬁlling the requisite properties for more than a century due to its ability to oﬀer outstanding mechanical performance [17,18]. However, in the last few decades, precipitated silica is emerging as a potential candidate and has partially or fully replaced carbon black, mainly due to lower rolling resistance and improved wet grip properties in tire applications despite sensitively varying tear strength values and crack resistance properties [16,19]. | 6c75b53b536bfb4577ee94986a6ee5a9a1a3ce64a0368b89127ff9c4426df7ba |
| PDF_PAGE:2 | However, in the last few decades, precipitated silica is emerging as a potential candidate and has partially or fully replaced carbon black, mainly due to lower rolling resistance and improved wet grip properties in tire applications despite sensitively varying tear strength values and crack resistance properties [16,19]. However, poor nano/microscale dispersion and interaction with rubber is one of the critical issues encountered with silica and is strongly inﬂuencing the failure properties of rubber products. However, these issues have been overcome through multi-stage mixing and by incorporating suitable silane coupling agents. | 39f7709f13bc4d81d9dbdafb6b5b46a531ba7760a3282694471be24803fb8a1a |
| PDF_PAGE:8 | Lower rolling resistance contributes to better fuel eﬃciency of the vehicle. Lower rolling resistance can be observed when the rubber compounds display lower hysteresis and smaller tan δ in the temperature range around ca 60 ◦C as well as with a reduced rolling friction. | 7c4d5cedeaf27bc9950c878c28323b5b1bdffb55cd28abc1936bc962c7ebc8b6 |
| PDF_PAGE:13 | Investigation of Mechanical and Fracture Mechanical Properties of Elastomers Filled with Precipitated Silica and Nanoﬁllers Based upon Layered Silicates. Rubber Chem. 2004, 77, 662–677. | 2cf3e37102d9a3416914fa3e28ff8feb96061a3915c41102d6f1241aec239a44 |
| PDF_PAGE:2 | Therefore, the rubbers display poorer tear strength and crack propagation characteristics. These synthetic rubbers do not have the ability to crystallize during mechanical deformation [13]. Technically, for such non-crystallizable rubbers, the reinforcement is mainly enhanced only via a proper selection of ﬁllers [14–16]. | 9e5f600e4fd505164409572159d35dbfd83b25f5020fceaea1e6daa5fb4768ea |
| PDF_PAGE:2 | carbon nanotubes, or graphene nanoplatelets have been emerging, which, due to their nanoscale and their special aspect ratios, oﬀer reinforcements beyond carbon black or silica [6–12]. Non-crystallizable rubbers like styrene butadiene rubber and acrylonitrile butadiene rubber have no self-reinforcement behavior. Therefore, the rubbers display poorer tear strength and crack propagation characteristics. | 6e392b0b29e93c9da2dbb6432ba60f56ab6fac915da41ff85e0dc323f41ac03f |
| PDF_PAGE:6 | Hereby, w is the elastic pure shear strain-energy density, measured from the unloading cycle of the stress-strain curve of an un-notched sample. Two un-notched pure shear specimens with diverse widths (W1 = 80 mm and W2 = 60 mm) were employed for evaluating the pure shear elastic strain energy density w to eliminate the energy contribution of the edge eﬀect region. | b841869af363f0c83cbc63b62b46b21a7e54de384e86eba466d9bdc417313950 |
| PDF_PAGE:2 | Non-crystallizable rubbers like styrene butadiene rubber and acrylonitrile butadiene rubber have no self-reinforcement behavior. Therefore, the rubbers display poorer tear strength and crack propagation characteristics. These synthetic rubbers do not have the ability to crystallize during mechanical deformation [13]. | 5097a5a0bb7f04aa2293cbaf49af16b29e063c1af753538d63673360a4d2c909 |
| PDF_PAGE:9 | To understand the abrasion behavior in detail, the topology of abraded surfaces is investigated by SEM spectroscopy and their respective micrographs are given in Figure 7. The abraded surfaces of SSBR samples ﬁlled with precipitated silica and in-situ silica compounds without the coupling agent TESPT are found to be rough in comparison with the silane modiﬁed samples. | df571bc6a182191af918a71c59a07e4cf8d1f5445551634d3098fb22029615ff |
