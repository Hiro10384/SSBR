---
schema_version: 1
visible_id: Journal-038
internal_id: 19db4c29-c4f7-5faf-b45e-71a311693eb0
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 6d08798e7bb9b02cf9dee90270c909d2831de7f475f68348f8bcf8ea31accd02
full_text_sha256: 6a547e1688bbe55fcfe53e6d2c2cb68c8b38453b79b92206e18202ceba8aeaf9
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-038 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-038
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文研究了液态聚丁二烯（LPB）替代TDAE对SSBR/BR硫化胶交联网络及力学性能的影响。结果表明，LPB的引入可改善二氧化硅分散性，降低Payne效应临界应变振幅，并减小室温与100℃下的拉伸强度差异。动态力学测试表明，材料在0℃和60℃的tanδ值分别作为湿抓地力和滚动阻力的代理指标。LPB中的侧基乙烯基参与硫磺硫化，消耗部分硫磺导致基体橡胶相邻交联点间数均相对分子量(⟨Mc⟩n)增加，模量和扭矩下降。不同牌号LPB因分子量和乙烯基含量差异表现出不同的扭矩响应。总体而言，LPB作为环保增塑剂未损害SSBR/BR的物理机械性能。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | 室温与100℃, 500 mm min⁻¹, ASTM D638 | M05@PDF_PAGE:4 |
| 动态力学分析(DMA) | 拉伸模式, 50–100℃, 升温速率3 K min⁻¹, 频率10 Hz, 静态应变5%, 动态应变0.25% | M06@PDF_PAGE:4 |
| Payne效应测试(RPA) | 应变扫描0%–100%, 固定频率1 Hz, 温度60℃ | M09@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 硬度 | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 68, 64, 66, 66, 69, 72, 69, 73, 75 | Shore A | - | M02@PDF_PAGE:7 |
| DIN磨耗体积 | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 0.089, 0.084, 0.086, 0.081, 0.079, 0.075, 0.079, 0.074, 0.072 | cm3 | - | M02@PDF_PAGE:7 |
| 100%定伸应力 | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 4.8, 4.0, 4.2, 4.2, 4.3, 4.6, 4.5, 4.7, 5.1 | MPa | - | M02@PDF_PAGE:7 |
| 0℃与60℃ tanδ值 | - | - | - | 高0℃ tanδ与低60℃ tanδ关联更优的滚动阻力、湿抓地力与牵引力表现 | M01@PDF_PAGE:8 |
| 拉伸强度温差差异 | TDAE vs LPB | - | - | 无显著差异 | M11@PDF_PAGE:7 |
| Payne效应临界应变振幅 | LPB vs TDAE | - | - | LPB减弱临界应变振幅 | M12@PDF_PAGE:10 |

## 证据约束下的专业解释

