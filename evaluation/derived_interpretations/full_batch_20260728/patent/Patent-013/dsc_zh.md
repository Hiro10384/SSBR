---
schema_version: 1
visible_id: Patent-013
internal_id: f4ebd9bc-3611-5015-9c07-c6fe130c0858
library: patent
document_type: patent
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b4ef775d1f60fe9a2989dcd21e73698a4a3d0d88e54490344bb9151115ee0903
full_text_sha256: 290dea526db04fbbb6fbb60b7e191c63f33c49b964517d8c17abe04d57f30c54
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Patent-013 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-013
- **文献库：** patent
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

采用差示扫描量热法(DSC)以10°C/min升温速率及峰值中点法测定玻璃化转变温度(Tg)。配方表列出了多种官能化SBR的Tg范围(-23°C至-80°C)。对比示例混合高/低Tg SBR或单一低Tg SBR，而发明示例混合两种低Tg SBR，后者在预测湿地、滚动阻力与雪地性能上表现相当或更优。专利权利要求限定Tg1为-70至-50°C，Tg2为-110至-70°C，且温差至少10°C。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法 (DSC) Tg测定 | 峰值中点法，升温速率10°C/min，依据ASTM D7426或等效标准 | D03@PDF_PAGE:3, D07@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| SBR1 Tg | SBR1 | -23 | °C | 高Tg参考聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| SBR2 Tg | SBR2 | -73 | °C | 低Tg官能化聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| SBR3 Tg | SBR3 | -60 | °C | 官能化聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| SBR4 Tg | SBR4 | -60 | °C | 官能化聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| SBR5 Tg | SBR5 | -80 | °C | 官能化聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| SBR6 Tg | SBR6 | -55 | °C | 官能化聚合物 | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| 预测轮胎性能 (湿地/滚动阻力/雪地) | I-1, I-2 | - | - | 与C-1至C-4相比相当或更优 | D02@PDF_PAGE:6, D01@PDF_PAGE:6 |
| 专利权利要求 Tg1 范围 | - | -70 to -50 | °C | 第一官能化SBR的声明范围 | D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7 |
| 专利权利要求 Tg2 范围 | - | -110 to -70 | °C | 第二官能化SBR的声明范围 | D08@PDF_PAGE:2, D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7 |
| 专利权利要求 Tg2 - Tg1 差值 | - | >= 10 | °C | 专利要求的最低温差 | D07@PDF_PAGE:3, D08@PDF_PAGE:2, D09@PDF_PAGE:2, D12@PDF_PAGE:7 |

## 证据约束下的专业解释

