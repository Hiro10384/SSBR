---
schema_version: 1
visible_id: Patent-022
internal_id: d22c5320-5231-585e-9aa4-2af8d143bc45
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 6c59fe0f93ccda5558a18d59d000f1314d4440f44b80e1627aaa354606ba7b49
full_text_sha256: eaceffd360d9a9d354bd828196c898c9090d048244d39030a4c4460fb537cf6c
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 9
---
# Patent-022 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-022
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

该专利披露了含熔融接枝官能化SBR的橡胶组合物，通过提高300%定伸应力和0℃ tan δ、降低60℃ tan δ，在保持抗磨性的同时改善了干/湿路面制动性能与低滚阻燃油经济性。测试采用ARES动态力学分析、ISO 37拉伸及DIN 53505硬度标准，tan δ作为轮胎性能的间接代理指标。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 300%定伸应力与拉伸强度 | ISO 37标准 | M04@PDF_PAGE:9 |
| 硬度 | DIN 53505 Shore A | M05@PDF_PAGE:9 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 300%定伸应力/拉伸强度 | Examples 1-4 vs Comparative Example 1 | - | kgf / cm² | Examples 1-4数值高于Comparative Example 1 | M01@PDF_PAGE:9, M04@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 断裂能 | Examples 1-4 vs Comparative Example 1 | - | kgf / cm² | Examples 1-4数值高于Comparative Example 1 | M01@PDF_PAGE:9, M03@PDF_PAGE:9, M07@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 0 ℃ tan δ | Examples 1-4 vs Comparative Example 1 | - | - | Examples 1-4数值高于Comparative Example 1 | M01@PDF_PAGE:9, M02@PDF_PAGE:9, M08@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 60 ℃ tan δ | Examples 1-4 vs Comparative Example 1 | - | - | Examples 1-4数值低于Comparative Example 1 | M01@PDF_PAGE:9, M02@PDF_PAGE:9, M06@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 硬度 | Examples 1-4, Comparative Example 1 | - | Shore A | 按DIN 53505测定 | M05@PDF_PAGE:9, M09@PDF_PAGE:9 |

## 证据约束下的专业解释

