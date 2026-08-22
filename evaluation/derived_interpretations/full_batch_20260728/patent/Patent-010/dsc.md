---
schema_version: 1
visible_id: Patent-010
internal_id: d6804de6-a913-5a81-bb1b-0cc2b88c91bd
library: patent
document_type: patent
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 04b8ad442a4aeb88967437edeca35f62bef32c1688c786c4509d4bd7312b88bf
full_text_sha256: 3a7d6023f653ef428ed8210c17c74cd177d2f18eb3ff939ddb9aaae08f089166
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Patent-010 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-010
- **文献库：** patent
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

专利通过差示扫描量热法（DSC）规定了多种组分（SBR、树脂、油类）的玻璃化转变温度（Tg）范围及测量标准，并列出了部分商用橡胶与树脂的参考Tg值。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 树脂Tg测定 | DSC，ASTM D6604或等效方法 | D05@PDF_PAGE:5 |
| 弹性体/组合物Tg测定 | DSC，峰值中点法，升温速率10ºC/min，ASTM D7426或等效方法 | D07@PDF_PAGE:4 |
| TDAE油Tg测定 | DSC，ASTM E1356或等效方法 | D10@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| Styrene-Butadiene 1 Tg | Styrene-Butadiene 1 (SLR6430) | -34 | °C | - | D01@PDF_PAGE:8 |
| Styrene-Butadiene 2 Tg | Styrene-Butadiene 2 (Tufdene E680) | -25 | °C | - | D01@PDF_PAGE:8 |
| Styrene-Butadiene 3 Tg | Styrene-Butadiene 3 (SLR3402) | -60 | °C | - | D01@PDF_PAGE:8 |
| Styrene-Butadiene 4 Tg | Styrene-Butadiene 4 (HPR 355H) | -27 | °C | - | D01@PDF_PAGE:8 |
| Resin 6 Tg | Resin 6 (Sylvatraxx4401) | +39 | °C | - | D01@PDF_PAGE:8 |
| Resin 7 Tg | Resin 7 (Oppera PR383) | 54 | °C | - | D01@PDF_PAGE:8 |
| SBR(A) Tg范围 | - | -80至-50 | °C | 专利规格 | D02@PDF_PAGE:2, D03@PDF_PAGE:8, D04@PDF_PAGE:10, D08@PDF_PAGE:4, D12@PDF_PAGE:1 |
| SBR(B) Tg范围 | - | -40至-10 | °C | 专利规格 | D02@PDF_PAGE:2, D03@PDF_PAGE:8, D04@PDF_PAGE:10, D08@PDF_PAGE:4, D12@PDF_PAGE:1 |
| 树脂Tg范围 | - | 至少30 | °C | 优选20至100或30至80 | D05@PDF_PAGE:5, D09@PDF_PAGE:1 |

## 证据约束下的专业解释