- 混合两种Tg均低于-50°C的官能化SBR可在不牺牲湿地牵引力与滚动阻力的前提下，提供优于或等同于含高Tg SBR配方的低温雪地预测性能。 （D02@PDF_PAGE:6）
- 专利权利要求划定Tg1 (-70至-50°C)与Tg2 (-110至-70°C)区间且要求温差≥10°C，旨在平衡化合物低温柔韧性、加工性与综合道路性能。 （D07@PDF_PAGE:3, D08@PDF_PAGE:2, D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 证据仅包含配方表与专利权利要求中的Tg范围声明，未提供实测DSC曲线、具体样品的Tg测量值或硫化态的对比数据。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Table 1 C-1 C-2 C-3 C-4 I-1 I-2 SBR1 (functionalized, Tg -23°C)1 30 0 0 40 0 0 SBR2 (functionalized, Tg -73°C)2 70 0 0 0 30 0 SBR3 (functionalized, Tg -60°C)3 0 100 0 0 0 0 SBR4 (functionalized, Tg -60°C)4 0 0 100 0 0 0 SBR5 (functionalized, Tg -80°C)5 0 0 0 60 0 20 SBR6 (functionalized, Tg -55°C)6 0 0 0 0 70 80 Hydrocarbon Traction Resin 10 10 10 10 10 10 Petroleum oil 28 28 28 28 28 28 Precipitated silica 90 90 90 90 90 90 Silane coupling agent 9 9 9 9 9 9 Antidegradants 4.8 4.8 4.8 4.8 4.8 4.8 Stearic acid 5 5 5 5 5 5 Sulfur 1.3 1.3 1.3 1.3 1.3 1.3 Zinc oxide 1.8 1.8 1.8 1.8 1.8 1.8 Cure accelerators 4.8 4.8 4.8 4.8 4.8 4.8 25 30 35 | 1eba129c4e0b1bb696638d125bf995d6a81f164b61f42e1a01c3bbcc310a1bfc |
| PDF_PAGE:6 | Samples C1 to C4 were made for comparative purposes to contain 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. The inventive examples, on the other hand, contain a combination of two low Tg functionalized SBRs. [0049] It is observed that a combination of two functionalized polymers, both of which having Tg below -50 °C, provides similar or better predictive properties for Wet, RR and Snow in comparison to 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. | f627b04c9a77876593cc10d83f96131076e37ef5b998422211315906e8d05d1b |
| PDF_PAGE:3 | Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D7426 or equivalent. [0016] A reference to glass transition temperature, or Tg, of a resin is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D6604 or equivalent. [0017] The rubber composition may include from 0 to 40 phr of one or more additional rubbers or elastomers containing olefinic unsaturation. | 916a9860403d73ae5f7fb79f628d565c349fa297ce0b98287ea1225ac253cfa7 |
| PDF_PAGE:6 | 1 Solution polymerized styrene-butadiene rubber, Tg = -23°C, end functionalized with sulfide and alkoxysilane groups as SE SLR 4602 from Trinseo 2 Solution polymerized styrene-butadiene rubber, Tg= -73°C, functionalized, as F1810 from LG Chem. 3 Solution polymerized styrene-butadiene rubber, Tg = -60°C, end functionalized with sulfide and alkoxysilane groups as SE SLR 3402 from Trinseo 4 Solution polymerized styrene-butadiene rubber, Tg= -60°C, end functionalized with aminoalkoxysilane groups, from Goodyear. 5 Solution polymerized styrene-butadiene rubber, Tg= -80°C, end functionalized with aminoalkoxysilane groups, from Goodyear. | a24b779810c3e1ae12c30637c9c78b961f901ec70da010d5b19cf458c4ed1cb5 |
| PDF_PAGE:7 | C-1 C-2 C-3 C-4 I-1 I-2 SBR2 (functionalized, Tg -73°C) 70 0 0 0 30 0 SBR3 (functionalized, Tg -60°C) 0 100 0 0 0 0 SBR4 (functionalized, Tg -60°C) 0 0 100 0 0 0 SBR5 (functionalized, Tg -80°C) 0 0 0 60 0 20 SBR6 (functionalized, Tg -55°C) 0 0 0 0 70 80 | ed465efacda21844548f1ace0707f5086ff2c6092ca8b63f8e04fa57e0e3ede9 |
| PDF_PAGE:6 | Rubber compounds were mixed in a multi-step mix procedures following the compositions given in Table 1, with all amounts in phr. Cured samples were tested for physical properties with results give in Table 2. Samples C1 to C4 were made for comparative purposes to contain 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. | 35efaa0c54cb25f65c8ac80d54cd659c487864e3630198b95b99af9d4751e61f |
| PDF_PAGE:3 | alternatively, Tg2 - Tg1 is at least 15°C, alternatively, Tg2 - Tg1 is at least 20°C. [0015] A reference to glass transition temperature, or Tg, of an elastomer or elastomer composition, where referred to herein, represents the glass transition temperature(s) of the respective elastomer or elastomer composition in its uncured state or possibly a cured state in a case of an elastomer composition. Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D7426 or equivalent. | 732d0b20cd9f247323493ac5b8f29d479611c854f40d7fc85f05563d26d004e4 |
| PDF_PAGE:2 | from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to - 70°C; wherein Tg2 - Tg1 is at least 10°C (i.e. the difference between Tg2 and Tg1 is at least 10°C and Tg2 is higher than Tg1); | 3c39ecabed2f1baa5f0ebd72ef04dbdc849f071e06cc4e03a61a0f2173915354 |
| PDF_PAGE:2 | [0008] There is disclosed a pneumatic tire comprising a vulcanization rubber composition, the vulcanizable rubber composition comprising: from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C; from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to - 70°C; | eaaa43272029b85ba4286da5b9616d9aa737d6e576aa0a301ebdec010fdc0aed |
| PDF_PAGE:2 | from 0 to 50 phr of a hydrocarbon resin; and from 10 to 50 phr of an oil. [0009] The vulcanizable rubber composition includes from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C, and from 10 to 50 phr of a second function- alized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to -70 °C. | 051de9f615dd46b6e4459bef76b118d5bc94c0506420b97b9a73c76ef388c20b |
| PDF_PAGE:4 | The BR preferably has at least a 90 percent cis 1,4-content. [0024] In one embodiment, the additional elastomer is from 10 to 30 phr of a styrene-butadiene rubber with a Tg ranging from -20 to -40°C. In one embodiment, the additional elastomer is an end-functionalized styrene-butadiene rubber with a Tg ranging from -20 to -40°C. | 1f8559db6264ee27721ca15f5b5ac1e41799cc1d585d0fa5120461fe55146b8b |
| PDF_PAGE:7 | from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C; from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to -70°C; | 309d0a872451ab5fb374358c717ac9e7a2a2980ac6b1638a133132fad4bdcad5 |
