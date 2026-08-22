---
schema_version: 1
visible_id: Journal-042
internal_id: 18a5c99c-f823-5da9-b6c7-3e42fef13e8a
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 7e75af503c1455a8e3e03c32c5006063a8e4478b624f9ae83c94fdbe28622703
full_text_sha256: cef6d0c6ba8b23723c48b664502aed697c2d5243f3ecaa4673bdbd759334f706
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-042 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-042
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

400 MHz 1H NMR谱图证实mCPBA选择性环氧化SSBR的trans-1,4与cis-1,4双键，而1,2-乙烯基双键基本保留。环氧化后在2.92和2.68 ppm处出现环氧CH质子新共振，~3.72 ppm处出现开环亚甲基信号。通过峰面积积分计算环氧百分比，确认ESSBR-x成功合成。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 核磁共振氢谱 (1H NMR) | Bruker AVANCE NEO 400谱仪，400 MHz，氘代氯仿溶剂 | N01@PDF_PAGE:3, N02@PDF_PAGE:3, N03@PDF_PAGE:3, N07@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| ESSBR-30新增环氧质子共振 | ESSBR-30 | 2.92 ppm / 2.68 ppm | ppm | 相较于SSBR出现归属于环氧CH质子的新共振 | N02@PDF_PAGE:3, N04@PDF_PAGE:4, N05@PDF_PAGE:4 |
| 环氧开环亚甲基信号 | ESSBR-x | ~3.72 ppm | ppm | 对应环氧开环产生的亚基质子 | N02@PDF_PAGE:3, N04@PDF_PAGE:4 |
| 双键类型响应变化 | ESSBR-x series | - | - | 1,2-乙烯基峰强不变；trans-1,4与cis-1,4峰强随环氧化程度持续下降 | N05@PDF_PAGE:4, N06@PDF_PAGE:4 |

## 证据约束下的专业解释

