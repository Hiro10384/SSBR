---
schema_version: 1
visible_id: Journal-020
internal_id: fd8281a3-79a9-5561-ac62-08503f46282f
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: fa035eccbdbe01de37dbb21db776ca33db5082cb54e098cf810bf504aa3ca866
full_text_sha256: 1b424fda2054c0696439d81402dff166e46612afbacb1178979fb093e08d0e84
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-020 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-020
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文研究了烷硫醇改性氧化石墨烯（CxGO）填充溶液聚合丁苯橡胶（SSBR）复合材料的静态与动态力学性能。结果表明，随着填料负载量增加，拉伸强度提升，C18GO/SSBR复合材料表现出最高的拉伸强度，但断裂伸长率在3 phr时下降。动态热机械分析显示，CxGO的引入降低了60 °C下的tan δ值，表明滚动阻力降低，且tan δmax基本保持不变。长链烷硫醇修饰增强了填料-橡胶相互作用和分散性，提升了整体力学与动态性能。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态拉伸测试 | 应变率 500 mm min−1，填料负载量变化 | M01@PDF_PAGE:6 |
| 动态热机械分析 (DMTA) | 测定损耗因子 (tan δ) 随温度变化及 60 °C 下的 tan δ 值 | M04@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | C18GO/SSBR | - | - | 所有复合材料中最高，随填料负载量增加而提高 | M01@PDF_PAGE:6 |
| 断裂伸长率 | C7GO/SSBR, C18GO/SSBR | - | - | 在 3 phr 填料负载量下较 GO/SSBR 体系下降 | M02@PDF_PAGE:6, M06@PDF_PAGE:6 |
| tan δmax | - | - | - | 几乎保持恒定 | M03@PDF_PAGE:5 |
| tan δ (60 °C) | CxGO/SSBR | - | - | 低于 GO/SSBR 复合材料 | M05@PDF_PAGE:6 |

## 证据约束下的专业解释

