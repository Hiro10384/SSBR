---
schema_version: 1
visible_id: Journal-035
internal_id: a10b5deb-5396-5156-a7e3-cfd65783f1aa
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 010f3ee55bec4a3e56e034f8c494dd25d19800ac28b52499bc1d744516568849
full_text_sha256: 813bec91825919e2ef584d6926142a8b0fc027a0798f66e6e9acd7703873939c
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 10
---
# Journal-035 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-035
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

采用低场固态核磁共振(LFSNMR)横向磁化弛豫(T2)技术结合平衡溶胀实验测定SSBR复合材料的交联密度。测试在80 ± 0.1 °C下进行，基于幻影模型拟合磁化衰减曲线以获取T2与残余偶极矩，进而计算交联点间相对分子量Mc。结果显示TGDY填充体系的交联密度最高，GO填充体系最低，证实TGDY能有效提升SSBR交联密度，与硫化仪曲线结果一致。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 低场固态核磁共振(LFSNMR)横向弛豫(T2)测试 | XLDS-15谱仪，测试温度80 ± 0.1 °C，采集磁化衰减曲线 | N02@PDF_PAGE:3, N03@PDF_PAGE:3, N04@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 交联密度相对排序(Mc反向指标) | TGDY filled / GO filled / Unfilled SSBR | - | - | TGDY填充体系交联密度最高，GO填充体系最低；SSBR-1TGDY高于SSBR-1GO与未填充SSBR | N05@PDF_PAGE:4, N07@PDF_PAGE:4 |

## 证据约束下的专业解释

- LFSNMR T2弛豫结果证实TGDY通过促进交联反应显著提高了SSBR复合材料的交联密度，其趋势与硫化仪测得的正硫化时间一致。 （N05@PDF_PAGE:4, N07@PDF_PAGE:4）
- 基于弛豫参数的Mc计算避免了传统溶剂萃取法的局限，更直接反映网络链段的弹性约束状态。 （N02@PDF_PAGE:3, N08@PDF_PAGE:3）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- NMR仅提供交联密度/Mc的相对趋势，文本未给出具体数值或分子量分布参数。
- 测试仅在单一高温(80 °C)下进行，可能无法完全代表室温或动态服役条件下的网络松弛行为。
- 幻影模型假设理想网络结构，实际体系中存在的缠结、自由端链或填料-聚合物界面作用可能导致理论计算值偏离真实交联状态。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | M1 was synthesized from 2,4,6-tris [(trimethylsilyl)ethynyl]-1,3,5-triazine according to the reported liter­ ature [33]. The chemical structure of M1 before deprotection was confirmed by 1H NMR and 13C NMR spectra (Fig. XPS was further applied to characterize the elemental composition of ob­ tained TGDY. | bde5d05a01788807475ba4ad18242ccc17989be9e5c9966912643b231d646fbb |
| PDF_PAGE:3 | Cross-linking density The molecular weight of network chain between cross-linking points (Mc) was determined by equilibrium swelling experiments (Eq. (1)) and low field solid 1H NMR. The low field solid state nuclear magnetic resonance (LFSNMR) transverse magnetization relaxation (T2) experi­ ment of SSBR composites was measured by XLDS-15 spectrometer (IIC Innovative Imaging Corp.KG, Germany). | 53e1573fe4575c9a8720c53a3e0de6e2d7c4c64b1577bf42ca1195a52d1a4294 |
| PDF_PAGE:3 | The low field solid state nuclear magnetic resonance (LFSNMR) transverse magnetization relaxation (T2) experi­ ment of SSBR composites was measured by XLDS-15 spectrometer (IIC Innovative Imaging Corp.KG, Germany). The measurement temperature was 80 ± 0.1 ◦C. A phantom model was proposed to describe the elastic behavior of the swollen network for the equilibrium swelling experiment [35]. | 5dd9cbd1de6831552cf57e76a811618c6c2070b9172d8be50fe08efd92a1bf98 |
| PDF_PAGE:3 | The measurement temperature was 80 ± 0.1 ◦C. A phantom model was proposed to describe the elastic behavior of the swollen network for the equilibrium swelling experiment [35]. The cross-linking density value, arising from low field solid NMR, was calculated according to Eq. | 8e877511a5361524f86b8b0fea7b0f3c9c90dc52dc2933cdf1ed1d826156a11f |
| PDF_PAGE:4 | NMR methods confirmed that the cross-linking density of the TGDY filled system was the highest, while that of the GO filled system was the lowest. In addition, the results of unfilled SSBR, SSBR-1GO and SSBR- 1TGDY cross-linking density in Fig. S6 also confirmed that the TGDY increased the cross-linking density of the SSBR composites. | bb70c0ed8d9d2360f470df4bd367f88b77c77a23eebe7550f84b834bf1c98af9 |
| PDF_PAGE:7 | by NMR-microscopy, Solid State Nucl. 6 (1996) 295–308. | badb62ab38e7558703804e931388aaadba4b3674d61919110514ab506159a73a |
| PDF_PAGE:4 | 2a and Table S2 that the cross-linking density of the TGDY filled system was the highest, while that of the GO filled system was the lowest. Afterward, the cross-linking density was detected through the equilibrium swelling and low field solid 1H NMR, as shown in Fig. The result was consistent with that of the curing curve. | 4ab240dff4c23eb357af2290d555bc1ee406a9162f294ea706566a6c266d59a9 |
| PDF_PAGE:3 | T2was the transverse relaxation time, and twas the test time. According to the fitting of magnetization attenuation curve in Eq. (2), T2and residual dipole magnetic moment qMrlcan be obtained, and the relative molecular weight Mcbetween cross-linking points can be determined by Eq. | 933c4d87d784b131e3f581d0ea05e3ac984f373f09bc62d52173f2b2dc49eaa1 |
| PDF_PAGE:3 | A0was the meaningless direct-current component; T2was the transverse relaxation time, and twas the test time. According to the fitting of magnetization attenuation curve in Eq. | 2a7786734afb6e7583484e660a4e0f998a73c3dc220322cad37cc8fdb67444c4 |
| PDF_PAGE:3 | qwas the anisotropy of the cross-linked chain segment, Mrlwas the residual dipole coupling of the rigid lattice; A0was the meaningless direct-current component; T2was the transverse relaxation time, and twas the test time. | 52008520fc7a09515a67389bc98156335c27fbb173df82aa29b236f0a45aeb80 |
