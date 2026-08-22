---
schema_version: 1
visible_id: Journal-043
internal_id: 890970d3-896e-5866-aee2-0b8f5edef927
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 84fc447e151932bfb7328cb35d692f6fd0c3ef1f0ea4a62d2c020fad196efa67
full_text_sha256: d68bc4fbf22eb993e445c286d5ce4146ccf88e0122ae0631476d034593866cc4
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-043 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-043
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

基于DMTA、应力-应变及RPA测试，评估了S-ESSBR/EBR与S-SSBR/BR-Si75纳米复合材料的动态力学性能。表2数据显示不同样品的Tg和0 °C tan δ值存在显著差异。tan δ在0 °C和7%应变下分别作为湿地抓地力和滚动阻力的代理指标。环氧改性通过调节相相容性与界面相互作用影响Tg及应变依赖性摩擦行为，并提升高应变模量与拉伸强度（至EBR12）。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械热分析 (DMTA) | 温度扫描测定tan δ峰值温度定义为Tg；记录0 °C tan δ | M03@PDF_PAGE:8, M08@PDF_PAGE:7 |
| 应变依赖性tan δ测试 | 低应变至高应变范围测量tan δ变化 | M02@PDF_PAGE:7, M05@PDF_PAGE:7, M06@PDF_PAGE:7, M10@PDF_PAGE:7 |
| 应力-应变测试 | 测定拉伸强度与断裂伸长率 | M04@PDF_PAGE:7, M07@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| tan δ at 0 °C | S-ESSBR/BR | 0.745 | - | - | M03@PDF_PAGE:8 |
| tan δ at 0 °C | S-ESSBR/EBR4 | 0.669 | - | - | M03@PDF_PAGE:8 |
| tan δ at 0 °C | S-ESSBR/EBR8 | 0.617 | - | - | M03@PDF_PAGE:8 |
| tan δ at 0 °C | S-ESSBR/EBR12 | 0.762 | - | - | M03@PDF_PAGE:8 |
| tan δ at 0 °C | S-ESSBR/EBR16 | 0.742 | - | - | M03@PDF_PAGE:8 |
| tan δ at 0 °C | S-SSBR/BR-Si75 | 0.246 | - | - | M03@PDF_PAGE:8 |

## 证据约束下的专业解释

