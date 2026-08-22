---
schema_version: 1
visible_id: Journal-031
internal_id: 366d2256-fc17-5e4a-a064-a09e8d30ea07
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: df18c556e340f9aa6ee2058181e799d4f12dd063340455d139a50642b4869efb
full_text_sha256: 99b875cee7899a341e16b4120a0a280582f6c24262bb52b2c51d19f448616917
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-031 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-031
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本研究评估了硅烷化温度和时间对二氧化硅填充SSBR胎面胶结合胶含量、Payne效应、填料团聚率(FFR)及滚动阻力(MMI)的影响。结果表明，提高硅烷化温度比延长时间更能有效增加化学结合胶；当化学结合胶超过约35%时，Payne效应不再显著下降。化学结合胶是降低FFR的关键因素，其增加会减少游离硅烷浓度，从而在硫化过程中减缓填料-聚合物交联速率，最终降低Marching Modulus现象。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| - | - | - |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 参考条件结合胶含量 | 参考条件 (150°C, 150 s) | 化学结合胶: 27% / 29%; 物理结合胶: 8% / 11%; 总结合胶: 35% / 40% | % | 混合工艺A vs 工艺B | M02@PDF_PAGE:7 |
| 最大化学结合胶含量 | 硅烷化参数变化 | ~40% / ~35% | % | 最高温度170°C (工艺A) vs 最长时效200 s (工艺B) | M01@PDF_PAGE:7 |
| Payne效应平台阈值 | 硅烷化参数变化 | ~35% | % | 对应≥160°C (工艺A) 或 ≥200 s (工艺B)，此后填料-填料相互作用不再进一步降低 | M03@PDF_PAGE:8 |
| FFR下降阈值 | 结合胶含量变化 | >~20% / >~15% | % | 总结合胶与化学结合胶分别超过此值时FFR开始下降 | M09@PDF_PAGE:8, M10@PDF_PAGE:8 |
| 结合胶测试精度容差 | - | ±5% | % | 结合胶评估的固有精度限制 | M01@PDF_PAGE:7 |

## 证据约束下的专业解释