- tan δ为轮胎性能的间接代理指标而非直接轮胎测试；0 ℃ tan δ代理干/湿路面制动性能，60 ℃ tan δ代理滚动阻力与燃油经济性。 （M01@PDF_PAGE:9, M06@PDF_PAGE:9, M08@PDF_PAGE:9）
- 引入熔融接枝官能化SBR（含甲基丙烯酸缩水甘油酯）相较于未官能化溶液聚合SBR，提高了300%定伸应力和0 ℃ tan δ并降低了60 ℃ tan δ，表明抗拉强度、干湿制动及低滚阻性能得到改善。 （M01@PDF_PAGE:9, M05@PDF_PAGE:9）
- 本文件为专利披露；所述趋势描述的是权利要求中的实施例，并非独立验证的实验数据集。 （M01@PDF_PAGE:9, M05@PDF_PAGE:9）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 文档类型为专利；结果代表权利要求中的实施例与商业配方，而非同行评审的独立测量数据。
- tan δ与Tg被用作动态轮胎性能的间接代理指标；缺乏直接轮胎测试数据。
- 提供的证据片段中截断了Examples 1-4与Comparative Example 1的具体数值，无法进行定量提取。
- 填料规格（炭黑与二氧化硅比表面积）仅作为组成参数列出，未提供配套的实验验证数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | [ 0133 ] Referring to results of the foregoing Table 2 , it can be seen that Examples 1 to 4 comprising a melt grafting functionalized styrene butadiene rubber will have improved tensile properties and strength by increasing 300 % modulus , improved braking performance on a dry road surface or a wet road surface by increasing 0 ° C. tand , and improved low fuel consumption properties by decreasing 60 ° C. tan 8 compared to Comparative Example 1 comprising a solution polymerized styrene butadiene rubber which is not function alized by melt grafting . | 63d47fce97cdc0180a4d5131b8471e0e0ba6543200c7729638f050ac0b28aded |
| PDF_PAGE:9 | 2.3 2.3 2.3 2.3 2.3 [ 0131 ] G ' , G " and tan d as viscoelasticity values were measured from -60 ° C. using an ARES measuring device under 0.5 % strain and 10 Hz fre quency . | 1a82da9e51b8ca380af042d58e33670eb82e1f5fe36a018a28d1af5305be784c |
| PDF_PAGE:9 | 300 % modulus exhibits that the higher a numerical value of 300 % modulus is , the more excellent tensile properties and strength of the rubber composition are . Fracture energy exhibits that the higher a numerical value of fracture energy is , the more excellent abrasion resistant performance of the rubber composition is . | a08aa3719ddf489fa1e9002a407399233bf0f2fd4a4cf917a51bcef26f8283f9 |
| PDF_PAGE:9 | [ 0129 ] 300 % modulus values , tensile strength values during 300 % elongation , were measured in accordance with ISO 37 . | efad4f3eac088ab6b5d343f89b726c54056768ab2a3aa3c9ceb32878149abdf4 |
| PDF_PAGE:9 | Comparative Example 1 ple 1 ple 2 ple 3 ple 4 BR ) 20 20 20 5 20 5 20 5 Carbon black ) Silica ) Coupling agent Synthetic oil10 ) Zinc oxide Antiaging agent Vulcanizing agent Accelerator 90 7.2 90 7.2 90 7.2 90 7.2 90 7.2 20 20 20 20 — 2 6 2 6 2 6 2 6 2 6 0.7 0.7 0.7 0.7 0.7 Unit : Parts by weight 1 ) Natural rubber , as rubber obtained from the nature , has chemical name of polyisoprene 2 ) SBR is a solution - polymerized styrene butadiene rubber ( S - SBR ) having a styrene content of 35 % and a content of 25 % of vinyl contained in butadiene , having a Tg of -35 ° C. , and including 37.5 parts by weight of SRAE oil 3 ) MG - SBR - 0.2 is a melt grafting styrene butadiene rubber having 0.2 wt % glycidyl methacrylate ( GMA ) introduced thereinto 4. MG - SBR - 0.5 is a melt grafting styrene butadiene rubber having 0.5 wt % glycidyl methacrylate ( GMA ) introduced thereinto MG - SBR - 1.0 is a melt grafting styrene butadiene rubber having 1.0 wt % glycidyl methacrylate ( GMA ) introduced thereinto MG - SBR - 2.0 is a melt grafting styrene butadiene rubber having 2.0 wt % glycidyl methacrylate ( GMA ) introduced thereinto DBR is butadiene rubber manufactured using a neodymium catalyst 8 Carbon black i? carbon black having a nitrogen adsorption value of 140 m² / g and a CTAB value of 130 m?lg Silica is high dispersibility silica having a nitrogen adsorption value of 175 m² / g and a CTAB value of 160 m?lg 10 ) Synthetic oil is synthetic oil having a total PAHs component amount of 3 wt % or less and a kinematic viscosity of 95 ( 210 ° F. SUS ) and comprising 20 wt % of an aromatic component , 30 wt % of a naphthenic component and 40 wt % of a paraffinic component in a softener TABLE 1 - continued [ 0128 ] Hardness was measured in accordance with DIN 53505 by using Shore A dur | e5b6aea9faea7387c58fc8c7747cca710d41a15fc1e58fcc79d3ead0ee1816ec |
| PDF_PAGE:9 | tan d which exhibits braking characteristics on a dry or wet road surface is , the more excellent braking perfor mance of the rubber composition is . The lower a numerical value of 60 ° C. tand which exhibits rolling resistance is , the more excellent low fuel consumption properties of the rubber composition are . | 6449285dc78945e8a10613394ea5f8c4d6183f3ab7aa04e58824f522059cb2e1 |
| PDF_PAGE:9 | [ 0130 ] Fracture energy values , which mean energy val ues obtained when rubbers are fractured in accordance with ISO 37 , were measured by a method of exhibiting strain energy values obtained when specimens were cut in a tensile testing machine as numerical values . | 5cb189dbeed3f0f2669fec16e4f38c2cd1e97872fbb56dab83bb7f8c2684f0f6 |
| PDF_PAGE:9 | The lower a numerical value of Tg which exhibits braking characteristics on an ice and snow road surface is , the more excellent braking performance of the rubber composition is . The higher a numerical value of 0 ° C. tan d which exhibits braking characteristics on a dry or wet road surface is , the more excellent braking perfor mance of the rubber composition is . | 3ef4535d2cda8bbf518bc009c1a8eed5c7dacd66b164e5a246de1404c1a101f0 |
| PDF_PAGE:9 | ( Shore A ) 300 % Modulus ( kgf / cm² ) Fracture energy ( kgf / cm² ) Tg ( ° C. tan 8 60 ° C. | 17248be0439a98cce347b3e7722b331c9bc2a4b4b220f9258a2eaedea4356cbb |
