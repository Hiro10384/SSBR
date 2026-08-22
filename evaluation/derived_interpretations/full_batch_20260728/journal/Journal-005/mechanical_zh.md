---
schema_version: 1
visible_id: Journal-005
internal_id: 8e821787-7dd1-5465-8abf-a0658153e4da
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: e28fbe1ef02848fc71f05c5621655c5f4e8fbf783d75a7a0953dcd581c1adf8a
full_text_sha256: 12d4b44cac869cb91650adc8aab9850c288f18f601e7e7aacd48fa1cb0ff595c
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-005 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-005
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过拉伸测试与动态力学分析评估了未改性二氧化硅、直接添加SCA及化学接枝M-Silica填充SSBR的力学与粘弹性行为。M-Silica体系在室温下表现出更高的断裂应力（21.3 MPa）、更低的Payne效应幅度及特定温区内的更低内摩擦。基于缠结-结合橡胶模型(EBRM)，界面共价键的自由旋转与主体橡胶的额外缠结补偿了结合橡胶含量的降低，而SCA接枝提升了吸附链迁移率并降低了交联势垒。低温下填料网络主导模量，高温下橡胶-填料相互作用占优。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | 室温，拉伸速率 500 mm min-1，GB/T1040-92标准，初始长度 25 mm，厚度 2 mm | M01@PDF_PAGE:2 |
| 动态力学分析（温度扫描） | 张力夹具，-100 至 100 C，升温速率 3 K/min，频率 2 Hz | M03@PDF_PAGE:3 |
| Payne效应测量 | 室温，动态振幅范围 0–5000 lm | M03@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 断裂应力 (原始SSBR) | pristine SSBR | 1.13 | MPa | 基准值 | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| 断裂应力 (SSBR/50 wt% Silica) | SSBR/Silica | 16.3 | MPa | 较原始SSBR增加13.4倍 | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| 断裂应力 (SSBR/M-Silica) | SSBR/M-Silica | 21.3 | MPa | 较SSBR/Silica进一步提升 | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| Payne效应幅度 | SSBR/unmodified silica | - | - | 较大，表明填料-填料相互作用强且填料-橡胶相互作用较差 | M06@PDF_PAGE:9 |
| Payne效应幅度 (改性后) | SSBR/M-Silica | - | - | 降低，SCA接枝最小化了二氧化硅-二氧化硅相互作用 | M06@PDF_PAGE:9 |
| 储能模量 (低温区) | SSBR/unmodified silica | - | - | 最大，但下降最快 | M09@PDF_PAGE:9 |
| 储能模量 (高温区) | SSBR/M-Silica | - | - | 高于SSBR/silica和SSBR/silica/SCA | M08@PDF_PAGE:10 |
| 内摩擦 | SSBR/M-Silica | - | - | 在特定温度范围内低于未改性二氧化硅填充体系 | M12@PDF_PAGE:10 |

## 证据约束下的专业解释

