---
schema_version: 1
visible_id: Journal-068
internal_id: 2bbb7cb1-67d1-537b-ba6b-91c16af41b5b
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3fc0969d02482b6a8ebbec5ab87f991dc2426b8abf191d67400e6feafba8ace1
full_text_sha256: 4bd39a44479a2c6f68c83a9610eb997036df800a81fc95fc3acc72b6caed8773
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-068 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-068
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文系统评估了官能化液体聚异戊二烯橡胶（F-LIR）在SSBR/白炭黑复合材料中的界面作用与力学性能。结果表明，适量添加F-LIR（2–6 phr）可通过端基硅烷与二氧化硅表面硅醇反应及与SSBR共交联，显著改善填料分散性、提高交联密度与结合胶含量，从而使拉伸强度、模量及撕裂强度在6 phr处达到峰值。动态力学测试显示，F-LIR的引入提升了0 °C下的tan δ（湿滑阻力代理指标），且4 phr样品在60 °C下tan δ最低（滚动阻力代理指标）。过量添加（>4 phr）会因自交联与增塑效应导致有效硫磺含量下降及应力集中，反而削弱拉伸强度。综合而言，4 phr F-LIR实现了力学增强与轮胎滚动/湿滑阻力平衡的最优配置。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸测试 | 室温，十字头速度 500 mm/min，依据 ASTM D412-16(2021) | M05@PDF_PAGE:7 |
| 动态力学分析（应变扫描） | 应变范围 0.1%–20%，频率 10 Hz，温度 40 °C | M11@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 邵氏 A 硬度 | - | 65/66/66/65/64 | - | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 100% 定伸应力 | - | 2.39/2.56/2.58/2.41/1.96 | MPa | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 300% 定伸应力 | - | 8.20/10.02/10.91/10.01/7.75 | MPa | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 拉伸强度 | - | 18.43/20.45/22.22/22.92/19.38 | MPa | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 断裂伸长率 | - | 517/496/481/523/534 | % | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 撕裂强度 | - | 34.88/35.40/36.07/36.54/32.43 | KN/m | 原文表格明确数值 | M01@PDF_PAGE:12 |
| 0 °C下tan δ | F-LIR含样 | - | - | 高于无F-LIR样品，2/4/6 phr间相当，作为湿滑阻力代理指标 | M03@PDF_PAGE:14, M06@PDF_PAGE:14, M10@PDF_PAGE:14 |
| 60 °C下tan δ | F-LIR含样 | - | - | 4 phr样品最低，作为滚动阻力代理指标 | M06@PDF_PAGE:14, M10@PDF_PAGE:14 |

## 证据约束下的专业解释

