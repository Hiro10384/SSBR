---
schema_version: 1
visible_id: Journal-008
internal_id: 6a29a230-7160-5944-a514-9749cebb18dd
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 2844b7b3706927466bb4e53fa4849d80d3d44ce6cd12e6dfa17118bdbd5a9e72
full_text_sha256: 559805bbd868b1ccf4fb60e597922b46de29b39ecb10a9dd7f02d854598004f5
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-008 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-008
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

采用差示扫描量热法(DSC)测定了纯橡胶与二氧化硅共凝聚橡胶的玻璃化转变温度(Tg)。添加二氧化硅后，Tg从-38.5°C升高至-36.7°C，增幅约2°C，表明界面键合增强和交联网络扩展限制了链段运动。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法(DSC) | STARe系统DSC仪，样品3-6 mg，氮气氛围，-80至40°C以10°C/min升温。Tg定义为比热容(Cp)台阶的拐点。 | D01@PDF_PAGE:4, D04@PDF_PAGE:7 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| DSC 玻璃化转变温度（Tg） | A- SSBR-1 | -38.5 | °C | 原文明确报告值 | D02@PDF_PAGE:7 |
| DSC 玻璃化转变温度（Tg） | SiO2/A-SSBR-1 | -36.7 | °C | 原文明确报告值 | D02@PDF_PAGE:7 |
| 加填料后的 Tg 增量 | - | ~2 | °C | 采用原文表述，未自行计算差值 | D05@PDF_PAGE:7 |

## 证据约束下的专业解释

