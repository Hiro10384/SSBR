---
schema_version: 1
visible_id: Journal-021
internal_id: 291ac88c-3880-565c-a3e3-d48c4ba189a3
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: fcabeeee756794dbd2b29635903274086395ba9e755e7415d2e7e8dce8f04f7a
full_text_sha256: a0a697aa6a88b524e58dec574c8fe59a754e2d2b1c306020629c43f9474795f6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-021 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-021
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过溶液聚合引入β-月桂烯改性S-SBR，利用异亚丙基单元增加交联点，优化了炭黑分散性并提升了湿抓地力。拉伸强度与断裂伸长率随月桂烯含量先升后降，最优配比（St:My:Bd=3:3:4）下分别达12.90 MPa和621.73%。动态力学分析显示0℃ tan δ显著高于S-SBR，而60℃ tan δ增幅较小，表明湿抓地力提升且滚动阻力未明显恶化。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与撕裂测试 | CMT4104仪器，ISO 372005与ISO 34/1-1994标准 | M01@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | St:My:Bd = 3:3:4 | 12.90 | MPa | - | M10@PDF_PAGE:2, M02@PDF_PAGE:9 |
| 断裂伸长率 | St:My:Bd = 3:3:4 | 621.73 | % | - | M10@PDF_PAGE:2, M02@PDF_PAGE:9 |
| 拉伸强度 | Emulsion-polymerized | - | - | 较低，受PDI=1.66及凝胶%影响 | M02@PDF_PAGE:9, M04@PDF_PAGE:9 |
| 100%定伸应力 | - | 2.57, 1.76, 2.73, 3.69, 1.06 | MPa | - | M07@PDF_PAGE:8 |
| 邵氏A硬度 | - | 59.3 to 70.8 | - | 随月桂烯含量增加而升高 | M08@PDF_PAGE:8 |
| 0℃ tan δ | S-SMBR vulcanizates | - | - | 均高于S-SBR，指示高湿抓地力 | M05@PDF_PAGE:9 |
| 60℃ tan δ | S-SMBR vulcanizates | - | - | 随月桂烯含量增加增幅较小，滚动阻力无明显上升 | M05@PDF_PAGE:9 |
| 初始储能模量 | S-SBR | 918 | kPa | 小应变振幅下最大，呈现显著Payne效应 | M12@PDF_PAGE:8 |
| 力学性能 | Free radical polymerization product | 6.4 | MPa | 低于溶液法，因交联/支化产生凝胶 | M11@PDF_PAGE:2 |

## 证据约束下的专业解释

