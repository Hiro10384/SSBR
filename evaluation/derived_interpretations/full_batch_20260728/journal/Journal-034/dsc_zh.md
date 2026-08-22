---
schema_version: 1
visible_id: Journal-034
internal_id: f4e2d201-d511-5441-9218-3b2a8d404560
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 03e5c385be7f3ee5ae06c11ab718a92c08bf7c5e6956a9c8b6304f802c86f89b
full_text_sha256: ae3297f7b6316315a292f66ba4b6bae5b9084ba557d67a875b81e691bd2e28cf
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-034 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-034
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

使用NETZSCH 204F进行DSC测试。HTSSBR-PUs仅显示玻璃化转变温度（Tg）而无结晶峰。Tg随苯乙烯和苯基含量增加而升高，受链段摩擦与位阻影响；随HS含量增加而降低，归因于微相分离程度提高。通过调节单体比例可实现Tg的精确调控。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法 | NETZSCH 204F仪器，从室温加热至100 °C | D03@PDF_PAGE:6, D10@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| HTSSBRs的Tg趋势 | - | - | - | 苯乙烯含量增加导致Tg快速上升，受苯环刚性与位阻效应驱动 | D01@PDF_PAGE:3, D05@PDF_PAGE:3 |
| HTSSBR-PUs的Tg趋势 | - | - | - | 苯基含量增加使Tg升高（链摩擦增大）；HS含量增加使Tg降低（相分离加剧） | D04@PDF_PAGE:3, D07@PDF_PAGE:3 |
| 结晶行为 | - | - | - | 仅观察到Tg，无晶体熔融峰，软段呈非晶态 | D04@PDF_PAGE:3, D08@PDF_PAGE:3 |

## 证据约束下的专业解释

