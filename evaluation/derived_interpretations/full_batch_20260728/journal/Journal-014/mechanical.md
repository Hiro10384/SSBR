---
schema_version: 1
visible_id: Journal-014
internal_id: 4f628551-4c13-572e-a391-e461e90c90bd
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 63f9beec75f9d02a3aab3a14431d84bc791214e52acebad8bc8e236bfca1bac7
full_text_sha256: ea966b327857c0ccc20c2006921293305fd12e6ba01aeea97c85bc04068c8dad
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-014 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-014
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过拉伸测试、应变扫描和动态热机械分析评估了TPES含量对SBTR/GNS复合材料力学性能及界面相互作用的影响。结果表明，TPES的引入显著提高了拉伸强度、高温储能模量并降低了Payne效应，归因于共价键形成增强了基体与石墨烯的界面结合及分散性。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与撕裂性能测试 | CMT 4104电子拉力机，遵循ISO 37–2005和ISO 34/1–1994标准 | M01@PDF_PAGE:3 |
| 应变扫描实验 | Rubber Process Analyzer 2000流变仪，60 °C，1 Hz，应变范围0.28%至400% | M01@PDF_PAGE:3 |
| 动态热机械分析 | VA 3000动态热机械分析仪，拉伸模式，试样尺寸12 mm × 12 mm × 1 mm | M01@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | SBTR-0/GNS, SNTR-1/GNS, SBTR-3/GNS | 2.37, 3.31, 3.92 | MPa | 随TPES含量增加而提高 | M02@PDF_PAGE:6 |
| 拉伸强度增幅 | SBTR-1/GNS, SBTR-3/GNS | 40.1%, 65.4% | % | 相对于基础SBTR/GNS硫化胶 | M03@PDF_PAGE:6 |
| 260 °C时储能模量(G')增幅 | SBTR-1/GNS, SBTR-3/GNS | 35.1%, 54.2% | % | 相对于SBTR-0/GNS硫化胶 | M04@PDF_PAGE:7 |
| Payne效应指标(G'00-G'10) | SBTR-0/GNS, SBTR-1/GNS, SBTR-3/GNS | - | - | 随TPES含量增加而降低 | M07@PDF_PAGE:5, M01@PDF_PAGE:3, M08@PDF_PAGE:3 |

## 证据约束下的专业解释

- TPES的引入促进了石墨烯分散并改善了界面相互作用，导致拉伸强度显著提升。强界面粘附限制了链段运动，使材料在较低应变下断裂。 （M10@PDF_PAGE:6）
- 储能模量提升和tan delta峰值下降表明基体与石墨烯之间存在强界面相互作用，限制了大分子链的运动。 （M04@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 文中样品标签存在不一致（如SNTR-1/GNS应为SBTR-1/GNS），可能影响数据追溯。
- 仅报告了实验室尺度的拉伸与动态力学数据，未提供直接轮胎滚动阻力或湿抓地力测试。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Tensile and tear properties were determined using a CMT 4104 electrical tensile instrument (Shenzhen SANS Test Machine Co., Ltd., Shenzhen, China) by following the ISO 37– 2005 and ISO 34/1–1994 protocols, respectively. Strain-sweep experiments were performed with a Rubber Process Analyzer 2000 rheometer (Alpha Technologies) at 60 8C and 1 Hz in a strain range from 0.28% to 400%. Dynamic mechanical thermal analysis was conducted using a VA 3000 dynamic mechanical thermal analyser (01 dB-Metravib Co., France) by using a rect- angular specimen (12 mm 3 12 mm 3 1 mm) and operating the analyser in tension mode. | 3d365042d93e3f100d96028d569cba9ec48e7ce699599a618df68b30beb27710 |
| PDF_PAGE:6 | To clearly evaluate the effect of TPES on the mechanical perfor- mance levels of the composites, the tensile strength and elonga- tion at break of SBTR/GNS vulcanisates with different levels of TPES content were compared, as presented in Figure 8. We clearly determined that the tensile strength increased with the TPES content in the SBTR. For example, the tensile strengths of the SBTR-0/GNS, SNTR-1/GNS, and SBTR-3/GNS vulcanisates were 2.37, 3.31, and 3.92 MPa, respectively. | f31bf8c02da1e3b07231950a6a9efebea4b154ff018835565507e0bf2b32427d |
| PDF_PAGE:6 | We clearly determined that the tensile strength increased with the TPES content in the SBTR. For example, the tensile strengths of the SBTR-0/GNS, SNTR-1/GNS, and SBTR-3/GNS vulcanisates were 2.37, 3.31, and 3.92 MPa, respectively. This observation means that 1 and 3 wt % TPES in the SBTR/GNS vulcanisates resulted in 40.1% and 65.4% increases in tensile strength, com- pared with the basic SBTR/GNS vulcanisate. | bef4cc5dd4f8ddec7a523a3f6419cbfcb707015670d97682a472814eac49a85b |
| PDF_PAGE:7 | shown in Figure 9(a), the storage modulus (G0) values of the SBTR-1/GNS and SBTR-3/GNS vulcanisates at 260 8C were inc- reased by 35.1% and 54.2%, respectively, compared with those of the SBTR-0/GNS vulcanisate, indicating the strong interfacial interactions between the SBTR matrix and the GNS. With increasing levels of TPES in the SBTR/GNS vulcanisates, the peak value of the dynamic loss coefficient (tand) decreased, while the Tg increased significantly, further demonstrating that the macromolecular chain mobility was limited by the stronger interfacial interaction. | 8d8b2ecf70ad27ed6a263c3c26ae85f0477d26253c69eab84795284a1711a3cf |
| PDF_PAGE:3 | Scanning electron microsco- py (SEM) was performed with an S-4800 (Hitachi Co., Japan) at an accelerating voltage of 5 kV. All samples were coated with platinum. Tensile and tear properties were determined using a CMT 4104 electrical tensile instrument (Shenzhen SANS Test Machine Co., Ltd., Shenzhen, China) by following the ISO 37– 2005 and ISO 34/1–1994 protocols, respectively. | 09fe72dfda8d9ed841c3c9617b647832763ac7ef81092f0ff771ee51f9dc41ae |
| PDF_PAGE:6 | Temperature dependence of (a) storage modulus (G0) for SBTR-0/GNS, SBTR-1/GNS, and SBTR-3/GNS vulcanisates, respectively. (b) Dynamic loss coefficient (tand) at 0.02% strain and 1 Hz for SBTR-0/GNS, SBTR-1/GNS, and SBTR-3/GNS vulcanisates, respectively. | 9ffc61d90a57d6cd8cbff40250cd0fbc3ba0155f3cd121d73db58c4f24f1c88e |
| PDF_PAGE:5 | A high plateau value G0 (G00) at low strain amplitudes and a low plateau value G0 (G10) at higher strain amplitudes were observed in every sample. The value of (G002G10 ) is generally calculated to evaluate the contri- butions of filler networks to the elastic modulus, which was known as the Payne effect.33 We clearly observed that the value of (G002G10 ) decreased with increasing TPES content in the SBTR matrix. This observation implies that high TPES content in the SBTR matrix promoted dispersion. | 73cb3940fbdb26eeee3953faad254a50cc5064d5bde6d1cf9ddc9f4c5c84c1dd |
| PDF_PAGE:3 | All samples were run in THF at 30 8C at a rate of 1.0 mL/min; linear polystyrene stand- ards were used for calibration. Differential scanning calorimetry (DSC) was conducted with a Q2000 differential scanning calo- rimeter (TA Instruments) under nitrogen purging at a heating rate of 10 8C min21 from 2100 8C to 100 8C. | 4ed22a6f157cac03d75a5a27cb2fa96a00db0a7fde5039d006b566c22b4cce2f |
| PDF_PAGE:5 | The value of (G002G10 ) is generally calculated to evaluate the contri- butions of filler networks to the elastic modulus, which was known as the Payne effect.33 We clearly observed that the value of (G002G10 ) decreased with increasing TPES content in the SBTR matrix. This observation implies that high TPES content in the SBTR matrix promoted dispersion. The number of cova- lent bonds formed by thermal reactions at interfaces improved the interfacial interactions that consequently prevented the aggregation of GNS particles. | 064a77ef65177da1eb88d4c058b3d2dd548cbd62dd82781524e987c7ae16705a |
| PDF_PAGE:6 | This observation means that 1 and 3 wt % TPES in the SBTR/GNS vulcanisates resulted in 40.1% and 65.4% increases in tensile strength, com- pared with the basic SBTR/GNS vulcanisate. This phenomenon was due to the improved interfacial interaction and dispersion of GNSs.34 In addition, the elongation at break of the SBTR/ GNS vulcanisates decreased with increased TPE content because the strong interfacial adhesion between the GNSs and the SBTR restricted the mobility of the chains, which caused the materials to break at lower strain levels. | a2a9da28157f3371c71f276563d7b8144d0433aad86628b2a4b9adc2431e642d |
| PDF_PAGE:1 | The dispersion of graphene and interfacial interaction between graphene and the SBTR was significantly increased by increasing the TPES content in SBTR composites, as demonstrated by differential scanning calorimetry, scanning electron microscopy, rubber process analysis, and dynamic mechanical thermal analysis. The mechanical properties of the SBTR/GNS composites were sig- nificantly improved by the improved dispersion and the increased surface affinity of SBTR for graphene. The developed approach can be generally applied to the functionalization of other polymer matrices by copolymerizing TPES with other vinyl monomers for pris- tine graphene-based composite materials. | c8d1a282b8e227c6214da954d1be5a372746229bc6855f7238f21d4f7a1ea421 |
| PDF_PAGE:3 | Gel- permeation chromatography (GPC) was performed using a Waters gel-permeation chromatograph 515 HPLC component system (2140 refractive index detector). All samples were run in THF at 30 8C at a rate of 1.0 mL/min; linear polystyrene stand- ards were used for calibration. | 95efe9bdc74c92db78055a00238c21f82329367b19bf59264ebd828a31ed7df5 |
