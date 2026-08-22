---
schema_version: 1
visible_id: Journal-017
internal_id: fc759143-e8f6-5685-8574-49b322b8f251
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b029f86270d9d92921ec6ba6c301eb18e7c83f0b9f06412863c6a49f3f7cd6a1
full_text_sha256: 03e466d6858e716d74c7e6dd9b4c0d8349203632f88cdc7b42fbd188d10c056f
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-017 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-017
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

差示扫描量热法测定HTSSBR的玻璃化转变温度，并考察交联密度对Tg及热行为的影响。交联剂比例增加会限制分子链运动，使Tg升高并减少能量损耗。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法(DSC) | 不同扩链剂与交联剂比例的HTSSBR-PU样品 | D03@PDF_PAGE:6, D08@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 交联密度对Tg的影响 | HTSSBR-PU | - | - | 随交联剂比例增加而升高 | D02@PDF_PAGE:6, D03@PDF_PAGE:6, D05@PDF_PAGE:6 |
| 损耗峰面积变化 | HTSSBR-PU | - | - | 随交联剂比例降低而增大 | D06@PDF_PAGE:6 |

## 证据约束下的专业解释

- 交联密度增加限制了交联点间分子链的运动，从而提升Tg。 （D02@PDF_PAGE:6, D05@PDF_PAGE:6）
- 交联密度提高可减少能量损耗，使损耗峰向高温移动。 （D06@PDF_PAGE:6）
- 聚氨酯热分解分两阶段进行（硬段与软段解离），可能干扰纯Tg的精确分离。 （D05@PDF_PAGE:6）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- DSC主要反映未交联或基础聚合物的Tg特征；交联后Tg的理论预测与实际测量存在差异。
- 未提供具体Tg数值，仅描述趋势。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | By analyzing 1H NMR and FT-IR spectroscopy, the content of 1,2-butadiene, 1,4-butadiene and styrene were 61.56%, 14.69 and 23.75%, respectively. The glass transition temperature is −22.47◦C as expected. The molecular weight is ∼3,000 and with a narrow distribution. | 891ecf09063010b843c18c1134bd7a6f1f693109788d90e482ceebf4a1883736 |
| PDF_PAGE:6 | where Tgx is the glass transition temperature of the cross- linked polymer, Tg is the glass transition temperature of the origin polymer, Kx is the characteristic constant, and ρ is the cross-linking density. As the cross-linking density increases, the glass transition temperature of the cross-linked polymer will rise correspondingly. Adding more crossing-linking agent into the system increases the chemical cross-linking density, and the mobility of molecular chains is restricted by the three-dimensional network restricts, which will raise the glass transition temperature. | a0687a450e66e76ff0f30b11cf7cf24fe06eac309e50c4f3b04b1e2603a19b83 |
| PDF_PAGE:6 | The thermal properties were acquired through thermogravimetric analysis and diﬀerential scanning calorimetry. Glass transition temperature (Figure 3A) of HTSSBR is−22.45◦C, and glass transition temperature increases as the ratio of chain extender to cross-linking agent reduces. As described in the theoretical formula of glass glass transition temperature: | c355039a2daeac6681173317524c8fac5e2259429600a5b25564d9943370c761 |
| PDF_PAGE:3 | To address this challenge, we put forward a new thought (Qin et al., 2018): we replace polyester polyols and polyether polyols of the soft segments of existing polyurethane materials with hydroxyl-terminated solution-polymerized styrene-butadiene rubber (HTSSBR) of designed and optimized molecule structure. HTSSBR exhibits a glass transition temperature that can be easily adjusted in a wide temperature range, and HTSSBR with relatively high levels of 1,2-butadiene and low levels of styrene possessed glass transition temperature of–25∼–15◦C measured by DSC. | 1250c53746c293f7de85605d0732d418c06e4325cb8eee356a85acb0395e5e21 |
| PDF_PAGE:6 | Adding more crossing-linking agent into the system increases the chemical cross-linking density, and the mobility of molecular chains is restricted by the three-dimensional network restricts, which will raise the glass transition temperature. The thermal decomposition progress (Figure 3B) of PU is composed of two-stages, including hard segment and soft segment dissociation (Petrovi´c et al., 2010), successively. The amount of ﬁnal residual carbon is almost equal. | 1afc376634baf0ef78a500c00d9aad480ef310126da84f7b4a64ae7d54ea1dab |
| PDF_PAGE:6 | The increase in cross-linking density limits the mobility of molecular chain between cross-link points, which will reduce the loss of energy, resulting in the decrease of peak area. The temperature of the loss peak moves to high temperature, as evidenced in DSC. | c666d6d50f0b471f65138bc4d7e70fab35879bc517b33a996f04337fb83b32fd |
| PDF_PAGE:2 | Moreover, airless tires made from polyurethane have better safety performance and their service life is four times than that of ordinary rubber tires. The application of polyurethane in retread tires can not only reduce energy consumption but also achieve the goal of recycling development (Chiou and Schoen, 2002), which has a tremendous strategic signiﬁcance of popularization. However, the undesirable wet traction, which has bearing on the glass transition temperature of the material, and poor heat resistance (Yoshida et al., 2017), which goes hand in hand with the structure of the material itself, of the preexisting polyurethane materials, bring up the inconvenience in driving security and preclude the possibility for its practical usage in the situation of high-speed and heavy-loading tires as well. | 7022346e87dc4703405d6e3df390f1a3a6275cda85ee8ee64152c48b3f466660 |
| PDF_PAGE:4 | FIGURE 3 \| (A) DSC curves and (B) TGA curves of HTSSBR-PU with different ratios of chain extender to cross-linking agent. | d6ba8c139a330748e0d0b20a1d0af35c8cd8eaaeaf594f871d13dbe4a9750606 |
