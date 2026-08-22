---
schema_version: 1
visible_id: Journal-001
internal_id: be3c24ef-7a65-5a77-93c7-5443ec982087
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 6eac26b30729b5db825ec1a2f50618c4bc6c75281c4874c435d8968d2e03c997
full_text_sha256: b6dd6dd0fa2b43f96509d0710a01034da6555a4f55e5850e10874980042dc2f4
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-001 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-001
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文系统评估了不同苯乙烯与乙烯基含量SSBR及共凝聚N-SSBR填充纳米二氧化硅复合材料的力学性能。结果表明，高乙烯基提升撕裂强度，高苯乙烯降低断裂伸长率；共凝聚工艺显著改善填料分散，降低Payne效应与内耗，并提高拉伸、撕裂强度及300%定伸模量。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | 25±2°C, ASTM D638, 500 mm/min | M01@PDF_PAGE:3 |
| 硬度测试 | 邵氏A硬度计 | M01@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 邵氏A硬度 | - | 56, 56, 57, 57, 56, 56 | - | - | M04@PDF_PAGE:6 |
| 300%定伸模量 | - | 3.5, 3.7, 3.9, 4.6, 3.1, 3.7 | MPa | - | M04@PDF_PAGE:6 |
| 拉伸强度 | - | 9.8, 10.7, 10.3, 11.9, 8.9, 10.3 | MPa | - | M04@PDF_PAGE:6 |
| 断裂伸长率 | - | 535, 522, 538, 489, 472, 455 | % | - | M04@PDF_PAGE:6 |
| 永久变形 | - | 6, 4, 6, 4, 6, 6 | % | - | M04@PDF_PAGE:6 |
| 撕裂强度 | - | 20.3, 21.5, 23.7, 25.5, 20.1, 22.2 | - | - | M04@PDF_PAGE:6 |
| Payne效应(ΔG') | N-SSBR/SiO2 vs SSBR/SiO2 | lower | - | N-SSBR/SiO2低于SSBR/SiO2 | M09@PDF_PAGE:6 |
| 0°C时tan δ | YK-2-1/YK-2-2 vs YK-1-1/YK-1-2 | higher | - | YK-2系列高于YK-1系列 | M05@PDF_PAGE:5 |
| 内耗tan δ | YK-3-1/YK-3-2 vs others | higher | - | YK-3系列略高于其他系列 | M07@PDF_PAGE:7 |

## 证据约束下的专业解释

- YK-3系列较高的苯乙烯含量限制了大分子链在拉伸应力下的变形与取向，导致其断裂伸长率较低。 （M03@PDF_PAGE:6）
- YK-2系列较高的乙烯基含量增强了分子链的抗撕裂能力，从而提高了撕裂强度。 （M06@PDF_PAGE:5）
- N-SSBR/SiO2纳米复合材料相比传统SSBR/SiO2表现出更高的拉伸、撕裂强度和300%模量，同时具有更低的Payne效应和内耗。 （M10@PDF_PAGE:8）
- 0°C时的tan δ作为湿地抓地力代理指标，YK-2系列因乙烯基含量高导致分子链难以松弛而数值较高。 （M05@PDF_PAGE:5）
- YK-3系列较高的tan δ反映了刚性苯乙烯基团在应变下产生更剧烈的摩擦，导致内耗增加。 （M07@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 力学性能仅在单一温度(25±2°C)和应变速率(500 mm/min)下测试，无法全面反映动态或低温工况表现。
- tan δ仅作为湿地抓地力和内耗的代理指标，未进行直接轮胎测试验证。
- Payne效应基于小应变储能模量差异评估，可能无法完全表征大变形下的网络行为。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | The mechanical properties of all vulcanizates were measured at (25 6 2)8C according to ASTM D638 with a CMT4104 electrical tensile tester (SANS, Shenzhen, China) at a tensile rate of 500 mm/min. The Shore A hardness of the vulcanizates was meas- ured with a rubber hardness apparatus made by the 4th Chemical Industry Machine Factory (Shanghai, China). | 4f09b110e9c2055223feff741eaf1adc5b15bd8dc10d38b91c30017a196c36ee |
| PDF_PAGE:3 | Transmission electron microscopy (TEM) photo- graphs of the microstructures of organically modi- ﬁed silica-SSBR composites were performed on an H-800-1 transmission electron microscope (Hitachi Corp., Tokyo, Japan), with an acceleration voltage of 200 kV. The mechanical properties of all vulcanizates were measured at (25 6 2)8C according to ASTM D638 with a CMT4104 electrical tensile tester (SANS, Shenzhen, China) at a tensile rate of 500 mm/min. | f9a21b452ae8b9dd415ada14daae847318e8c77ac88f31df8f1847fd75020101 |
| PDF_PAGE:6 | It can be seen from Table II that YK-3-1 and YK-3- 2 have slightly lower elongation at break than other two series of samples. It is possibly because higher styrene content of YK-3 leads to difﬁcult deforma- tion and orientation of its macromolecular chains under tensile stress so that YK-3-1 and YK-3-2 samples are ruptured at lower elongation. | 5c116a581a4bf98ece7e331080a761b9a40959ad30b7936a043ccefb2a262355 |
| PDF_PAGE:6 | Shore A hardness 56 56 57 57 56 56 Modulus at 300%c (MPa) 3.5 3.7 3.9 4.6 3.1 3.7 Tensile strengthd (MPa) 9.8 10.7 10.3 11.9 8.9 10.3 Elongation at breake (%) 535 522 538 489 472 455 Permanent setf (%) 6 4 6 4 6 6 Tear strengthg (KNm21) 20.3 21.5 23.7 25.5 20.1 22.2 | 54b3867daa005e19073d9b0522725e6c8c5c4678721039a28d6552514fdce1b0 |
| PDF_PAGE:5 | From Figure 4, it can be seen that the glass-transi- tion temperature and tan d values at 0 °C (i.e., wet- skid resistance) of YK-2-1 and YK-2-2 are higher than those of corresponding YK-1-1 and YK-1-2, respectively. It is possibly because YK-2 has higher vinyl content than YK-1 so the macromolecular chains are hard to relax. | 47123e71ea0f77874b5cb7f7c944971228797954cfd8fd733c1200a709218d5a |
| PDF_PAGE:5 | The data in Table II shows that, YK-2-1 and YK-2- 2 have relatively higher tear strength than other two series of samples. It is possibly because higher vinyl content of YK-2 leads to increasing chain tear resist- ance so that YK-2-1 and YK-2-2 samples need more strength to be torn. | a7c2c0f664cea00d1f639520ba323ce650a53127b5cf4caaa994272d1ad0d852 |
| PDF_PAGE:7 | Figure 6 also shows that the tan d values (i.e., in- ternal friction loss values) of YK-3-1 and YK-3-2 are slightly higher than the other two series of samples. It is possibly because higher styrene content of YK-3 leads to severe friction among these rigid groups under a certain strain. | c36c7e975a7d88063cfa33bd5d31c451bd4a4cee0594bc99b530c2a55170b62d |
| PDF_PAGE:5 | G0 versus T and tan d versus T curves of four vul- canizates (YK-1-1, YK-1-2, YK-2-1, and YK-2-2) are shown in Figure 4. | 49039b3e94d73d581de48c0aa48e077e0b51460d6bb81d98a7acc23518e8c3ed |
| PDF_PAGE:6 | Figure 5 shows that, compared with SSBR/SiO2 nanocomposites, the DG0 (the difference value between G0 in 0.28 and 100% of the strain) of N- SSBR/SiO2 nanocomposites are lower (i.e., a lower Payne effect).16 Payne effect usually is the measure- ment of the three-dimensional network construction for the ﬁller-ﬁller interaction and polymer-ﬁller interaction. The lower Payne effect manifests the | b6d45f9a8b4e5f0ce5c3e38a63808bc3b95c35f090c93c0476851917c64db5e5 |
| PDF_PAGE:8 | The tensile strength, tear strength, and modulus at 300% of the N-SSBR/SiO2 nanocomposites are all slightly higher than those of SSBR/SiO2 nanocompo- sites. Moreover, the N-SSBR/SiO2 nanocomposites have lower Payne effect and internal friction loss values. | 1f7593e1bd9625e0a1b498cd3a14c8896d9f26ff8d98e546f65a850bf9635f8a |
| PDF_PAGE:4 | Figure 3 G0 T and tan d T curves of crude rubbers and co-coagulated rubbers: (a) YK-1/YK-1-0, (b) YK-2/YK- 2-0, and (c) YK-3/YK-3-0. | d137850452360fb9ea32386846e7962b61b8dbb0fdb7cd3892b95d0533bf6319 |
| PDF_PAGE:5 | Figure 4 G0 T and tan d T curves of SSBR/SiO2 and N-SSBR/SiO2 nanocomposites: (a) YK-1-1/YK-1-2 and (b) YK-2-1/YK-2-2. | d3d16ffd13fb738df9cfd439545fbbcf9860f4d7a93fd99e2da34223f30df884 |
