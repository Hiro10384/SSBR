---
schema_version: 1
visible_id: Patent-015
internal_id: c862b3d5-3613-5c9a-bd0f-92c3603ee815
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 68d8ea0ccf27d33099de3a2fc8f356e2e821d19c89f79e4a0e086df2215d3cb2
full_text_sha256: 7475d4be487a4310824914dd21b5b5980be3a5deb1a0ac7f1f0a3d61618a6d1d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Patent-015 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-015
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

该专利文献描述了用于轮胎胎面的交联橡胶组合物的机械性能测试方法与目标范围。方法涵盖邵氏A硬度、拉伸强度、回弹及动态力学分析（DMA）。提供的定量结果包括M300%模量在参考例与实施例中的具体测量值，以及权利要求中规定的tan delta（70°C）和回弹（23°C/70°C）性能区间。tan delta与回弹指标被用作滚动阻力/滞后与湿抓地力的代理参数，而邵氏A硬度虽详述了测试规程但未见具体数值。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 邵氏A硬度测试 | Zwick 3150硬度计，DIN 53505标准，23°C，5次测定间距≥6.0 mm且距边缘≥12 mm | M01@PDF_PAGE:6 |
| 拉伸强度测试 | Zwick Z005仪器，拉伸速率500 mm/min，硫化条件160°C/20分钟，ISO 37标准样条 | M01@PDF_PAGE:6 |
| 动态力学分析（DMA） | Metravib DMA+450双剪切模式，硫化170°C/10分钟，圆柱体8 mm直径×2 mm厚度，温度扫描25-80°C，频率10 Hz，应变6% | M01@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 邵氏A硬度 | Ref 1, Ref 2, Exp 1, Exp 2 | - | - | - | M01@PDF_PAGE:6, M04@PDF_PAGE:7 |
| M300%模量（静态刚度） | Ref 1 | 12.3 | MPa | - | M04@PDF_PAGE:7 |
| M300%模量（静态刚度） | Ref 2 | 16.6 | MPa | - | M04@PDF_PAGE:7 |
| M300%模量（静态刚度） | Exp 1 | 17.1 | MPa | - | M04@PDF_PAGE:7 |
| M300%模量（静态刚度） | Exp 2 | 15.6 | MPa | - | M04@PDF_PAGE:7 |
| tan delta (70°C) | Claimed Embodiment | ≥0.06 to ≤0.09 | - | - | M02@PDF_PAGE:6, M03@PDF_PAGE:8 |
| 回弹 (23°C) | Claimed Embodiment | ≥15% to ≤25% | % | - | M02@PDF_PAGE:6 |
| 回弹 (70°C) | Claimed Embodiment | ≥65% to ≤80% | % | - | M02@PDF_PAGE:6 |
| G" (0°C) | - | - | MPa | - | M04@PDF_PAGE:7 |

## 证据约束下的专业解释

