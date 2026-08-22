---
schema_version: 1
visible_id: Journal-069
internal_id: 737f572d-6622-59e4-98fc-866b36c081ed
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 03d3ba2fb158d54767b44ce249500262bf9f5b29578124e631b4ce602ce796f0
full_text_sha256: 6f8c34a4b2d2f5de8e3983ec45cbb068af807fe0fe5f469088b7a7db8fd0ceb8
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 2
---
# Journal-069 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-069
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本研究采用分子动力学（MD）模拟探究温度对含3-巯基丙酸链内改性丁苯橡胶（SBR）与白炭黑复合材料界面结合特性的影响。前期研究表明引入极性基团可增强填料-橡胶相互作用并改善分散性，最佳改性剂含量为14.2 wt%。MD模拟被用于直观追踪氢键演化并预测热条件下的宏观力学响应。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 分子动力学模拟 | 温度依赖性分析含3-巯基丙酸改性剂的白炭黑/SSBR复合材料体系 | M01@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 最佳改性剂含量（界面结合与分散） | Previous study | 14.2 | wt% | 对应最强界面相互作用与最佳白炭黑分散 | M02@PDF_PAGE:1 |
| 界面玻璃层形成 | - | - | - | 强相互作用下形成，其厚度决定应力传递与力学性能 | M02@PDF_PAGE:1 |

## 证据约束下的专业解释

- 相较于依赖间接信息的实验手段，MD模拟能够直接提供氢键的类型、数量及其随温度、压力或时间的演化规律，从而更直观地揭示界面结合机制。 （M01@PDF_PAGE:2）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 提供的文本仅为引言与背景部分，未包含具体的模拟力场参数、温度梯度设置、边界条件及定量力学输出数据。
- 仅提及前期研究结果，缺乏本模拟工作的具体数值验证或对比。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | that aﬀects the microstructures and macroscopic properties, especially for some high-polarity materials.14,15 Many studies have indicated that the eﬀect of temperature on cavity size,16 Molecular dynamics (MD) simulation based on force elds has been demonstrated to be an eﬀective tool for analyzing microstructures and predicting the macroscopic properties of polymers and their nanocomposites.27–29 In the eld of MD simulation, great progress has been made on research about the interfacial characteristics of polymers lled with silica, gra- phene or carbon nanotubes.30–33 One of the studied factors is the eﬀect that the surface chemistry of the ller has on the inter- facial properties of nanocomposites. The temperature depen- dence of the polymer properties has also been studied extensively via MD simulation, and some examples are as follows: structural properties and chain conguration of poly- ethylene,34 thermal conductivity of cross-linked epoxies,35 pol- yglutamine aggregation,36 and the bulk modulus of polyisoprene,37 etc. Most of the early MD simulation studies focused on the temperature dependence of pure polymers, and the temperature dependence of polymer nanocomposites was rarely reported. In addition, MD simulation has unique advantages in the study of hydrogen bonds. Compared with experimental methods with which the information on hydrogen bonds is indirect, MD simulation can intuitively give the type, number and evolution of hydrogen bonds as a function of temperature, pressure or time.29,38 In this study, in-chain modied SBR models with various modier (3-mercaptopropionic acid) content were rst con- structed. Then, the eﬀect of temperature on the interfacial bonding characteristics of silica/SSBR composites was Table 1 Simulated unit contents of SBR an | debd0d97790097aad357fe68a3baf341651b6c79f1008cd99a186c84db3ef471 |
| PDF_PAGE:1 | Our previous studies also revealed that the in-chain modication of SSBR using 3-mercaptopropionic acid can improve wet skid resistance while reduce rolling resis- tance.5,11 It is well known that interfacial bonding strength between ller and rubber and ller dispersion are two major factors that inuence the nal properties of composites. Previous studies have veried that a glass layer in a polymer– nanosheet interface can form as long as the strong interfacial interactions are strong, and the thickness of the glass layer determines the stress transfer and mechanical properties.12,13 It is based on the perspective of these interactions and ller dispersion that the introduction of polar groups was found to improve the polarity of SSBR, enhancing the interfacial bonding strength between the silica, a polar ller and SSBR and improving silica dispersion in our previous work.5 Additionally, we found that there was an optimum modier content (14.2 wt%) at which the silica/SBR composite had the strongest interfacial interactions and the best silica dispersion.11 | f5c98bc2929ad47a404473239943ec2419b2f0bc369f0fdbf149bab1c1a96848 |
