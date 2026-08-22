---
schema_version: 1
visible_id: Journal-039
internal_id: a1fa83a5-1e9c-57a3-ab92-33d5f0a030cd
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 169695f8c234e7a860df40628dc207add5304a9f4f6256b046121af119a699c6
full_text_sha256: 8ccb7c641d10a41ae6ad5425eb8abcf5d4afa987923d8404694418f8fb4ab2ba
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-039 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-039
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

采用1H NMR波谱技术对氧化天然橡胶（ENR）的分子链结构及环氧度进行表征。谱图显示NR特征峰位于5.1 ppm（烯烃质子）和2.1 ppm（亚甲基质子），而ENR在保留5.1 ppm峰的同时，于2.7 ppm处出现新峰，归属于环氧环上的质子。该结果证实NR成功环氧化，且环氧度可通过指定方程计算。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H NMR波谱分析 | 样品溶于CDCl3（浓度0.2 mg/ml），使用Bruker AV400光谱仪测定 | N03@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| NR烯烃质子峰位 | NR | 5.1 | ppm | 基准对照 | N01@PDF_PAGE:4, N04@PDF_PAGE:3 |
| NR亚甲基质子峰位 | NR | 2.1 | ppm | 基准对照 | N01@PDF_PAGE:4 |
| ENR未反应NR烯烃质子峰位 | ENR | 5.1 | ppm | 保留NR特征 | N01@PDF_PAGE:4 |
| ENR环氧环连接质子峰位 | ENR | 2.7 | ppm | 新增特征峰 | N01@PDF_PAGE:4 |

## 证据约束下的专业解释

- 1H NMR谱图中2.7 ppm新峰的出现明确指示环氧基团已成功接枝到天然橡胶主链上，5.1 ppm峰的保留证明双键未完全消耗，符合原位环氧化反应特征。 （N01@PDF_PAGE:4, N02@PDF_PAGE:2）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 仅提供1H NMR数据，未提供13C NMR或弛豫时间（Mc）数据。
- 未报告分子量分布或GPC衍生参数。
- 溶剂CDCl3中可能存在峰重叠，具体环氧度数值未在证据中列出。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | Figure 1 shows the 1H NMR spectra of ENR with dif- ferent epoxy degree. The main absorption peaks of NR are at 5.1 and 2.1 ppm, which represents the characteris- tic absorption peak of olefinic protons (HC–) and methy- lene protons (–CH2–).29 The 1H-NMR of ENR showed two main absorption peaks at 5.1 and 2.7 ppm, which represent the olefinic protons of unreacted NR and the proton attached to the epoxy ring. | c73c2f87320c9c3dd788ab991cbc2ab3609ed95f125ac585b4775ceaf7cc81d5 |
| PDF_PAGE:2 | After stirring at 40 C for 30 min in constant temperature water bath, formic acid and hydrogen peroxide are successively added.28 ENR33 and ENR50 were prepared when the reaction time reached 6 and 12 h. After being flocculated with ethanol, ENR was immersed in 1 wt% sodium car- bonate solution for 24 h and dried in an oven at 80 C until the mass remains the same. The proportion of epoxy groups and the molecular chain structure of ENR were analyzed by 1H NMR, and the epoxy degree was calcu- lated using the following Equation (1)29: | be8ee2f20cbbc4ec9c0b516ba4ce792867a0f62d051c683bfeb204953d7669c4 |
| PDF_PAGE:4 | ENR was dissolved in CDCl3 at a concentration of 0.2 mg polymer/ml and its 1H NMR spectroscopy was measured on a Bruker AV400 spectrometer. | ff4a730a71f10231bcc9ebd2f5f41bdc8beca9e9ce3b6a297c5ffdc702836011 |
| PDF_PAGE:3 | of NR at 5.1 ppm in the 1H NMR spectra,29 which is shown in Figure 1. | 5cfa761f6815e1798fe9cf06c1be2886d12eb1b14a0bee6625382793771cd89d |
| PDF_PAGE:3 | FIGURE 1 Structure characterization of NR and ENR: (a) FTIR spectra and (b) 1H NMR spectra [Color figure can be viewed at wileyonlinelibrary.com] | 06b99c992d9ed9edc4170f1f5c4391234fe5c0a4c4a038c0cd818cf7123230fa |
