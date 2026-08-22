---
schema_version: 1
visible_id: Patent-012
internal_id: 1380566d-80ac-54ee-ba06-7628dad10237
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 489636abbb985198ad90402c2658a12f621987b3271292824f4df757291aa5c4
full_text_sha256: 83d14ab47f66c589a2f52150d77b9278bc724befd90a51fcb5f890f3b2b7b8a6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Patent-012 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-012
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

专利描述了橡胶组合物（样品1与样品2）的粘弹性、硫化及拉伸性能。测试涵盖特定频率、应变和温度下的储能模量、tan delta、扭矩变化及硫化时间，并依据ASTM D412、DIN 53539及振荡盘流变仪标准进行表征。结果表明控制样与发明样在模量、焦烧/正硫化时间及拉伸参数上存在差异，树脂添加被关联于相容性与粘弹性能的优化。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与断裂伸长率测试 | 环状试样法，基于ASTM D412或等效标准；硫化条件为170°C下10分钟 | M03@PDF_PAGE:2, M01@PDF_PAGE:9 |
| 撕裂阻力测试 | ASTM D4393变体：2.5 cm试样宽度，插入5 mm宽透明Mylar塑料薄膜窗口，测量同种共硫化层间的界面附着力(N/mm) | M02@PDF_PAGE:10, M06@PDF_PAGE:10 |
| Strebler撕裂强度测试 | 依据DIN 53539或等效标准 | M05@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | Viscoelastic/Properties1 | 19.83/20.29 | MPa | 原文表格明确数值 | M01@PDF_PAGE:9 |
| 断裂伸长率 | Viscoelastic/Properties1/G | 485/610/30 | % | 原文表格明确数值 | M01@PDF_PAGE:9 |
| 储能模量 G' (0.83Hz, 100°C, 15%应变) | Sample 1 / Sample 2 | 0.205 / 0.231 | MPa | 发明样高于控制样 | M01@PDF_PAGE:9 |
| 储能模量 G' (1Hz, 100°C, 1%应变) | Sample 1 / Sample 2 | 1.723 / 1.295 | MPa | 控制样高于发明样 | M01@PDF_PAGE:9 |
| 储能模量 G' (1Hz, 100°C, 50%应变) | Sample 1 / Sample 2 | 0.798 / 0.669 | MPa | 控制样高于发明样 | M01@PDF_PAGE:9 |
| tan delta (1Hz, 100°C, 10%应变) | Sample 1 / Sample 2 | 0.100 / 0.098 | - | 控制样略高于发明样 | M01@PDF_PAGE:9 |
| 扭矩变化 Delta Torque | Sample 1 / Sample 2 | 16.87 / 11.94 | dN-m | 控制样高于发明样 | M01@PDF_PAGE:9 |
| 焦烧时间 T25 | Sample 1 / Sample 2 | 2.3 / 3.39 | min | 控制样快于发明样 | M01@PDF_PAGE:9 |
| 正硫化时间 T90 | Sample 1 / Sample 2 | 6.92 / 11.11 | min | 控制样快于发明样 | M01@PDF_PAGE:9 |
| 300%定伸应力 | Sample 1 / Sample 2 | 10.67 / 7.18 | MPa | 控制样高于发明样 | M01@PDF_PAGE:9 |

## 证据约束下的专业解释

- 苯乙烯/α-甲基苯乙烯树脂的存在与特定分子量特征结合，被认为对复杂模量、储能模量、损耗模量和tan delta等粘弹性能有益，相容性程度直接决定组合物性质。 （M04@PDF_PAGE:5）
- 复数模量、储能模量、损耗模量、tan delta和损耗柔量等参数在业内广为人知，通常在不同温度/频率/应变条件下进行评估。 （M07@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 专利未提供填料粒径、分散状态或微观结构数据
- tan delta仅作为高温滚动阻力代理指标，未报告直接轮胎路试数据
- 硫化条件（170°C/10分钟）与部分工业标准流程可能存在差异
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | 15 Table 2 Sample 1 2 Viscoelastic Properties1 G’ (0.83Hz, 100 C, 15% strain), MPa 0.205 0.231 G’ (1 Hz, 100 C, 1% strain), MPa 1.723 1.295 G’ (1 Hz, 100 C, 50% strain), MPa 0.798 0.669 Tan delta (1 Hz, 100 C, 10% strain) 0.100 0.098 20 Cure Properties2 (60 minutes at 150 C) Delta Torque, dN-m 16.87 11.94 T25, min 2.3 3.39 T90, min 6.92 11.11 25 Tensile Properties (Cured 10 minutes at 170 C) 300% Modulus, MPa 10.67 7.18 Tensile Strength, MPa 19.83 20.29 Elongation at Break, % 485 610 30 | 9d8d6d7e80560100bb4d02fe8d889d2e0377e2fcfbfe447e283cb3c1ae7ccc23 |
| PDF_PAGE:10 | A typical cure curve obtained on an oscillating disc rheometer is shown on Page 555 of the 1990 edition of The Vanderbilt Rubber Handbook. 3The tear resistance property (tear strength) determination is conducted for peel adhesion of a sample to another sample of the same material. A description may be found in ASTM D4393 except that a sample width of 2.5 cm is used and a clear Mylar plastic film window of a 5 mm width is inserted between the two test samples. | 95409ae78a20fedcb862a0feff6d99c2e319ce8a56eecc0474b5b7f57465d723 |
| PDF_PAGE:2 | [0010] Tensile strength and/or elongation at break have been determined by a ring sample test based on ASTM D412 or equivalent, percentages are percentages of elongation, respectively strain; tensile strength is stress at break; elon- gation is elongation at break in percent. | 94e2104c59895e022bc49f27bc6de6d09db0394ceb8b0e041b32b0e22da575c3 |
| PDF_PAGE:5 | It is considered that, in one aspect, its glass transition temperature (Tg) characteristic combined with its molecular weight (Mn) and molecular weight distribution (Mw/Mn) provides a suitable compatibility of the resin in the rubber composition, the degree of compatibility being directly related to the nature of the rubber composition. [0051] The presence of the styrene/alphamethylstyrene resin with a rubber blend which contains the presence of the styrene-butadiene elastomer is considered herein to be beneficial because of observed viscoelastic properties of the tread rubber composition such as complex and storage modulus, loss modulus tan.delta and loss compliance at different | 619b2898aa44788877ae35bd9d1eeeac4f21634fc69f4ddde3826ce80d046300 |
| PDF_PAGE:2 | tensile strength is stress at break; elon- gation is elongation at break in percent. [0011] The Strebler tear strength test is according to DIN 53539 or equivalent. | 53546a7f8ce08558bffe9b608cf179720c844d23bcaa17e268eca25999685d5c |
| PDF_PAGE:10 | 3The tear resistance property (tear strength) determination is conducted for peel adhesion of a sample to another sample of the same material. A description may be found in ASTM D4393 except that a sample width of 2.5 cm is used and a clear Mylar plastic film window of a 5 mm width is inserted between the two test samples. It is an interfacial adhesion measurement (pulling force expressed in N/mm units) between two layers of the same tested compound which have been co-cured together with the Mylar film window there between. | 090768d894589be079c74105ffc59ed4897823880b18c2eb8b444097f5a40e11 |
| PDF_PAGE:6 | temperature/frequency/strain as hereinafter generally described. [0052] The properties of complex and storage modulus, loss modulus, tan.delta and loss compliance are understood to be generally well known to those having skill in such art. | 36d02fdba3fcc0fbb3ba8132248eac67022f1534f535bdcfac77e13935ca5f0a |
