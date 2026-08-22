---
schema_version: 1
visible_id: Journal-048
internal_id: cda94496-a18f-5377-b278-37efccaf20c2
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 048632cebfbf7051d6c575f8da24330ffd776378f0018873fd22691d658d8eeb
full_text_sha256: 6c2141fb51b6cf357584a066fd338843b35b8c2eab749518da38ec8d321ab2d7
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Journal-048 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-048
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

采用1H NMR对溶液聚合SSBR与三苯基硅烷(TPS)的氢化硅烷化反应进行表征。在50 °C及1,2-丁二烯:TPS:催化剂=1:1:1‰摩尔比条件下反应0.5–5小时。谱图显示4.93 ppm处(1,2-丁二烯单元)信号面积显著下降，而5.33 ppm处(1,4-丁二烯单元)基本不变，表明TPS优先加成至1,2-丁二烯双键。7.30–6.75 ppm归属为SSBR苯环质子信号。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H NMR波谱分析 | 400 MHz Bruker Advanced III光谱仪，CDCl3溶剂(δ=7.26 ppm)，反应温度50 °C，时间0.5–5 h，摩尔比1,2-丁二烯:TPS:催化剂=1:1:1‰ | N02@PDF_PAGE:3, N03@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 4.93 ppm信号面积变化 | FSSBR | 明显下降 | - | 相对于初始SSBR | N04@PDF_PAGE:4 |
| 5.33 ppm信号面积变化 | FSSBR | 几乎不变 | - | 随反应时间延长(0.5–5 h) | N03@PDF_PAGE:4, N04@PDF_PAGE:4 |
| 苯环质子化学位移范围 | SSBR | 7.30–6.75 | ppm | 归属于SSBR苯环(a,b,c) | N05@PDF_PAGE:4 |
| 反应后峰面积下降比例 | FSSBR | 1:2 | ratio | 4.93 ppm与5.53 ppm面积下降比值 | N04@PDF_PAGE:4 |

## 证据约束下的专业解释

- TPS优先与1,2-丁二烯单元发生氢化硅烷化反应生成Si–C键，而1,4-丁二烯单元难以反应，符合Chalk-Harrod机理中Si–H键对碳碳双键加成的特征。 （N04@PDF_PAGE:4, N07@PDF_PAGE:1）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 仅依赖相对峰面积趋势评估反应选择性，未提供绝对接枝率定量数据
- 未报告核磁共振弛豫法测定的Mc或分子量分布参数
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | (a)1H NMR spectra of SSBR, (b) 1H NMR spectra of TPS, (c) 1H NMR spectra of carbon‑carbon double bonds at different time, (d) 1H NMR spectra of 1,2- butadiene at different time, (e) the grafting percentage versus time, (f) influence of contact time between SSBR and catalyst on the grafting percentage. | 845b6b2d05251656220245c6e7a71ba627eb0315850acf220e8593716b2f336b |
| PDF_PAGE:3 | Nuclear magnetic resonance hydrogen spectra (1H NMR) of SSBR and FSSBR were recorded by a 400 MHz advanced III spectrometer (Bruker, Germany) and CDCl3 (δ = 7.26 ppm) was used as the solvent. Fourier transform infrared (FTIR) spectra of SSBR and FSSBR were recorded by TENSOR-27 infrared spectrometer (Bruker, Germany), scanning in the 4000–400 cm−1 range with a resolution of 4 cm−1 in attenuated total reflection (ATR) mode. | b8c2b65a2f8e0bfcf3756915f57784ff92a4bb520f71b75b3c172c0b0e651764 |
| PDF_PAGE:4 | The hydrosilylation of SSBR was conducted with the molar ratio of 1,2-butadiene: TPS: catalyst = 1: 1: 1 ‰ at 50 ◦C and different reaction time (0.5 h, 1 h, 2 h, 3 h, 4 h and 5 h, respectively). The 1H NMR spectra | efe4ad1b0e193d64b0205e1c8247dfc0b8db8e74bd6ffa33d90ddb3bd5c369a0 |
| PDF_PAGE:4 | With increasing reaction time, the areas at 4.93 ppm and 5.33 ppm corre­ sponding to 1,2-butadiene units and 1,4-butadiene units become broad, because the addition of TPS causes a deviation in the chemical shift. The integral area at 4.93 ppm obviously decreases, moreover, decreasing ratio of the area at 4.93 ppm to at 5.53 ppm is 1: 2 after the reaction, indicating the TPS is preferentially added to the 1,2-butadiene units of SSBR. The integral area at 5.33 ppm is almost unchanged with increasing reaction time, indicating the 1,4-butadiene units are hard to occur hydrosilylation. | b0b06511670cbb51c28d0c355ad603e887794532db64464e70dc807b3718e957 |
| PDF_PAGE:4 | The chemical structures of SSBR, TPS and FSSBR are analyzed through 1H NMR spectra as shown in Fig. S2(Supporting In­ formation). 3(a), the signals at 7.30–6.75 ppm are attributed to benzene ring (a,b,c) of SSBR [3,24]. | d658854680d0ff9c1dd3ba4b99261fdeb29040a99cf026f52472a0cdc69d0142 |
| PDF_PAGE:7 | 604 (2) (2000) 208–210. Sauer, 1H NMR chemical shifts of ammonia, methanol, and water | 9e46ec0f14733e590b1cda97b63bd3ecac6d830ac77c537cdd67abcd3e8c35cc |
| PDF_PAGE:1 | According to the classical Chalk-Harrod mechanism [19,20], the addi­ tion of Si–H bond to carbon‑carbon double bonds of SSBR forms Si–C bond in the presence of catalyst, as shown in Fig. The influence of different reaction conditions on hydrosilylation of SSBR is investigated by nuclear magnetic resonance hydrogen spectrum (1H NMR) and | 79e6c87502729ff2cbe9086e01692414631cdf694cd4d8f134a2f840d5f8c831 |
