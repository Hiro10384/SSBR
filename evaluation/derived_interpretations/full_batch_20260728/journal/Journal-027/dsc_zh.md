---
schema_version: 1
visible_id: Journal-027
internal_id: 01d321a9-a9e1-5ede-a132-53e1e87b1ab6
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: e79d393228cf9e93a90c0bcfa17c1362b3a79ae1de762d83aa250b62b79b2a75
full_text_sha256: d192942ed4b4da1668301dea03a4ba13dac7c5a700eed7ea972d42e6bb123380
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-027 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-027
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

同步热分析（TGA-DSC）表明，PPD-GO中的氨基能够捕获热氧降解过程中产生的自由基，使SSBR复合材料主降解阶段（200–440 °C）的最高失重速率温度提高约10 °C，并显著减弱降解过程中的放热峰强度，从而有效提升材料的热氧稳定性。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 热重-差示扫描量热同步分析（TGA-DSC） | NETZSCH STA449F3 Jupiter仪器，升温速率10 °C/min，40 °C至800 °C，氧气/空气气氛 | D01@PDF_PAGE:4, D02@PDF_PAGE:7, D05@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 主降解阶段最高失重速率温度 | SSBR/PPD-GO | - | °C | 较纯SSBR高10 °C | D02@PDF_PAGE:7 |
| 降解过程放热峰强度 | SSBR vs SSBR/PPD-GO | - | - | 纯SSBR的放热峰比SSBR/PPD-GO更明显 | D02@PDF_PAGE:7 |

## 证据约束下的专业解释

- PPD-GO表面的氨基通过捕获热氧降解产生的自由基，延缓了橡胶链的主降解进程，表现为降解起始温度上移和放热效应减弱。 （D02@PDF_PAGE:7）
- PPD-GO的引入显著提升了SSBR复合材料的热氧稳定性。 （D03@PDF_PAGE:1, D04@PDF_PAGE:1）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 测试在纯氧/空气气氛下进行，可能与复杂实际服役环境存在差异。
- 分析聚焦于热降解动力学，未从DSC曲线中提取或报告玻璃化转变温度（Tg）。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | Tensile test was conducted on a MTS CMT 6104 universal tensile testing machine (MTS Systems (China) Co., Ltd., Shanghai, China) according to the standard of GB/ t528‐2009. The samples were cut into a dumbbell shape with thickness of 2 mm, width of 6 mm and the middle standard length of 25 mm. Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) was carried out on a NETZSCH STA449F3 Jupiter instrument (NETZSCH, Bavaria, Germany) with the heating rate of 10 °C /min from 40 °C to 800 °C. | 7b5f60f29c1b6a912c845528e736b5a31ab2b7643684877bdd829c1973d444f8 |
| PDF_PAGE:7 | tensile strength (Mpa) after aging 6.3 ± 0.3 elongation at before aging 301 ± 19 break (%) after aging 194 ± 26 3.3 The Thermal Properties of SSBR Composites Table 3. Mechanical properties SSBR composites before and after aging Sample SSBR PPD-GO1 PPD-GO2 PPD-GO3 PPD-GO4 PPD-GO5 before aging 16.6 ± 0.3 17.6 ± 0.2 18.6 ± 0.4 20.3 ± 0.4 21.5 ± 0.5 18.3 ±0.4 7.3 ± 0.4 7.6 ± 0.5 6.6 ± 0.3 7.5 ± 0.5 7.9 ± 0.3 375 ± 18 364 ± 14 350 ± 5 319 ± 2 384 ± 20 225 ± 4 193 ± 13 181 ± 8 166 ± 2 224 ± 23 The synchronous thermal analysis of SSBR composites was tested under oxygen atmosphere. The content of PPD‐GO was 4 phr. In Figure 6a, the TGA curve of SSBR composites was mainly divided into two stages. The first stage was from 200 °C to 440 °C, which mainly attributed to the primary degradation of rubber chains. The second stage was from 440 °C to 600 °C，which attributed to the further degradation of rubber and thermal oxidation degradation of carbon black. In the first stage, the temperature corresponding to the maximum degradation rate of SSBR/PPD‐GO was 10 °C higher than that of SSBR. This is because some of the free radicals generated in the thermal oxygen degradation process were captured by the amino group on PPD‐GO [6]. Figure 6b showed the DSC curve of SSBR/PPD‐GO. The exothermic peak of SSBR in the whole degradation process was more obvious than that of SSBR/PPD‐GO, indicating that the PPD‐GO effectively slowed down the thermal oxygen degradation of SSBR. | 69e1218e7db9488e527f5b66f17da13184ff66993b928c7ed85e8a66fd1269cd |
| PDF_PAGE:1 | Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. | c83276edfbf23b7a8634d6aaa6128b4a2e56291d54c6d1981ed2231fe2b39fff |
| PDF_PAGE:1 | The structure of modified GO (PPD‐GO) was characterized by Fourier transform infrared spectroscopy (FTIR), X‐ray diffraction (XRD) and Raman spectroscopy. Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. | cb89a8bda9bcdab250260645f46f5cda00accd7c4c1de1ba41218253130a22ef |
| PDF_PAGE:7 | Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) curves of SSBR and SSBR/PPD‐GO under air atmosphere. (a) The TGA curve; (b) The DSC curve. | 52f70d07df85cf5317d996b4a9f84377d5865ff5d4dd8ca0ec1db28691f09fcd |