- LPB侧基乙烯基参与硫磺硫化反应消耗部分硫磺，导致基体橡胶相邻交联点间数均相对分子量(⟨Mc⟩n)增加，模量与扭矩下降。 （M03@PDF_PAGE:5）
- Payne效应源于填料网络变形与结合胶恢复；LPB改善二氧化硅分散性，降低Payne效应临界应变振幅。 （M04@PDF_PAGE:4, M08@PDF_PAGE:4, M12@PDF_PAGE:10）
- 0℃与60℃下的tanδ值作为粘弹性代理指标，分别关联湿抓地力与滚动阻力表现。 （M01@PDF_PAGE:8）
- AL与AV牌号扭矩差异归因于分子量与1,2-乙烯基含量不同，较高乙烯基含量与较长链长对应更高扭矩。 （M03@PDF_PAGE:5）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tanδ仅作为轮胎滚动阻力与湿抓地力的粘弹性代理指标，未提供直接轮胎测试数据。
- 表4中0℃与60℃的具体tanδ数值未在正文文本中列出。
- DMA测试温度范围限定为50–100℃，可能无法完整反映全温域玻璃化转变或高温行为。
- 交联密度(⟨Mc⟩n)通过最大扭矩间接推断，未采用化学滴定或溶胀法直接测定。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Figure 6 shows the temperature dependence of tanδ for SSBR/BR vulcanizates, and the specific value of tanδj0°C and tanδj60°C are shown in Table 4. The rheological behavior of viscoelastic materials follows time– temperature equivalence principle. The behavior of materials at low temperature is equivalent to that at high frequency (short time), while that at high temperature is equivalent to that at low frequency (long time).[40,41] The dynamic mechanical properties of materials can be expressed by the temperature of loss factor (tanδ). The rolling resistance depends on the tanδ of the range of 50–80°C. The wet skid resistance depends on the tanδ of the range of 20°C to 0°C. From the viscoelastic view, when the rubber material has a high tanδ at 0°C and a lower tanδ at 60°C, the rolling resistance, wet skid resis- tance, and tractive force of the material can reach a great | 7cf693b8a76940094ba759071486a14722f2fe4286a3ba047ea5879151ffa27c |
| PDF_PAGE:7 | TABLE 3 Physical and mechanical properties of SSBR/BR vulcanizates Properties TDAE AL AV L-Sa L-Sb L-Sc V-Sa V-Sb V-Sc Hardness [Shore A] 68 64 66 66 69 72 69 73 75 DIN abrasion volume [cm3] 0.089 0.084 0.086 0.081 0.079 0.075 0.079 0.074 0.072 100% modulus [MPa] 4.8 4.0 4.2 4.2 4.3 4.6 4.5 4.7 5.1 | 5597d4e9dd3fb7f9f5cd014bb704727d11460fef16ad2326fd0d35ca48d2ae33 |
| PDF_PAGE:5 | TDAE was different from LPB which contains side vinyl groups with high reactivity. LPB could crosslink with sulfur and occupy part of sulfur which reacted with matrix rubber. The maximum torque reflected the modulus, which was directly proportional to the density of rubber and inversely proportional to the number average relative molecular weight between two adjacent crosslinking points (⟨Mc⟩n), as shown in Equation (3).[32,33] When LPB consumed part of sulfur, the ⟨Mc⟩n of the polymer chains of the matrix rubber increased, the modulus and the torque decreased. The torque of SSBR/BR compound plasticized by AV was higher than that plasticized by AL. The 1,2-vinyl content and the molecular weight of AL were lower than that of AV (Table 1). Longer chain length and higher 1,2-vinyl | b456431fc2c6eb62f408d888c16f6ccdf7ef1f1c421d739ed523f30510bf434a |
| PDF_PAGE:4 | Payne effect is the complex nonlinear response of filled elastomer to oscillatory load, which is related to the dis- persion of fillers and the interaction between fillers and rubber matrix.[26,27] When the strain was >0.1%, the shear storage modulus (G0) decreased rapidly with the increase of strain. According to the view of the condensed structure, Payne effect can be attributed to the deformation-induced change of material microstructure (the fracture and recovery of weak physical bonds con- necting adjacent fillers).[28,29] It can be seen from Figure 1 that G0 was higher at low strain, due to the exis- tence of bound rubber. | c8bac9c2a9806c54a27d2d80406adca89e34f67b19ba15c8c524773162aee051 |
| PDF_PAGE:4 | The tensile properties at room temperature and 100°C were investigated by using universal tensile testing machine (Z005, Zwick-Roell) and high- and low- temperature servo control tensile testing machine (AI-7000, High-speed Rail Technology Co., Ltd.), carried out with 500 mm min 1, according to ASTM D638. | 59a4d04a4001c8124f636b4f71ce566ede2165b0c09c23d79b73f61d597d7325 |
| PDF_PAGE:4 | Dynamic mechanical properties of the vulcanizates were investigated in tension mode using a dynamic mechani- cal analyzer, DMA (Eplexor 500 N, NETSCH GABO), over a temperature range from 50°C to 100°C at a heating rate of 3 k min 1 at 10 Hz. The specimens were deformed at static strain, dynamic strain, and frequency of 5, 0.25%. | 2ebb3b2aa99ca057f752859eadd88672eaf8983113c25ba83c7f891dae07a54f |
| PDF_PAGE:2 | found that the homopolymer liquid polybutylene rubber (LBR-305) could improve the toughness and viscosity of polylactic acid (PLA).[19] Chen et al. found that the block copolymer liquid isoprene rubber (LIR-390) could improve the fatigue crack growth.[20] Kim D. found that, com- pared to the Treated Distillate Aromatic Extract (TDAE), center-functionalized liquid butadiene rubber (C-LqBR modified with ethoxysilyl group) showed a low Payne effect and Mooney viscosity, and the introduction of functional groups into LqBRs was expected to lower hys- teresis loss caused by the free chain ends of LqBR.[21-23] | 54e068205f4c6534c112f5beb0758a123121ac9e72eb715e7abf4e23ba281423 |
| PDF_PAGE:4 | network of fillers was destroyed, the bound rubber recov- ered to rubber state to participate in deformation, resulting in G0 decreased. The Payne effect of TDAE and two brands of LPB plasticizing SSBR/BR compounds was estimated by Equation (2). | dc32cb5f052892e5f186b105477e2229bc8828cf8a71d70689fbd47d3cd8b2e7 |
| PDF_PAGE:3 | The Payne effect was estimated by relation of storage moduli as a function of strain amplitude measured by a rubber processing analyzer, RPA (2000, Alpha Technolo- gies). The strain sweep test was performed in the strain ranges of 0%–100% with a fixed oscillating frequency of 1 Hz and tested temperature of 60°C. | c9b44bb1ce9661988d3e8264b07029ea4268245852a50f58a235765930b610f9 |
| PDF_PAGE:2 | Salort et al. found that the application of silane-termi- nated liquid polybutadiene could both improve traction indicators and limit the negative hysteresis effect com- monly associated with the use of liquid polybutadiene resins.[24] In this paper, two kinds of LPB, different con- tents of Mn, Tg, viscosity, and 1,2-vinyl, were used to replace TDAE of low content of PAHs to plasticize solu- tion polymerized styrene-butadiene rubber/cis-1,- 4-polybutadiene rubber (SSBR/BR). The influence of LPB on crosslinking network and properties of SSBR/BR were effectively investigated by Payne effect (combined with scanning electron microscope), crosslinking density anal- ysis, physical, and mechanical properties, as well as dynamic mechanical properties. | 08ae0451582de8dd3ae408fe3b426dd71b13946ea3132010ed0993b3d3a17127 |
| PDF_PAGE:7 | Figure 5 shows the tensile strength of SSBR/BR vulcani- zate at room temperature and 100°C. In Figure 5A, it is clearly seen that there was no significant difference in tensile strength of SSBR/BR plasticized by TDAE and LPB. In other words, LPB instead of TDAE as plasticizer did not damage the physical and mechanical properties of SSBR/BR. | 016b0d32fc92fc0e5199168ccf0e2bbbc48601c2bc808306caa98a91d9de7032 |
| PDF_PAGE:10 | The purpose of this work was to study the effect of LPB (a non-polluting chemical plasticizer) as a substitute for TDAE (physical plasticizer containing PAHs) on the crosslinking network and mechanical properties of SSBR/ BR. The results showed that adding LPB could improve the dispersion of silica (weaken the critical strain amplitude for Payne effect) and reduce the difference of tensile strength between room temperature and 100°C. | 8f79ce3deddd6558e70a2981ae689cd01ae545f01bc14f2b279c9e2cd7b7b742 |
