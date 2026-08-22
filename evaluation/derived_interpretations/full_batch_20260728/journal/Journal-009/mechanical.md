---
schema_version: 1
visible_id: Journal-009
internal_id: 6c019fc8-3b3b-583a-aaa9-26fcfc21513a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 8fd2eeb939553bde43789d839f880076064fd79a9d731a8fe4d779f115758a44
full_text_sha256: 856b2575564a392c6b5c39c03ab99761ec5f4cad00dabe38fcf8869aff20e60d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-009 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-009
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过引入DPES基团实现炭黑与SBDR基体的共价接枝，显著改善填料分散性并增强界面相互作用。随着DPES含量增加，硫化胶的拉伸强度、断裂伸长率及结合胶含量同步提升，Payne效应减弱；动态力学测试表明湿抓地力与滚动阻力得到协同优化。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与撕裂性能测试 | CMT 4104电子拉力机，遵循ISO 37-2005和ISO 34/1-1994标准 | M03@PDF_PAGE:5 |
| 动态机械热分析 | VA 3000分析仪，拉伸模式，矩形试样(12mm×12mm×1mm)，温度范围−80 °C至80 °C，升温速率3 °C/min，频率1 Hz | M03@PDF_PAGE:5 |
| 应变扫描实验 | RPA 2000流变仪，60 °C，1 Hz，应变范围0.28%至400% | M05@PDF_PAGE:5, M03@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 最小扭矩/最大扭矩 | CB/SBDR–0 | 20.4 / 45.7 | Nm | 基准样品 | M01@PDF_PAGE:15 |
| 最小扭矩/最大扭矩 | CB/SBDR–2 | 21.1 / 54.5 | Nm | 含1.9 wt% DPES | M01@PDF_PAGE:15, M08@PDF_PAGE:16 |
| 最小扭矩/最大扭矩 | CB/SBDR–5 | 22.1 / 57.3 | Nm | 含5.1 wt% DPES | M01@PDF_PAGE:15 |
| 结合胶含量 | CB/SBDR-0 | 13.5 | wt % | 基准 | M06@PDF_PAGE:12, M07@PDF_PAGE:12 |
| 结合胶含量 | CB/SBDR-2 | 19.1 | wt % | 含1.9 wt% DPES | M06@PDF_PAGE:12, M07@PDF_PAGE:12, M08@PDF_PAGE:16 |
| 结合胶含量 | CB/SBDR-5 | 26.9 | wt % | 含5.1 wt% DPES | M06@PDF_PAGE:12, M07@PDF_PAGE:12, M01@PDF_PAGE:15 |
| 拉伸强度/断裂伸长率增幅 | CB/SBDR-5 vs SBDR-0 | 43.8 / 11.6 | % | 相对于SBDR-0显著提升 | M02@PDF_PAGE:15, M04@PDF_PAGE:15 |
| 0 °C时损耗因子 | SBDR vulcanizates | - | - | 随DPES含量增加而升高 | M08@PDF_PAGE:16, M10@PDF_PAGE:16 |
| 60 °C时损耗因子降幅 | SBDR-2 / SBDR-5 | 18.3 / 30.8 | % | 1.9 wt%和5.1 wt% DPES分别导致tanδ降低 | M08@PDF_PAGE:16, M09@PDF_PAGE:16 |
| Payne效应指标(G∞'–G0') | CB/SBDR vulcanizates | - | - | 随DPES含量增加而减小 | M12@PDF_PAGE:15 |

## 证据约束下的专业解释

