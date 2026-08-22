---
schema_version: 1
visible_id: Journal-014
internal_id: 4f628551-4c13-572e-a391-e461e90c90bd
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 63f9beec75f9d02a3aab3a14431d84bc791214e52acebad8bc8e236bfca1bac7
full_text_sha256: ea966b327857c0ccc20c2006921293305fd12e6ba01aeea97c85bc04068c8dad
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-014 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-014
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

利用质子在核磁共振波谱仪上采集了SBTR共聚物的1H NMR谱图，通过分析特征峰面积比计算各单体摩尔数，证实了TPES成功接枝至SBTR主链中。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 质子核磁共振波谱 | ARX400 (400 MHz)波谱仪，CDCl3溶剂，四甲基硅烷内标，浓度5 wt % | N01@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 特征峰面积比 | SBTR-0, SBTR-1, SBTR-3 | - | - | 用于估算nBd1,2, nBd1,4, nSt, nTPES摩尔数 | N02@PDF_PAGE:2, N01@PDF_PAGE:3, N03@PDF_PAGE:2 |

## 证据约束下的专业解释

- 1H NMR谱图确认了TPES的成功共聚，并通过峰面积积分定量了0、1和3 wt % TPES在SBTR链中的接枝含量。 （N03@PDF_PAGE:2）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- NMR提供的是本体组成平均值，无法直接解析空间分布或固态复合材料中的界面键合状态。
- 溶液态测试条件（CDCl3，5 wt %）可能与实际固态复合材料环境下的链构象存在差异。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Measurements Proton nuclear magnetic resonance (1H NMR) (5 wt %, CDCl3) spectra were recorded on an ARX400 (400 MHz) spec- trometer (Bruker Corporation) with CDCl3 and tetramethylsi- lane as the solvent and internal reference, respectively. Gel- permeation chromatography (GPC) was performed using a Waters gel-permeation chromatograph 515 HPLC component system (2140 refractive index detector). All samples were run in THF at 30 8C at a rate of 1.0 mL/min; | ae5fb13db110f0cbbeadc54ace651c12146e81d0def43ebdc5bf86eb56a0c240 |
| PDF_PAGE:2 | nBd1,2, nBd1,4, nSt, and nTPES represent the molar numbers of 1,2- Bd, 1,4-Bd, St, and TPES in the SBTR, respectively, and A5–5.6, A4.9–5, A3.9–4.1, and A6.4–7.26 represent the ratios of the peak areas in the 1H NMR spectra in ranges of d 5 5–5.6, 4.9–5, 3.9–4.1, and 6.4–7.26 ppm, respectively. | 1c4c8b10ce735afeea8e3de2514e2c390669ba95c75654c5155689e47084bdb1 |
| PDF_PAGE:2 | After separation from ethanol, the resultant polymers were dried under vacuum at 60 8C in an oven to maintain a constant weight. SBTRs were prepared with 0, 1, and 3 wt % TPES in the polymer chains and the resultant products were denoted as SBTR-0, SBTR-1, and SBTR-3, respectively. The composition of SBTR can be estimated from the 1H NMR spectra by using eqs. | fe217010fd7097ecf4f437e70227fd6a417747622fb82a41b4689c8169d66eff |
| PDF_PAGE:3 | Figure 1 shows the 1H NMR spectra of the SBTRs obtained by the copolymerization process. The peaks from 4.9 to 5.0 ppm | caace2f0005e284de58b679ded22c1305629e0756a113cb5472874402de5ef12 |
| PDF_PAGE:3 | Typical 1H NMR spectra of SBTR-0, SBTR-1, and SBTR-3, respectively. [Color figure can be viewed at wileyonlinelibrary.com] | dfe397365cc6b2ad7ae71ebc17373620bd46361e2a52d9e0493f2b117b8cc854 |
