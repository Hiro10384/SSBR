---
schema_version: 1
visible_id: Patent-014
internal_id: f0f5998e-9197-5cdb-b3c4-a41b0cd4ae11
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: d931a507569535ca9e982d7d9b65ec491da4b65dd07ef00b53d105ed167b3c67
full_text_sha256: 0dde947ef9deb64a841b494ce9e2413eeb0736b89a7ec1b755770e4e494a154f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 1
---
# Patent-014 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-014
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

专利实验数据表明，官能化弹性体共混物（A-H）与对照组相比，300%定伸模量显著提升，但拉伸强度、断裂伸长率和耐磨性（DIN磨耗）有所下降。动态力学指标显示，湿抓地力指示值（0°C tan δ）和低温性能（-20°C G'）大幅改善，而滚动阻力指示值（30°C tan δ）略有上升。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与定伸测试 | 标准橡胶试样测试 | M01@PDF_PAGE:8 |
| 动态力学分析(DMA) | 0°C与30°C下测定tan δ，-20°C下测定储能模量G' | M01@PDF_PAGE:8 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | - | 20.7/17.4/19.0/16.8/19.0/18.6/19.9/18.8 | MPa | 原文表格明确数值 | M01@PDF_PAGE:8 |
| 300%定伸模量 | Control vs A-H | 7.9 vs 8.5-10.1 | - | 实验共混物模量高于对照组 | M01@PDF_PAGE:8 |
| 断裂伸长率 | Control vs A-H | 599 vs 471-546 | - | 实验共混物伸长率显著降低 | M01@PDF_PAGE:8 |
| DIN磨耗量 | Control vs A-H | 48 vs 62-113 | - | 实验共混物磨耗量增加（耐磨性下降） | M01@PDF_PAGE:8 |
| 湿抓地力指示值(0°C tan δ) | Control vs A-H | 0.27 vs 0.51-0.60 | - | 实验共混物湿抓地力指示值显著提高 | M01@PDF_PAGE:8 |
| 滚动阻力指示值(30°C tan δ) | Control vs A-H | 0.18 vs 0.19-0.27 | - | 实验共混物滚动阻力指示值略有上升 | M01@PDF_PAGE:8 |
| 低温性能(-20°C G') | Control vs A-H | 8 vs 29-54 | - | 实验共混物低温储能模量大幅增加 | M01@PDF_PAGE:8 |

## 证据约束下的专业解释

- 专利实验示例表明，通过配方调整在提升湿抓地力和低温刚性的同时，牺牲了部分耐磨性和伸长率，并伴随滚动阻力指示值的轻微上升，呈现典型的轮胎胎面胶性能权衡特征。 （M01@PDF_PAGE:8）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 数据来源于专利实验实施例，未提供具体测试标准与方法细节。
- 动态力学指标（tan δ）仅为性能指示代理，非实际轮胎道路测试结果。
- 未提供统计显著性分析或重复实验数据。
- 样品范围有限，仅涵盖单一对照组与八个实验配方。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | 35 40 45 50 TABLE 2 Samples Control Experimental A B C D E F G H Tread Wear/Abrasion 300% Modulus, MPa 7.9 8.5 8.8 9.1 8.9 9.5 10.1 9.9 Tensile Strength, MPa 20.7 17.4 19.0 16.8 19.0 18.6 19.9 18.8 Elongation 599 503 546 471 529 493 496 484 DIN (lower is better) 48 113 110 94 80 62 65 71 Wet Grip Indicator Tan D at 0° C. (higher the better) 0.27 0.51 0.53 0.55 0.58 0.53 0.57 0.60 Rolling Resistance Tan D at 30° C. (lower the better) 0.18 0.19 0.20 0.19 0.27 0.20 0.20 0.20 Winter Performance G’ -20° C. (lower the better) 8 29 36 38 54 35 38 45 | a27c1564f95e70d02e8c1e0ff42730f5c74ae902bfefeecb4f4480b011c33a1c |
