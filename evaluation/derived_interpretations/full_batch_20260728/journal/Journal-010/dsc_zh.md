---
schema_version: 1
visible_id: Journal-010
internal_id: 66ee1155-960c-5815-989d-84c268b88f90
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 8a89dc6c173325c8b9c1fc2969fb58a440fedc17d4bf561d8f132f4af041171e
full_text_sha256: 885aa57981fd6faa946fa54558453da837e6c31239c5811caabeccde5682601a
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-010 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-010
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

通过DSC测量与MD模拟对比，二氧化硅/SSBR复合材料的Tg随改性剂含量变化呈现先升后降趋势，其中g4体系模拟Tg最高(256 K)，星形结构Tg高于非改性线性结构，DSC实测值(M0-M3)与模拟趋势一致。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法(DSC) | 冷却至玻璃态 | D01@PDF_PAGE:6, D02@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| DSC测得Tg | Silica/M0 | 246.0 | K | - | D01@PDF_PAGE:6 |
| DSC测得Tg | Silica/M1 | 246.5 | K | - | D01@PDF_PAGE:6 |
| DSC测得Tg | Silica/M2 | 247.8 | K | - | D01@PDF_PAGE:6 |
| DSC测得Tg | Silica/M3 | 249.3 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g0 | 241 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g1 | 245 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g2 | 248 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g3 | 253 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g4 | 256 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g5 | 249 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/g6 | 247 | K | - | D01@PDF_PAGE:6 |
| MD模拟Tg | Silica/star-shaped SSBR | 251 | K | - | D01@PDF_PAGE:6 |

## 证据约束下的专业解释

- Tg随改性剂含量变化呈先升后降趋势，g4体系达到峰值，星形结构Tg高于非改性线性结构，DSC实测结果与模拟趋势吻合。 （D01@PDF_PAGE:6, D02@PDF_PAGE:4）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- DSC数据引用自前作文献，本文件未提供原始DSC曲线或具体升温速率
- MD模拟Tg基于密度突变定义计算，非直接量热法测定
- 仅报告了部分改性样品(M0-M3)的DSC数值
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Table 6 Tg of silica/SSBR composites by MD simulation and DSC measurements MD simulation Tg/K DSC measurements Tg/K Silica/g0 241 Silica/M0 246.0 Silica/g1 245 Silica/M1 246.5 Silica/g2 248 Silica/M2 247.8 Silica/g3 253 Silica/M3 249.3 Silica/g4 256 Silica/g5 249 Silica/g6 247 Silica/star-shaped SSBR 251 Star-shaped SSBR g0 g1 g2 g3 g4 g5 g6 r( A) 13.7 14.1 14.8 15.5 15.7 15.0 14.3 15.0 | 9d5ca22dc5d54421d163a4b9b5ef5769bb88be0cad1b1aab7701d2477236a340 |
| PDF_PAGE:4 | Based on the change, we can use MD simulation to calculate the r as a function of temperature and then gure out Tg from the linear ts to the data. Fig. 5 shows the simulated Tgs of all SSBR systems. The Tg rst increases, reaches a maximum for g4, and then decreases. The silica/g4 composite has the highest Tg of 256 K and the star-shaped structure has a higher Tg than the non-modied SSBR. As can be seen in Table 6, the variation of Tg with the g0, g1, g2, g3, and g4 systems exhibits the same trend as the variation of Tg with the M0, M1, M2, and M3 systems for DSC measurements.2 3.5. Silica dispersion in SSBR matrix In MD simulation, the dispersion of ller can be analyzed by examining the radial distribution function gAB(r).38 The gAB(r) gives a measure of the probability that, given the presence of an atom at the origin of an arbitrary reference frame, there will be an atom with its center located in a spherical shell of inni- tesimal thickness at a distance r from the reference atom.39 The | c9c0abad05e136bbe3517d5334591941d787c2ae124f115aabd9c2db5d03c237 |
| PDF_PAGE:2 | In this study, we elucidated the eﬀect of non-modied, in- chain modied by 3-mercaptopropionic acid, and star-shaped SSBR on silica dispersion and ller–rubber interactions at the molecular level. The reason for the existence of an optimum modier content was investigated. Additionally, the modeling results were compared with the results from our previous experimental analyses including diﬀerential scanning calorim- etry (DSC), static contact angle measurements, rubber process analyzer (RPA) measurements, dynamic mechanical analysis (DMA), and transmission electron microscopy (TEM).2 | ac02437f57d7aaaf34b70d31e30d606b410f40a5a092db1b24e8f230b27e2455 |
| PDF_PAGE:1 | displacement (MSD), binding energy, glass transition temperature (Tg), and radial distribution function g(r) | 1e33931d30ef9cbc736250df183027fe86b1b398ea174fd8599c6bb27e018d67 |
| PDF_PAGE:4 | As a rubber is cooled and turned into the glassy state, an abrupt change in its density r or specic volume v will occur at Tg.37 | e2061f72860092a596d9d7b6d8bc06f0796d9731baa7b90fca06ec19d6c7e8d7 |