- tan δ在0 °C的值被用作轮胎胎面湿地抓地力的代理指标；S-ESSBR/EBR12的该值较S-SSBR/BR-Si75提高210%。 （M01@PDF_PAGE:8）
- tan δ在7%应变下的值反映滚动阻力；S-ESSBR/EBR复合材料的该值随EBR环氧度增加先降后升。 （M05@PDF_PAGE:7, M10@PDF_PAGE:7）
- Tg变化受相相容性改善（降低Tg）与二氧化硅-聚合物界面相互作用增强（升高Tg）的平衡控制。 （M03@PDF_PAGE:8, M08@PDF_PAGE:7）
- S-SSBR/BR-Si75中橡胶链被包裹于填料聚集体内导致低应变tan δ较低，而高应变下因分散差和界面弱导致tan δ快速上升。 （M06@PDF_PAGE:7）
- S-ESSBR/EBR复合材料在低应变下模量较低、高应变下模量较高，且EBR12样品表现出最高拉伸强度。 （M04@PDF_PAGE:7, M07@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ仅作为湿地抓地力与滚动阻力的代理指标，未提供直接轮胎路试数据。
- DMTA测得的Tg定义与DSC不同，且未报告DSC结果。
- 交联密度差异可能干扰部分力学趋势的直接归因。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | The S-SSBR/BR-Si75 nanocomposite has the lowest tan δ peak due to poor dispersion. Usually, the wet skid resistance of tire tread can be predicted by the tan δ at 0 ◦C [56]. Compared with S-SSBR/BR-Si75 nanocomposite, the tan δ values at 0 ◦C of the S-ESSBR/EBR12 nano­ composite is enhanced by 210%. | 3e7168a426f740bed86980fc69fc844eb196b666d93d64aac087807d6e350ff9 |
| PDF_PAGE:7 | 10(a) exhibits the strain dependence of loss factor (tan δ) of the S-ESSBR/BR, S-ESSBR/EBR and S-SSBR/BR-Si75 nanocomposites. The filler network isn’t destroyed at low strain and the internal friction of the nanocomposites is from the friction of rubber molecular chains [8,48]. The filler network is gradually broken down as the strain increases and the internal frictions are primarily influenced by both the filler-filler friction and the filler-rubber interaction [15,30]. | 908741dfd14899d0d81f863d0dbcc16d3f44c1954fabf9a49ce4a533478637d3 |
| PDF_PAGE:8 | Table 2 Tg and tan δ at 0 ◦C by DMTA. sample Tg (◦C) tan δ at 0 ◦C S-ESSBR/BR 3.2 0.745 S-ESSBR/EBR4 −0.7 0.669 S-ESSBR/EBR8 −9.0 0.617 S-ESSBR/EBR12 −7.0 0.762 S-ESSBR/EBR16 −5.4 0.742 S-SSBR/BR-Si75 −19.8 0.246 better phase compatibility and lower Tg of −9 ◦C. For S-ESSBR/EBR12 and S-ESSBR/EBR16 nanocomposites, Tg increases because silica-epoxidized rubber interaction plays a major role. Compared with the S-ESSBR/EBR nanocomposites, the S-SSBR/BR-Si75 nanocomposite has a lowest Tg of −19.8 ◦C, showing the S-ESSBR/EBR nanocomposites have stronger the interfacial interaction. The Tg of S-ESSBR is 3.4 ◦C in Fig. S3 (Supporting Information) while the Tg of S-ESSBR/BR is 3.2 ◦C. The close Tg indicates that more silica nanoparticles stay in the ESSBR phase due to nonpolar BR. The broad­ ness of the peak of the S-ESSBR/EBR4 nanocomposite increases and the peak height decreases, indicating a formation of an interphase between the two rubbers [54]. The height of tan δ peak at Tg indicates mobility extent of the rubber molecular chain [55]. The epoxy groups on the EBR enhances interpenetration and entanglement of two phases to restrict the motion of the polymer chains. For S-ESSBR/EBR8 and | b34fb4787241962997775fbbc2dd100a58f0da964e18c817f21eea79386e4501 |
| PDF_PAGE:7 | As EBR’s epoxidation degree in­ creases, tensile strength increases except S-ESSBR/EBR16 nano­ composite and elongation at break decreases. The decrease in tensile strength of S-ESSBR/EBR16 is due to its too high crosslinking density. The S-ESSBR/EBR12 shows the highest tensile strength. | 0301771a6c455c279b4b336802408c6f2c6fac5f866ccabd0ca285ca6ebbe9d8 |
| PDF_PAGE:7 | In contrast, the S-ESSBR/EBR nanocomposites show higher tan δ at low strain because of weak filler network and lower tan δ at high strain because of strong interfacial interaction. In the tire industry, tan δ at 7% strain can reflect the rolling resistance [43]. The S-ESSBR/BR nano­ composite shows the highest tan δ due to its the lowest crosslinking density. | 1b8215b1f5c918ad6fcc27cb8bd8b7b88fb211e11e9004c2a27d8397a883bf61 |
| PDF_PAGE:7 | For S-SSBR/BR-Si75 nanocomposite, rubber molecular chains are occluded in the filler ag­ gregates and the less rubber molecular chains take part in the friction, resulting in a low tan δ at low strain. With increasing strain, tan δ rapidly rises because of the poor dispersion and weak interfacial interaction. In contrast, the S-ESSBR/EBR nanocomposites show higher tan δ at low strain because of weak filler network and lower tan δ at high strain because of strong interfacial interaction. | 9fc9d7a6b2dfbb4b61239021505a4ca5ac1ab599beec9c0df3a621f1eea4ac49 |
| PDF_PAGE:7 | 11(a) shows stress-strain curves of the S-ESSBR/BR, S-ESSBR/ EBR and S-SSBR/BR-Si75 nanocomposites. The tensile strength and elongation at break are compared in Fig. The S-ESSBR/EBR nanocomposites have lower moduli at low strain and higher moduli at high strain than the S-SSBR/BR-Si75 nanocomposite. | f5827a4d1a10092e8bcb52182af359744461a113fbc1a7783c58e88bfcaea220 |
| PDF_PAGE:7 | DMTA is performed and the tan δ dependences of the S-ESSBR/BR, S- ESSBR/EBR and S-SSBR/BR-Si75 nanocomposites on temperature are showed in Fig. 12. Corresponding data of Tg and tan δ at 0 ◦C are listed in Table 2. The curves of BR, EBR, ESSBR are provided in Fig. S2 (Supporting Information). The temperature at the maximum tan δ is defined as Tg. All nanocomposites exhibit a single Tg. With increasing epoxidation degree of EBR, Tg of the S-ESSBR/EBR nanocomposites decreases and then increases. In theory, the shift in Tg is determined by a change in phase compatibility and silica-polymer interaction [53]. A good compatibility between phases shifts Tg toward lower temperature. By contrast, interfacial interaction shifts Tg to a higher temperature. The change in Tg of the S-ESSBR/EBR nanocomposites is thought to be the counterbalancing effect of two factors. From S-ESSBR/BR to S-ESS­ BR/EBR8 nanocomposites, Tg decreases because the improvement of phase compatibility plays a major role. For the S-ESSBR/EBR8 nano­ composite, ESSBR and EBR with same epoxidation degree lead to a | 0a96465efe54290fc24907671dd1275d0c392b46f73e69431b859a828f06d951 |
| PDF_PAGE:11 | and PVC/ENR50 binary blends and PVC/ENR50/NBR ternary blends by DMA and solid state NMR, Eur. 37 (1) (2001) 167–178. | 30cd745924e0d7dfbdfaa807c9417e2a48d918836c686da4c1c90e21d8e4857c |
| PDF_PAGE:7 | In the tire industry, tan δ at 7% strain can reflect the rolling resistance [43]. The S-ESSBR/BR nano­ composite shows the highest tan δ due to its the lowest crosslinking density. The tan δ values at 7% strain of the S-ESSBR/EBR nano­ composites decrease and then increase with increasing epoxidation de­ gree of EBR. | 7acc9ba1cb9e17cb27e3aaed6ecdd1ba8cfa4a7941a65ad004a1a1ee82cd1775 |
| PDF_PAGE:6 | A decrease in the storage modulus (G′) in filler/rubber compounds with an extending strain is called Payne effect. It can be characterized by the difference between initial G′ and G′ at the largest strain. Payne effect is related with the filler dispersion and filler-rubber interactions [40]. | 8070d235cdc428d9edcaa9926ca6797918f83afab07c0163d28753c751351e2e |
| PDF_PAGE:2 | In this work, the ESSBR and EBR are synthesized with an oxidant H2O2 and reaction-controlled phase transfer catalyst CPC-PW4O16 as shown in Fig. 1, which avoids the use of organic peracid and reduces the side reactions. ESSBR with the epoxidation degree of 8% is blended with EBR with different epoxidation degree and then the S-ESSBR/EBR nanocomposites were prepared. The microstructure and performance of S-ESSBR/EBR nanocomposites were investigated and compared with the silica reinforced SSBR/BR(S-SSBR/BR-Si75) nanocomposite using Si75 as SCA. The S-ESSBR/EBR nanocomposite has high wet skid resistance, low rolling resistance and excellent abrasion resistance. Moreover, the S- ESSBR/EBR nanocomposites without using SCA are eco-friendly and have an application prospect in producing green tire tread. Rubber nanocomposites were prepared according to Table 1. Firstly, ESSBR with epoxidation degree of 8% and EBR with different epoxida­ tion degrees or BR were masticated for 2–3 min on a two-roll mill at a gap of 1 mm. Secondly, ZnO, stearic acid, antioxidant, and wax were added successively, followed by five times side cuts at both the left and right, and a triangle package was implemented 3 times. Thirdly, the compound was sheeted and subjected to heat treatment at 150 ◦C for 5 min on a heated two-roll mill for facilitating reaction between epoxy groups on the rubber and silica. Then, the obtained compound was removed and cooled until room temperature. Finally, the sulfur and curing accelerators were added, followed by five times side cuts at both the left and right. Then, a triangle package was implemented 8 times and thin-passing for 8 times. Exported slices were allowed to stand for above | a27d1592680d19f8622d5f0cb98d2120eebe1b58ffec18cc15de939271592939 |
