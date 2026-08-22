---
schema_version: 1
visible_id: Journal-019
internal_id: 0cb5c7ed-e357-5924-8712-37c69f4bb09e
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 1c661a8c700a625053d9b1e47bd64cd8e92ca3afa907a0a2821bf40a6b3518ea
full_text_sha256: ffa8d1c03bdf3c0398ea02eb3a0c407af209e9fd4ab04d5d6277cfb638a5ce86
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-019 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-019
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过调控网络结构（如羟基含量和丙烯酸酯官能度）可显著调节SSBR的力学性能，提高模量和拉伸强度而不牺牲断裂伸长率。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | 室温, ASTM D 412, 哑铃型样品 115 mm × 6 mm × 0.6 mm, 拉伸速率 500 mm/min, 仪器 UCAN UT-2060 | M03@PDF_PAGE:2, M04@PDF_PAGE:2 |
| 动态力学分析 | 拉伸模式, TA Q800, 温度范围 °80 至 100 °C, 频率 1 Hz, 升温速率 3 °C/min | M04@PDF_PAGE:2, M07@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 200%应变下的拉伸模量 | OS7.8A42.6 vs OS7.8A23.2 | 增加 90% | % | OS7.8A42.6 较 OS7.8A23.2 提升 | M01@PDF_PAGE:7 |
| 拉伸强度 | OS7.8A42.6 vs OS7.8A23.2 | 增加 51% | % | OS7.8A42.6 较 OS7.8A23.2 提升 | M01@PDF_PAGE:7 |
| 200%应变下的模量 | OS7.8A35 | 4.8 | MPa | 高于对比样品 | M02@PDF_PAGE:5 |
| 断裂伸长率 | OSx系列 | - | - | 基本不受羟基含量影响 | M05@PDF_PAGE:5 |
| tan δ峰值 | OSx | - | - | 随羟基含量增加而持续下降 | M12@PDF_PAGE:5 |

## 证据约束下的专业解释