- mCPBA环氧化具有区域选择性，优先攻击trans-1,4和cis-1,4双键，而1,2-乙烯基双键几乎不被环氧化。 （N05@PDF_PAGE:4, N06@PDF_PAGE:4）
- 特定质子信号的消长与环氧特征峰的明确出现，共同证实了ESSBR-x的成功合成与结构转化。 （N02@PDF_PAGE:3, N04@PDF_PAGE:4, N05@PDF_PAGE:4）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 溶液态1H NMR在氘代氯仿中测定，仅能评估溶解聚合物的化学结构，无法探测固态填料-聚合物界面或结合橡胶分数。
- 基于峰面积积分的环氧百分比计算依赖准确的基线分配，并假设所有链段具有均匀的溶解性与信号响应。
- 该NMR方法不提供分子量分布、数均/重均分子量或多分散指数数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | (SSBR: 1H NMR [400 MHz, Chloroform-d] δ 7.12 [s, 5H], 5.55 [s, 1H], 5.38 [s, 17H], 4.97 [s, 2H], 2.55 [s, 1H], 2.38–1.45 [m, 42H]; ESSBR-5: 1H NMR [400 MHz, Chloroform-d] δ 7.12 [s, 5H], 5.56 [s, 1H], 5.38 [s, 16H], 4.97 [s, 2H], 2.92 [s, 1H], 2.68 [s, 1H], 2.55 [s, 1H], 2.38–1.45 [m, 42H]; ESSBR-10: 1H NMR [400 MHz, Chloroform-d] δ 7.12 [s, 5H], 5.56 [s, 1H], 5.37 [s, 15H], 4.96 [s, 2H], 2.92 [s, 1H], 2.68 [s, 1H], 2.55 [s, 1H], 2.38–1.45 [m, 42H]; | a6731dae572dda4412a41401031efda913eada932eec2b1813ccfccbf96f5513 |
| PDF_PAGE:3 | FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. DSC operated on the NETZSCH DSC204F1 under nitrogen atmosphere, the temperature range was °90 to 40°C with a heating rate of 10°C/min. | f4f3b245886abe1494cc088f65d611fde42bd9f44a163e9ca438b4e76c3241d2 |
| PDF_PAGE:3 | ESSBR-x, where x represents the molar percentage of the epoxidized butadiene units in the total butadiene units. The dosage of mCPBA utilized in the preparation of ESSBR-x is tabulated in Table S1. (SSBR: 1H NMR [400 MHz, Chloroform-d] δ 7.12 [s, 5H], 5.55 [s, 1H], 5.38 [s, 17H], 4.97 [s, 2H], 2.55 [s, 1H], 2.38–1.45 [m, 42H]; | 5ba004dcd9d47d8c1817e25efd2ec53b1d179d4535ddef74354d3330712a457b |
| PDF_PAGE:4 | Additionally, when compared with the 1H NMR spectrum of SSBR, ESSBR-30 exhibits new resonance at 2.92 and 2.68 ppm assigned to the CH protons in epoxy.[4] Based on the integration of peak areas, the epoxy percent of ESSBR-x is calculated and tabulated in Table S1. It should be noted that the resonance at around 3.72 ppm is corresponding to the protons in methylene because of the ring-opening for epoxy.[37] Moreover, the glass transition temperature by DSC measurement is con- sistently elevated with the increase of epoxy ratio (Figure S3), as the polarity of the SSBR chains is enlarged. Collectively, all the FT-IR, 1H NMR and DSC results indicate the successful synthesis of ESSBR-x. | 2cf9e25615dd2668b706fabd688700c324630989dc2c57ba53c2a4ee20a3e881 |
| PDF_PAGE:4 | respectively.[38] The peak intensity of 1,2-vinyl keeps invariable with the increase of the epoxidation degree (Figure S1), whereas the peak intensity for trans-1,4 and cis-1.4 isomer are continuously declined (Figure S2), indi- cating that epoxidation of three type double bonds with mCPBA were selective and the vinyls are hardly to be epoxidized. After the 1,4-isomer of SSBR being epoxi- dized, a newly emerging peak at 889 cm°1 is observed attributed to the asymmetric deformation vibration of C O C.[42] Besides, the absorption at 1730 cm°1 is also an evidence for the generation of epoxy groups because of the vibration coupling effect between C O C and C C bonds.[4] Wide peak from 3000 to 3500 cm°1 is hydroxyl peak formed by the ring opening of epoxy group. Additionally, when compared with the 1H NMR spectrum of SSBR, ESSBR-30 exhibits new resonance at 2.92 and 2.68 ppm assigned to the CH protons in epoxy.[4] Based on the integration of peak areas, the epoxy percent of ESSBR-x is calculated and tabulated in Table S1. | 14810b11e2b8e60b8a2a477fff01807f3bd5eb2f93a4fd3b8f8898cbcb896a55 |
| PDF_PAGE:4 | ESSBR was prepared by oxidizing double bonds of SSBR to epoxy groups under mild conditions (Scheme 1A), and the FT-IR and 1H NMR spectra were applied to evaluate epoxy groups. As show in Figure 1A, the absorptions at 2840 and 2916 cm°1 are belong to the symmetric and antisymmetric stretching vibrations of methylene.[41] The peaks at 911, 966, and 759 cm°1 are due to the bending vibrations of 1,2-vinyl, trans-1,4 and cis-1.4 isomer, respectively.[38] The peak intensity of 1,2-vinyl keeps invariable with the increase of the epoxidation degree (Figure S1), whereas the peak intensity for trans-1,4 and cis-1.4 isomer are continuously declined (Figure S2), indi- cating that epoxidation of three type double bonds with mCPBA were selective and the vinyls are hardly to be epoxidized. | e9003b670ba5859657e0dfaa5ca653e59a33c137602ec98219ca7f223d50703f |
| PDF_PAGE:3 | To verify the successful epoxidation of the double bonds in SSBR, Fourier infrared spectroscopy (FT-IR), 1H NMR spectroscopy, and differential scanning calorimetry (DSC) of ESSBR-x were performed. FTIR spectra were recorded on a Bruker VERTEX70 spectrometer. The 1H NMR spectra were obtained on the Bruker/AVAN CE NEO 400 spectrometer. | 435ad9ff4d43bb419f38d780bc3be005ca0e3cdaa95bec6953a94e1498eefb87 |
| PDF_PAGE:7 | In addition, the depen- dence of loss factor (tan δ) on temperature for SS and SS/ES-x are displayed in Figure 6A, which can demon- strate the compatibility between the SSBR and ESSBR-x. The peak of tan δ for SS occur at a temperature of around °41°C, due to the bulk segmental relaxation of SSBR. One single peak for SS/ES-5 and SS/ES-10 is observed relating to the glass transition temperature (Tg). | ff1fb23ca1ccec0588a7f164ac2f6d32e5ca46ec5e1ed5621e03d274b58272c3 |
