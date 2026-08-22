---
schema_version: 1
visible_id: Patent-016
internal_id: 3841c63d-7c9d-5e7d-9fa2-0619c5241c04
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 4900ef0982ed6d8b40f576468a5f41d16890c20e741c59bf5c306d58db3099c6
full_text_sha256: d777f7ed67b0294f7fd592dc1acc7fe2066793e1b8c9165cad11146575851c4a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Patent-016 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-016
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

专利公开了含官能化SBR弹性体、二氧化硅与苯乙烯/α-甲基苯乙烯树脂的橡胶共混物。经150°C硫化32分钟后，材料表现出适中的焦烧时间、中等定伸应力与拉伸强度、高断裂伸长率及良好的低温至高温回弹性。RPA动态测试显示储能模量适中，100°C下的tan delta值较低，提示优异的抗生热性能。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态硫化与力学测试 | 150°C下硫化32分钟 | M01@PDF_PAGE:7 |
| RPA动态应变扫描 | 选定温度（如100°C），频率（如1或10 Hz），应变范围1%至50%，以1%应变参考计算储能模量G' | M03@PDF_PAGE:7, M01@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 邵氏 A 硬度 | - | 66/67/66 | - | 原文表格明确数值 | M01@PDF_PAGE:7 |
| 拉伸强度 | - | 18.1/16.2/16.9 | MPa | 原文表格明确数值 | M01@PDF_PAGE:7 |
| 断裂伸长率 | - | 600/485/525 | % | 原文表格明确数值 | M01@PDF_PAGE:7 |
| 300%定伸应力(环) | - | 8.5–9.7 | MPa | - | M01@PDF_PAGE:7 |
| 断裂伸长率 | - | 485–600 | % | - | M01@PDF_PAGE:7 |
| 回弹(冷/O.C.) | - | 9.4–13 | % | - | M01@PDF_PAGE:7 |
| 回弹(23°C) | - | 24–28 | % | - | M01@PDF_PAGE:7 |
| 回弹(热/100°C) | - | 54–55 | % | - | M01@PDF_PAGE:7 |
| 储能模量(G') | - | 3.05–4.09 | MPa | - | M02@PDF_PAGE:7 |
| 损耗因子(tan delta) | - | 0.157–0.17 | - | - | M02@PDF_PAGE:7 |

## 证据约束下的专业解释

- 三组未标记配方的橡胶共混物在150°C硫化32分钟后展现出均衡的加工窗口与力学性能。100°C下的tan delta值（0.157–0.17）作为滚动阻力/生热的代理指标，表明该体系具有优异的热耗散能力。RPA动态测试方法确认了储能模量的测定基准。 （M01@PDF_PAGE:7, M02@PDF_PAGE:7, M03@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 专利性质导致数据仅涵盖三个未明确命名的示例配方，缺乏统计显著性验证。
- 回弹测试条件中“O.C.”表述模糊，可能指0°C或室温，但未明确定义。
- RPA测试频率仅作为示例提及（1或10 Hz），表格数据未绑定具体频率参数。
- tan delta仅作为轮胎滚动阻力/生热的代理指标，未提供实胎直接测试数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | 0085. The rubber blends are exemplified in the following Table 1. T90 (minutes) 12.6 19.6 17.1 Stress-Strain, Cure 32 minutes at 150 C. 300% modulus (ring) (MPa) 8.5 9.7 9.1 Ultimate tensile strength (MPa) 18.1 16.2 16.9 Ultimate elongation (%) 6OO 485 525 Shore A hardness (23 C.) 66 67 66 Rebound (cold), Zwick (O. C.) 13 1O 9.4 Rebound, Zwick (23 C.) 28 26 24 Rebound (hot), Zwick (100° C.) 55 54 55 RPA Data | 681ae1b28d78e682c56e3441986eda0bd20e5dc5f7efd23b079744d09be9faae |
| PDF_PAGE:7 | Storage modulus, G', 1% strain, 3.05 4.09 3.4 100° C. (MPa) Tan delta (100° C.) 0.17 O.158 0.157 | a5caaaefd6b77e23fbca9f297c9a6fb16066a2d48590ba85afa11d86d1ccc481 |
| PDF_PAGE:7 | *An RPA (Rubber Process Analyzer) instrument which measures the dynamic strain sweep at a selected temperature (e.g. to 100 C.) at a selected frequency (e.g. one Hertz or ten Hertz) over a range of, for example, 1 to 50 percent strain, with the one percent strain being refer enced in this Example to determine the storage modulus G'. | 088bb15df3fcadf9d83d506035ab3b0fa585df3f1ecb2a7be73ef921eae05d58 |
| PDF_PAGE:7 | 0087 Such method of determining the storage modulus G' is believed to be well known by those having skill in such art. | 185b00903f5796e1a4eeeb32ff3d27bf6afa55a4eb2f36f634e7ddf85260d9dd |