- 基于缠结-结合橡胶模型(EBRM)，二氧化硅通过受缠结主体橡胶与结合橡胶控制的过渡区影响橡胶性能；强过渡区因强填料-橡胶相互作用导致Gc增加。 （M05@PDF_PAGE:7, M10@PDF_PAGE:7）
- M-Silica中结合橡胶含量较少，诱导主体橡胶形成更缠结的结构；虽然界面相互作用可能弱于原始二氧化硅，但更多的主体橡胶缠结补偿了结合橡胶的减少。 （M11@PDF_PAGE:8）
- 表面接枝的SCA分子提高了吸附在填料表面的橡胶链的迁移率，降低了交联反应势垒，从而改善了分散性、力学性能并降低了特定温区的内摩擦。 （M12@PDF_PAGE:10）
- 低温下链段运动冻结，填料-填料相互作用主导储能模量；升至室温及以上时Payne效应减弱，填料-橡胶相互作用和橡胶网络成为主导。 （M07@PDF_PAGE:10, M08@PDF_PAGE:10）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- DMA温度扫描应变小于10%，动态行为属于线性范围，未能充分表征高应变下的非线性粘弹性。
- Payne效应仅在室温下测量，缺乏不同温度下的非线性流变数据。
- 结合橡胶含量仅定性描述，证据中未提供具体定量数值。
- 动态振幅单位“lm”疑似笔误，影响应变/振幅精确报告。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | The tensile strength was tested with an SHI- MADZU, AG-20KNG material testing machine (with a 1 kN load cell) at room temperature with tensile rate of 500 mm min-1 according to the GB/T1040-92 standard. The initial length and thickness of samples were 25 mm and 2 mm. | 0e4d4c075aba319d6fd300ecd3b70a77b54b5e4bce6bb419ffe94998be8f811b |
| PDF_PAGE:6 | The stress–strain curves of pristine and the filled SSBR were displayed in Figure 5, Effective enhance- ment in tensile property can be achieved by intro- ducing silica into SSBR as indicated in Figure 5. The stress at break is increased by 13.4 times from 1.13 MPa for pristine SSBR to 16.3 MPa for the filled SSBR with 50 wt % silica. SSBR filled with M-Silica exhibits further improvement in tensile strength which goes up from 16.3 MPa for SSBR/Silica to 21.3 MPa. | ac2acbf0376e90353891d13f58a130450411920867ef149de31284c2a4671da4 |
| PDF_PAGE:3 | The properties were measured by using tension clamp in the temperature range from -100 to 100 C at a heating rate of 3 K/min. The tests were carried out at a frequency of 2 Hz. The Payne effect was measured at room tem- perature in the dynamic amplitude range of 0–5000 lm. | c4e837bef8c2c5ce6a8cd99f4cccb82f7ad61ada07f1f9aee6dd1220534bec19 |
| PDF_PAGE:6 | The stress at break is increased by 13.4 times from 1.13 MPa for pristine SSBR to 16.3 MPa for the filled SSBR with 50 wt % silica. SSBR filled with M-Silica exhibits further improvement in tensile strength which goes up from 16.3 MPa for SSBR/Silica to 21.3 MPa. It is worth noting that improvement in stress of the M-Silica is obviously superior to that of silica and SCA separately added during the com- pounding process as aforementioned. | 50db868695fc680d00cc548e45c077fdc50733e26b02e2ff82ec11f20cdecd75 |
| PDF_PAGE:7 | These phenomena can be described through the entanglement-bound rubber model (EBRM).47 According to EBRM, the silica affects the rubber property through the filler–rubber interac- tion, which is controlled by the entangled bulk rub- ber with bound rubber in a transition zone between the highly immobilized and localized bound rubber and the mobile bulk rubber phases. Because a sin- gle molecule of bound rubber is likely to adsorb on silica surface site, the bound rubber is essentially immobile in this model. The strong transition zone layer produces an increase of Gc, because of the for- mation of strong filler–rubber interaction. | 6b311490133b5236e381c4d87b719b4a05c729b9f2bd781b92d19e82a333139b |
| PDF_PAGE:9 | As shown in Figure 7 and Table IV, the SSBR reinforced by unmodified silica had a larger magnitude of the Payne effect, indicating more powerful filler–filler interactions and accordingly poor filler–rubber inter- actions.49,50 However, when the M-Silica was filled in SSBR, the magnitude of the Payne effect was decreased in that the graft of SCA molecules onto the filler surface minimized the silica–silica interac- tion. As can been observed in Figure 7(b), the loss factor (tan d) shows a typical loss peak, which takes place at the approximately the same dynamic ampli- tude range where the storage modulus is mostly rapidly decreasing. | ee78f55d66d654a316b19eaff86d168203d66cf3693552a28e814a7d97fd7ada |
| PDF_PAGE:10 | Actually, the strain of samples in the dynamic mechanical analysis with temperature is less than 10%, so according to Figure 7 the dynamic behavior within this strain belongs to linear behavior. In the low temperature domain, the segmental motion was frozen and the filler–filler interaction mainly contributes to the stor- age modulus. On the contrary, as the temperature goes up to ambient temperature and above, the Payne effect becomes weaker and weaker.51 At that time, the rubber–filler interaction and rubber net- work dominate the storage modulus. | 933553aa3070f97f23ed34a32224cccb8c0e18a07db798d23a60bb7c07deae1e |
| PDF_PAGE:10 | On the contrary, as the temperature goes up to ambient temperature and above, the Payne effect becomes weaker and weaker.51 At that time, the rubber–filler interaction and rubber net- work dominate the storage modulus. This could course the fact that the SSBR filled with M-Silica exhibits higher modulus than the SSBR/silica and SSBR/silica/SCA in higher temperature. | 3948b1b27e3a6289e2f8735e68c11324063cd56b41e7f92444ef9dae82285341 |
| PDF_PAGE:9 | The dynamic mechanical spectra with temperature of the filled SSBR given in Figure 8 are very enlight- ening. From Figure 8(a), it can be observed that the SSBR filled with unmodified silica shows largest modulus below the glass transition temperature, whereas the modulus drops fastest compared with | 725f7f403a0b2cb918320a864e1cf8101c30b96c567cd780b02a11a8581862fb |
| PDF_PAGE:7 | (11) and (12) are listed in Table IV. Compared with pristine SSBR, SSBR filled with unmodified silica presents major differences in both values of Gc and Ge. These phenomena can be described through the entanglement-bound rubber model (EBRM).47 According to EBRM, the silica affects the rubber property through the filler–rubber interac- tion, which is controlled by the entangled bulk rub- ber with bound rubber in a transition zone between the highly immobilized and localized bound rubber and the mobile bulk rubber phases. | 2619f934b9120cbbfbf6be96dfb2ae3be149bdb265764bb5c65e0f70eac0f05a |
| PDF_PAGE:8 | Less amount of bound rubber in the M-Silica-filled SSBR induces a more entangled structure in which the mobility of rubber chain is hindered for lateral fluctuations by the presence of the neighboring chains. Unlike the bound rubber which is totally immobilized, covalent bonds between M-Silica and rubber matrix can rotate freely, so in the particular interface the interaction with rubber matrix is probably weaker than in pris- tine silica compounds. Distinguished from SSBR/ Silica, although SSBR/M-Silica contains less bound rubber, more entanglements are present in the bulk rubber phases, which compensate for the reduced content of bound rubber. | 63cec0bc032de11cd9e6276d2e5a67f0cf77c94c90d1b1be887e0636864d14f7 |
| PDF_PAGE:10 | Compared with the pristine silica-filled SSBR, the SSBR reinforced by the M-Silica presents not only better filler dispersity and mechanical properties but also lower internal friction in the certain temperature range. The kinetics parameters of the SSBR/M-Silica varied from those of SSBR with pristine silica due to the fact that SCA molecules grafted on the silica surface provoked an enhanced mobility of rubber chain adsorbed onto filler surface and then decreased the barrier of crosslink reaction. This was also proved by the variation of bound rubber content. | a0732618672d2022d7d2248525332eb436d8355017118a1eab42065ed2dcef76 |