- 专利通过设定不同组分的Tg区间以调控最终充气轮胎在宽温域下的湿抓地力与干操控性能；树脂Tg需显著高于环境温度以保证相容性与模量贡献。 （D05@PDF_PAGE:5, D08@PDF_PAGE:4）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 所列Tg值多为商用产品数据表参数或专利权利要求范围，非本专利独立实测数据
- 不同材料类别引用了三种不同的DSC测试标准（ASTM D6604、D7426、E1356），缺乏统一报告协议
- 未提供具体配方样品的实际DSC曲线或相分离行为分析
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Table 1. Sample No. 1 2 3 4 5 Styrene-Butadiene 1 40 0 0 0 0 Styrene-Butadiene 2 50 0 0 0 0 Styrene-Butadiene 3 0 68 68 0 42 Styrene-Butadiene 4 0 32 32 100 38 Polybutadiene 5 10 0 0 0 0 Natural Rubber 0 0 0 0 20 Silica 112 112 140 140 155 Resin 6 12 0 0 0 0 Resin 7 0 25 28 20 30 Oil 8 39 30 55 63 68 10 15 1 Solution polymerized SBR with styrene content of 40% and 1,2-vinyl content of 14% Tg = -34 °C, as SLR6430 from Trinseo. 2 Solution polymerized SBR with styrene content of 34% and 1,2-vinyl content of 38% Tg = -25 °C, as Tufdene E680 from Asahi Chemical. 3 Solution polymerized SBR with styrene content of 15% and 1,2-vinyl content of 30%, Tg = -60 °C, functionalized with alkoxysilane and thiol groups, as SLR3402 from Trinseo. 4 Solution polymerized SBR with styrene content of 27% and 1,2-vinyl content of 57%, Tg = -27 °C, functionalized with alkoxysilane and amino groups, as HPR 355H from JSR. 5 High cis polybutadiene, obtained as Budene 1223 from The Goodyear Tire & Rubber Company 6 Copolymer of styrene and alpha-methylstyrene, Tg =+39°C, obtained as Sylvatraxx4401 from Arizona Chemicals 7 Hydrocarbon resin of aromatic modified polydicyclopentadiene, Tg = 54 C, as Oppera PR383 from ExxonMobil. 8 Extender oil from elastomers and added oil | 4404be626391bba731895cc5fcd508ef8fbae06b187f539835f1ca8e4d0350bb |
| PDF_PAGE:2 | (A) from 30 to 50 phr of a first solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) ranging from -80 °C to -50 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; (B) from 30 to 50 phr of a second solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) ranging from -40 °C to -10 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; | 39617b3d0d6d62867e536db594ef3030c8e2209dd83c4d0b4c14d6965de036a1 |
| PDF_PAGE:8 | (A) from 30 to 50 phr of a first solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -80 °C to -50 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; (B) from 30 to 50 phr of a second solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -40 °C to -10 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; | 531ccf2c5705d398d213c157f2d308d3ec73bebd2cd9d41733454f9ff02be231 |
| PDF_PAGE:10 | (A) from 30 to 50 phr of a first solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -80 °C to -50 °C and functionalized with an alkoxysilane group and a primary amine group; (B) from 30 to 50 phr of a second solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -40 °C to -10 °C and functionalized with an alkoxysilane group and a thiol group; | f2dfa24c7bf73e7f6eaaadfe43544c6b943ff38187331465cad59d6dc4db72ca |
| PDF_PAGE:5 | This believed to be advantageous because of the selective compatibility with the polymer matrix and because of a contemplated use of the tire in wet and dry conditions over a wide temperature range. [0038] The glass transition temperature Tg of the copolymer resin is preferably in a range of 20ºC to 100ºC, alternatively 30ºC to 80ºC, depending somewhat upon an intended use of the prepared tire and the nature of the polymer blend for the tire tread. [0039] The measurement of Tg for resins is DSC according to ASTM D6604 or equivalent. | 0e5fa94bee51c737c018936d65edb020b8720ff544ddb6f5d98a333ab4ebe13a |
| PDF_PAGE:4 | Generally, suitable low PCA oils include those having a glass transition temperature Tg in a range of from -40ºC to -80ºC. MES oils generally have a Tg in a range of from -57ºC to -63ºC. TDAE oils generally have a Tg in a range of from -44ºC to -50ºC. | 54d8a65bc87601098674cf863a4020725d466df3ce32135538ca0b2501e7ac75 |
| PDF_PAGE:4 | A Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10ºC per minute, according to ASTM D7426 or equivalent. [0022] Suitable styrene-butadiene rubbers functionalized with an alkoxysilane group and a thiol group are available commercially, such as Sprintan SLR 3402 and SLR 4602 from Trinseo. [0023] Another component of the rubber composition is from 0 to 40 phr or from 5 phr to 30 phr of polyisoprene rubber having a cis 1,4 content greater than 95 percent. | 3269c6dc3460fff48c79922b7e19aca774e7ded07b4de4655c497b54d4b76012 |
| PDF_PAGE:4 | In one embodiment, each R4 group is the same or different, and each is independently a C1-C5 alkyl, and R5 is C1-C5 alkyl. [0020] The first solution polymerized styrene-butadiene rubber has a Tg ranging from from -80 °C to -50 °C, and the second solution polymerized styrene-butadiene rubber has a glass transition temperature (Tg) ranging from -40 °C to -10 °C. [0021] A reference to glass transition temperature, or Tg, of an elastomer or elastomer composition, where referred to herein, represents the glass transition temperature(s) of the respective elastomer or elastomer composition in its uncured state or possibly a cured state in a case of a cured elastomer composition. | 62d401ec3fb6650603b25da48c4321c8416f70b11a7c7f1b3e95b52cd7669a31 |
| PDF_PAGE:1 | (B) from 30 to 50 phr of a second solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -40 °C to -10 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; (C) from 0 to 40 phr of a polyisoprene having a cis 1,4 content greater than 95 percent selected from the group consisting of natural rubber and synthetic polyisoprene; (D) from 20 to 60 phr of a hydrocarbon resin having a Tg of at least 30°C; | f99c4c3811101a5b4f4942d34b17ddf0559317f94e9d24e8116ecdbd36ee22c7 |
| PDF_PAGE:4 | Heavy naphthenic oils generally have a Tg in a range of from -42ºC to -48ºC. A suitable measurement for Tg of TDAE oils is DSC according to ASTM E1356, or equivalent. [0026] Suitable low PCA oils include those having a polycyclic aromatic content of less than 3 percent by weight as determined by the IP346 method. | 62c268ea08c32d9ba1f0179bc739613247e012c92fea358f3ddb3f573c9b3102 |
| PDF_PAGE:4 | EP-A-0 839 891; JP-A-20002-097369 or ES-A-2122917. Generally, suitable low PCA oils include those having a glass transition temperature Tg in a range of from -40ºC to -80ºC. | f273dc0006ee7fb90ab6505e3a86ca437c478875bc79adcf5c2d5ef7d59290c8 |
| PDF_PAGE:1 | (57) A rubber composition is disclosed comprising, based on 100 parts by weight of elastomer (phr), (A) from 30 to 50 phr of a first solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -80 °C to -50 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; (B) from 30 to 50 phr of a second solution polymerized styrene-butadiene rubber having a glass transition temperature (Tg) in a range of from -40 °C to -10 °C and functionalized with an alkoxysilane group and at least one functional group selected from the group consisting of primary amines and thiols; | 53479a221fbdca6ec8366460aea5f9a396e1df4d4f5e5bfd3b8e357e6c1043e4 |
