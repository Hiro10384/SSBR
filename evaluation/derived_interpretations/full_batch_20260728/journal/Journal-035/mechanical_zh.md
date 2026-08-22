---
schema_version: 1
visible_id: Journal-035
internal_id: a10b5deb-5396-5156-a7e3-cfd65783f1aa
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 010f3ee55bec4a3e56e034f8c494dd25d19800ac28b52499bc1d744516568849
full_text_sha256: 813bec91825919e2ef584d6926142a8b0fc027a0798f66e6e9acd7703873939c
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-035 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-035
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过DMA温度扫描与应变扫描、拉伸测试及磨耗测试评估了SSBR/CB/TGDY复合材料的力学性能。TGDY的加入显著降低了60°C下的tan δ（较SSBR-40CB和SSBR-40CB-1GO分别降低8.3%和16.5%），削弱了Payne效应，并提高了300%定伸应力与耐磨性（提升14%）。这些变化归因于TGDY促进交联密度增加及改善炭黑分散，从而降低滞后损失并优化综合力学表现。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态机械分析(DMA)应变扫描 | 拉伸模式，记录储能模量(E′)与损耗因子随形变的变化 | M05@PDF_PAGE:4 |
| 静态力学性能测试 | 测定300%定伸应力、断裂伸长率、撕裂强度、回弹弹性、硬度与磨耗阻力 | M04@PDF_PAGE:6, M06@PDF_PAGE:6, M08@PDF_PAGE:6, M11@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 60 °C下tan δ相对变化 | SSBR-40CB-1TGDY | decreased by 8.3% | % | 较SSBR-40CB降低8.3%，较SSBR-40CB-1GO降低16.5% | M01@PDF_PAGE:6, M03@PDF_PAGE:6 |
| 低形变(约1%)下储能模量(E′)与Payne效应(ΔE′) | SSBR-40CB-1GO / SSBR-40CB-1TGDY | - | - | SSBR-40CB-1GO的E′最高且Payne效应最明显；SSBR-40CB-1TGDY的E′显著降低且Payne效应减弱 | M02@PDF_PAGE:5, M07@PDF_PAGE:5, M10@PDF_PAGE:6, M12@PDF_PAGE:5 |
| 300%定伸应力 | SSBR-40CB-1TGDY / SSBR-40CB-1GO | - | - | SSBR-40CB-1TGDY最高，SSBR-40CB-1GO最低 | M04@PDF_PAGE:6, M08@PDF_PAGE:6, M11@PDF_PAGE:6 |
| 断裂伸长率 | SSBR-40CB-1GO / SSBR-40CB-1TGDY | - | - | SSBR-40CB-1GO最高；添加TGDY后断裂伸长率显著降低 | M04@PDF_PAGE:6, M08@PDF_PAGE:6, M11@PDF_PAGE:6 |
| 磨耗阻力改善幅度 | SSBR-40CB-1TGDY | 14 | % | 相比未加TGDY体系提升14% | M06@PDF_PAGE:6, M09@PDF_PAGE:6 |

## 证据约束下的专业解释

