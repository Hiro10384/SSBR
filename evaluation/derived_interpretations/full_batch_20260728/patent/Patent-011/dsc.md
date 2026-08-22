---
schema_version: 1
visible_id: Patent-011
internal_id: ac83ddfe-3bf9-5264-be85-89e0a006b185
library: patent
document_type: patent
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 06833a37910bcc47d98075048a8c6ff653f7025ae911bd7d409fd651bfef4acb
full_text_sha256: 6448e504934fce9e0783f6f45eee3bad978a744e71c69f2c49a2eaae2c14a6a2
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 1
---
# Patent-011 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-011
- **文献库：** patent
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

差示扫描量热法（DSC）用于界定结晶聚合物组分的熔点，定义为熔融曲线中吸热量峰值对应的温度。专利指出将熔点控制在140°C或更低（优选135°C或更低）有助于实现低滞后损失与优异湿抓地力。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法 (DSC) | 记录熔融曲线并确定吸热峰值温度 | D01@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 熔点优选上限 | - | 140 | °C | 专利推荐范围 | D01@PDF_PAGE:7 |
| 熔点更优选上限 | - | 135 | °C | 专利推荐范围 | D01@PDF_PAGE:7 |

## 证据约束下的专业解释

- DSC测得的熔点峰值被用作调控结晶聚合物热行为的工艺目标；较低的熔点被认为有利于降低动态滞后并提升湿地牵引力。 （D01@PDF_PAGE:7）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 仅列出专利推荐的熔点阈值，未提供实际样品的DSC实测数值或完整热谱图
- DSC仅用于定义熔点参数，未涉及玻璃化转变温度（Tg）或其他热转变的测定
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | The melting point is preferably 140°C or lower, more preferably 135°C or lower, since such a melting point achieves sufficient low hysteresis loss property and wet grip property of the resultant crosslinked product. The melting point of the crystalline polymer corresponds to a temperature at which the amount of heat absorbed by crystal melting peaks in a melting curve obtained by means of a differential scanning calorimeter (DSC) . [0038] The weight average molecular weight (Mw) of the crystalline polymer (in terms of polystyrene) determined by GPC is preferably 3.0 3 104 to 1.0 3 106, more preferably 5.0 3 104 to 8.0 3 105, still more preferably 7.0 3 104 to 5.0 3 105, since such a value achieves a good balance between the hardness of the resultant crosslinked product and the processability of the rubber composition. | 7aaeb8977acddc5febeffc0eee84b12ef2060dcff5a2abd227b62a15cf33a834 |
