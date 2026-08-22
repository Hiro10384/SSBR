---
schema_version: 1
visible_id: Journal-075
internal_id: 5c20e3bb-8c3c-5127-8747-dc71b1817554
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b2701b60514f32e2d4c02ce8aaf610763fbdcc683bb06e94a3c679b9d6604ae1
full_text_sha256: 0aae9e9eb26def0c9d894a755380884d1f27575125b1dc0ba842a9e8d4e3f23a
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Journal-075 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-075
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

利用1H NMR光谱定量积分环氧基团、不饱和1,2-乙烯基单元及1,4-丁二烯单元的峰面积，用于精确计算ENR的环氧度。该方法为材料配方设计提供了直接的化学结构表征依据。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 氢核磁共振波谱 (1H NMR) | Bruker AV400波谱仪 | N04@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 环氧基团积分面积 (Aepoxy) | ENR | - | - | 用于环氧度计算公式 | N01@PDF_PAGE:4, N06@PDF_PAGE:4 |
| 不饱和1,2-乙烯基与1,4-丁二烯单元积分面积 | ENR | A(1,2) / A(1,4) | - | 用于环氧度计算公式 | N01@PDF_PAGE:4 |
| 双键积分面积 (Adouble bond) | ENR | - | - | 替代参数用于环氧度计算 | N06@PDF_PAGE:4 |

## 证据约束下的专业解释

- 通过定量积分特定化学位移区域的峰面积，结合预设方程可准确推导ENR的环氧度，验证了环氧化反应程度。 （N01@PDF_PAGE:4, N06@PDF_PAGE:4）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | where Aepoxy, A(1,2), and A(1,4) are the integrated areas of epoxy groups, unsaturated 1,2-vinyl units, and 1,4-butadiene units by 1H NMR, respectively. The epoxidation degree of ENR was calculated by eq 2,28 | 334a3447104b77e4f14749917ba1f3f1ba6b65ae7d2822d1fdfe1bb527c2f898 |
| PDF_PAGE:11 | Kawahara, S.; Quantitative Analysis for Reaction between Epoxidized Natural Rubber and Poly (L-lactide) through 1H-NMR Spectroscopy. 2010, 115 (6), 3598−3604. | 7b41227aac50c1d9083bd0100e47133388758baee4b1fd9d79d9a647cd2460df |
| PDF_PAGE:9 | Table 2. Tg and tan δ at 0 °C by DMTA Sample Tg (°C) tan δ (0 °C) S-ESSBR12/ENR6 5.0/−48.8 0.84 S-ESSBR12/ENR12 3.5/−45.4 0.95 S-ESSBR12/ENR18 2.8/−44.0 1.09 S-ESSBR12/ENR24 −2.7/* 1.04 S-Si75-SSBR/NR −10.8/* 0.50 ESSBR12/ENR18 nanocomposite, the Tg corresponding to ESSBR gradually decreases while the Tg corresponding to ENR gradually increases. The Tg shift of both phases toward each other indicates an improvement in the compatibility between the two phases.46 The Tg (5.0 °C) of the ESSBR phase in the S-ESSBR12/ENR6 nanocomposite is obviously higher than that of the S-ESSBR12 nanocomposite (2.3 °C), demonstrat- ing that more silica nanoparticles stay in the ESSBR phase due to stronger silica−ESSBR interaction. The ESSBR’s Tg in the S-ESSBR12/ENR12 and S-ESSBR12/ENR18 nanocomposites is still higher than that of the ESSBR12 nanocomposite, but gradually decreases, indicating that silica nanoparticles transfer from the ESSBR phase to the ENR phase because the increased ENR’s epoxidation degree enhances silica−ENR interaction. For the S-ESSBR12/ENR18 nanocomposite, the Tg of the ESSBR phase (2.8 °C) is close to that of the S- ESSBR12 nanocomposite, which suggests the distribution of silica is relatively uniform in the two phases. The S-ESSBR12/ ENR24 nanocomposite shows single Tg, indicating good compatibility. Compared with the Si75-SSBR/NR nano- composite (−10.8 °C), the higher Tg (−2.7 °C) of the S- ESSBR12/ENR24 nanocomposite can be ascribed to the stronger interfacial interaction between silica and epoxidized rubber. The peak height in the glass-transition zone results from the mobility of polymer chain segments.1 The improved silica dispersion allows more polymer chains to involve in the relaxation and the tan δ tends to be higher at low temperature.4 The S-ESSBR12/EN | e2881bc6311c4ed6f211540e86be7a3ab0d480a038c722f91973c3ca5e4a1628 |
| PDF_PAGE:4 | Characterization. The hydrogen nuclear magnetic resonance (1H NMR) spectra of ESSBR and ENR were obtained by using a Bruker AV400 spectrometer. | e784b61cfe7827e852145f47a3baa075942832accf90e1fae4084f14a4ba999c |
| PDF_PAGE:4 | 1H NMR spectra of (a) SSBR and ESSBR12, (b) NR and ENR. | a86369f94cfe19a00497229d2fb3b93c9c74006c9c7ad1851854e1a93759a563 |
| PDF_PAGE:4 | where Aepoxy and Adouble bond are the integrated areas of epoxy groups and double bonds by 1H NMR, respectively. | acab53b30d5cc31cc725d6ad7cc01b204e25cf41adedbdaf977c5adebd43f5d2 |
