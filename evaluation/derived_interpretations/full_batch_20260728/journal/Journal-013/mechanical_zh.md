---
schema_version: 1
visible_id: Journal-013
internal_id: 5e8cfe09-1ec2-5a19-9cf7-8b23d8dfe1cc
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: bdeefadc6efa95ae08a8000e5679221b4b285ce1a61f8f1be8b7fde9942249c5
full_text_sha256: 591a27eb118abcf80a3dad843e5dc137c99a1a203344b351ab8ae1146d4b031a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-013 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-013
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过三唑啉二酮（TAD）点击化学在SSBR中引入可逆氢键物理交联，构建了双网络弹性体。动态力学分析（DMA）显示本体玻璃化转变温度（Tg）保持在约−60 °C不变，但出现随TAD接枝率升高而向高温移动的第二损耗峰。储能模量随TAD比例连续显著上升，在5.32%时呈现刚性塑料屈服行为。氢键簇作为牺牲键，通过解离动力学和被困聚合物塑性变形耗散能量，在保持高模量的同时显著提升韧性。原子力显微镜（AFM）的DMT模量图与介电测试进一步证实了微相分离结构与物理网络的渐进断裂机制。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态力学分析（DMA） | 温度扫描，测量损耗因子（tan δ）与储能模量（Eʹ），样品为SSBR与不同TAD接枝率的SSBR-TAD-x（最高至5.32%） | M01@PDF_PAGE:2, M02@PDF_PAGE:2, M06@PDF_PAGE:2, M12@PDF_PAGE:3 |
| 变应变率拉伸测试 | 测量归一化应力f*随伸长比λ的变化，对比SSBR与SSBR-TAD-3.56 | M11@PDF_PAGE:4 |
| 原子力显微镜-DMT模量映射 | 扫描尺寸1 µm × 1 µm，表征SSBR-TAD-3.56与SSBR-TAD-5.32截面模量分布 | M06@PDF_PAGE:2, M07@PDF_PAGE:2, M12@PDF_PAGE:3 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| DMA本体玻璃化转变温度 | SSBR及SSBR-TAD-x | ≈−60 | °C | 与纯SSBR相比几乎保持不变 | M06@PDF_PAGE:2, M09@PDF_PAGE:3 |
| 第二损耗峰/相变温度 | SSBR-TAD-x | - | - | 随TAD接枝率增加向更高温度偏移 | M02@PDF_PAGE:2, M09@PDF_PAGE:3 |
| 储能模量（Eʹ） | SSBR-TAD-x | - | - | 随TAD接枝率连续急剧上升，高于纯SSBR | M03@PDF_PAGE:4, M05@PDF_PAGE:4 |
| 宏观力学行为与韧性 | SSBR-TAD-x vs 纯SSBR | - | - | 除模量更高外韧性改善；5.32%接枝率时表现为刚性塑料并出现明确屈服 | M03@PDF_PAGE:4, M05@PDF_PAGE:4, M10@PDF_PAGE:4 |
| 归一化应力（f*）随伸长比（λ）变化 | SSBR-TAD-3.56 | - | - | 随λ降低，归因于物理网络渐进断裂 | M11@PDF_PAGE:4 |

## 证据约束下的专业解释