- 硅烷化温度对结合胶形成的有效性高于时间；混合过程中较高的聚合物-填料偶联度可能引发早期焦烧。 （M01@PDF_PAGE:7）
- 化学结合胶含量超过约35%后，进一步增加无法继续降低填料-填料相互作用(Payne效应趋于稳定)。 （M03@PDF_PAGE:8）
- 化学结合胶强烈主导二氧化硅团聚行为并决定FFR降低程度，而物理结合胶与之无相关性。 （M09@PDF_PAGE:8, M10@PDF_PAGE:8）
- 结合胶含量升高会消耗游离硅烷，这可能在硫化阶段促进填料-聚合物反应，导致交联速率变慢，从而减轻Marching Modulus现象。 （M08@PDF_PAGE:13）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 结合胶测试存在±5%的测量容差，限制了数据精度
- Payne效应的降低在化学结合胶达到~35%后出现平台期，无法通过单纯增加结合胶进一步改善填料网络
- 未进行直接轮胎路试验证，MMI仅作为流变学代理指标评估滚动阻力倾向
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | Figure 4 shows the amount of bound rubber as a function of silanization temperature (mixing procedure A) and silanization time (mixing procedure B). Mixing condition (150 ◦C and 150 s) in both mixing procedures A and B was used as a reference silanization step. The bound rubber values corresponding to the reference silanization condition in Figure 4a,b show some diﬀerences. However, admittedly, the accuracy of the values of bound rubber tests is limited. When the actual values (Table 4) and the possible tolerance scale of the bound rubber evaluation (±5%) are taken into account, it can be stated that the values of the bound rubber corresponding to the reference silanization condition in Figure 4a,b are within the tolerance range. A higher amount of chemically bound rubber is observed when the compounds were mixed at a higher silanization temperature and a longer silanization time. It is well known that, already during mixing, some polymer–ﬁller coupling via the silane may occur, in the worst case resulting in pre-scorch. Thus, a higher degree of polymer–ﬁller coupling is already established during mixing at a higher silanization temperature or with a longer silanization time. For mixing procedure A, the amount of chemically bound rubber gradually increased along with silanization temperature, and a maximum value (~40%) was obtained at the highest silanization temperature employed, namely 170 ◦C. However, the maximum chemically bound rubber content (~35%) for mixing procedure B was observed after 200 s of silanization time and leveled oﬀfrom this point onwards. This indicates that the silanization temperature is more eﬀective for bound rubber formation than the silanization time. The physically bound rubber did not change, irrespective of the silanization conditions in e | 00bde5b67185b5bebab779172bcc0d36554f6f3579ecdeb71aceb1b56978b577 |
| PDF_PAGE:7 | Table 4. Amount of bound rubber of mixing procedures A and B corresponding to the reference silanization condition (150 ◦C and 150 s). Bound Rubbers Mixing Procedure A Mixing Procedure B Chemically 27% 29% Physically 8% 11% Total 35% 40% All the Payne eﬀect values of compounds mixed according to mixing procedures A and B and their chemically bound rubber content values show a good correlation, as shown in Figure 5, namely | 7904284f779fd79e1d0f7835820fa71a5ad42e03183a39e760c90c2b615ef90a |
| PDF_PAGE:8 | Another interesting point can be found in this ﬁgure. As was already stated based on Figure 3, from 160 ◦C onwards in mixing procedure A or 200 s in mixing procedure B, the Payne eﬀects level oﬀ, and at these points both mixing procedures reach the same chemically bound rubber content of approximately 35%, see Figure 4. This indicates that a further reduction of ﬁller–ﬁller interaction with increasing chemically bound rubber content does not occur when the amount exceeds 35%. | 4ab90b95d967510fd788d3ba91f1b49e0a663a60b0d03752ec007daea8b90789 |
| PDF_PAGE:4 | RPA Elite, TA Instruments, New Castle, DE, USA). The storage shear moduli (G’) were measured at a temperature of 100 ◦C, a frequency of 0.5 Hz, and varying strains in the range of 0.56%–200%. The Payne eﬀects were calculated from the diﬀerence in storage shear moduli at low strain (0.56%) and high strain (100%), that is, G’(0.56%)–G’(100%). | b10dcae7aa9ea8cc3b76dd4521d91f04fd9db9f6188cc36d54df82bd810835e1 |
| PDF_PAGE:10 | The maximum diﬀerence of MMI 0.5◦of the compounds in mixing procedure B is about 40% of mixing procedure A, and the MMI values in the range of 50 to 200 s of silanization time are almost the same. The MMI at 3◦plotted as a function of both silanization temperature and time, as shown in Figure 12, show good correlations, except for the compounds mixed at a very low silanization temperature of 120 ◦C or silanization time of 0 s. These exceptional MMI 3◦values can be explained by the intensity of ﬁller–ﬁller interaction still present at the early stage of silanization, as seen in Figure 3 with the high Payne eﬀects. | faff16c0d3787ab31c0f3a198a0bd62a0866907fefbed867989fe778249b215f |
| PDF_PAGE:6 | Then, the samples were removed from the toluene, dried at 105 ◦C for 24 h, and weighed. The chemically bound rubber content was also calculated according to Equation (5). The physically bound rubber content was calculated by subtraction of the chemically bound rubber content from the total bound rubber content. | cd8c4a19ba6d0fada837e7816451f2509579977f70c009bd78779637272151ec |
| PDF_PAGE:1 | For the present work, the eﬀect of silanization temperature and time on the marching modulus of silica-ﬁlled rubber was evaluated. The correlations between these mixing parameters and their eﬀect on the factors that have a strong relation with marching modulus intensity (MMI) were investigated: the amount of bound rubber, the ﬁller ﬂocculation rate (FFR), and the ﬁller–polymer coupling rate (CR). The MMI was monitored by measuring the vulcanization rheograms using a rubber process analyzer (RPA) at small (approximately 7%) and large (approximately 42%) strain in order to discriminate the eﬀects of ﬁller–ﬁller and ﬁller–polymer interactions on the marching modulus of silica-ﬁlled rubber compounds. | bcc73a6ace5c00bd750a71d1015a5d9028d15ebba782b363e37adfce2590fd35 |
| PDF_PAGE:13 | high amount of chemically bound rubber no longer aﬀects the silica ﬂocculation rate, indicating that the FFR has an upper and a lower limit. The consequence of a higher amount of chemically bound rubber is a lower concentration of free silane which may enhance the ﬁller–polymer coupling reaction during vulcanization. Therefore, as the amount of bound rubber increases, a slower ﬁller–polymer coupling rate is obtained during vulcanization and results in a reduction of the marching modulus phenomenon of silica compounds. | b82f1a5416c496e86247aedb6858ff33ade3422c5272783b28e6363dd61e6426 |
| PDF_PAGE:8 | FFR values of all mixing series are plotted against total and chemically bound rubber content of these compounds in Figure 7. The FFR values start to decrease when the total and chemically bound rubber contents exceed approximately 20% and 15%, respectively. No correlation was observed between FFR and physically bound rubber. | defb3ad39481105691bed6b0f3d85b157f0b6a798c33daa21c6019223ce6a181 |
| PDF_PAGE:8 | The FFR values start to decrease when the total and chemically bound rubber contents exceed approximately 20% and 15%, respectively. No correlation was observed between FFR and physically bound rubber. This means that it is only the chemically bound rubber that strongly inﬂuences the silica ﬂocculation behavior, and thus the degree of silanization is the key for FFR reduction. | 1868b1664820cb74d122dbe482b70bc81518b4aeb87a82249be1e5260db4a28a |
| PDF_PAGE:6 | Besides silanization temperature, the silanization time is also a major factor that enhances the degree of silanization. Even though the mixing temperature of all compounds in mixing procedure B reached 150 ◦C, a higher Payne eﬀect value is observed when a relatively short or no silanization time was applied. The compound according to mixing procedure B with no silanization time shows even a 7% higher Payne eﬀect level compared to the compound which was mixed at 120 ◦C | a9db8d1e03e3004b82d4c8eec5e38bbdd69fab61f92b4293d6a459fd8d168fd1 |
| PDF_PAGE:4 | In particular, silica ﬁllers have many -OH groups on their surface and thus form a strong ﬁller network in the rubber matrix via hydrogen bonding [28]. In general, the storage modulus of such ﬁlled rubber compounds decreases with increasing strain amplitude due to the breakdown of the ﬁller network. This eﬀect is commonly known as the Payne eﬀect, which is obtained from the diﬀerence in storage moduli between low strain and high strain amplitude [26,27]. | ab76743ac6e6cac4ee778e71ef0ddf682009343eb9c1498de7b1b3007dbc2ae9 |