- 长链烷硫醇修饰显著提高了物理交联密度和填料-橡胶相互作用，导致断裂伸长率下降，同时改善了分散性并降低了滚动阻力（以 60 °C 下的 tan δ 作为经验代理指标）。 （M05@PDF_PAGE:6, M06@PDF_PAGE:6, M11@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ 在 60 °C 的值仅为滚动阻力的经验代理指标，未提供直接轮胎测试数据
- 表 S5 中的具体数值未在正文中列出，仅引用参考
- MD 模拟结果未在力学部分详细展开
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Typical stress-strain curves of SSBR composites containing 3 phr ﬁller were obtained by using an electrical tensile instrument with a strain rate of 500 mm min−1, as shown in Fig. The tensile strengths and the elongation at break of SSBR composites with various ﬁller loadings were presented in Fig. The tensile strengths for all compo- sites improved with increasing the ﬁller loading, and the C18GO/SSBR composite showed the highest tensile strength. | f199811f7a9765a66a464ce2e9adb96b2fe800fd4609624fb96e9af8c9d14905 |
| PDF_PAGE:6 | The results of tensile strengths were in agreement with the results of Ebinding. However, the elongation at break of C18GO/SSBR composite was the lowest. In ad- dition, compared with GO/SSBR composites where the elongation at break increased with increasing the ﬁller loading, the elongations at break of C7GO/SSBR and C18GO/SSBR composites declined at a ﬁller loading of 3 phr. | 9f937e4fe55799e3a78e95fb6aa69738853ff09b93f87de878f6d2ae24191cd5 |
| PDF_PAGE:5 | The temperature dependence of loss factor (tan δ) for the composites containing 3 phr ﬁller is shown in Fig. Tg determined at the maximum tan δ (tan δmax) and tan δ at 60 °C are listed in Table S5. Tg was almost constant, indicating that the ad- dition of GO or CxGO has no impact on the relaxation of chain | 619943885de2bd92f7250a9335f181b8394fbb2f54e5eb351fe18e32810a5650 |
| PDF_PAGE:5 | We determined the dynamic mechanical properties of SSBR com- posites by DMTA measurements. The temperature dependence of loss factor (tan δ) for the composites containing 3 phr ﬁller is shown in Fig. Tg determined at the maximum tan δ (tan δmax) and tan δ at 60 °C are listed in Table S5. | 94b4e1349b5df4c547214155f277fff7be4a29150830a43953bb2b9191ffa6f2 |
| PDF_PAGE:6 | Empirically, the rolling resistance is described by tan δ at a high temperature (60 °C) [2]. As shown in Table S5, CxGO/SSBR composites have a lower value of tan δ at 60 °C com- pared with GO/SSBR composites. The long chain length of the grafted alkanethiol indicated low rolling resistance. | 4ebff7478fe763b01a201c650c2177d8933b92b6cfce90914917da984886ddb8 |
| PDF_PAGE:6 | In ad- dition, compared with GO/SSBR composites where the elongation at break increased with increasing the ﬁller loading, the elongations at break of C7GO/SSBR and C18GO/SSBR composites declined at a ﬁller loading of 3 phr. A possible reason for the decline was the signiﬁcantly high physical crosslinking density for CxGO/SSBR composites with the loading of 3 phr CxGO. | 2a38942809ce64399fb6303dd3d636fb47baa0c9137bc6f87722727fd19a31e5 |
| PDF_PAGE:1 | Results showed that the 1-heptanethiol-modiﬁed GO (C7GO)/SSBR composite had the smallest fractional free volume and the least mobility of the polymer chains. Moreover, the 1-octadecanethiol-modiﬁed GO (C18GO)/SSBR composite displayed the largest binding energy (Ebinding). Thermal stability, gas barrier, dynamic, and static mechanical properties were improved by introducing CxGO. | ed215013368c84a79c1afda07a02ee0ab32291a0e53530c8cc5903368ce769b3 |
| PDF_PAGE:5 | In this section, we investigated the eﬀect of alkanethiol-modiﬁed GO on gas barrier and the dynamic and static mechanical properties of the composites. GO sheet has a large speciﬁc surface area and is par- ticularly eﬀective in improving the gas barrier properties of rubber materials by the forming of tortuous paths in rubber matrix [31]. 6 shows the gas permeabilities of neat SSBR and SSBR composites with the loading of 3 phr GO or CxGO. | eebbfbc135ac06f4340385cb857ce9259d016fb489b8314a1f16680a85544c95 |
| PDF_PAGE:2 | For in- stance, long aliphatic amine groups improve GO dispersion in organic solvents [18]. Besides, GO is capable of generating free radicals upon heating so that GO can in situ induced crosslinking and reinforcement of SBR by the fotmation of chemical bonds between GO and SBR [19]. This method can obtain better mechanical properties of SBR than SBR crosslinked with conventional sulfur. | c4befe4221c595ee249219ba40b061a009c2e94b1fc81df03abb3f597bff0ca9 |
| PDF_PAGE:6 | Meanwhile, the Ebinding value was large, and ﬁller dispersion was ex- cellent in the C18GO/SSBR composite. The resulting performance in- dicated the C18GO/SSBR composite has the best overall performances including thermal stability, gas barrier, dynamic mechanical properties, | 8214c6375440b2f37b40619533210c90bc203279cede5aba6f0c5b2440820934 |
| PDF_PAGE:6 | Therefore, the decrease of tan δmax was attributed to the improvement of ﬁller–rubber interactions. In the tire industry, the rolling resistance that characterizes the heat build-up of tires in op- eration is an important parameter. Empirically, the rolling resistance is described by tan δ at a high temperature (60 °C) [2]. | 32221eb9f19c9930721cfd183c59aae651f851ce42b54cdbd383370c3e1aaa00 |
| PDF_PAGE:1 | Thermal stability, gas barrier, dynamic, and static mechanical properties were improved by introducing CxGO. The long chain length of CxGO indicated that the composites had good performance. We believe that these results provide a basis for the design and fabrication of high-performance GO/SSBR composites. | a3d4b2abce5c27e0eecbea45c2044a2c6606c7d4dfe53b755328fb7f0fc40073 |
