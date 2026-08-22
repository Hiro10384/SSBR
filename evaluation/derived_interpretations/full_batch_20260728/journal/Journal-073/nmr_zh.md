---
schema_version: 1
visible_id: Journal-073
internal_id: 1bb4a14d-09f5-5eb6-8670-eb2747e27a80
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 91137366299442a7eed07f0bad9c3bda7caeb3ccdde27fc04a2ff57fb5dd4827
full_text_sha256: fc7dea0e3da85cbf194f93f729774e89c00fd3842e96c4215f18337f21c55e7e
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-073 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-073
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

利用500 MHz 1H-NMR谱仪对溶聚丁苯橡胶的合成正确性、共聚物微观结构及端基官能化进行了表征。通过质子峰面积积分验证了单体比例，并通过特征化学位移确认了APTES硅烷端基的成功接枝，排除了GPC分子量数据的干扰。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H核磁共振波谱分析 | Bruker Avance II 500 spectrometer | N02@PDF_PAGE:9, N03@PDF_PAGE:13 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 共聚物微观结构验证 | SB, T-SB, A-SB | - | - | 通过质子峰面积积分确定单体相对数量 | N06@PDF_PAGE:14, N07@PDF_PAGE:14, N08@PDF_PAGE:14 |
| 端基官能化确认 | A-SSB | - | - | 检测到5个APTES氢特征峰，与纯APTES谱图匹配 | N04@PDF_PAGE:13, N05@PDF_PAGE:13, N10@PDF_PAGE:33 |
| 次甲基化学位移 | SB, T-SB, A-SB | - | - | 在所有样品谱图中均可识别 | N04@PDF_PAGE:13, N06@PDF_PAGE:14 |

## 证据约束下的专业解释

- 1H-NMR谱中各质子峰的面积直接正比于其对应的质子数量，为共聚物组成与序列分布提供了定量依据。 （N07@PDF_PAGE:14, N08@PDF_PAGE:14）
- A-SSBR谱图中出现纯APTES的特征信号峰，结合FT-IR结果，确证了硅烷偶联剂已成功反应并接枝至橡胶分子链末端。 （N05@PDF_PAGE:13, N12@PDF_PAGE:5）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 1H-NMR仅提供局部化学环境与官能团信息，难以解析立体规整度或长程序列分布
- 文中提及的分子量与分散度数据被排除在此领域外，导致缺乏完整的聚合度与流变学关联
- 未进行弛豫时间测量或扩散实验，无法获取交联密度(Mc)或链段动力学参数
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:13 | Thus, to reach the favorable molecular weight, i.e. 150000-200000, 0.49-0.67 ml of initiator was calculated. Hence, the main batches were carried out using the same amount of initiator, solvents, and monomers. The average molecular weight and dispersity of the samples used in preparing each vulcanizate are listed in Table 5. It can be seen that the values do not show a significant difference. | ef0b9a627863e94cbaedc6c704866374e31d0f63b3c411c32d4c1f47fdc99b42 |
| PDF_PAGE:9 | 1H nuclear magnetic resonance (1H-NMR), using Bruker Avance II 500 spectrometer FT-1H-NMR | 6b3f7e7d5b81bc07946ef81600e6f4e7391983cd70638d2437e9ddea91343f90 |
| PDF_PAGE:13 | 3.3- 1H Nuclear Magnetic Resonance Spectrometry | 5c2047bacfa578079f9893d31c5778a2620a1107de1d241b26bc88cd4e6d29df |
| PDF_PAGE:13 | detected in the 1H-NMR spectra of all the samples. In one case, the chemical shifts of methine | b4677160bf3dbda8f07ff61211102323d12102b22e9da1fa96e54e5261fc6266 |
| PDF_PAGE:13 | spectrum of pure APTES NMR with that of the A-SSBR case, 5 remarkable peaks of APTES hydrogens | 8326d99ed42e5244407d529362f65c16e9b039a78f8a3ef330329cd70ff9b63b |
| PDF_PAGE:14 | 1H-NMR spectra of the SB, T-SB, and A-SB copolymers | df9e8214f37bedf876fb9c36907636d59d5700ae5fc392bca1c181484cebcebc |
| PDF_PAGE:14 | The area under every proton peak in the 1H-NMR spectrum is directly related to its number or, in | 081705ece3ac0572da1e061cc6bc3c285a6a41a2ce45ff21ab7943bbff80d8c4 |
| PDF_PAGE:14 | to ethoxy proton peak. The SB, T-SB, and A-SB NMR spectra are represented in Figure 3. | 192ce091adc980c5d970f55190866796dff7b0199a666510d63064c729e0ec9f |
| PDF_PAGE:33 | [57] TEOS NMR Spectra, SIGMA ALDRICH. | 85822b128b99624b6c06ab60a636436067b62dc31f6ba7288cab4fe9d6eb6e04 |
| PDF_PAGE:33 | [58] APTES NMR Spectra, SIGMA ALDRICH. | cf90dacd4cc2fab89df441ae325259cd273a53588cfc213e8cf7db03ed715b97 |
| PDF_PAGE:4 | final application may need analyses such as Fourier transform infrared, nuclear magnetic resonance, | 7188db4d12e925dd29876df2c609217d0634e7a34da40e821754953a2a935463 |
| PDF_PAGE:5 | related other mechanical properties. The modification, proved by FT-IR and NMR spectroscopy, gave | 0e1d794e4c19aff9c887c00144b1992500d7aa5edc2d43bf3c9b1deede53153a |
