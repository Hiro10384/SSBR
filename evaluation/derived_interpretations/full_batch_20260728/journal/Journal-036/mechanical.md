---
schema_version: 1
visible_id: Journal-036
internal_id: ffe8a73f-8228-57bc-a64d-87f44954a8f6
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 4b4b90a1204ea5f8fd761d7d5795f7a03f3bbeeb1aad52e11b1f86f7d1e741bc
full_text_sha256: 2d637db39c10384c1e087f6c844fdee4f920f335182e1ee6d561db7441dd1b9d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-036 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-036
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过动态热机械分析、拉伸测试、动态流变学与生热实验评估了rGO-g-SiO2/SSBR复合材料的力学与动态性能。1.5%填料掺量的样品表现出最优的综合静态与动态力学特性，其拉伸强度、增强指数及玻璃态储能模量显著提升，同时0°C损耗因子升高而60°C损耗因子降低，生热量减少。强界面相互作用与优化的填料分散削弱了填料网络，限制了分子链运动并降低了动态滞后损失。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态热机械分析(DMTA) | 温度扫描（玻璃态至高弹态） | M05@PDF_PAGE:8, M07@PDF_PAGE:9 |
| 单轴拉伸测试 | 测定拉伸强度与断裂伸长率 | M03@PDF_PAGE:8, M04@PDF_PAGE:8, M12@PDF_PAGE:9 |
| 动态流变学测试 | 应变扫描评估Payne效应与弹性模量(G0) | M09@PDF_PAGE:8 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 0°C损耗因子变化 | 1.5%-rGO-g-SiO2/SSBR | +119.7% / +118.2% | % | 对比rGO/SiO2/SSBR与rGO-T/SiO2-K/SSBR | M01@PDF_PAGE:9, M07@PDF_PAGE:9 |
| 增强指数(RI)变化 | 1.5%-rGO-g-SiO2/SSBR | +168.7% / +138.4% | % | 对比rGO/SiO2/SSBR与rGO-T/SiO2-K/SSBR | M02@PDF_PAGE:8, M04@PDF_PAGE:8 |
| 拉伸强度变化 | 1.5%-rGO-g-SiO2/SSBR | +150.4% / +133.9% | % | 对比rGO/SiO2/SSBR与rGO-T/SiO2-K/SSBR | M03@PDF_PAGE:8, M06@PDF_PAGE:8 |
| 玻璃态储能模量(E0) | 1.5%-rGO-g-SiO2/SSBR | Highest | - | 高于rGO/SiO2/SSBR与rGO-T/SiO2-K/SSBR | M05@PDF_PAGE:8 |
| 弹性模量(G0)趋势 | Various SSBR composites | Decreases significantly | - | 达到临界应变时下降(Payne效应) | M09@PDF_PAGE:8 |

## 证据约束下的专业解释

