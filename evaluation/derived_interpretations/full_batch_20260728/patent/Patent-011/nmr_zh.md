---
schema_version: 1
visible_id: Patent-011
internal_id: ac83ddfe-3bf9-5264-be85-89e0a006b185
library: patent
document_type: patent
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 06833a37910bcc47d98075048a8c6ff653f7025ae911bd7d409fd651bfef4acb
full_text_sha256: 6448e504934fce9e0783f6f45eee3bad978a744e71c69f2c49a2eaae2c14a6a2
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Patent-011 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-011
- **文献库：** patent
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

核磁共振氢谱（1H-NMR）被指定用于定量测定改性共轭二烯基聚合物中的1,2-乙烯基键含量及芳香族乙烯基化合物结构单元含量。专利规定1,2-乙烯基键含量优选不高于70 mass%，芳香族结构单元含量优选为3至55 mass%，这些化学计量参数旨在平衡耐磨性与湿地牵引力。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 核磁共振氢谱 (1H-NMR) | 测定1,2-乙烯基键含量与芳香族结构单元比例 | N01@PDF_PAGE:5, N03@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 1,2-乙烯基键含量优选上限 | - | 70 | mass% | 专利推荐范围 | N01@PDF_PAGE:5 |
| 芳香族乙烯基化合物结构单元含量优选范围 | - | 3 to 55 | mass% | 专利推荐范围 | N03@PDF_PAGE:3 |

## 证据约束下的专业解释

- NMR测定的化学组成是专利配方设计的核心约束；控制1,2-乙烯基键含量可确保耐磨性，而调节芳香族单体比例则优化低滞后损失与湿地抗滑性的平衡。 （N01@PDF_PAGE:5, N02@PDF_PAGE:5, N03@PDF_PAGE:3, N04@PDF_PAGE:3）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 仅列出专利推荐的化学组成阈值，未提供实际样品的NMR积分数据、化学位移或谱图
- 未报告任何基于NMR弛豫的Mc值或GPC衍生的分子量分布参数
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | The 1,2-vinyl bond content is preferably 70 mass% or less, more preferably 68 mass% or less, still more preferably 65 mass% or less, since such a 1,2-vinyl bond content enables the resultant crosslinked product to secure sufficient wear resistance. As used herein, the term "1,2-vinyl bond content" refers to the percentage of structural units having a 1,2-bond relative to all butadiene structural units in the modified conjugated diene-based polymer. The 1,2-vinyl bond content is measured by means of 1H-NMR. | 50ce8c2a0744184c567e0d22831e3009edea7dc8f6504cb4a9f68f50d924fe4e |
| PDF_PAGE:5 | The 1,2-vinyl bond content is measured by means of 1H-NMR. [0025] The amount of the modified conjugated diene-based polymer contained in the rubber composition is preferably 20 mass% or more, more preferably 30 mass% or more, still more preferably 40 mass% or more, relative to the entirety of the polymer components contained in the rubber composition, in order to sufficiently increase the hardness of the resultant crosslinked product and to improve the wear resistance, low hysteresis loss property, and wet grip property of the crosslinked product. The amount of the modified conjugated diene-based polymer is preferably 95 mass% or less, more preferably 90 mass% or less, still more preferably 80 mass% or less. | f7a28310a020e15843efb8cadfd240cc4e9fe5a80d3c21581276bce723632018 |
| PDF_PAGE:3 | Among these, at least one of styrene and α-methylstyrene is pref- erable. [0013] When the conjugated diene-based polymer is a copolymer having a structural unit derived from the conjugated diene compound and a structural unit derived from the aromatic vinyl compound, the amount of the structural unit derived from the aromatic vinyl compound in the polymer is preferably 3 to 55 mass%, more preferably 5 to 50 mass%, relative to the total amount of the conjugated diene compound and aromatic vinyl compound used for the polymerization, since such an amount enables the resultant crosslinked product to have a better balance between low hysteresis loss property and wet skid resistance. The amount of the structural unit derived from the aromatic vinyl compound in the polymer is measured by means of 1H-NMR. | 01caad8d7023fffe5cf994fff1129892ec25c0eba3e252e483b47c40777e29e1 |
| PDF_PAGE:3 | The amount of the structural unit derived from the aromatic vinyl compound in the polymer is measured by means of 1H-NMR. [0014] When the modified conjugated diene-based polymer is the copolymer of the conjugated diene compound and the aromatic vinyl compound, the modified conjugated diene-based polymer is preferably a random copolymer of the conjugated diene compound and the aromatic vinyl compound. The random copolymer may contain a block moiety formed of the conjugated diene compound or the aromatic vinyl compound. | 128420f0ae8042da43c4dc8a49277ea477865cdd559b22602bca8b12c141a152 |