- Tg的升高部分归因于SiO2/A-SSBR-1强化的界面键合，部分归因于反应性eSi(OCH3)3基团间形成的扩展交联网络，共同降低了聚合物链段的滑移和运动阻力。 （D03@PDF_PAGE:8）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 仅使用单次加热扫描，未记录冷却或二次加热循环以评估热历史或物理老化影响。
- 仅评估了一种填充橡胶体系(SiO2/A-SSBR-1)的Tg偏移，未比较其他端基功能化程度或填料含量的影响。
- DSC测得的Tg反映宏观链段运动，可能与局部填料界面处的受限动力学存在尺度差异。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | The curves for samples (3-6 mg) were obtained by heating sample from -80 to 40 °C at a rate of 10 °C/min under nitrogen atmo- sphere. Appearing as a step in the baseline or heat capacity (Cp), the Tg could be calculated by either the half height of the Cp step, the onset of the transition obtained by extrapolating the tangent of the inﬂection point to the initial baseline, the inﬂection point of the step, or the 1/2 DCp between the baselines. In our case, Tg was estimated by the inﬂection point of the step. | 3ba69af915682e17048963dba85386c9697ed88dd2aca49b7ba4a7c1d338f9fc |
| PDF_PAGE:7 | DSC curves of SiO2/A-SSBR-1 co-coagulated rubber and A-SSBR- 1 pure rubber are shown in Fig. A single transition in the tem- perature range from -50 °C to -30 °C with Tg at -38.5 °C for A- SSBR-1 and that with Tg at -36.7 °C for SiO2/A-SSBR-1 are observed, i.e. | a8167e9049e429b01539ccd83297f4d36e8efc1373f0edd3de3f1429c853f8f1 |
| PDF_PAGE:8 | Fig. 6. DSC curves of A-SSBR-1 pure rubber and SiO2/A-SSBR-1 co-coagulated rubber. Table 5 Bound rubber contents of rubber compounds. Sample no. 1# rubber compound 2# rubber compound 3# rubber compound Bound rubber 14.69 59.52 48.95 content (%) | e9281206b027a360015e7eae68cea08be79115e49ee52b7ee737e88cbb3e3cb1 |
| PDF_PAGE:7 | Table 4 Silicon element contents of SSBR and A-SSBR. Sample no. SSBR A-SSBR-1 A-SSBR-2 Initial mass of sample (g) 0.1500 0.1500 0.1500 Mass of sample after heated (g) 0.0001 0.0006 0.0006 Mass fraction of silicon element 6.41 48.08 46.58 displayed in EDS (%) 6.41 × 10-6 2.88 × 10-4 2.79 × 10-4 Mass of silicon element in sample (g) From the above three characterization results, the accurate structural information can be obtained. The conclusion that A-SSBR is indeed terminated by eSie(OCH3)3 groups is drawn, demon- strating that alkoxysilane functionalizations on the ends of macromolecular chains are achieved. 3.2. Processability interaction among silica particles induced by the fewer silanol groups [6] after end-group functionalization, the lower viscosity values of 2# and 3# rubbers are exhibited, which manifest the better processability than 1# rubber. In neg curves, the non-Newtonian index values of 2# and 3# rubbers decrease signiﬁcantly when the shear rate increases, manifested as the non-Newtonian behavior. This may be caused by 2# and 3# rubbers’ strong ﬁller-polymer interaction, which also results in good ﬁller dispersion [44], besides may be caused by the diversiﬁed conformation of rubber macromolecules in the ﬂow process. 3.3. Filler-polymer interaction 3.3.1. Effect of macromolecular chain terminals passivated by silica particles on Tg DSC curves of SiO2/A-SSBR-1 co-coagulated rubber and A-SSBR- 1 pure rubber are shown in Fig. 6. A single transition in the tem- perature range from -50 °C to -30 °C with Tg at -38.5 °C for A- SSBR-1 and that with Tg at -36.7 °C for SiO2/A-SSBR-1 are observed, i.e. an increment of nearly 2 °C after adding silica to rubber. This may be partly caused by SiO2/A-SSBR-1’s strengthened interfacial bonding, and partly by an extended cr | d2ac3ed752cdb3590505501168090435bafa0fce458655eb80d9870df73603f9 |
| PDF_PAGE:7 | an increment of nearly 2 °C after adding silica to rubber. This may be partly caused by SiO2/A-SSBR-1’s strengthened interfacial bonding, and partly by an extended crosslinked network among reactive eSi(OCH3)3 groups [45]. It enables the increased resistance to the slippage and motion of polymer segments [46], the decrease of chain mobility [47], and the enhancement of Tg. | 2ffd9d929bb9696e2a74b76507ff2265a129628be31f8e38b27e1dce4267253d |
| PDF_PAGE:4 | Differential scanning calorimetry (DSC) The determination of glass-transition temperature (Tg) to assess the interfacial bonding was carried out on a STARe system differ- ential scanning calorimeter (Mettler-Toledo, Switzerland). The curves for samples (3-6 mg) were obtained by heating sample from -80 to 40 °C at a rate of 10 °C/min under nitrogen atmo- sphere. | c9be0f958dc04ed7e7965034acedfb0c999f10ee5a7cc9fbb2e9672c56d3feee |
| PDF_PAGE:8 | 3.3.3. Crosslink density To further study the ﬁller-polymer interaction, the data of 1H NMR relaxation parameters measured by a NMR crosslink density analyzer are listed in Table 6. 1H NMR relaxation is produced by intermolecular and intramolecular magnetized-dipole interaction [49]. When the testing temperature is above Tg, the intermolecular dipole interaction can be neglected and hence the main part is intramolecular dipole interaction, which is affected by surround- ings and can reﬂect molecular activity ability. Signal decay data and molecular weight between crosslinking points (Mc) are analyzed according to a Gaussian-exponential function [50] and a formula reported by Kuhn [51], respectively. Also from Table 6, the highest A(Mc) values and lowest A(T2) values of 2# rubber are exhibited; the second is 3# and the last is 1#. It demonstrates that the larger amount of chemical bonding derived from condensation reaction between silica and function- alized polymer corresponds to the larger crosslinking point amount and the lower mobile fraction. It is proved that the free movement of the molecular chain ends is restrained after the macromolecular chains’ end-group functionalization and condensation reaction with silica. Furthermore, the result of the lowest Mc values for 2# rubber also implies its densest chemical crosslinking and strongest interfacial bonding between silica and A-SSBR. This is in accordance with the data of bound rubber content and S. J. Park [52] ’s inves- tigation reporting that the organic functional groups on the silica surface make an increase of the adhesion at interfaces between silica and rubber matrix, resulting in improved crosslink density. | 1be7fbf8efe450d0a13dbb23029d2e281bb398dfc8daa167b4ba4de3ff98099c |
| PDF_PAGE:7 | Effect of macromolecular chain terminals passivated by silica particles on Tg | a1c52f66dc35c7d54b1e1f54c60bf621e04e9cd7791b66fe0bf0ebac52b113b4 |