- 强界面相互作用限制分子链运动，使玻璃化转变向高温移动，提高0°C下的tan δ值，作为湿抓地力改善的代理指标。 （M07@PDF_PAGE:9）
- 填料分散性改善及较弱的填料网络减少了应力集中区，降低了60°C下的动态滞后损失和生热量，从而提升抗滚动阻力性能。 （M06@PDF_PAGE:8, M07@PDF_PAGE:9, M08@PDF_PAGE:9, M11@PDF_PAGE:11）
- 增强的增强效率和静态力学性能源于填料-聚合物相互作用面积的增加以及优化的填料用量（1.5%）。 （M03@PDF_PAGE:8, M04@PDF_PAGE:8, M10@PDF_PAGE:11）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ值仅作为湿地抓地力和滚动阻力的代理指标，未进行直接轮胎性能测试。
- 结合能(Ebinding)、自由体积分数(FFV)和橡胶加工分析仪(RPA)的具体定量数据引用自补充材料，正文中未明确列出。
- 引用分子动力学(MSD)模拟预测来支持实验观察，但提供的证据中缺乏详细的数值相关性。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | In fact, it is well known that the loss factor (tan δ) values at 0 and 60°C can be used to separately evaluate the wet skid resistance and rolling resistance of tire rub- ber materials.[34] The higher value at 0°C and the lower value at 60°C for tan δ represents a better performance for wet-skid resistance and rolling resistance, which are the key factors for manufacturing rubber tires. Here, 1.5%-rGO-g-SiO2/SSBR shows promising data, with the loss factor increasing by 119.7% and 118.2% at 0°C and decreasing by 21.9% and 20.0% at 60°C, respectively, com- pared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, as shown in Figure 9B,D. | ccb787d07365992429dacd8b1b678254196054af0c2bf30e4e069adf5c6a3586 |
| PDF_PAGE:8 | The reinforcing index[6] (RI, modulus at 100% divided by the modulus at 300%) was used to directly reflect the reinforcing ability of the fillers in the rubber matrix, and the results are shown in Figure 8C. Similarly, the RI for rGO-g-SiO2/SSBR is higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. Additionally, the RI for 1.5%- rGO-g-SiO2/SSBR is determined to be 168.7% and 138.4% higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, respectively. | 4633407357dddb1a41e7c8f749b176c5f3f1d481b2a9a67005d5c4c8af5fa96c |
| PDF_PAGE:8 | As shown in Figure 8B, the tensile strength of x-rGO-g-SiO2/SSBR is enhanced due to the improvement in dispersion and the increase in the interactional area between the fillers and polymer. The tensile strength results are also in agreement with the Ebinding and FFV data given in Table S1. Especially for 1.5%-rGO-g-SiO2/ SSBR, the tensile strength is separately increased by 150.4% and 133.9% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. | eb4c8756d500d6a9597cfb8bbeb449dbad2a72b9c856a92b13776d93ac75abad |
| PDF_PAGE:8 | Additionally, the RI for 1.5%- rGO-g-SiO2/SSBR is determined to be 168.7% and 138.4% higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, respectively. The tensile strength and RI results indicate that rGO-g-SiO2 improves the reinforcing effi- ciency of fillers and increases the mechanical properties. Among the SSBR composites, the 1.5%-rGO-g-SiO2/SSBR possesses the optimal static mechanical properties. | 53febf4e352b8ccf4c6ae5968256fc41e857671853db82c6131f98de05a949ce |
| PDF_PAGE:8 | The influence of different fillers on the dynamic mechanical properties of the rGO/SiO2/SSBR, rGO-T/ SiO2-K/SSBR and x-rGO-g-SiO2/SSBR was studied by dynamic mechanical thermal analysis (DMTA). As shown in Figure 9A,C, the storage modulus (E0) decreases with increasing temperature since the molecular chains turn from a glassy state into a rubbery state. The move- ment of molecular chains is highly restricted on the filler surface, which has an intensified effect on the dynamic behavior.[33] The E0 for x-rGO-g-SiO2/SSBR shows a higher value than that for rGO/SiO2/SSBR and rGO-T/ SiO2-K/SSBR in the glassy region, and the highest E0 is obtained for 1.5%-rGO-g-SiO2/SSBR. | 7b6f525ebca73dc9eb9a94f5a25cbb951b2c53662039724bb647739231b8329d |
| PDF_PAGE:8 | The tensile strength results are also in agreement with the Ebinding and FFV data given in Table S1. Especially for 1.5%-rGO-g-SiO2/ SSBR, the tensile strength is separately increased by 150.4% and 133.9% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. On the one hand, rGO-g-SiO2 improves the dispersion of fillers in the SSBR matrix and a weaker filler-filler network is obtained, as characterized by RPA, which reduces the regions of stress concentration. | b0f8b4af572d1bb8e6a29a16b4c6c3838b49a0e1d22b572f5360a718806cecee |
| PDF_PAGE:9 | Here, 1.5%-rGO-g-SiO2/SSBR shows promising data, with the loss factor increasing by 119.7% and 118.2% at 0°C and decreasing by 21.9% and 20.0% at 60°C, respectively, com- pared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, as shown in Figure 9B,D. These results can be explained by the strong interfacial interaction limiting the movement of molecular chains that promotes the glass transition temperature toward a higher tempera- ture, which increases the value of tan δ at 0°C.[35] Mean- while, the positive dispersion of rGO-g-SiO2 in the SSBR matrix prevents the aggregation of rGO and SiO2, which reduces the dynamic hysteresis loss at 60°C.[23] The activ- ity of the molecular chains verifies the prediction based on the MSD in Data S4.3. | 58e66398a928b02c5f1771fc02d1ec9acc7d5da5445899fe907076bf640ebe1d |
| PDF_PAGE:9 | As a proof of the concept, the interfacial interaction and the dynamic mechanical properties of rubber com- posites were also investigated by a heat build-up experi- ment, in which heat is mainly generated by filler-filler friction.[36] As shown in Figure 10A, the x-rGO-g-SiO2/ SSBR shows a lower heat build-up. The heat build-up for 1.5%-rGO-g-SiO2/SSBR is decreased by 28.9% and 19.7% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2- K/SSBR, respectively. | f1f08cce8e2ef66188f5ae3a841c7e224c92caa67e433aeaaffb00fa40c6c77c |
| PDF_PAGE:8 | Figure 7 shows the dynamic rheological properties of var- ious SSBR composites, which were applied to examine the filler-filler network in the SSBR matrix. The value of the elasticity modulus (G0) significantly decreases when the strain reaches a certain value. This phenomenon is called the “Payne effect,” which is due to the destruction of the filler-filler network and the release of trapped and caged molecular chains.[32] | 25628d1a4bf6aaac70c390edc3a10c99f2141fcb210d1c299b233d3ff582e8e2 |
| PDF_PAGE:11 | Furthermore, the 1.5%-rGO-g-SiO2/ SSBR composite shows optimal comprehensive proper- ties. The tensile strength and thermal conductivity of 1.5%-rGO-g-SiO2/SSBR are enhanced by 168.7% and 114.0%, respectively. This composite also shows better wet-skid resistance, wear resistance and thermal con- ductivity properties. | 1699d006fdaa93a594da351fe5a8b61feddfc776954bbf78a9facc66eac853c9 |
| PDF_PAGE:11 | These results are attributed to a diminished filler-filler network and stronger filler-rubber interfacial interaction in rGO-g- SiO2/SSBR, which is consistent with the MD simula- tion predictions. Furthermore, the 1.5%-rGO-g-SiO2/ SSBR composite shows optimal comprehensive proper- ties. The tensile strength and thermal conductivity of 1.5%-rGO-g-SiO2/SSBR are enhanced by 168.7% and 114.0%, respectively. | 9fae31f47258c7f7b1c074958b0734a3aee333c08f5cf26367d88768f9beb07b |
| PDF_PAGE:9 | FIGURE 8 (A) Stress–strain curves for solution polymerized styrene butadiene rubber (SSBR) composites; (B) tensile strength and elongation at break for SSBR composites; (C) modulus and RI for SSBR composites | a2370a8e6d771cafb408ed01b17ac57a22abfa0693305bd1eb866d8fdac33791 |
