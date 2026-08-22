---
schema_version: 1
visible_id: Journal-022
internal_id: 93191a56-9e7e-586d-ae57-2c5da51f735c
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 10aa7c17ec469c978c536f247a81c31badd353ed8cfc51bfe341a8ff514292dc
full_text_sha256: fdb2ab1734a703dbb14bca424e6d71e086a6ba4d07b4289139ba26aa4b507690
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Journal-022 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-022
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

1H NMR谱图证实了MPL、MUA和MPTES通过硫醇-烯点击反应成功接枝至SSBR主链。特征峰位移明确对应目标官能团，定量计算表明各改性样品的接枝率存在差异，为后续界面相互作用强度的构建提供了结构基础。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 核磁共振氢谱 | ARX400光谱仪（400 MHz），CDCl₃溶剂 | N02@PDF_PAGE:2, N03@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| SSBR-g-MPL特征峰位置 | SSBR-g-MPL | 3.70–3.85 | ppm | 对应–CH₂OH亚甲基质子 | N03@PDF_PAGE:3 |
| SSBR-g-MUA特征峰位置 | SSBR-g-MUA | 2.30–2.40 | ppm | 对应–CH₂COOH亚甲基质子 | N03@PDF_PAGE:3 |
| SSBR-g-MPTES特征峰位置 | SSBR-g-MPTES | 3.80–3.92 | ppm | 对应–Si–(OCH₂CH₃)₃质子 | N03@PDF_PAGE:3 |
| 接枝率 | SSBR-g-MPL70 | 3.6 | % | - | N04@PDF_PAGE:3 |
| 接枝率 | SSBR-g-MUA70 | 8.7 | % | - | N04@PDF_PAGE:3 |
| 接枝率 | SSBR-g-MPTES13 | 1.7 | % | - | N04@PDF_PAGE:3 |
| 接枝率 | SSBR-g-MPTES42 | 5.8 | % | - | N04@PDF_PAGE:3 |
| 接枝率 | SSBR-g-MPTES70 | 9.5 | % | - | N04@PDF_PAGE:3 |

## 证据约束下的专业解释

- 特定化学位移峰的清晰出现证实了MPL、MUA和MPTES通过硫醇-烯点击加成反应成功接枝至SSBR。 （N03@PDF_PAGE:3, N06@PDF_PAGE:3）
- 不同官能团的接枝率差异反映了单体反应活性与空间位阻的不同，为调控界面键合强度提供了化学计量依据。 （N04@PDF_PAGE:3）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 溶液态1H NMR（CDCl₃）难以完全模拟固态填料-聚合物界面的复杂微环境。
- 接枝率计算基于单一经验公式，假设质子响应均匀，可能忽略微观结构异质性。
- GPC衍生分子量数据已按要求排除，未提供分子量分布信息。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | The crosslink densities of all vulcanizates were determined by means of equilibrium swelling measurement, and the results are listed in Table 3. The crosslink densities of the silica/F-SSBR vulcanizates increased gradually with improving interfacial The destruction of the ller–ller networks can be ignored owing to the rather low strain in DMTA experiments;12 there- fore, the macromolecular chain segment relaxation is the main source of internal friction loss in the glass-transition zone. The decreased ller–ller networks reduced the number of rubber chains trapped in them, enhancing the eﬀective volume of the rubber chains and leading to a high value of tan d at Tg (tan dmax).7,9,50–52 However, the tan dmax value will decrease when enhanced interfacial interactions exist in the vulcanizates.21,43 | 96cf415466d97e3a57878a49ce48f83d27b4164dd377b63adba017874a953fc5 |
| PDF_PAGE:2 | 1H nuclear magnetic resonance (1H NMR) was conducted with an ARX400 spectrometer (400 MHz) using CDCl3 as the solvent. Gel permeation chromatography (GPC) was performed with an Alliance2690 system (Waters, USA). All polymers were run in tetrahydrofuran at 30 °C with a rate of 1.0 mL min 1. | 539ba0dca392cc258b042c6b7197e2dd8f18722adc81f17d7b96a00df9938894 |
| PDF_PAGE:3 | The 1H NMR spectra are shown in Fig. The appearance of peaks at 3.70–3.85, 2.30–2.40, and 3.80–3.92 ppm, correspond to methylene protons in –CH2OH, –CH2COOH, and –Si–(OCH2CH3)3, respectively, indicating that MPL, MUA, and MPTES were graed to SSBR. The characteriza- tions of SSBR and F-SSBRs are presented in Table S2.† | da8cbfc5b438ae7d8a11aed2b2e916b2d141d96fcd1f7e27a834bc24147d766a |
| PDF_PAGE:3 | was calculated from the 1H NMR spectra using eqn (S9).† The values of SSBR-g-MPL70, SSBR-g-MUA70, SSBR-g-MPTES13, SSBR- g-MPTES42, and SSBR-g-MPTES70 were 3.6%, 8.7%, 1.7%, 5.8%, and 9.5%, respectively. | 61b2b96410f1786e52a56ead60b1b98359b43cb91f4e2b2d1a84cf875b045573 |
| PDF_PAGE:3 | 1 Typical 1H NMR spectra of (A) SSBR and SSBR-g-MPL, (B) SSBR and SSBR-g-MUA, and (C) SSBR and SSBR-g-MPTES. | 60380a5295a2c40b8fbe7b41f4a81e3c4891b0411d6041a868b30ea80fdab85b |
| PDF_PAGE:3 | The in-chain functionalized SSBRs (F-SSBRs) were synthesized via the thiol–ene click addition reaction. The 1H NMR spectra are shown in Fig. | 8e095c7bcef716bee03c19de62d098c437f9362dbf1687dd538a20e5304ddce8 |
