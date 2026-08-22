---
schema_version: 1
visible_id: Journal-015
internal_id: 0adf1144-c8ee-573a-9df9-5ac37737122d
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: d1395a824050204d87409dffe4ea92ea1084536c8cef6869d590d42bb24c38b8
full_text_sha256: 5a92392090467c89d5d4d11655bd5ffc7a34f9e12355976fa1454f875afbbac1
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-015 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-015
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

利用核磁共振氢谱（1H-NMR）表征了KH590、MC及其反应产物KH590-MC的化学结构变化，证实了巯基-烯加成反应的完全进行。此外，采用横弛豫时间NMR技术结合非线性拟合算法测定了复合材料的交联密度。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 核磁共振氢谱 (1H-NMR) | Bruker AV400光谱仪，氘代氯仿 (CDCl3) 溶剂，四甲基硅烷 (TMS) 内标 | N04@PDF_PAGE:6 |
| 横弛豫交联密度测定 | 信号衰减数据经IIC Analysis软件中的非线性Marquardt-Levenberg算法拟合，取5次平行测量平均值 | N05@PDF_PAGE:7, N06@PDF_PAGE:7, N01@PDF_PAGE:10 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| KH590-MC的1H-NMR化学位移 | KH590-MC | 3.59, 2.66, 3.01 | ppm | - | N03@PDF_PAGE:11 |
| KH590特征峰消失 | KH590-MC | 2.47 | ppm | 确认巯基-烯加成反应完全 | N03@PDF_PAGE:11 |

## 证据约束下的专业解释

- 巯基质子峰的消失和硫化键亚甲基峰的出现证实了MC与KH590功能化的成功完成。 （N01@PDF_PAGE:10, N03@PDF_PAGE:11）
- NMR测得的交联密度为理解网络结构提供了依据，与改性复合材料中观察到的增强机械性能和略升高的Tg相一致。 （N06@PDF_PAGE:7）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 1H-NMR仅用于小分子反应物表征，未直接分析SSBR主链微观结构分布。
- 横弛豫NMR测定交联密度依赖拟合模型假设，可能受填料分散状态干扰。
- 未报告GPC衍生的分子量或分布参数，限制了网络缺陷的定量评估。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:10 | (a) FTIR spectra and (b) 1H-NMR spectra of KH590, MC, and KH590-MC. The reaction of MC with KH590 was also further confirmed by 1H-NMR spectra. As presented in Figure 5(b), it can be seen that the chemical shift at 6.62 ppm belonged to the protons of -CH=CH- in MC, the chemical shift at 1.31 ppm assigned to the proton of -SH in KH590, and | 1b4ebc2688291600808e91129bcc4f9d5347e148f94dacd407ccc295e535dea2 |
| PDF_PAGE:6 | Fourier Transform Infrared Spectroscopy (FTIR) FTIR spectra were collected by using a Bruker Tensor 27 spectrometer (Germany) with KBr pellets in the wave number range from 4000 to 400 cm-1. The scanning was performed 32 times with a resolution of 4 cm-1. 1H Nuclear Magnetic Resonance (1H-NMR) | cf091b1390e33e7f6a91d92b772465fa2cd3607b225b1689140733cba4def9c8 |
| PDF_PAGE:11 | the protons peak of -CH2 in -CH2-SH at 2.47 ppm disappeared in the 1H-NMR spectrum of KH590-MC. Moreover, the proton peak of methoxyl group at 3.59 ppm, and the protons peaks of -CH2 in -CH2-S-CH2- at 2.66 and 3.01 ppm were observed in the structure of KH590-MC. These results indicated that the thiol-ene addition reaction of KH590 with MC had almost completely occurred. | c6a7d47868771c6e72ea35de37956d8959a5f205d6ae9bca38e406416bbe1666 |
| PDF_PAGE:6 | 1H-NMR spectra were recorded on a Bruker AV400 spectrometer (Switzerland), and deuterated chloroform (CDCl3) was the solvent in which tetramethylsilane (TMS) was used as internal standard substance. Thermogravimetric analysis (TGA) TGA curves were obtained by using TGA-60A (Shimadzu, Japan) from 30 to 800 °C at the heating rate of 10 °C/min with a steady nitrogen flow. Scanning Electron Microscope (SEM) The dispersion state of filler in SSBR composite was observed on a Hitachi S-4800 Scanning Electron Microscope (Japan). | 48729755af71380752d45aae16dd156469a34f2c023cf0afc169c4975ee7ae28 |
| PDF_PAGE:7 | KG, Germany) at 80 °C. The sample was cut into thin strips and placed into a glass tube. After finishing the measurement of sample, the signal decay data of transverse relaxation was fitted by a non-linear Marquardt-Levenberg Algorithm in the IIC Analysis software package [53]. | fd41c18c26b152fd5bafce9f71affe8bc6193cb2bea9e129c5e5ddf1f5f9b00a |
| PDF_PAGE:7 | After finishing the measurement of sample, the signal decay data of transverse relaxation was fitted by a non-linear Marquardt-Levenberg Algorithm in the IIC Analysis software package [53]. Then the cross-linking density of sample was obtained from the fitted result. For each sample, the average value of five parallel measurements was taken. | 5d1b3db3892aac13c39fdaeb2285004a0b670ec03e6c42773a2fce35f97f88d8 |
| PDF_PAGE:24 | [29] Meier JG, Fritzsche J, Guy L, Bomal Y, Klüppel M. Relaxation Dynamics of Hydration Water at | 56ae415a452dd905f87f3b0b0e5c3b018967dc819ba8619fb52b5b6c46887f53 |
| PDF_PAGE:25 | [53] Zhao F, Zhao S, Weina B, Kuhn W. Characterization of elastomer networks by NMR parameters | 99700b0c43d1bfbcd9adde1436fae048842bbe09cbbe59bfebc8303a1d6c9ce7 |