- 通过设计苯乙烯、1,2-丁二烯和1,4-丁二烯的相对比例，可实现Tg的精确控制。 （D01@PDF_PAGE:3, D02@PDF_PAGE:3）
- HTSSBR-PUs软段的非晶态特征与DSC测量结果一致，XRD在2𝜃≈20°处的弥散峰佐证了这一点。 （D08@PDF_PAGE:3）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | The increase in the styrene content caused a rapid rise in the Tg due to the in- crease in the rigidity and the hindrance eﬀect caused by the p structure. Thus, Tg can also be tuned by ﬁxing the styrene con- tent through adjusting the relative content between 1,2-butadiene and 1,4-butadiene (Figure S2, Supporting Information). This in- dicates that the precise control of Tg can be achieved through the design of the relative proportions of styrene, 1,2-butadiene, and 1,4-butadiene. | c7b7b8635f4a28136aeb18209671451f7530954d3fe3326a87ac4c4dbeabd67c |
| PDF_PAGE:3 | This in- dicates that the precise control of Tg can be achieved through the design of the relative proportions of styrene, 1,2-butadiene, and 1,4-butadiene. Figure 1d shows the gel permeation chromatog- raphy (GPC) curves of HTSSBRs with diﬀerent structures. The molecular weight of HTSSBRs was theoretically adjusted to 4000 (Table S3, Supporting Information). | 801b4a2eb7e96490d8466074582841c174a0720d068ea0807cbbbf18afb538b1 |
| PDF_PAGE:6 | The FTIR spectra were obtained using a Nicolet Nexus 670, in which the liquid-drop method was used for HTSSBRs and the attenuated total reﬂection mode was used for HTSSBR-PUs at a scanning range of 4000– 500 cm−1 and a resolution of 4 cm−1 (scan times = 32 times). The data used for DSC was obtained from the German NETZSCH com- pany model 204F. | 04cbc7dc9b21f5cbd5c153a539bd9ad650735229e60d8f68830ae131eca1d9a8 |
| PDF_PAGE:3 | Ac- cording to Figure 2a, only Tg was observed for HTSSBR-PUs, but there was no crystal. The Tg of HTSSBR-PUs increased with the increase in the phenyl content, which can be attributed to the increase in the friction of the molecular chain. The Tg of HTSSBR-PUs decreased with the increase in the HS content, which can be attributed to the increase in the phase separation (Figure 4). | 57fb1866abde5d1dc9f489f43a0a21d07b9c7b9b018c85a221a41af70545b6d0 |
| PDF_PAGE:3 | Figure 1c shows diﬀerential scanning calorimetry (DSC) curves of HTSSBRs with diﬀerent structures. The increase in the styrene content caused a rapid rise in the Tg due to the in- crease in the rigidity and the hindrance eﬀect caused by the p structure. | 0b1ee33eda1bf3f3a615367d3ae6efc95f0209d33c2a6c07c57095ebd677adf8 |
| PDF_PAGE:2 | adjustable glass transition temperature (Tg), and narrow distri- bution of molecular weight using traditional synthesis methods. Anionic polymerization, which was introduced by Szwarc for the ﬁrst time, can be eﬃciently used to design molecular structures, control the number of side groups, and adjust Tg.[19] Telechelic polymers have special functional groups and can be prepared using anionic polymerization, which enables using functional SBR as the SS of polyurethane via anionic polymerization.[20] | 0e1a572a7edb114515abe50af4d295329c6061df81d199d917549f570af08bd9 |
| PDF_PAGE:3 | The Tg of HTSSBR-PUs increased with the increase in the phenyl content, which can be attributed to the increase in the friction of the molecular chain. The Tg of HTSSBR-PUs decreased with the increase in the HS content, which can be attributed to the increase in the phase separation (Figure 4). HTSSBRs are a nonpolar polyol, and there is no hy- drogen bond between SS and HS. | f6bc58f0c6314bbd0ece314cc0ff3b77fff2872752eb6111d3fb927b161170fb |
| PDF_PAGE:3 | Figure 2c shows X-ray diﬀraction (XRD) results for HTSSBR-PUs. The dispersion peak was observed near the peak at 2𝜃≈20°. This is mainly because the SS of HTSSBR-PUs is an amorphous region which is consistent with the DSC measure- ment. | d310345ccfc9e2f62a2874ae274573cbce26f4fe1462efa3bbd627734c1c17ce |
| PDF_PAGE:3 | The Tg of HTSSBRs can be controlled by adjusting the dosage of DTHFP at a constant styrene content. Figure 1b shows the Fourier-transform infrared (FTIR) spectra of HTSSBRs with diﬀerent structures. The characteristic peak of methylene linked to its hydroxyl group was observed at 3363 cm−1, which conﬁrms the presence of the hydroxyl group. | 59789f0fc7288bc186697167f693fdce5482cb222c1307829608cab432d3403e |
| PDF_PAGE:6 | The data used for DSC was obtained from the German NETZSCH com- pany model 204F. The sample was heated from room temperature to 100 | 335ac4bb0fd62c240d1b9057c471ad3c9cc8181b87c3f00aabdca1b0f39eaf98 |
| PDF_PAGE:2 | Benvenuta-Tapia et al.[21] adjusted the Tg of SBR from −60 to −15 °C by controlling the styrene content. Lee et al.[22] success- fully prepared block copolymers of styrene isoprene styrene (SIS) and styrene isoprene styrene (ISI) with diﬀerent vinyl content by adjusting the reaction temperature and polarity-modiﬁer dosage. Adjusting the vinyl content enables controlling Tg within a wide temperature range. | dbe1ba9084ead2a0d0689a866d80c7dfed63b5471c5eba36ce6b91e6f627ef7a |
| PDF_PAGE:4 | We compare the damping properties of HTSSBR-PUs with those of polyurethane and SSBR composites in previous lit- eratures as displayed in Figure 3.[2,30,31,34-42] It is obvious that HTSSBR-PUs are superior to the common SSBR composites and polyurethane materials in terms of damping performance. Com- pared to SSBR composites, the hard segments of HTSSBR-PUs are self-reinforcing and require no additional curing process or ﬁller reinforcement. Moreover, the mechanical properties of un- reinforced SSBR are poor.[39] The soft segments of HTSSBR-PUs are highly designable and can be adapted to diﬀerent working en- vironments by changing the glass transition temperature com- pared to common polyurethane elastomers. | de86977bdbc21614e381f647c00d4cdc1acf96280407f5b0e0ab911446c2aa45 |