- 60 °C下tan δ降低表明滚动阻力更低，该指标为轮胎实际滚动阻力的代理参数。 （M03@PDF_PAGE:6）
- SSBR-40CB-1TGDY在任意形变下损耗因子最小，表明填料分散最佳，减少了因填料网络破坏与重建产生的滞后损失。 （M12@PDF_PAGE:5）
- 交联密度增强与炭黑分散改善共同对CB填充SSBR/TGDY纳米复合材料的力学性能产生显著影响。 （M03@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- DMA测得的tan δ仅为滚动阻力的代理指标，未提供直接轮胎测试数据。
- 多项关键力学数值（如300%定伸应力、断裂伸长率、硬度、磨耗体积）仅引用图表(Fig. 6b, Table S3, Fig. S8)，文本中未列出具体数字。
- 未填充SSBR及单组分改性样品的对比数据仅提及趋势，缺乏详细量化结果。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | The dynamic mechanical properties of the three kinds of vulcanizates were measured by DMA temperature sweep. The tan δ - T curve was shown in Fig. It can be seen that the tan δ value of the SSBR-40CB- 1TGDY was lower than that of the other two systems around 60 ◦C, where the tan δ value was decreased by 8.3% and 16.5%, compared with that of the SSBR-40CB and the SSBR-40CB-1GO. | b9cae17afdf0d2c6921786e07bcfcab0f471275fabd8e4b7d492eb40453855d4 |
| PDF_PAGE:5 | The influencing factors of Payne effect have been widely studied during past years [43–45]. 5a showed the variation of the storage modulus (E′) of the SSBR-40CB, SSBR-40CB-1GO, and SSBR-40CB-1TGDY nanocomposites with the in­ crease of the deformation. The E′ value of SSBR-40CB-1GO nano­ composite was the highest under low deformation (ca.1%), and the Payne effect, which was marked with ΔE’, was more obvious compared with other samples. | 9285949bee0ad6c96fec22acc0383bebcb30da50f5ef0ee141b30d95e59ea9f1 |
| PDF_PAGE:6 | It can be seen that the tan δ value of the SSBR-40CB- 1TGDY was lower than that of the other two systems around 60 ◦C, where the tan δ value was decreased by 8.3% and 16.5%, compared with that of the SSBR-40CB and the SSBR-40CB-1GO. It can be induced that the SSBR-40CB-1TGDY had lower rolling resistance than the others. The enhancement of the cross-linking density and the improvement of CB dispersion combined to exert significant impacts on the mechanical properties of CB filled SSBR/TGDY nanocomposites. | 8c40e1407bd334ed77d83a3e739da46dff50fab0deef88829a4dab374c8b7f0b |
| PDF_PAGE:6 | 6b that the 300% modulus of the SSBR-40CB-1TGDY was the highest, while that of the SSBR-40CB-1GO was the lowest. However, the elongation at the break of the SSBR-40CB-1GO was the highest. Although there was no significant difference in the tensile strength of the composites before/ after adding TGDY, the elongation at break was significantly reduced. | 6af0d9b6a972f8552855ab7289fbd983e336429629411ac56f17f5864c0a8196 |
| PDF_PAGE:4 | Mechanical properties analysis Dynamic mechanical analysis (DMA) was carried out on an Eplexor 500 N dynamic measurement system (GABO Qualimeter, Germany) in tension mode. The temperature sweeps were in the range from −90 to 120 ◦C with a heating rate of 2 K/min and a constant frequency of 10 Hz. The strain sweeps were conducted with Eplexor 500 N dynamic mea­ surement system in tension mode. | 99ba00303318666678aa489692122264e1bcc2b859f04de194724371a7c855da |
| PDF_PAGE:6 | As seen in Table S3, the addition of TGDY had little effect on the tear strength and rebound resilience of the SSBR composites, but it improved its hardness and abrasion resistance. Especially, the improvements of the abrasion resistance of the SSBR-40CB-1TGDY composite was 14%. In addition, the 300% modulus and the elongation at break of the unfilled SSBR, SSBR-1GO, and SSBR-1TGDY composites (Fig. | 5abf78d738931009e81e085097d225db72f42c8b4c2d1c6cc737598c5f403e1f |
| PDF_PAGE:5 | 5a showed the variation of the storage modulus (E′) of the SSBR-40CB, SSBR-40CB-1GO, and SSBR-40CB-1TGDY nanocomposites with the in­ crease of the deformation. The E′ value of SSBR-40CB-1GO nano­ composite was the highest under low deformation (ca.1%), and the Payne effect, which was marked with ΔE’, was more obvious compared with other samples. The above results clearly confirmed that the CB network degree was the strongest in this system. | 927dfe6f0870e63e035fab376ff8e312298c8e8c1b5377ed5dea2a692a34c83e |
| PDF_PAGE:6 | 6 and Table S3 showed the mechanical properties of the SSBR-40CB, SSBR-40CB-1GO, and SSBR-40CB-1TGDY composites. It can be seen from Fig. 6b that the 300% modulus of the SSBR-40CB-1TGDY was the highest, while that of the SSBR-40CB-1GO was the lowest. | cb93edf47ac891d98ab00d34c33c93a541d98fe9475a098f8ea83dd2dd3d3a36 |
| PDF_PAGE:6 | Especially, the improvements of the abrasion resistance of the SSBR-40CB-1TGDY composite was 14%. In addition, the 300% modulus and the elongation at break of the unfilled SSBR, SSBR-1GO, and SSBR-1TGDY composites (Fig. S8), exhibited a similar tendency to the results in Fig. | 0a268a262d1e0ab50f9442e40a51cfde6f80f74a48fbd5a24d2c11d0d24d0716 |
| PDF_PAGE:6 | Relationship between storage modulus (a), loss factor (b), and dynamic strain with DMA strain sweep of SSBR-40CB, SSBR-40CB-1GO and SSBR-40CB-1TGDY vulcanizates. (c) Relationship between loss factor and temperature with DMA temperature sweep for the same samples. Inset: ΔE′ of SSBR-40CB, SSBR-40CB-1GO and SSBR-40CB-1TGDY vulcanizates. | b0a435857c9218461a5c2b4ecefc1e7cfea96bde2fd5b82e4196930302b7b38b |
| PDF_PAGE:6 | Stress-strain curves (a) and 300% modulus and elongation at break (b) of SSBR-40CB, SSBR-40CB-1GO and SSBR-40CB-1TGDY. | 60cfd5c14d80bbfbb0fea730024b520e95295cb6c4a46a7e22dfd3e6d2905409 |
| PDF_PAGE:5 | However, the E′ value of SSBR-40CB-1TGDY nanocomposite was significantly reduced, accompanied by a weakened Payne effect, indicating that the TGDY was helpful in enhancing the dispersion effect of CB in the SSBR matrix. 5b showed that the loss factor of SSBR-40CB-1TGDY was the smallest under any deformation. On one hand, the filler dispersion was the best under this condition, and it reduced the hysteresis loss, arising from the destruction and rebuilding of the filler network [46]. | 4e661c3fd89517aae64d98335e50ba31d02fbd4424d3a3e931db480c2bd11b93 |