- 异亚丙基单元提供额外交联点，使力学性能随月桂烯含量先升后降；溶液聚合避免了乳液法的凝胶与宽分布问题。 （M06@PDF_PAGE:8, M04@PDF_PAGE:9）
- 0℃ tan δ作为湿抓地力代理指标显著优于S-SBR，而60℃ tan δ增幅有限，表明滚动阻力未明显恶化。 （M05@PDF_PAGE:9）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ仅作为轮胎性能的代理指标，未报告直接轮胎路试数据
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | Differential scanning calorimetry (DSC) was conducted with a Q2000 differential scanning calorimeter (TA Instruments, New Castle, America) under nitrogen purging at a heating rate of 10 C/ min from −100 to 100 C. To erase thermal his- tory, the glass transition temperature (Tg) was determined from the second heating run. Tensile and tear properties were determined using a CMT4104 electrical tensile instrument (Shenzhen SANS Test Machine Co, Ltd., Shenzhen, China) according to the ISO 372005 and ISO 34/1-1994 protocols, respectively. | 7d50a1a2e6eea0cb56583691b43a35ff1b0f14484e4509d973efb8c924113025 |
| PDF_PAGE:9 | the tensile strength and elongation at break were excellent up to 12.60 MPa and 621.73% (St:My:Bd = 3:3:4). In addition, the com- parison of the fourth and ﬁfth groups of data indicated that the tensile strength and the crosslink density of the emulsion- polymerized styrene–myrcene rubber were lower, due to the higher PDI and gel production of the polymer obtained by emulsion poly- merization (PDI = 1.66, gel% = 5%)17. | fdfd762b3fe2144b89c4f794a2c607514f29d7b61d40b154e17482d55f5c1f1c |
| PDF_PAGE:3 | 1.5 min under argon before test. Dynamic mechanical thermal analysis was conducted using a VA 3000 dynamic mechanical ther- mal analyzer (01 dB-Metravib Co, France) for a rectangular speci- men (12 mm × 12 mm × 1 mm), and the analyzer was operated in the tension mode. The test was conducted at a frequency of 1 Hz and 0.1% dynamic strain over a temperature sweep range from −80 to 80 C. | 5e3b5fdd66bd00663ffacd5c1b812899eb330be1b17902720318799a8ded7b80 |
| PDF_PAGE:9 | In addition, the com- parison of the fourth and ﬁfth groups of data indicated that the tensile strength and the crosslink density of the emulsion- polymerized styrene–myrcene rubber were lower, due to the higher PDI and gel production of the polymer obtained by emulsion poly- merization (PDI = 1.66, gel% = 5%)17. Furthermore, the control of the microstructure of the emulsion-polymerized styrene–myrcene rubber was not satisfactory, which resulted in 1,2-vinyl and 3,4-microstructural defects.19 However, all of the aforementioned problems could be solved by solution polymerization. | d928f74e42ae6fec351f126aa8b47da4bda947fae2b1732d0ac6caaf5e00ba3b |
| PDF_PAGE:9 | Dynamic Mechanical Properties of S-SMBR Vulcanizates The dynamic mechanical analysis of the S-SMBR vulcanizates with varying myrcene contents was performed, and the results were pres- ented in Figure 9. According to Figure 9, the tan δ values at 0 C for S-SMBR vulcanizates were all higher than those of S-SBR, indi- cating that a high wet skid resistance35 could be attained by incorpo- ration of myrcene. However, as the myrcene content increased, a smaller increase of tan δ was observed at 60 C (Supporting Infor- mation Table S6), conﬁrming a less noticeable increase in rolling resistance. | da700653d943bc2a1b682d8f720a4c053a5dcb8dfc83aa0104a2b73da8961823 |
| PDF_PAGE:8 | On the other hand, with the increase in the myrcene content, the tensile strength and the elongation at break clearly exhibited a tendency to increase ﬁrst and then decrease (the ﬁrst four groups of data in Table III). This was due to the presence of the additional crosslinking point gener- ated by the isopropylidene [ CH C(CH3)2] unit in myrcene, which increased the crosslink density. When the crosslink density initially increased, both the tensile strength and the elongation at break increased. | 978313d130096356434ec9592686c2dacef74a776d8506a435e570c7bbaefa96 |
| PDF_PAGE:8 | 100% modulus (MPa) 2.57 1.76 2.73 3.69 1.06 | 7c2137ff6534affe1d759d305806cf10b09df346279e3a766b30d6adce9e8842 |
| PDF_PAGE:8 | On the one hand, with the increase in the myrcene content in S-SMBR, the rubber’s Shore A hardness increased from 59.3 to 70.8, and resilience improved, which was manifested in the form of a reduction in the permanent deformation. On the other hand, with the increase in the myrcene content, the tensile strength and the elongation at break clearly exhibited a tendency to increase ﬁrst and then decrease (the ﬁrst four groups of data in Table III). | cae71917da2873c609f104448c5bf4ce621514a9262b2fa7869debe5337dacb6 |
| PDF_PAGE:2 | Tensile and tear properties were determined using a CMT4104 electrical tensile instrument (Shenzhen SANS Test Machine Co, Ltd., Shenzhen, China) according to the ISO 372005 and ISO 34/1-1994 protocols, respectively. The chemical crosslink density of the vulcanized rubber was measured by the equilibrium swelling method. The operation process and calculation method are described in the Supporting Information. | b396f54d9649eae646a511aa23d8ab965f769a3334bda8cad0b53221dda8c0ff |
| PDF_PAGE:2 | The results showed that the introduction of a long nonpolar pendant group containing isopropylidene imparted unique and novel performance characteristics to this new structural rubber. With the increase of myrcene content to a certain value (styrene:myrcene:butadi- ene = 30:30:40), the vulcanized rubber exhibited a better physical and mechanical performance (with the tensile strength at 12.90 MPa and the elongation at break up to 621.73%). Moreover, the dispersibility of the carbon black ﬁller was signiﬁcantly improved by the introduction of myrcene and a high wet skid resistance was achieved when the material was used for the tread rubber of green tires. | 6f5cef0badc45e73b0b3933f6b13efc99436cea882ea719392b218c718364111 |
| PDF_PAGE:2 | Early work by David15 presented emulsion copolymerization of styrene/methyl methacrylate and myrcene initiated by 2,2-azobisisobutyronitrile, wherein a higher molecular weight (20 000 Da) but a lower conversion rate (5–13%) was obtained. In the last 3 years, additional works initiated by free radi- cals have been investigated.16–24 However, those studies revealed that free radical polymerization did not produce ideal results as they encountered issues such as longer reaction time (>15 h),16 uncon- trollable microstructure, and unsatisfactory conversion rate (only up to 80%).19 In addition, crosslinked or branched products could eas- ily produce gels, which would directly lead to lower performance of the rubber (with the mechanical performance at 6.4 MPa and the elongation at break at 396%).16 Since 2015, some literatures25–29 | f8c827d282a590eaaf169fa271ad2c4719a2b8307a08c329045f115b73c3bc96 |
| PDF_PAGE:8 | the initial storage modulus (G00) of S-SBR was the largest (918 kPa) at small strain amplitude; the ﬁller tended to form a continuous phase, and a strong network structure formed between the ﬁllers. This evident Payne effect for the S-SBR was consistent with the processing phenomena previously described. | d6906817e288cf6de6c52c6ab97aeeb4d46f5d95efe7918bd2dba20c122b9c5b |
