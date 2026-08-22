---
schema_version: 1
visible_id: Journal-006
internal_id: daae6089-4104-5b6f-a4a1-8adec8a4eb60
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3a1da88a4b51513566f3d10d7906d55d3cc05edd78f8a46a51574939d92d3157
full_text_sha256: 9d02e624867418e382400213977788b404d13063343881a91967f2dffc1b6182
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-006 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-006
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文研究了膨胀石墨（EG）和改性膨胀石墨（MEG）填充的溶液聚合SSBR硫化物在有无炭黑（CB）存在下的力学与动态力学性能。结果表明，纳米填料的均匀分散显著提升了复合材料的拉伸强度、撕裂强度、模量及耐磨性，其中MEG-CB共填充体系表现最优。动态力学分析显示填料增强了界面应力传递，但同时也可能因片层内摩擦导致动态生热增加。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 万能材料试验机测试 | ASTM D-412-06, ASTM D-624-00, ASTM D2240-05, 25±2°C, 500 mm/min, 5个样品平均 | M03@PDF_PAGE:3, M07@PDF_PAGE:3, M11@PDF_PAGE:3 |
| 动态机械热分析 | TA DMA 2980, 拉伸模式, 1 Hz, 0.1%应变, -80至+80°C, 3°C/min升温速率, 矩形样品 20×1.25×6.2 mm | M06@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | Pure SSBR | 2.6 | MPa | 基准 | M02@PDF_PAGE:6 |
| 断裂伸长率 | Pure SSBR | 755 | % | 基准 | M02@PDF_PAGE:6 |
| 300%定伸模量 | Pure SSBR | 0.71 | MPa | 基准 | M02@PDF_PAGE:6 |
| 撕裂强度 | Pure SSBR | 11.1 | N/mm | 基准 | M02@PDF_PAGE:6 |
| 邵氏A硬度 | Pure SSBR | 34 | Shore A | 基准 | M02@PDF_PAGE:6 |
| DIN磨耗质量损失 | Pure SSBR | 46 | % | 基准 | M02@PDF_PAGE:6 |
| 拉伸强度 | SCB | 10.5 | MPa | 较纯SSBR提升303% | M02@PDF_PAGE:6, M04@PDF_PAGE:5 |
| 拉伸强度 | SEGCB | 11.6 | MPa | 较纯SSBR提升346% | M02@PDF_PAGE:6, M04@PDF_PAGE:5 |
| 拉伸强度 | SXMEGCB | 12.7 | MPa | 较纯SSBR提升388% | M02@PDF_PAGE:6, M04@PDF_PAGE:5 |
| DIN磨耗质量损失 | SXMEGCB | 62 | % | 最低质量损失 | M02@PDF_PAGE:6 |

## 证据约束下的专业解释

