---
schema_version: 1
visible_id: Patent-011
internal_id: ac83ddfe-3bf9-5264-be85-89e0a006b185
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 06833a37910bcc47d98075048a8c6ff653f7025ae911bd7d409fd651bfef4acb
full_text_sha256: 6448e504934fce9e0783f6f45eee3bad978a744e71c69f2c49a2eaae2c14a6a2
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 6
---
# Patent-011 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-011
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

专利通过ARES-RDA流变仪测定了橡胶组合物交联产物的动态力学性能，以0℃和50℃下的tanδ指数评估湿抓地力与滚动阻力。测试条件为50°C、剪切应变5.0%、角速度100 radians/second。结果以对比实施例1的100为基准进行归一化索引表示。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械分析 (DMA) | 50°C, 剪切应变 5.0%, 角速度 100 radians/second | M01@PDF_PAGE:10 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 0℃ tanδ 指数 | - | 100, 144, 127, 142, 147, 151, 130, 145, 144, 140, 148 | - | 相对于对比实施例1（100） | M03@PDF_PAGE:12, M01@PDF_PAGE:10 |
| 50℃ tanδ 指数 | - | 100, 124, 95, 122, 120, 118, 125, 124, 122, 117, 110 | - | 相对于对比实施例1（100） | M04@PDF_PAGE:12, M01@PDF_PAGE:10 |

## 证据约束下的专业解释

- tanδ指数作为湿抓地力（0℃）与滚动阻力/燃油效率（50℃）的代理指标；专利权利要求指出重均分子量与1,2-乙烯基键含量需控制在特定范围以平衡拉伸强度、加工性与耐磨性。 （M01@PDF_PAGE:10, M02@PDF_PAGE:4, M03@PDF_PAGE:12, M04@PDF_PAGE:12）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tanδ数据仅以相对指数形式提供，未报告绝对损耗因子值
- 提取文本中未包含各具体实施例样品标签与数值的明确对应关系
- 未提供直接轮胎路试数据验证动态力学性能
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:10 | [0060] The 50°C tanδ was determined by means of ARES-RDA (manufactured by TA Instruments) at 50°C (shear strain: 5.0%, angular velocity: 100 radians/second). The results were indicated by an index relative to that of Comparative Example 1 as 100. | 6a82431d06b286b254402d03361e877b861ce047212d047e0d95fc0bbab34902 |
| PDF_PAGE:4 | The Mw of less than 1.0 3 104 tends to lead to a reduction in the tensile strength, fuel efficiency, and wear resistance of the resultant crosslinked product, whereas the Mw exceeding 2.0 3 106 tends to lead to impairment of the processability of the resultant rubber composition. The Mw is more preferably 1.2 3 104 to 1.5 3 106, still more preferably 1.5 3 104 to 1.0 3 106. [0024] The 1,2-vinyl bond content of the modified conjugated diene-based polymer is preferably 20 mass% or more, | 4d6458b38d27d801063f078801a8c91bde4edaf4495746a8ec5bafe85deb5a4a |
| PDF_PAGE:12 | 0°C tanδ 100 144 127 142 147 151 130 145 144 140 148 | b72ac13ec74bdb2d1d5d7863b98895d9ae69f8ed6b95b7d3a4f0d46619c1c577 |
| PDF_PAGE:12 | 50°C tanδ 100 124 95 122 120 118 125 124 122 117 110 | 0df12ab3c49de5da1aabacc7c29852c258c5fdab3d8a0f4a2dea5c02220e558c |
| PDF_PAGE:10 | (3) 50°C tanδ | 5264e9d51926b59e3132e399c92c8cdaad69aea1757048f7584e7363fbba9704 |
| PDF_PAGE:10 | (4) 0°C tanδ | 23d0c6e65cda8a0a402ccc8c0d8655cfdd4ddf7ff047c783a594521f7773bd5b |
