---
schema_version: 1
visible_id: Journal-070
internal_id: b7281400-7c29-5581-989a-4061557875c4
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 9f141b8a6b6d9c51b79a5287da3a93d977098af284459fcbe7c23b32dd28e357
full_text_sha256: 7a0aae6d9574f509412349b2a67bddb5c629f0c20ea0163583c9c18079fe7f22
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-070 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-070
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

基于硫醇-烯点击反应的原位界面偶联技术通过两步法策略有效增强了硅橡胶(SiR)与丁苯橡胶(SSBR)的界面相互作用，提高了复合材料的拉伸强度、模量和硬度，同时降低了高温滞后损失。一步法因TMPMP倾向于交联SSBR而非偶联两相，导致应力集中和力学性能下降。DMA测试表明两步法复合材料在60°C时tan δ降低（预示更低滚动阻力），在0°C时tan δ升高（预示更高抗湿滑性），但SSBR的玻璃化转变峰无明显变化，表明热力学不相容性未根本改变。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态拉伸性能测试 | 电子拉力机，十字头速度500 mm/min，标准ISO 37:2011 | M06@PDF_PAGE:3 |
| 邵氏A硬度测试 | 标准ISO 868:2003 | M06@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 (MPa) | blank | 14.7 | MPa | 基准 | M03@PDF_PAGE:4 |
| 拉伸强度 (MPa) | one-step | 14.1 | MPa | 较空白下降 | M03@PDF_PAGE:4 |
| 拉伸强度 (MPa) | two-step | 15.6 | MPa | 较空白上升 | M03@PDF_PAGE:4 |
| 断裂伸长率 (%) | blank | 368 | % | 基准 | M03@PDF_PAGE:4 |
| 断裂伸长率 (%) | one-step | 264 | % | 较空白下降 | M03@PDF_PAGE:4 |
| 断裂伸长率 (%) | two-step | 290 | % | 较空白下降 | M03@PDF_PAGE:4 |
| 100%定伸模量 (MPa) | blank | 1.9 | MPa | 基准 | M03@PDF_PAGE:4 |
| 100%定伸模量 (MPa) | one-step | 2.6 | MPa | 较空白上升 | M03@PDF_PAGE:4 |
| 100%定伸模量 (MPa) | two-step | 2.5 | MPa | 较空白上升 | M03@PDF_PAGE:4 |
| 200%定伸模量 (MPa) | blank | 5.5 | MPa | 基准 | M03@PDF_PAGE:4 |
| 200%定伸模量 (MPa) | one-step | 8.4 | MPa | 较空白上升 | M03@PDF_PAGE:4 |
| 200%定伸模量 (MPa) | two-step | 7.8 | MPa | 较空白上升 | M03@PDF_PAGE:4 |

## 证据约束下的专业解释

