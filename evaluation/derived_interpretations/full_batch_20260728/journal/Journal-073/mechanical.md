---
schema_version: 1
visible_id: Journal-073
internal_id: 1bb4a14d-09f5-5eb6-8670-eb2747e27a80
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 91137366299442a7eed07f0bad9c3bda7caeb3ccdde27fc04a2ff57fb5dd4827
full_text_sha256: fc7dea0e3da85cbf194f93f729774e89c00fd3842e96c4215f18337f21c55e7e
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-073 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-073
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文通过测定结合胶含量、撕裂强度与硬度，结合磨损表面SEM观察，评估了端基官能化溶聚丁苯橡胶（SB、T-SB、A-SB）的力学性能与填料分散性。结果表明，硅烷改性显著提高了结合胶含量与橡胶-填料相互作用，从而增强撕裂强度并改善耐磨性。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 撕裂强度测试 | 使用Gotech AL-3000拉伸试验机 | M02@PDF_PAGE:11, M10@PDF_PAGE:27 |
| 硫化胶硬度测试 | 邵氏A硬度计 | M09@PDF_PAGE:19 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 结合胶含量 | SB | 19.12 | % | 基准样品 | M01@PDF_PAGE:39 |
| 结合胶含量 | T-SB | 46.31 | % | 较SB显著提高 | M01@PDF_PAGE:39 |
| 结合胶含量 | A-SB | 62.76 | % | 最高值，表明最强的橡胶-填料附着 | M01@PDF_PAGE:39 |
| 硬度变化趋势 | - | - | - | 随结合胶含量增加而升高 | M09@PDF_PAGE:19 |
| 磨耗行为关联 | - | - | - | 硬度适度下降伴随磨耗损失降低 | M11@PDF_PAGE:41, M12@PDF_PAGE:41 |

## 证据约束下的专业解释

- 结合胶含量越高，填料表面吸附位点越多，橡胶-填料连接越强，从而形成更强的补强结构并提高撕裂强度。 （M06@PDF_PAGE:16, M07@PDF_PAGE:16, M08@PDF_PAGE:16, M10@PDF_PAGE:27）
- 乙烯基三甲氧基硅烷/APTES改性改善了白炭黑在复合材料中的分散性，降低了Payne效应，促进了应力向二氧化硅颗粒的有效传递。 （M04@PDF_PAGE:3, M05@PDF_PAGE:5, M12@PDF_PAGE:41）
- 高撕裂强度赋予材料优异的抗裂纹形成与扩展能力，结合优化的硬度水平，共同实现耐磨性的提升。 （M11@PDF_PAGE:41, M12@PDF_PAGE:41）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 未提供定量Payne效应数据或动态机械分析(DMA)结果以验证粘弹性阻尼特性
- 磨损机制主要依赖SEM形貌定性描述，缺乏直接轮胎滚动阻力或磨耗试验的定量对比
- 硬度和撕裂强度仅给出趋势性结论，缺少具体数值范围
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:39 | Bound rubber content (%) Table 7. Bound rubber contents of compounded rubber samples Sample SB T-SB A-SB 19.12 46.31 62.76 | ee2933e6c777a1c0af07fe8838d37322897f900f5ac5b11a7184fbd3f8234d0c |
| PDF_PAGE:11 | The tear strength of the vulcanizates was measured using Gotech AL-3000 tensile testing machine | 5de9f01fb65ed6589f28da68f0ad0a31ee0ac23b1b044858de7a04c910e1fc18 |
| PDF_PAGE:16 | higher mechanical properties of the vulcanized rubber [26]. | a3b39b80a253b6ae6a6e7be011c3e32eddf6020282f2ff5de1fe4a58a85f88b0 |
| PDF_PAGE:3 | dispersed silica with fewer agglomerates and higher tear strength, confirming the higher interaction | 599ed20c388c8877507bf80a20d869adc34dea787ec5b4862212e15981212f8e |
| PDF_PAGE:5 | vinyltrimethoxysilane helped it disperse better in the composites as Payne effect studies showed the | 0adc919be1a1550cfb8c29d0a7856f9d772209b949007ddf133f0147350dd701 |
| PDF_PAGE:16 | Obviously, the higher the bound rubber content, the more the adsorption sites on the | d4b9153edf0a528c9a161520f0955476ef1427818ef069391cc02f8e6bf3f795 |
| PDF_PAGE:16 | a higher bound rubber content. The most rubber-filler attachment was found in A-SB sample, where | 37c8343605e738decd33d1160c63933acd076ef6911d8af95728ac02f53ea5ee |
| PDF_PAGE:16 | in poor attraction properties and consequently weak reinforced structure. The lower bound rubber | 7ae529998bfceccffedc13f909ed361ab2a678cdbace783a42ff64b030fbc738 |
| PDF_PAGE:19 | cured sections is higher, which causes higher Shore A hardness. Hence, the obvious higher hardness | 882ab586903ac5c44ffa9d9a10706b3840432187435fdee0cf244b878b864388 |
| PDF_PAGE:27 | transferring stress forces to the silica particles, which resulted in a higher tear strength. | 8ce0dd97178276ef46cc76e948b994653a081e6651903886c55908f5af23f8fe |
| PDF_PAGE:41 | • A desirable decrease in the hardness, concurrent with wear loss decreasing. • High tear strength, resulting in high resistance to crack formation and growth. • Detection of fine wear characterization from SEM images, agreeing wear experiment. | 570d2036287d3ebf825246d0d06f42ebaef3e35664ca236f38c574da34628790 |
| PDF_PAGE:41 | • Higher filler dispersion in the matrix due to increased silica-rubber interaction. • A desirable decrease in the hardness, concurrent with wear loss decreasing. • High tear strength, resulting in high resistance to crack formation and growth. | df2ca72bb7bba3044127dc642bfa38d777b9c2ff49aad364d820977dd02f8a41 |
