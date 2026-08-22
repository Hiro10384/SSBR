---
schema_version: 1
visible_id: Journal-036
internal_id: ffe8a73f-8228-57bc-a64d-87f44954a8f6
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 4b4b90a1204ea5f8fd761d7d5795f7a03f3bbeeb1aad52e11b1f86f7d1e741bc
full_text_sha256: 2d637db39c10384c1e087f6c844fdee4f920f335182e1ee6d561db7441dd1b9d
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-036 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-036
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

采用氢核磁共振波谱对VTEOS、TMDS及中间体TTED的结构进行定性验证。反应后VTEOS的乙烯基质子信号消失，TMDS的硅氢质子信号保留，TTED中出现新的乙氧基质子信号，证实了氢硅化反应的成功进行及三乙氧基硅烷基团的引入。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 氢核磁共振波谱(1H NMR) | 溶液态NMR用于VTEOS、TMDS和TTED的结构确证 | N01@PDF_PAGE:3, N02@PDF_PAGE:3, N03@PDF_PAGE:3, N04@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| VTEOS乙烯基质子信号(CH=CH) | VTEOS | 6.00 ppm | ppm | 在VTEOS中存在，在TTED中消失 | N02@PDF_PAGE:3, N03@PDF_PAGE:3 |
| TMDS硅氢质子信号(-Si-H) | TMDS | 4.71 ppm | ppm | 在TMDS和TTED中均存在 | N02@PDF_PAGE:3, N03@PDF_PAGE:3 |
| TTED乙氧基质子信号(O-CH2-CH3) | TTED | 3.82 ppm, 1.24 ppm | ppm | TTED谱图中出现的新峰 | N03@PDF_PAGE:3, N04@PDF_PAGE:3 |

## 证据约束下的专业解释

- 6.00 ppm乙烯峰消失且4.71 ppm硅氢峰保留，证实VTEOS与TMDS通过氢硅化反应成功生成TTED。 （N02@PDF_PAGE:3, N03@PDF_PAGE:3, N04@PDF_PAGE:3）
- 3.82 ppm和1.24 ppm新峰的出现证实了三乙氧基硅烷基团的引入，与FT-IR结构结果相互印证。 （N03@PDF_PAGE:3, N04@PDF_PAGE:3）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 分析仅限于低分子量前驱体和中间体(VTEOS、TMDS、TTED)，无法直接揭示最终SSBR共聚物的微观结构或接枝密度。
- 光谱数据仅为定性展示，缺乏积分值，限制了反应转化率或产物纯度的评估。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | FIGURE 1 (A) FT-IR and (B) 1H NMR spectra for VTEOS, TMDS and TTED (C) The mass spectrum of TTED. TMDS, 1,1,3,3-tetramethyldisiloxane; TTED, 1,1,3,3-tetramethyl-1 [(2-triethoxysilyl)ethyl]-disiloxane; | 3b42bbd303289675337eef435abb3d6f485c669663fd807d0a0c1dfa058ff77d |
| PDF_PAGE:3 | Additionally, TTED is synthesized with VTEOS and TMDS, which was confirmed by 1H NMR spectroscopy, as shown in Figure 1B. Clearly, the broad proton peak for CH CH in VTEOS at 6.00 ppm vanishes in the 1H NMR spectrum for TTED. TMDS shows one chemical shift at 4.71 ppm for the proton of -Si-H that appears in TTED. | eecf4d83ebe05fac1cd6278a9c799d85ee4ca5f4c11ea3ed62abed1510fc97e5 |
| PDF_PAGE:3 | Clearly, the broad proton peak for CH CH in VTEOS at 6.00 ppm vanishes in the 1H NMR spectrum for TTED. TMDS shows one chemical shift at 4.71 ppm for the proton of -Si-H that appears in TTED. Also, two new chemical shifts are observed at 3.82 ppm and 1.24 ppm for the protons of | 7696c9390e598adb444203edd5337253db3e9d878f036585dceb64cc1888cb7a |
| PDF_PAGE:3 | O CH2 CH3 in TTED. The 1H NMR spectra show that TTED is produced and verify the FT-IR results. | b18a5c4bdc018408e3f1cc70d48b7148ed6e4493f6b7d424f5a8c5a483978ce9 |
