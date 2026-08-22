---
schema_version: 1
visible_id: Journal-032
internal_id: 35442f40-8b23-549c-a1d8-d4b857a26b8c
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: ec3a94a4989167ff89cb35f7e16ac37ce6e9d68d51ffb1b50d28e80a15823a2d
full_text_sha256: 8c362a77550e48b46081c55c607f7cffa7b64a179eee7cff95e1d7fbdee6a8cb
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 10
---
# Journal-032 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-032
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

通过溶液核磁共振氢谱确认了SSBR成功环氧化，观察到环氧基团次甲基特征峰及少量开环羟基峰。固态核磁用于表征复合材料交联密度，但未提供具体数值。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 溶液核磁共振氢谱 | Bruker AV400光谱仪，CDCl3溶剂，浓度7–20 mg/mL | N07@PDF_PAGE:5 |
| 固态核磁共振 | Bruker AVANCE III 400 WB仪器，90°C下扫描以表征交联密度 | N05@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 双键质子峰位置 | SSBR2557 | 4.90, 5.25 | ppm | - | N01@PDF_PAGE:6, N03@PDF_PAGE:6 |
| 环氧基团次甲基共振峰位置 | ESSBR | 2.55, 2.80 | ppm | - | N01@PDF_PAGE:6, N02@PDF_PAGE:6 |
| 羟基峰位置 | ESSBR | 3.64 | ppm | - | N02@PDF_PAGE:6 |

## 证据约束下的专业解释

- 2.55 ppm和2.80 ppm处的新峰分别对应反式和顺式环氧基团的次甲基共振，证明SSBR已成功环氧化。3.64 ppm处峰源于环开反应形成的羟基，但含量极少且对环氧度影响很小。 （N01@PDF_PAGE:6, N02@PDF_PAGE:6）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 固态核磁仅说明用于表征交联密度，未提供具体Mc或交联密度数值。
- 羟基信号较弱，定量分析受限。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | In the 1H NMR spectrum of SSBR2557, there are two peaks at 4.90 (f,l) and 5.25 (d.e)ppm, attributed to the protons of the double bonds 1,2 and 1,4 butadiene units (cis and trans) in the polymer. In the 1H-NMR spectrum of ESSBR, three new peaks appear at 2.55 (j,k), 2.80 (h,i), and 3.64 ppm (m,). The peaks at 2.55 (j,k) and 2.80 (h,i) ppm correspond to the methine resonance of the epoxy groups in trans and cis position, respectively, which demonstrate that SSBR was successfully epoxidized. | ad06563d8f985e1a27c19651579e2df97b7a9e0113969215b3b91d6be0ba2163 |
| PDF_PAGE:6 | In the 1H-NMR spectrum of ESSBR, three new peaks appear at 2.55 (j,k), 2.80 (h,i), and 3.64 ppm (m,). The peaks at 2.55 (j,k) and 2.80 (h,i) ppm correspond to the methine resonance of the epoxy groups in trans and cis position, respectively, which demonstrate that SSBR was successfully epoxidized. The peaks at 3.64 (m,) derive from hydroxyl groups [29] which formed during ring-opening reactions after epoxidation and the wide bands in 3100–3600 cm−1 from FT-IR also indicates the presence of hydroxyl groups, but the amount of hydroxyl groups was few and the epoxy degree was little aﬀected. | e37c7ff47ccc510ef39e984b9e1f19d20bbc1eb903c4cab75e497d3f9fbb8804 |
| PDF_PAGE:6 | As shown in Figure 3b, H atoms in SSBR and ESSBR are marked as a–k according to their local chemical environment. The peaks shown reasonably correspond to the protons of styrene, butadiene (including 1,4-addition and 1,2-addition), and the epoxy group. In the 1H NMR spectrum of SSBR2557, there are two peaks at 4.90 (f,l) and 5.25 (d.e)ppm, attributed to the protons of the double bonds 1,2 and 1,4 butadiene units (cis and trans) in the polymer. | 5b3bdab7c0fb5cd6ef0ddd82dc1af73950ed67bd65e49097af5d00485dc6fe11 |
| PDF_PAGE:14 | A 13C NMR study of hydroxylated natural rubber. 1987, 33, 2731–2742. [CrossRef] 27. | b31d062be38d645abfa64d51f7ff868754a7913b200ac171b0c5d6ed9b08a542 |
| PDF_PAGE:5 | A Bruker AVANCE III 400 WB solid-state NMR spectrometer was used to characterize the crosslink density of silica/SSBR/BR composites. The sample was packed into a 10 mm diameter NMR tube and then moved to the heating zone of the nuclear magnetic instrument with the same temperature as the oven. The sample was stabilized for 5 min and then scanned at 90 ◦C. | b6f43fe1a83cb2f0e3ea2f0be00182151895a0453099cd67b19a79c4562d6c4d |
| PDF_PAGE:1 | Fourier transform infrared (FTIR) spectroscopy and nuclear magnetic resonance (NMR) analyses veriﬁed that the diﬀerent ESSBRs were successfully synthesized from solution polymerized styrene-butadiene rubbers (SSBR). With the help of the reaction between epoxy groups and silicon hydroxyl without any VOC emission, nanosilica can be well dispersed in the rubber matrix when SSBR partially replaced by ESSBR which was proved by Payne eﬀect and TEM analysis. Dynamic and static mechanical testing demonstrated that silica/ESSBR/SSBR/BR nanocomposites have better performance and no VOC emission compared with Bis-(γ-triethoxysilylpropyl)-disulﬁde (TESPD) modiﬁed silica/rubber nanocomposites. | 09b08607d59033f7405a8291df5aa3a6b60f6398d8bb57d77725f36d5c89f60b |
| PDF_PAGE:5 | The 1H NMR spectroscopy were recorded on a Bruker AV400 spectrometer and CDCl3 was the solvent, using a concentration of 7–20 mg polymer/mL. | e0471676fb0ed142d2c7a0787b14b7e8ea8857401477272fba15272d36524477 |
| PDF_PAGE:1 | Those VOCs will do great harm to the environment and the workers’ health. In this work, epoxidized solution polymerized styrene-butadiene rubbers (ESSBR) with diﬀerent epoxy degrees were prepared and used as macromolecular coupling agents aimed at fully eliminating VOCs. Fourier transform infrared (FTIR) spectroscopy and nuclear magnetic resonance (NMR) analyses veriﬁed that the diﬀerent ESSBRs were successfully synthesized from solution polymerized styrene-butadiene rubbers (SSBR). | daf81128431cf67e2ed9aa3eb294a25aa6fd48b8936e874ebf0c1add3a8ec929 |
| PDF_PAGE:6 | Structure characterization of SSBR and epoxidized solution polymerized styrene-butadiene rubbers ESSBRs: (a) FT-IR spectra (b) 1H NMR spectra and (c) DSC. | ee6b88b1ca9cc2a26f85f3aac1399d0c332285602dbde299879a062de924bb47 |
| PDF_PAGE:14 | Perera, M.C.S.; Bradbury, J.H. A 13C NMR study of hydroxylated natural rubber. | cfa8c1a0ba2185a6beb04149e062f0a2ee60c67df062ff3bc23f089fa3d78c11 |
