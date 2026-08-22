---
schema_version: 1
visible_id: Journal-049
internal_id: a524ae50-0423-5be6-aba2-e49db3bd8021
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: ef860abaabd6ef4ddf3f21a451dbb690f781c5e0730d13d82bbe7593ad67f336
full_text_sha256: 5149250c688310b22585d7ebd59e88a83d3e4f8348245c157dd5bd7e3315e6dd
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-049 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-049
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过无溶剂机械捏合与溶液法对SSBR进行离子功能化，改性后的SSBR在硫化前后均表现出显著的力学性能提升。低应变模量、极限强度及断裂伸长率随接枝转化率提高而增加，归因于羧基与吡啶基团间的离子相互作用及氢键网络作为牺牲键有效缓解应力集中。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 单轴拉伸测试 | 25°C，十字头速度100 mm/min，ISO 37-4标准哑铃型试样 | M02@PDF_PAGE:2 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 低应变模量与极限强度 | Py_COOH_SBR_Ks | - | - | 随C=C键转化率升高而增加 | M04@PDF_PAGE:9 |
| 断裂伸长率与断裂应力 | Py_COOH_SBR_K4 | - | - | 在约16%最高改性比例样品中表现最优 | M06@PDF_PAGE:9 |

## 证据约束下的专业解释