- 模量和强度的提升归因于高羟基含量带来的内聚能密度改善。 （M05@PDF_PAGE:5）
- 减少弱交联点（2C2）有助于抑制软化区并提高拉伸模量。 （M08@PDF_PAGE:7, M10@PDF_PAGE:7）
- 高官能度交联剂赋予材料更高的应变硬化程度，降低上翘起始应变，有利于橡胶链取向，从而获得高拉伸强度和模量。 （M11@PDF_PAGE:7, M10@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | The typical stress-strain curves of acrylates-cured OS7.8 are shown in Fig. One can see that with the increment of func- tionality, the tensile strength and modulus increased monoto- nously. Strikingly, compared with OS7.8A23.2, the tensile modulus (stress at strain of 200%) and tensile strength of OS7.8A42.6 are increased by 90% and 51%, respectively. | eb4cfb4832b9e26d2445997394193c8052110826d5ee70e8d9c0d73ee153dd18 |
| PDF_PAGE:5 | The stress-strain curves of A3-cured OSx and sulfur-cured OS7.8 are shown in Fig. With the increasing of A3 dose, the tensile strength and modulus of A3-cured OS7.8 increase obviously while the elongation at break is compromised, which should be ascribed to the increased crosslink density. Speciﬁcally, the modulus at 200% strain of OS7.8A35 is as high as 4.8 MPa, which is even higher than | 0f70faa9e4003eac008824e54ea16304fcf4e15172390142fbcc5f6db5128ddf |
| PDF_PAGE:2 | Tensile tests at room temperature were measured using a UCAN UT-2060 (Taiwan) in- strument following ASTM D 412. The tensile sample is a dumbbell shape with a typical dimension of 115 mm 6 mm 0.6 mm manufactured by corresponding cutting machine. The extension rate is 500 mm/min. | a6e2629a7a8f55f91f3e80d5c32b2d90d79443874fe7c2b7cff042b57c0457c3 |
| PDF_PAGE:2 | The tensile sample is a dumbbell shape with a typical dimension of 115 mm 6 mm 0.6 mm manufactured by corresponding cutting machine. The extension rate is 500 mm/min. Dynamic mechanical analysis (DMA) in tensile mode was performed on a TA Q800 machine. | 6cfe57a7a0c7a35ccd0de0ddcbdcbe4e07203294e089adfa35ca81f44786f066 |
| PDF_PAGE:5 | It is clear that the tensile strength and modulus are enhanced with the increment of hydroxyl content. However, the elongation at break is essentially independent of hydroxyl content. Although increasing crosslink density may lead to the improvement in modulus and strength, in this system, the enhanced modulus and strength should be attributed to the improved cohesive energy density rising from the higher hydroxyl content. | d60653b6c2efb3982226e569c75facc4b894d937526ce67a9654ebf7dc098e62 |
| PDF_PAGE:8 | By improving the hydroxyl content, the tensile strength and modulus can be improved while the break strain remains unchanged. Increasing contents and functionality of acrylates can also improve the mechanical properties, especially the striking improvement in modulus. The correlation between mechanical properties and network structure is accordingly ach- ieved, which provides essential base for the future application of the diene rubbers cured by oxa-Michael reaction. | 3ada71a23c573a58d06c4fd4dcb22e43c28d87c348c6f4beafa5dd8b9d558dcd |
| PDF_PAGE:2 | Dynamic mechanical analysis (DMA) in tensile mode was performed on a TA Q800 machine. The scanning tem- perature is ranged from °80 to 100 °C. The frequency and heating rate were set as 1 Hz and 3 °C/min, respectively. | 4d421c605470e1f58cb5ab65e1268020124dd16215327fef1322544a11e88fbf |
| PDF_PAGE:7 | The occurrence of softening region where stress increases slowly with increasing strain, is an important reason for the low modulus of diene rubber [43,44]. The softening region is thought mainly rooting from the existence of weak crosslinks (namely 2C2) [45]. Therefore, reducing 2C2 is beneﬁcial to suppressing the softening region and improving tensile modulus. | 2462a32a091be0be43206b9601d50819f8ea7e0731a101a36409459245010dd5 |
| PDF_PAGE:8 | Spe- ciﬁcally, pendent hydroxyls are introduced onto the SSBR via thiol- ene click reaction and the modiﬁed SSBR can be effectively cured by various acrylates based on the oxa-Michael reaction without the use of any additional additives. By improving the hydroxyl content, the tensile strength and modulus can be improved while the break strain remains unchanged. Increasing contents and functionality of acrylates can also improve the mechanical properties, especially the striking improvement in modulus. | 9a160bb23d701062e74890a673faa99dec9f229b1cdc0ad58800dd677b2e3a0b |
| PDF_PAGE:7 | The softening region is thought mainly rooting from the existence of weak crosslinks (namely 2C2) [45]. Therefore, reducing 2C2 is beneﬁcial to suppressing the softening region and improving tensile modulus. Consequently, higher f im- parts elastomer greatly enhanced modulus. | aa0ed07218765c7483ceda12a729699519478cb70ed4af914b932a5dfc572c9a |
| PDF_PAGE:7 | We can ﬁnd that crosslinker with higher functionality imparts samples higher degree of strain hardening. At the same time, the onset strain of upturning decreases continu- ously with increasing f, indicating that high f is beneﬁcial to the orientation of rubber chains, which may be responsible for the high tensile strength and modulus of crosslinked diene rubbers. The occurrence of softening region where stress increases slowly with increasing strain, is an important reason for the low modulus of diene rubber [43,44]. | 84c75a99e3102bfd688b9ec738d297f45fef747d4413851587a438e29a7ecc42 |
| PDF_PAGE:5 | Although increasing crosslink density may lead to the improvement in modulus and strength, in this system, the enhanced modulus and strength should be attributed to the improved cohesive energy density rising from the higher hydroxyl content. The inﬂuence of -OH content on the dynamic behavior of vulcanizates is revealed in Fig. 7d, with increasing hydroxyl content, the peak value of tan d decreases consistently due to improved con- straints in segmental mobility. | 3dc6a18ba5c3672fee59a22376b7898d567c8b8304fdce5f0647f2a28af6c846 |