- MEG填充的SSBR硫化物在有无CB时均表现出优于EG填充体系的力学性能，归因于MEG对橡胶基体更好的增强效果及更强的界面相互作用。 （M04@PDF_PAGE:5, M05@PDF_PAGE:4）
- 储能模量和损耗模量的增加表明填料增强了界面应力传递；损耗模量的上升可能暗示动态条件下片层内摩擦增大导致生热增加。 （M08@PDF_PAGE:5, M12@PDF_PAGE:5）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 未提供具体的填料负载量数值
- 动态力学性能通过储能/损耗模量间接评估，未进行直接轮胎滚动阻力测试
- 仅基于单一配方设计进行比较
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Tensile strength, tear strength, modulus, % elongation at break, hardness (Shore A), and DIN abrasion mass loss % of EG- and MEG-ﬁlled SSBR vulcanizates in the pres- ence and absence of CB are reported in Table 3. EG- and MEG-loaded SSBR compounds show enhancement in me- chanical properties than their respective control. The uni- form distribution of the nanoﬁllers leads to high reinforc- ing efﬁciency in the rubber matrix. This contributes for better improvement in the mechanical properties. It can DOI 10.1002/pen POLYMER ENGINEERING AND SCIENCE—-2014 37 | 28092c2af8f2618806a55bf270719024e05d50f97845ba4c8671fcdeeadfcb30 |
| PDF_PAGE:6 | TABLE 3. Mechanical properties and DIN abrasion study results of the rubber composites. Tensile strength % Elongation Designation (MPa) at break Pure SSBR 2.6 755 0.71 11.1 34 46 SCB 10.5 950 2.14 23.2 25 56 SEG 3.5 680 1.42 15.0 31 50 SXMEG 3.7 670 1.58 19.2 29 49 SEGCB 11.6 970 3.18 28.0 28 60 SXMEGCB 12.7 940 3.25 33.2 23 62 the composites was further improved. Song et al. [28, 44] investigated the effect of exfoliated graphite and acid graphite on the mechanical properties of SBR and noticed a drastic improvement in the overall mechanical proper- ties of modiﬁed graphite–ﬁlled composites than the pure one. Yang et al. [45] studied the inﬂuence of graphite par- ticle size and shape on the properties of NBR, and they found that the hardness, modulus, and tensile strength of 300% modulus (MPa) Tear strength DIN abrasion Mass loss (%) Shore A Hardness (N/mm) NBR vulcanizates increased with the increase of ﬁller contents. From DIN abrader test results, MEG-CB–loaded SSBR compound shows lowest mass loss among the nanoﬁller- loaded composites. MEG-ﬁlled SSBR compound in the presence of CB show higher abrasion resistance because of the presence of XSBR/MEG in the SSBR vulcanizates. EG-CB–loaded SSBR show moderate increase in abrasion | e4754180a638d3c2bd193fb99bd6584fc3bb2f1cb30ffdc0efdaf85fa570a03d |
| PDF_PAGE:3 | Mechanical properties of the hybrid nanocomposites were performed by using Universal tensile testing machine (Hounsﬁeld H 10KS) under ambient conditions (at 25 ± 2 °C). Tensile strength was determined according to ASTM D-412-06, and tear strength was determined according to ASTM D-624-00 (2007). | f13ff0d817ea776f6d854fd131ebf58b3aadb7163a7cb64c7bce632f72671a7f |
| PDF_PAGE:5 | be seen that tensile strength was increased by 35, 42, 303, 346, and 388% than the pure SSBR for the SEG, SXMEG, SCB, SEGCB, and SXMEGCB nanocomposites, respectively. Tear strength of SEG, SXMEG, SCB, SEGCB, and SXMEGCB compounds was increased by 35, 73, 109, 152, and 199%, respectively. MEG-ﬁlled SSBR vulcanizates show better mechanical properties than the EG-loaded compounds in the presence and ab- sence of CB, which was due to the better reinforcing effect of MEG imparted to the rubber matrix. | 84e0234c1cb1a20316a98afcd33f34df8938c90149b68388a3cbed65bd8467c1 |
| PDF_PAGE:4 | FIG. 3. EDX spectra of (a) EG, (b) MEG. SSBR compound. Maximum torque (MH) is generally considered a measure of hardness and modulus of the materials [34], and the torque difference can be correlated with the extent of cross-linking [35, 36]. EG- and MEG- containing SSBR compounds in the presence and absence of CB show increase in the MH value and torque differ- ence compared with the pure one. Among the nanocom- posites, MEG-ﬁlled SSBR vulcanizates show the superior torque value and torque difference, which indicates the interaction and good interfacial adhesion between MEG and SSBR. WAXD Analysis WAXD analysis was performed to investigate the state of dispersion of nanoﬁllers in the SSBR matrix. X-ray dif- TABLE 2. Curing features of the rubber composites. | 006f8ac30c314efab270309396782819af001f08b5bb8a8cfe6e16046874d9ca |
| PDF_PAGE:3 | Dynamic mechanical thermal analysis (DMTA) of the prepared nanocomposites was done by using a TA instru- ment DMA 2980 model in tension mode at a constant fre- quency of 1 Hz, a strain of 0.1%, in the temperature range of -80 °C to +80 °C, and at a heating rate of 3 °C/ min. The sample size is rectangular (length ¼ 20 mm, thickness ¼ 1.25 mm, and width ¼ 6.2 mm). | 623f9da39c89bc8949665a36af52eca8bedcadaf2ca4eab11c70c6a200c3ca54 |
| PDF_PAGE:3 | Tensile strength was determined according to ASTM D-412-06, and tear strength was determined according to ASTM D-624-00 (2007). For each batch, ﬁve samples were tested, and the results presented were the average values. The measured length of the sample was 25 mm, and the speed of jaw separation was 500 mm/ min. | aec2f2eb40408355c1ccd72acac428c9c1a7c23937031415f6b248dc81463244 |
| PDF_PAGE:5 | Figure 5a and b represents the effect of temperature on the storage modulus (E0) and loss modulus (E00) of the EG- and MEG-ﬁlled SSBR vulcanizates in the presence and ab- sence of CB. Incorporation of EG and MEG in the presence and absence of CB into the SSBR matrix shows an increase in the storage and loss modulus of the composites com- pared to the pure one at room temperature. It was due to the reinforcing effect imparted by the EG/MEG that pro- vided greater stress transfer at the interface [41]. | 4ab15d9ebda60a416daf1dc2fa1bdcdc8a249a0e739659e6fd2bc4711b3caf6d |
| PDF_PAGE:5 | Few researchers have studied the effect of graphite and modiﬁed graphite on the mechanical proper- ties of different elastomers. [42] investigated the reinforcing effect of EG on the mechanical properties of xNBR and found a signiﬁcant improvement in the me- chanical properties of the composites. Ismail and Khalaf [43] studied the effect of graphite on the mechanical properties of SBR vulcanizates and observed that increas- ing the graphite content in SBR matrix, tensile strength of | a4a827d847bd6aee7a0db51f98216b5600946029363c76d1c5562420264b5795 |
| PDF_PAGE:1 | Nanocomposites containing MEG in the presence of CB show improvement in mechanical, ther- mal, and dynamic mechanical properties. SCI., 54:33–41, 2014. ª 2013 Society of Plastics Engineers | 9567cacabb7f804998bf2134d816f8c3aaab928f0d3545cee1c0dcec78968f50 |
| PDF_PAGE:3 | For each batch, ﬁve samples were tested, and the results presented were the average values. The measured length of the sample was 25 mm, and the speed of jaw separation was 500 mm/ min. The hardness was measured by Shore A hardness tester as per ASTM D2240-05. | ea35fc87d691159afb22f8d044190797c9fbfd950a6a6d2686f4aa63f484ad5c |
| PDF_PAGE:5 | It was due to the reinforcing effect imparted by the EG/MEG that pro- vided greater stress transfer at the interface [41]. The increases in the loss modulus indicate that there might be some increase in the temperature (heat build up) under the dynamic condition because of the internal friction within the EG platelets. The temperature-dependent storage mod- ulus of SSBR vulcanizates containing MEG both in th pres- ence and absence of CB was drastically high compared with EG-loaded SSBR compounds. | 17f94583e969f7faaf58d6b90cb6561eaf56987895c6cf064de8c87698c6fa77 |