- 羧基与吡啶基团间的相互作用形成增强网络结构，氢键作为牺牲键缓解应力集中，从而提升断裂能。 （M03@PDF_PAGE:10, M04@PDF_PAGE:9, M07@PDF_PAGE:10, M10@PDF_PAGE:9）
- 柔性交联（酸碱官能团间）是力学性能提升的主要机制。 （M08@PDF_PAGE:1, M09@PDF_PAGE:1, M12@PDF_PAGE:2）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 静态拉伸数据未涵盖动态载荷下的牺牲键解离与重组动力学，需结合TSSR和SAXS进一步阐明微观力学机制。
- 固体捏合法虽高效但尚未评估长期剪切历史对离子网络均匀性的影响。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | room temperature, followed by further kneading at 70◦C to produce the modified SSBR in solid form. Remarkably, the solvent-free modification with CNO–py achieved over 95% conversion in just 15 min of kneading, considerably outperforming the solution-based method (Table 2, Table S2). | f23d94d173ef4c114871a2c48fa387f1141beb492aed7009424d7b12865222d8 |
| PDF_PAGE:2 | DSC analyses were performed using a NEXTA DSC600 (Hitachi, Japan) under a nitrogen atmosphere with a flow rate of 50 mL/min to determine the glass transition temperature (Tg). Tensile tests were performed at 25◦C using a TOYOSEIKI E3-L equipped with a 100 kN load cell and a crosshead speed of 100 mm/ min, employing dumbbell-shaped specimens conforming to ISO 37–4 standards. Thermogravimetric analyses were performed with a TGA 500 (TA Instruments, USA). | 4c3089f4ac2a6d20bd8fe9976a7f39843473f2f41e1d31085b82dadad8e3488a |
| PDF_PAGE:10 | The resulting modified SSBRs demonstrated strong mechanical properties, particularly after sulfur vulcanization, indicating the potential for developing a universal methodology for rubber reinforcement. The increased reinforcement effect, in terms of the fracture energy defined by the area of stress strain relationship up to the ultimate behavior, would be attribute to the ionic interaction including hydrogen bonds acting as sacrificing bonds to mitigate the stress concentration in the network. The structural and mechanical mechanisms behind the reinforcement will be investigated with time and temperature dependence of mechanical properties throughout temperature scanning stress relaxation tests (TSSR) and small angle X-ray scattering. | 04a615fb2b20c684bbdefb25d8ce2046147d4f3c203cc7644261a05880c0aa24 |
| PDF_PAGE:9 | It is evident that both the modulus at low strains and the ultimate strength increase with higher conversion levels for both unvulcanized and vulcanized Py_COOH_SBR_Ks (Fig. This suggests that the interaction between COOH and pyridine groups leads to the formation of a network structure that enhances mechanical properties. When comparing the stress–strain curves of uncured SSBRs Py_SBR_S and COOH_SBR_S, the curve for their mixture at a similar modification ratio consistently showed improved mechanical properties, as illustrated in Fig. | bcd85b4fa493355045136bbb0a2c50a58c6101979d3ec77bb2412d3bb3fb32de |
| PDF_PAGE:1 | Func­ tionalization was performed both in solution and by bulk kneading, resulting in a practical conversion of C = C bonds in SSBR, with the degree of conversion controllable in a range of 2 %–16 %. The selectivity of C = C bonds in 1,3-dipolar cycloadditions was analyzed through comparisons with model compounds. The modified rubber demonstrated increased tensile strength and strain, as well as a higher glass transition temperature, compared to the original SSBR. | 74774e4bfa440b2bc7a6c8acdbd65843a76f2d6475e644659264cc76026a6020 |
| PDF_PAGE:9 | Notably, Py_COOH_SBR_K4 exhibited the highest mechanical properties in terms of elongation at break and stress at break among those with the highest modification ratios (approximately 16%). This trend was also observed in the crosslinked rubbers (Fig. | f05d8da7e17923bfbc45278e12fd90b0a65073f474d109129ace22ec05b91324 |
| PDF_PAGE:10 | The grafting re­ actions achieved excellent conversion yields not only in solution but also in solid-state via kneading, highlighting their considerable potential for application in tire manufacturing and processing. The resulting modified SSBRs demonstrated strong mechanical properties, particularly after sulfur vulcanization, indicating the potential for developing a universal methodology for rubber reinforcement. The increased reinforcement effect, in terms of the fracture energy defined by the area of stress strain relationship up to the ultimate behavior, would be attribute to the ionic interaction including hydrogen bonds acting as sacrificing bonds to mitigate the stress concentration in the network. | db194154ec25a21f5780fb6957e2924d50fe1af9d3caf918b8e3c6cea98cfecc |
| PDF_PAGE:1 | The selectivity of C = C bonds in 1,3-dipolar cycloadditions was analyzed through comparisons with model compounds. The modified rubber demonstrated increased tensile strength and strain, as well as a higher glass transition temperature, compared to the original SSBR. These property enhancements are likely due to the flexible crosslinking between the basic and acidic functional groups introduced by the catalyst-free reactions with nitrile N-oxides. | d6fdce288f5a9af972cdd574e7563bc7233c0570247a498874d7883db035ead1 |
| PDF_PAGE:1 | The modified rubber demonstrated increased tensile strength and strain, as well as a higher glass transition temperature, compared to the original SSBR. These property enhancements are likely due to the flexible crosslinking between the basic and acidic functional groups introduced by the catalyst-free reactions with nitrile N-oxides. These results suggest that this novel approach has potential applications for graft reactions in the tire manufacturing process. | e0493e1be90db7d0b614d2c13d784d0ce5399ecc89fdd407c7604bf1514e798f |
| PDF_PAGE:9 | It is clear that hydrogen bonds influence mechanical properties. To investigate the impact of the introduced functional groups (COOH and pyridine) and modification ratios on these properties, uniaxial tensile tests were performed on both vulcanized and unvulcanized samples. | f4b0be2491f9d29a61435e4872035f436abfec2b0e26b43964405cca4365acb5 |
| PDF_PAGE:9 | To investigate the impact of the introduced functional groups (COOH and pyridine) and modification ratios on these properties, uniaxial tensile tests were performed on both vulcanized and unvulcanized samples. The stress–strain curves for unvulcanized and vulcanized rubbers with varying conversion levels are shown in Fig. 8, respectively. | 2d769dc743e2458049f61b42f96d2f22cd66b9879a6bcce26c9e11febbd8a413 |
| PDF_PAGE:2 | In this work, we present an effective rubber reinforcement protocol through the ionic modification of SSBR using novel nitrile N-oxides with acidic and basic moieties. Nitrile N-oxide reagents containing carboxylic acid and pyridine groups were synthesized and used to modify SSBR both in solution and in the solid state, employing a catalyst-free, effi­ cient, and environmentally friendly approach. The modified SSBRs exhibited enhanced mechanical properties, attributed to the flexible crosslinking between the acidic and basic functional groups introduced. | 96efe72fe8a5616c42a43edfcbce76b1a78b792f3204f2e88f5e93215b2935fd |