- tan delta在70°C的值与70°C回弹数据共同作为橡胶材料滞后损失与滚动阻力的代理指标。 （M02@PDF_PAGE:6, M04@PDF_PAGE:7）
- 23°C回弹与G"(0°C)被关联用于评估湿抓地性能。 （M02@PDF_PAGE:6, M04@PDF_PAGE:7）
- M300%模量直接反映交联橡胶组合物的静态刚度特性。 （M01@PDF_PAGE:6, M04@PDF_PAGE:7）
- 专利文本区分了宽泛的权利要求性能区间与具体的实验测量值，表明所列范围为设计目标而非全部实测统计。 （M02@PDF_PAGE:6, M03@PDF_PAGE:8, M04@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 邵氏A硬度测试规程已详细说明，但提供的摘录中未包含任何具体数值结果。
- DMA测试采用双剪切模式、6%应变与10 Hz频率，与ISO 4662回弹测试的标准条件不同，限制了数据的直接可比性。
- tan delta与回弹指标仅为轮胎级湿抓地与滚动阻力的间接代理参数，文中未报告直接轮胎路试或台架测试结果。
- 专利文件将权利要求范围与实施例数据分开呈现，缺乏完整配方体系的全面对比数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | EP 4 438 327 A1 [0037] The present invention also encompasses a tyre comprising a tyre tread, characterised in that the tyre tread comprises a cross-linked rubber composition according to the invention. [0038] The present invention will be further described with reference to the following examples without wishing to be limited by them. [0039] Hardness Test: A hardness test was performed on a Zwick 3150 Shore A Hardness Tester according to DIN- 53505 at 23°C. The hardness (in Shore A) for a test specimen was measured by making 5 determinations at different positions using a Durometer type A as described in the Hardness Shore A manual from Zwick. The determinations were at least 6.0 mm apart and at least 12 mm from any edge. [0040] Tensile strength: Tensile strength analysis was performed for cured samples on a Zwick Z005 apparatus with a speed of 500 mm/min speed. Samples were cured at 160°C for 20 minutes and standard tensile specimens were cut from rubber sheet according to ISO 37 standard. Measuring tensile strength and force elongation properties via tensile method also determines modulus at various elongations i.e. 25%, 100%, 200% and 300% which indicates static stiffness. [0041] Rebound: Rebound measurements were performed for cured samples on a Zwick/Roell 5109 Rebound Resil- ience Tester according to the standardised ISO4662 method at 23°C and 70°C. [0042] Dynamic mechanical properties by DMA: Dynamic mechanical analysis (DMA) analysis was performed for cured samples by Metravib DMA+450 in double shear mode. Samples were cured at 170°C for 10 minutes shaped as cylinders of 8 mm diameter and 2 mm thickness. DMA was performed by temperature sweep at constant frequency 10 Hz with 6 % strain in a temperature range of 25°C to 80°C. Table 1: Composition of Examples: Co | 162b26063784b190712c71f9edf26b213c202d3e5a30357114bac32b475bed33 |
| PDF_PAGE:6 | ranging from ≥ 65 % to ≤ 75% and has a tan delta value at 70°C (as per DMA double shear - 80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. [0035] In an embodiment, the cross-linked rubber composition has a rebound value at 23°C (as per ISO 4662) ranging from ≥ 15 % to ≤ 25 % and a rebound value at 70°C (as per ISO 4662) ranging from ≥ 65 % to ≤ 80% and/or a tan delta value at 70°C (as per DMA double shear -80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. | 499eeab18f34813d3fbd0f7f50c88e7fd4a82c29c7f2cc835e3bb766e252ecf6 |
| PDF_PAGE:8 | The cross-linked rubber composition according to one of claims 9 or 10, with a tan delta value at 70°C (as per DMA double shear -80°C to 25°C at 0.1%) ranging from ≥ 0.06 to ≤ 0.09. | d42877803110806a1b7592b5ce69446511d535b587db8dc0466c7b0247ddec41 |
| PDF_PAGE:7 | EP 4 438 327 A1 [0045] SSBR 1 was HPR850 manufactured by JSR Corporation, a solution polymerized styrene-butadiene rubber (SSBR) comprising an alkoxysilane group and a primary amino group with a styrene content of 27.5 wt.% and vinyl content of 59%. Non-oil extended product was used. [0046] SSBR 2 was Trinseo SLR 4602, a functionalised SSBR having a styrene content of 21% and a vinyl content of 50%. [0047] Silica was Highly Dispersable Silica (P type) supplied by PPG Industries. [0048] Carbon black was N339. [0049] Mercaptosilane was Silaan VP Si 363 Degussa supplied by Evonik Industries. [0050] TESPD was (triethoxysilylpropyl) disulfide supplied by Evonik Industries. [0051] TESPT was bis-(3-triethoxysilylpropyl) tetrasulfide supplied by Evonik Industries. [0052] The resin was terpene phenolic resin supplied by Kraton Corporation. [0053] Durometer hardness (shore A) was measured to relate to hardness properties. [0054] M300% (MPa) was measured relating to static stiffness. [0055] Rebound at 70°C was measured relating to hysteresis. [0056] Rebound at 23°C was measured relating to wet grip. [0057] G" (0°C) (MPa) was measured relating to wet grip. [0058] Tan delta (70°C) was measured relating to hysteresis. Table 2: Test results: Result Ref 1 (phr) Ref 2 (phr) Exp 1 (phr) Exp 2 (phr) M300% MPa 12.3 16.6 17.1 15.6 | 532ed8bd49b321fc3feb481f73f670aa8b5b21c5991410046c7cce04d3a6111d |