- 通过共价网络与基于氢键的微相分离簇构建双重交联网络。本体Tg不变表明大部分尿唑基团形成多重聚集体并组装成簇，未显著干扰SSBR链段运动。 （M05@PDF_PAGE:4, M09@PDF_PAGE:3）
- 氢键簇在拉伸过程中充当牺牲键，其解离动力学与被困聚合物的塑性变形共同耗散能量，从而在提升模量的同时赋予材料高韧性。 （M08@PDF_PAGE:3, M10@PDF_PAGE:4）
- tan δ仅作为热松弛与相分离行为的代理指标，未提供直接轮胎性能测试数据。 （M01@PDF_PAGE:2, M02@PDF_PAGE:2）
- AFM-DMT模量图与介电α*-弛豫拟合（Arrhenius行为）共同证实了硬域微相分离结构及其非链段运动的解离机制。 （M06@PDF_PAGE:2, M07@PDF_PAGE:2, M08@PDF_PAGE:3）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 主要文本未提供储能模量、韧性及精确相变温度的具体数值，详细数据引用自补充信息表S4与S3。
- AFM-DMT技术仅能表征表面或近表面区域的局部模量分布，可能无法完全代表块体材料的宏观力学响应。
- tan δ仅作为松弛行为的代理参数，缺乏与宏观轮胎实际工况的直接关联验证。
- 变应变率拉伸测试的描述为定性趋势，未提供主曲线推导的具体定量参数或时间-温度叠加细节。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | This was verified by the continuous blue-shifts of the absorption peak at ≈1700 cm−1, ascribed to CO stretching vibrations in TAD, with increasing TAD grafting ratio in Fourier transform infrared spec- troscopy (Figure S1, Supporting Information). To evaluate the thermal relaxation behavior of the samples, dynamic mechanical analysis (DMA) was conducted. The tempera- ture dependence of the loss factor (tan δ) and storage mod- ulus (Eʹ) of SSBR and SSBR-TAD-x are shown in Figure 1a,b. | 68c6e08c5f062e8df37eaf21e85325b246c8b3d4309dcc0b2904a9dcd08ab798 |
| PDF_PAGE:2 | To evaluate the thermal relaxation behavior of the samples, dynamic mechanical analysis (DMA) was conducted. The tempera- ture dependence of the loss factor (tan δ) and storage mod- ulus (Eʹ) of SSBR and SSBR-TAD-x are shown in Figure 1a,b. When the TAD grafting ratio increases to 2.75% (mole per- cent of double bonds), SSBR-TAD-x has two distinct loss peaks. | 3251168ab24c6f37e23e699035268e3f6aeb6da08c579d63cbdaa57f714e26f1 |
| PDF_PAGE:4 | With increasing TAD grafting ratio, the modulus continuously and sharply increases. When the TAD grafting ratio is 5.32%, the sample behaves like a rigid plastic and exhibits definite yielding, which is attributed to the highly effi- cient reinforcement of the hard domains. Compared with the neat SSBR, except for a higher modulus, SSBR- TAD-x possesses improved toughness. | 7c505fdbc95b1e6a497708c5bd74174de982afe3371d55eb73d88988a755bb3a |
| PDF_PAGE:2 | In addition, reported diene rubbers with sacrificial bonds are limited to certain pre-functionalized rubbers, like butadiene–styrene–vinyl pyridine rubber and epoxidized natural rubber. Reversible triazolinedione (TAD) click chemistry was first introduced into polymers by Du Prez and co-workers.[14] TAD-based modification of polydienes was early reported in the 1970s.[15,16] The reaction was demonstrated to be ultrafast and catalyst-free and to occur at room temperature.[14–16] In addition, the pendant urazole groups on TAD- functionalized polydienes form intermolecular and intramolecular hydrogen bond interactions, which gave rise to intense investigation of the related properties, such as elasticity, changes in solubility, thermal behavior, and tensile strength.[17–22] Inspiringly, TAD click chem- istry enables the construction of sacrificial bonds in diene rubbers via modification of pre-crosslinked polydienes with unchanged covalent networks, which has not been previously reported. | 17ce49c698e95ba568db39e025d4c57aa104da0d9cc199cf5612dadea9fb78c7 |
| PDF_PAGE:4 | As demonstrated above, a dual-crosslink network with physical crosslinks of microphase-separated clusters based on hydrogen bonds was successfully constructed in SSBR, as schematically shown in Figure 3a. The typical stress–strain curves of SSBR and SSBR-TAD-x are depicted in Figure 3b, and the mechanical properties are summa- rized in Table S4 in the Supporting Information. With increasing TAD grafting ratio, the modulus continuously and sharply increases. | e793c69b3abda060881b92989e4ed8707acee910098ce4389a527f5e9e66f5a3 |
| PDF_PAGE:2 | The first is the glass transition of the SSBR bulk segment at ≈−60 °C. The additional peak at higher tem- perature may indicate a microphase separation in SSBR- TAD-x. Derjaguin–Muler–Toporov (DMT) modulus maps of SSBR-TAD-3.56 and SSBR-TAD-5.32 were measured by atomic force microscopy, as shown in Figure 1c,d. | c20da18f2200f3e51c457f2309b75436dd19b0091066d7315285f2d87414cf59 |
| PDF_PAGE:2 | Derjaguin–Muler–Toporov (DMT) modulus maps of SSBR-TAD-3.56 and SSBR-TAD-5.32 were measured by atomic force microscopy, as shown in Figure 1c,d. The cor- responding phase images are presented in Figure S2 in the Supporting Information. The microphase-separated structures are visually confirmed. | e43871299955b3a7ddec33ee5e56d7992bd0641e2eac5473ce7f85f27bbeee8b |
| PDF_PAGE:3 | The fitting curves and calculated parameters are shown in Figure S3c and Table S3 in the Supporting Information, respectively. The temperature values at which the relaxation times reach 100 s, i.e., the dielectric Tg, show good agreement with DMA values for all the investigated samples (Table S3, Supporting Infor- mation). The α*-relaxation is well fitted by the Arrhe- nius function, suggesting that this process should not be ascribed to the segmental motions of the trapped poly- mers.[26] Moreover, segmental motion of these polymers requires the dissociation of the hydrogen bondings.[27] | 05370579845db4673f4f679e916d01cd82c2393192f824ac92c511ddcb99b9ab |
| PDF_PAGE:3 | transition at higher temperature, as demonstrated in DMA. With increasing TAD grafting ratio, the second transition temperature shifts to higher values. The Tg of the SSBR bulk in SSBR-TAD-x remains almost unchanged compared with neat SSBR, suggesting that most of the urazole groups form multiplets and further assemble into clusters. | 9f98d222569f8cb4dd12566c00b0935ecc9dd73bbb829df345a9afa5ef1f6a5f |
| PDF_PAGE:4 | Compared with the neat SSBR, except for a higher modulus, SSBR- TAD-x possesses improved toughness. This is because the clusters based on hydrogen bonds in SSBR-TAD-x can serve as sacrificial bonds during stretching; and both the plastic deformation of the trapped polymers and the dis- sociated dynamics of hydrogen bonds dissipate energy. | da4f7fce700e706af4287dca9d368e35d4e5807e5f2769123d1595ff36610e89 |
| PDF_PAGE:4 | The dynamic behavior of the modified SSBR under deformation was further revealed by tensile tests at varied strain rate (Figure S4, Supporting Information).[28] The reduced stress f* of SSBR is almost invariable with extension ratio λ, indicating that there is little effect of nonpermanent entanglements. While the f* of SSBR-TAD-3.56 decreases with λ, which is attributed to the progressive rupture of physical net- works. A master curve based on f* at intermediate times is derived from the stress–strain curves. | 04a867dd2867bb39f6597bf9c5fe2b630de2dac2c0763bdd9b0bd9343b23e8eb |
| PDF_PAGE:3 | Dependences of a) tan δ and b) E′ on temperature for SSBR and SSBR-TAD-x. c) Log DMT modulus maps of the cross-section of SSBR-TAD-3.56 and d) SSBR-TAD-5.32; scan size 1 µm × 1 µm. | e38ed3f956a0758e22f0eea10c131f749502c5413dd1e39eb88fa53b70a71299 |