- F-LIR端基硅烷与二氧化硅表面硅醇反应并与SSBR共交联，增强了聚合物-填料界面相互作用，抑制了填料絮凝，从而在低添加量（0–6 phr）下提升拉伸强度与模量。 （M01@PDF_PAGE:12, M08@PDF_PAGE:1）
- 当F-LIR含量超过4 phr时，自交联与增塑效应的叠加导致应力集中及有效硫磺含量降低，致使拉伸强度下降。 （M01@PDF_PAGE:12）
- tan δ值在此研究中仅作为间接代理指标；4 phr F-LIR通过优化填料网络与界面结合，在湿滑阻力与滚动阻力之间取得最佳平衡。 （M03@PDF_PAGE:14, M06@PDF_PAGE:14, M10@PDF_PAGE:14）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 测试的F-LIR添加量上限为8 phr，未探索更高浓度下的性能演变
- 动态力学表征仅限于单一温度（40 °C）下的应变扫描
- tan δ数据仅作为轮胎性能的间接代理，缺乏直接胎面测试验证
- 高浓度F-LIR引发的增塑与自交联效应限制了其进一步用于提升拉伸强度的潜力
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | Table 3. Mechanical properties of SSBR/silica composites with different F-LIR contents. Title 1 0 phr 2 phr 4 phr 6 phr 8 phr Tensile strength (MPa) 18.43 20.45 22.22 22.92 19.38 Modulus at 100% (MPa) 2.39 2.56 2.58 2.41 1.96 Modulus at 300% (MPa) 8.20 10.02 10.91 10.01 7.75 Elongation at break (%) 517 496 481 523 534 Tear strength (KN/m) 34.88 35.40 36.07 36.54 32.43 Shore A hardness 65 66 66 65 64 It is well established that improved silica dispersion and stronger filler–polymer inter- actions positively affect the mechanical properties of vulcanizates, such as tensile strength and modulus at 100% and 300% elongation. The SSBR vulcanizates containing 6 phr F-LIR exhibited the highest tensile strength and stress at given elongation, indicating that this loading facilitated silica dispersion, reduced filler–filler networking, and enhanced inter- facial interactions. With increasing F-LIR content, tensile strength initially increased and reached a maximum at 6 phr, then decreased at higher loadings. At low F-LIR loadings (0–6 phr), the improved tensile strength can be attributed to stronger polymer–filler inter- actions: F-LIR participated in co-crosslinking with SSBR chains and reacted with surface silanol groups on silica, enhancing crosslink density and suppressing filler flocculation. At higher F-LIR contents (>4 phr), the combined effects of self-crosslinking and plasticiza- tion contributed to stress concentration and reduced effective sulfur content, leading to a decrease in tensile strength. The 300% modulus and the 100% modulus showed a trend consistent with tensile strength, and reached a maximum at 4 phr. The 300% modulus reflects the crosslinking density of vulcanized rubber. The ratio of 300% to 100% modulus, an indicator of polymer–filler interfacial streng | a83da9775448a264f78ed7e0cb77286a665ca98c4e7e2dc5ed318858a381d196 |
| PDF_PAGE:11 | The mechanical properties of the vulcanizates are shown in Figure 6 and Table 3. The Shore A hardness exhibited a slight variation with increasing F-LIR loading. When the content of F-LIR is 2 and 4 phr, the Shore A hardness value is relatively high, reaching 66 Shore A. | 6d94d1ab695a4009dcc191a310c185d46e420fd7c48c4324037f85d96a29c33a |
| PDF_PAGE:14 | Higher tan δ values at 0 ◦C are favorable for improved wet skid resistance, whereas lower tan δ values at 60 ◦C correspond to lower rolling resistance. The vulcanizates containing F-LIR exhibited higher tan δ values at 0 ◦C than the vulcanizate without F-LIR, suggesting improved wet skid resistance. Moreover, the tan δ values at 0 ◦C were comparable for the samples containing 2, 4, and 6 phr F-LIR. | 9fa6a95d328e8973968f8a3bc26175a36af9ade6c282f6e7d197bce846c39bc2 |
| PDF_PAGE:10 | Table 2. Vulcanization properties of SSBR/silica compounds with various F-LIR loadings at 160 ◦C. Title 1 0 phr 2 phr 4 phr 6 phr 8 phr T10 (min) 0.83 1.29 1.7 1.77 1.53 T90 (min) 26.63 28.93 29.08 28.49 26.46 ML 6.27 4.51 4.23 4.09 3.91 MH 34.64 30.16 28.62 27.71 26.35 MH-ML 28.37 25.65 24.39 23.62 22.44 Figure 5. (a) Strain-dependent storage modulus (G′) of SSBR/silica composites containing different amounts of F-LIR at 40 ◦C and 10 Hz. (b) Bound rubber content of uncured SSBR/silica composites. (c) Crosslink density of SSBR/silica composites determined by equilibrium swelling. | 3a98acc1ba2c9ce4d129116519d763979665c5386bc9b2c3d30a50c76012895d |
| PDF_PAGE:7 | The tensile testing was analyzed by using tensile tester (GOTECH Testing Machines Co., Ltd., Taichung City, Taiwan) in accordance with ASTMD412-16(2021) [37] at room temperature. The measurements were carried out at a crosshead speed of 500 mm/min. The tensile strength, elongation at break, stresses at 100% and 300% strain were obtained from the stress–strain curve. | d1e0bfcc998c4d90c87c39f46c078da8cc369c3325ef61b914d002ff07be71af |
| PDF_PAGE:14 | Moreover, the tan δ values at 0 ◦C were comparable for the samples containing 2, 4, and 6 phr F-LIR. However, the vulcanizate containing 4 phr F-LIR exhibited the lowest tan δ value at 60 ◦C, indicating the lowest rolling resistance among all F-LIR-containing samples. Overall, the incorporation of 4 phr F-LIR effectively improved silica dispersion, weakened filler networking, and enhanced filler–rubber interfacial interactions, thereby achieving an improved balance between wet skid resistance and rolling resistance. | badcf3560e38b1c10a0e87bac08d110a368604d52325e03675f9d1b9d3853737 |
| PDF_PAGE:1 | Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR) were used to confirm the successful introduc- tion of silyl groups at the chain ends of liquid polyisoprene. The optimal loading of F-LIR in SSBR was evaluated through bound rubber content, dynamic mechanical analysis, and mechanical performance testing. The results demonstrated that F-LIR improved the tensile strength, modulus at 300% elongation, and bound rubber content of SSBR composites. | 28e31723dcfa12bc56a1d34176d57acb3008cad50181eadd00ce97a69fa6993c |
| PDF_PAGE:1 | The optimal loading of F-LIR in SSBR was evaluated through bound rubber content, dynamic mechanical analysis, and mechanical performance testing. The results demonstrated that F-LIR improved the tensile strength, modulus at 300% elongation, and bound rubber content of SSBR composites. These enhancements are attributed to the reaction between the silyl groups of F-LIR and surface hydroxyl groups of silica, together with the co-crosslinking interaction between F-LIR and SSBR. | 8ec877e2cf257f346d857d6a6eef7ded36d29236a4d5f1559497ec45118e3170 |
| PDF_PAGE:14 | The reactive F-LIR not only acted as a plasticizer but also participated in co-crosslinking with the matrix, reducing the Payne effect and improving bound rubber content, curing behavior, and mechanical properties. Vulcanizates containing 4 phr F-LIR exhibited the best overall performance, with optimal tensile strength, modulus, and interfacial reinforcement while maintaining a favorable balance between wet skid and rolling resistance. These results demonstrate that F-LIR is an effective multifunctional additive and a promising strategy for high-performance green tire materials. | 99ed3ae1225b5dd995f50267efc7cbb82a9fc903b5c30a6e33772b5603ef525b |
| PDF_PAGE:14 | The tanδ values at 0 ◦C and 60 ◦C are closely related to the wet skid resistance and rolling resistance of tire tread compounds, respectively. Higher tan δ values at 0 ◦C are favorable for improved wet skid resistance, whereas lower tan δ values at 60 ◦C correspond to lower rolling resistance. | 4239f4dac32b81bc01aafe3aaa7676652128b579f992048d276fb4ddd28ca238 |
| PDF_PAGE:7 | and the frequency was 10 Hz. For the strain sweep, the strain range was from 0.1% to 20% at 10 Hz and the temperature was 40 ◦C. The elastic modulus, loss modulus and tanδ were acquired through these two kinds of sweep. | 1047daab910366b736211e7723ebe3ab5dd2ddbd0bbae5d37b2b436424bfdfc1 |
| PDF_PAGE:16 | Effects of cashew nut shell liquid as a plasticizer on cure characteristics, processability, and mechanical properties of 50: 50 NR/EPDM blends: A comparison with paraffin oil. 2007, 106, 2696–2702. [CrossRef] 14. | cc195147ddce64dbba53f87449b6f0b2d349d7ac7c94fd32a4f65b1696637cbc |