- 拉伸强度和断裂伸长率的提升归因于CB与SBDR基体间的强共价相互作用及CB颗粒的广泛分散，从而实现优异的应力传递。 （M01@PDF_PAGE:15, M04@PDF_PAGE:15）
- 0 °C时较高的损耗因子作为湿抓地力的代理指标，表明引入DPES基团可改善湿地安全性。 （M08@PDF_PAGE:16, M10@PDF_PAGE:16）
- 60 °C时较低的损耗因子作为滚动阻力的代理指标，其下降归因于共价键形成后CB与DPES功能化橡胶基体间相互作用的增强。 （M08@PDF_PAGE:16, M09@PDF_PAGE:16）
- Payne效应减弱表明CB分散更广；更高DPES含量在界面处产生更多共价键，导致CB聚集体破裂、颗粒间距增大且粒子间相互作用降低。 （M12@PDF_PAGE:15）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 损耗因子(tan δ)仅作为湿地抓地力和滚动阻力的代理指标，未提供直接轮胎测试数据。
- 拉伸强度与断裂伸长率仅报告了相对基准样品的百分比增幅，未提供绝对数值。
- 完整力学数据集引用自补充表S3-S5及图10-12，主文本证据中未包含全部原始数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:15 | Samples Minimum torque Maximum torque (Nm) (Nm) CB/SBDR–0 20.4 45.7 25.3 13.1 CB/SBDR–2 21.1 54.5 33.4 9.1 CB/SBDR–5 22.1 57.3 35.2 7.1 3.5 Mechanical properties of CB/SBDR vulcanizates TABLE 3. Vulcanization characteristics of CB in different SBDR compounds Torque difference Optimum cure time (Nm) t90 (min) The mechanical properties of CB/SBDR vulcanizates with different DPES contents are summarized in Table S4, and the representative stress–strain curves are illustrated in Figure 11. We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. The enhancements in tensile strength and elongation at break can be ascribed to the strong covalent interactions between CB and the SBDR matrix and the wide dispersion of CB particles, leading to excellent stress transfer | b6bd07cf094611a57480e7ed992e26b2078cdaaa58f3bb7deebc3c9625f2d772 |
| PDF_PAGE:15 | The mechanical properties of CB/SBDR vulcanizates with different DPES contents are summarized in Table S4, and the representative stress–strain curves are illustrated in Figure 11. We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. | 16517b8f78e3c1b06882fa48c7053d35e0a2b9ef1de1689a05fdb3a46600bc7b |
| PDF_PAGE:5 | Tensile and tear properties were determined using a CMT 4104 electrical tensile instrument (Shenzhen SANS Test Machine Co., Ltd., Shenzhen, China) by following the ISO 37-2005 and ISO 34/1-1994 protocols, respectively. Dynamic mechanical thermal analysis was conducted using a VA 3000 dynamic mechanical thermal analyzer (01 dB-Metravib Co., France)by using a rectangular specimen (12mm×12mm×1mm) and operating the analyzer in tension mode. The test temperatures ranged from −80 °C to 80 °C and the heating rate was 3 °C/min−1at a frequency of 1Hz. | 593a107b350eec8b3ddae0f8572e8ace90013efb22a6d7fd2e926b5c6a783dbd |
| PDF_PAGE:15 | We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. The enhancements in tensile strength and elongation at break can be ascribed to the strong covalent interactions between CB and the SBDR matrix and the wide dispersion of CB particles, leading to excellent stress transfer | 733a6dd22cc08e84b0882efea4a57b19b438af044c35ada66524e50d34e5469e |
| PDF_PAGE:5 | Contents of bound rubber were determined by extraction of unbound free rubbers with toluene for 5 days and drying in a vacuum at 60 °C in an oven to maintain a constant weight. Weights of the samples before and after the extraction were measured and the bound rubber contents were calculated.33 Strain-sweep experiments were performed with a Rubber Process Analyzer 2000 rheometer (Alpha Technologies, USA) at 60 °C and1 Hz in a strain range from 0.28% to 400%. The cure characteristics of the CB/SBDR compounds were studied by a MR-C3 rotorless rheometer (Beijing Ruida Chenyu Instrument Co., China) at 150 °C and a test frequency of 1.67 Hz. | 5b31de1cc5fde2bd079f24bf0f5626b287ebb13a3c2d1c90f8663a8dcc5aaa99 |
| PDF_PAGE:12 | Additionally, the bound rubber contents in CB/SBDR-0, CB/SBDR-2 and CB/SBDR-5 compounds were 13.5 wt %, 19.1 wt % and 26.9%, respectively. The bound rubber content increased dramatically with increasing DPES content in SBDR. This was in accordance with expectation based on the strong covalent bond mechanism presented above. | e5d8e8e67ad4e996bd360ff481cf1c91a3b380e3aa0bf0ab4508b69b3e24011c |
| PDF_PAGE:12 | On the basis of these results, we concluded that the SBDR was successfully grafted onto the surface of CB with covalent bonds. Additionally, the bound rubber contents in CB/SBDR-0, CB/SBDR-2 and CB/SBDR-5 compounds were 13.5 wt %, 19.1 wt % and 26.9%, respectively. The bound rubber content increased dramatically with increasing DPES content in SBDR. | ae802474119daf07add5d9b3c172018bcc7260b5a0ecf58d4d33ba1b380a9a40 |
| PDF_PAGE:16 | Figure 12 shows that the value of the loss factor at 0 °C for SBDR vulcanizates increased with an increase in DPES content, indicating that the functionalization of a rubber matrix by introducing DPES groups along its backbone improves wet skid resistance. The values of the loss factor at 60 °C for SBDR-2 and SBDR-5 vulcanizates were lower than that of SBDR-0, suggesting lowered rolling resistance. For example, 1.9 wt % and 5.1 wt % DPES in SBDR led to 18.3% and 30.8% decreases in the value of tanδ at 60 °C, respectively (Table S5). | e9a414c534156f5cf0a4c057ffa55e95be4fbdff73879391e61949aa3094d9b5 |
| PDF_PAGE:16 | The values of the loss factor at 60 °C for SBDR-2 and SBDR-5 vulcanizates were lower than that of SBDR-0, suggesting lowered rolling resistance. For example, 1.9 wt % and 5.1 wt % DPES in SBDR led to 18.3% and 30.8% decreases in the value of tanδ at 60 °C, respectively (Table S5). This observation can be attributed to the strengthened interaction between CB and the DPES-functionalized rubber matrix as a result of the formation of covalent bonds. | 11915322bb42e7b7a0319e662bdbf7be9efb1286aee83a45791b3c690fa2f110 |
| PDF_PAGE:16 | contents are shown in Figure 12. The loss factor, tanδ , at 0 °C and 60 °C is particularly relevant to the design of the tread rubber of green tires from the standpoints of safety and fuel consumption.40-43 A higher loss factor at 0 °C and lower loss factor at 60 °C impart higher wet skid resistance and lower rolling resistance, respectively. Figure 12 shows that the value of the loss factor at 0 °C for SBDR vulcanizates increased with an increase in DPES content, indicating that the functionalization of a rubber matrix by introducing DPES groups along its backbone improves wet skid resistance. | 640404eb2042ba92a31dc0ea59dbb96e0e26fd97bc06c34847d6ebc484486e2f |
| PDF_PAGE:5 | Transmission electron microscopy (TEM) for ultramicrotomed samples was conducted on a Tecnai G2 20 S-Twin electron microscope (FEICompany, USA) operated at an accelerating voltage of 200 kV. Small-angle X-ray scattering (SAXS) measurement was performed at various distances by using a Xeuss 2.0 and employing Cu Kα radiation from a PW 1830 X-ray generator (Philips Healthcare, USA). Contents of bound rubber were determined by extraction of unbound free rubbers with toluene for 5 days and drying in a vacuum at 60 °C in an oven to maintain a constant weight. | cdce002f6f7d646f36b219f2c7f1309f596b1e817e4fb2ddc4de09fe6b26f47c |
| PDF_PAGE:15 | Page 14 of 20 The strain amplitude dependence of the storage modulus (G’) of CB/SBDR vulcanizates with different DPES contents is shown in Figure 10. G’ was nonlinear and decreased with strain. A high plateau value G0’was observed at lower strain amplitudes and a low plateau value G∞’ was observed at higher strain amplitudes in every sample. (G∞’–G0’) is generally used to characterize the contributions of filler networks to the elastic modulus, commonly known as the Payne effect.38 The values of (G∞’–G0’), as shown in Table S3, decreased with increasing DPES content, indicating that a wider dispersion of CB in the SBDR matrix was obtained by increasing the content of DPES in the rubber matrix.38 We offer an explanation for this phenomenon: a higher DPES content leads to a higher number of covalent bonds at the interface, which causes the breakage of CB aggregates. The distance between CB particles is then increased and the interaction between CB particles is reduced, leading to a lower Payne effect. By analyzing the results of TEM, SAXS, and rubber process analysis, we concluded that the enhanced CB–rubber interaction and improved CB dispersion in SBDR vulcanized composites can be attributed to the DPES groups along the polymer backbones. TABLE 3. Vulcanization characteristics of CB in different SBDR compounds | ff280e7beeb27ced92f77fca28649ce93d4804523dca5f67c339b35f89757a7c |
