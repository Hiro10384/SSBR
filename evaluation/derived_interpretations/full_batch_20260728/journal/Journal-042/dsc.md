---
schema_version: 1
visible_id: Journal-042
internal_id: 18a5c99c-f823-5da9-b6c7-3e42fef13e8a
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 7e75af503c1455a8e3e03c32c5006063a8e4478b624f9ae83c94fdbe28622703
full_text_sha256: cef6d0c6ba8b23723c48b664502aed697c2d5243f3ecaa4673bdbd759334f706
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-042 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-042
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

DSC测量显示，随着环氧比例增加，复合体系的玻璃化转变温度（Tg）持续升高，反映链极性增大。当环氧水平较高时，体系出现两个Tg峰且温差扩大（SS/ES-15为22.8°C，SS/ES-30达48.6°C），表明SSBR与ESSBR-x的相容性随环氧度上升而恶化。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| - | - | - |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| Tg随环氧比例的变化趋势 | ESSBR-x blends | - | - | 玻璃化转变温度一致升高 | D02@PDF_PAGE:4 |
| 双Tg峰温差 | SS/ES-15 / SS/ES-30 | 22.8°C / 48.6°C | °C | SS/ES-15温差22.8°C，SS/ES-30温差扩大至48.6°C | D04@PDF_PAGE:7 |

## 证据约束下的专业解释

- Tg升高与SSBR链极性因环氧化而增大直接相关。 （D02@PDF_PAGE:4）
- Tg差异随环氧水平增加而扩大，证实SSBR与ESSBR-x的相容性逐渐变差。 （D04@PDF_PAGE:7）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 单一升温速率（10°C/min）可能限制对重叠热转变的分辨率，无法完全区分界面受限层与本体相的独立松弛。
- DSC仅反映宏观体相热行为，未定量表征二氧化硅-聚合物界面的厚度或局部链段动力学。
- 文中仅报告了相对趋势与温差极值，未提供各组分在共混物中的绝对Tg数值表。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. DSC operated on the NETZSCH DSC204F1 under nitrogen atmosphere, the temperature range was °90 to 40°C with a heating rate of 10°C/min. | f4f3b245886abe1494cc088f65d611fde42bd9f44a163e9ca438b4e76c3241d2 |
| PDF_PAGE:4 | Additionally, when compared with the 1H NMR spectrum of SSBR, ESSBR-30 exhibits new resonance at 2.92 and 2.68 ppm assigned to the CH protons in epoxy.[4] Based on the integration of peak areas, the epoxy percent of ESSBR-x is calculated and tabulated in Table S1. It should be noted that the resonance at around 3.72 ppm is corresponding to the protons in methylene because of the ring-opening for epoxy.[37] Moreover, the glass transition temperature by DSC measurement is con- sistently elevated with the increase of epoxy ratio (Figure S3), as the polarity of the SSBR chains is enlarged. Collectively, all the FT-IR, 1H NMR and DSC results indicate the successful synthesis of ESSBR-x. | 2cf9e25615dd2668b706fabd688700c324630989dc2c57ba53c2a4ee20a3e881 |
| PDF_PAGE:3 | To verify the successful epoxidation of the double bonds in SSBR, Fourier infrared spectroscopy (FT-IR), 1H NMR spectroscopy, and differential scanning calorimetry (DSC) of ESSBR-x were performed. FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. | 435ad9ff4d43bb419f38d780bc3be005ca0e3cdaa95bec6953a94e1498eefb87 |
| PDF_PAGE:7 | However, with the increase of epoxy level for ESSBR-x, two Tg peaks are gradually appeared for SSBR and ESSBR-x respectively, and the discrepancy between the two Tgs are getting larger with a value from 22.8°C for SS/ES-15 to 48.6°C for SS/ES-30. These results indicate that the compatibility of SSBR and ESSBR-x is getting worse, which is caused by the increased polarity of ESSBR-x with higher epoxy level. | 805a4b506a0a534c9334b8a48994183e6616cdd10d20f49f310d20ac858cd5a6 |