- 一步法中TMPMP倾向于交联SSBR而非偶联SiR与SSBR，导致应力集中，使拉伸强度和断裂伸长率下降。 （M01@PDF_PAGE:6, M04@PDF_PAGE:6）
- 两步法成功增强了SiR与SSBR之间的界面相互作用，表现为拉伸强度和模量的提升。 （M01@PDF_PAGE:6, M04@PDF_PAGE:6）
- SSBR的玻璃化转变峰在各复合材料间无显著差异，表明界面偶联几乎未改变SiR与SSBR的热力学不相容性。 （M01@PDF_PAGE:6）
- 两步法复合材料在60 °C时tan δ较低且0 °C时tan δ较高，分别对应更低的滚动阻力和更高的抗湿滑性能（tan δ作为轮胎性能的代理指标）。 （M01@PDF_PAGE:6）
- 复合材料滞后tan δ的降低归因于界面摩擦减小，该原位界面偶联技术有望在轮胎工业中部分替代石油基橡胶。 （M09@PDF_PAGE:6, M10@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 一步法策略因交联倾向导致应力集中和力学性能下降，仅两步法实现有效界面增强。
- DMA测得的tan δ仅为滚动阻力与抗湿滑性的代理指标，未提供直接轮胎测试数据。
- 界面偶联虽改善宏观力学与动态性能，但未根本改变SiR与SSBR的热力学不相容性。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | 3.3. Static Mechanical Properties of the Composites. The static mechanical properties of the three composites are shown in Table 4. Compared with the blank composite, both the one-step and two-step composites showed an increased modulus, and the one-step composite showed a higher rise in modulus. This was consistent with the torque results of the compounds. Whereas the tensile strength and elongation at break of the one-step composite decreased, indicating the increasing of stress concentration, which was introduced by the tendency of TMPMP to cross-link the SSBR rather than couple the SiR with the SSBR. However, the two-step composite showed an increased tensile strength and tensile modulus, indicating that the interface interaction between SiR and SSBR were successfully enhanced by the coupling reaction. 3.4. Dynamic Mechanical Properties of the Compo- sites. The viscoelastic properties of the composites were measured to investigate the interface interaction of the blends. The temperature sweep was carried out, and the curves are shown in Figure 7. The glass transition peak of SSBR showed no signiﬁcant diﬀerences among the composites, suggesting that the thermodynamic immiscibility of SiR and SSBR could hardly be changed by the interface coupling. However, the one- step and two-step composites had tan δ at high temperature lower than that of the blank composite. This phenomenon was ascribed to the stronger interface interaction, which decreased the interface friction. The dynamic mechanical properties could also reﬂect the potential of this interface coupling technique in the tire industry. The two-step composite showed lower tan δ at 60 °C and higher tan δ at 0 °C compared to those of the blank, which correlated to lower rolling resistance and higher wet-skid resista | 05c6c5084c79940d3b22b64f5a55ce09cfc122716c5ec71c25b649a10d8b6076 |
| PDF_PAGE:3 | The dynamic mechanical properties were measured using a VA 3000 dynamic mechanical analyzer (DMA) (Metravib Co., Ltd., France). The specimens were tested under the tensile mode, strain amplitude of 0.1%, frequency of 10 Hz, and temperature range from −40 to 80 °C at a heating rate of 3 °C/min. | 7c5ee51c2266fca240f93df4cec4d1cdcebbf807636d542159e015364bf6241a |
| PDF_PAGE:4 | tensile strength (MPa) 14.7 14.1 15.6 elongation at break (%) 368 264 290 modulus at 100% (MPa) 1.9 2.6 2.5 modulus at 200% (MPa) 5.5 8.4 7.8 shore A hardness 63 63 64 | d1b5080b15dbb8e22b58d7a643e800907c6c0d76ef74e9c3424a53b1a426f1a4 |
| PDF_PAGE:6 | This was consistent with the torque results of the compounds. Whereas the tensile strength and elongation at break of the one-step composite decreased, indicating the increasing of stress concentration, which was introduced by the tendency of TMPMP to cross-link the SSBR rather than couple the SiR with the SSBR. However, the two-step composite showed an increased tensile strength and tensile modulus, indicating that the interface interaction between SiR and SSBR were successfully enhanced by the coupling reaction. | 41855f9b92c721ed4f32540e0f5253338a635b553743d67e28336938e920ada1 |
| PDF_PAGE:6 | Static Mechanical Properties of the Composites. The static mechanical properties of the three composites are shown in Table 4. Compared with the blank composite, both the one-step and two-step composites showed an increased modulus, and the one-step composite showed a higher rise in modulus. | c32c39074e05b29d6e9612cb7eceb9630c00f954194846df9a7db910417498e1 |
| PDF_PAGE:3 | The tensile properties were measured using an electronic tensile machine (Shenzhen SANS Test Machine Co., Ltd., China) at a crosshead speed of 500 mm/min according to standards ISO 37:2011. The shore A hardness was measured according to ISO 868:2003. | ced0204fd218e8dd9fe0b96b50405c5187ff6feb35d2e15b20ca0fc67c8be70c |
| PDF_PAGE:1 | Accordingly, a two-step strategy was proposed to prepare SiR/SSBR composites. Transmission electron microscopy indicated that the two-step strategy reduced the phase domain size of the blend. The composite exhibited higher mechanical properties and lower hysteresis. | 0bcbda7e02a20b615f3da3c381201e9eb4fa264d56bd52c9ee1eca27b9fcb504 |
| PDF_PAGE:1 | The composite exhibited higher mechanical properties and lower hysteresis. The results would extend SiR applications. | 5bfb3346859a2123a4dea500e0d19d5d765383721499efac496b0c5131578081 |
| PDF_PAGE:6 | The hysteresis tan δ of the composites was also reduced due to the lower interface friction. This in situ interface coupling technique would make the SiR widely used, partly replacing the petrochemical rubber in the tire industry and other ﬁelds. ■AUTHOR INFORMATION | 5f0f6e5547ed6d19f4a2a7ec0de2e6becafe318b24e5d78652ac440603029bed |
| PDF_PAGE:6 | Then, the dangled mercapto groups reacted with SSBR in the second step. The phase separation morphology conﬁrmed that the in situ coupling could reduce the domain size of SiR. The hysteresis tan δ of the composites was also reduced due to the lower interface friction. | 3c0fd92e23d7b8842e6525cfc67c785c5891b67ef0649eaba64ad1ae09ceb872 |
| PDF_PAGE:6 | Mercapto-modified copolymers in polymer blends. The effect of functionalized ethylene-propylene- diene rubber (EPDM) on curing and mechanical properties of NBR/ EPDM blends. 2001, 82, 38. | 5e7c8be714eb378dab19a705fc2901d7ee9dce76f62f252324a77a5b423ea2e9 |
| PDF_PAGE:4 | Loss factor tan δ vs temperature curves of the composites. | 2a0e236986f76f3ae26a67007dc9f4785b5984af65e70528010b812482d10b4b |
