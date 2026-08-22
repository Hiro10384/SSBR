---
schema_version: 1
visible_id: Journal-008
internal_id: 6a29a230-7160-5944-a514-9749cebb18dd
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 2844b7b3706927466bb4e53fa4849d80d3d44ce6cd12e6dfa17118bdbd5a9e72
full_text_sha256: 559805bbd868b1ccf4fb60e597922b46de29b39ecb10a9dd7f02d854598004f5
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-008 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-008
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过ASTM标准测试了三种硫化胶的静态力学、动态机械及填料网络特性。端基功能化显著改善了二氧化硅分散和填料-聚合物相互作用，使2#胶料在拉伸强度、撕裂强度、定伸模量及压缩生热方面表现最优，并在湿抓地力与滚动阻力之间取得平衡。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态力学性能测试 | 依据ASTM D412、D624、D2240、D395；CMT4104拉力机，500 mm/min，25±2°C，初始标距25 mm | M02@PDF_PAGE:4 |
| 动态机械分析（DMA）温度扫描 | DMTA V分析仪，矩形拉伸模式，频率10 Hz，升温速率3°C/min，应变振幅0.1%，范围-100至100°C | M03@PDF_PAGE:7, M07@PDF_PAGE:4, M04@PDF_PAGE:9 |
| Payne效应评估 | 基于储能模量G0对应变ε%曲线，计算ε=0.28%与ε=100%之间的ΔG' | M09@PDF_PAGE:4, M04@PDF_PAGE:9 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 结合胶含量 | 1#/2#/3# | 14.69/59.52/48.95 | % | 原文表格明确数值 | M10@PDF_PAGE:8 |
| 邵氏 A 硬度 | 1#/2#/3# | 68/60/60 | - | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 100% 定伸应力 | 1#/2#/3# | 1.7/1.6/1.7 | MPa | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 300% 定伸应力 | 1#/2#/3# | 4.2/7.3/6.7 | MPa | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 拉伸强度 | 1#/2#/3# | 14.3/17.6/16.0 | MPa | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 断裂伸长率 | 1#/2#/3# | 593/440/459 | % | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 永久变形 | 1#/2#/3# | 18/10/10 | % | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 撕裂强度 | 1#/2#/3# | 31.9/38.0/37.4 | kN·m⁻¹ | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 压缩生热 | 1#/2#/3# | 14.9/8.5/10.2 | °C | 原文表格明确数值 | M11@PDF_PAGE:10 |
| 0°C tan δ（湿地抓地力代理指标） | 2# | - | - | 2#最高，表明湿地抓地力优异 | M08@PDF_PAGE:9 |
| 60°C tan δ（滚动阻力代理指标） | 2# | - | - | 2#最低，表明滚动阻力低 | M08@PDF_PAGE:9 |
| 储能模量(G0) | 1#/2#/3# | - | - | 2#和3#较低且接近，1#最高，归因于1#内填料聚集体限制基体流动性 | M11@PDF_PAGE:10 |

## 证据约束下的专业解释

- 端基功能化通过两步反应法显著改善了A-SSBR-1/二氧化硅体系的填料分散和界面相互作用，从而提升了硫化胶的综合力学性能和抗撕裂能力。 （M04@PDF_PAGE:9）
- 2#胶料在0°C tan δ最高和60°C tan δ最低的表现，证明端基功能化能在高湿地抓地力和低滚动阻力之间实现理想平衡。 （M08@PDF_PAGE:9）
- CPTMO的存在可能促进填料分散或降低刚性无机粒子的增强效应，从而降低储能剪切模量并减少动态压缩过程中的摩擦热损耗。 （M11@PDF_PAGE:10, M12@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 表8中定伸应力(100%和300%)的具体数值缺失，无法进行定量对比。
- 0°C和60°C下的tan δ具体数值未在文本中列出，仅提供了相对排序。
- 仅测试了三种配方，未涵盖更广泛的填料含量或硫化体系变化。
- tan δ作为轮胎实际性能的代理指标，与实际道路测试结果存在差异。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:10 | The modulus at 300% elongation, tensile strength, tear strength, and lowest permanent set of 2# vulcanizate are the highest in Table 8. Polmanteer [72] and Pal [73] discovered that some prop- erties of sulfur-cured rubbers, such as tensile strength and tear strength, were improved as the quality of silica dispersion increased. This result therefore indicates that the ﬁller dispersion [74], ﬁller-polymer interaction, and external force resistance are improved and the propagation paths of tear crack are lengthened after the reactive blending of A-SSBR-1/silica by two steps. | 6517ee15f59ff09aede409ca4832f5ca17e8c065c34177bdb0228ac10f5fee04 |
| PDF_PAGE:4 | Mechanical properties The tensile strength, tear strength, Shore A hardness, and dy- namic compression properties of vulcanizates were measured ac- cording to ASTM D412 (dumbbell shaped), ASTM D624 (right-angle shaped), ASTM D2240, and ASTM D395, respectively. The tensile and tear strengths of the samples prepared from hot pressed sheets were clamped at the both ends and pulled in uniaxial elongation with a CMT4104 electrical tensile tester (Shenzhen SANS, Guang- dong, China) at 25 ± 2 °C, with a constant crosshead speed of 500 mm/min and an initial gauge length of 25 mm. | ea26075bff015a642a36078c1690f31f243818780d07ff24ca902b3264a4873a |
| PDF_PAGE:7 | Bound rubber content The bound rubber content is affected by the ﬁller-polymer interaction [48]. The bound rubber contents of 1#, 2#, and 3# rubber compounds are displayed in Table 5. In Table 5, the higher bound rubber contents of 2# and 3# rubber compounds are exhibited, indicating more chemical bondings between macromo- lecular chains and silica particles. | a78d11e435f98e79b03bebd53da13f2fc58b0174dde478885835355551bf8de9 |
| PDF_PAGE:9 | In tire industry, tand values at 0 °C and 60 °C usually are used as the indexes to evaluate wet skid resistance and rolling resistance respectively [59,60]. Also from Table 7, 2# vulcanizate exhibits the highest 0 °C tand value and lowest 60 °C tand value, implying a balance between high wet skid resistance and low rolling resis- tance can be achieved through end-group functionalization. This result indicates that the ﬁrm eSieOeSie bonds formed by condensation reaction between silica and functionalized end-group can enhance the ﬁller-polymer interaction. Besides, the constrained terminals also can greatly reduce the irregular thermal motion among macromolecular chains, thus resulting in the low tand value at 60 °C. 3# vulcanizate is not better than 2# vulcanizate in above aspects, for its relatively lower degree of end-group functionalization. 3.4.2. Strain sweep G0-ε% and tand-ε% curves of all the vulcanizates are shown in Fig. 8. Payne reported [61] that G0 decreased with the increase of strain. This result was explained by the breakdown of aggregated secondary network of ﬁller particles or agglomerates formed by van der Waals-London attraction forces. This consideration was sup- ported by Kraus [62]. Therefore, Payne effect [61,63,64] usually is used as an evaluation of the three-dimensional ﬁller network for ﬁllereﬁller and ﬁllerepolymer interaction. The lower Payne effect implies the stronger ﬁller-polymer interaction and better ﬁller dispersion [65]. From G0-ε% curve, the DG’ values (G0 difference between ε ¼ 0.28% and ε ¼ 100%) and Payne effect of both 2# and 3# vulcanizates are lower than those of 1# vulcanizate, i.e., fewer agglomerates and stronger ﬁller-polymer interaction. This reveals that functionalized groups at the end of macromolecular chains can | b4bd543dd11bbff3375af6531ad8061f458002bc70623091771ff3329d1c9e03 |
| PDF_PAGE:10 | improve the silica-rubber linkage and silica dispersion in rubber matrix. From tand-ε% curve, tand value of 1# vulcanizate is the highest and increases rapidly with the increase of strain. This result shows that its ﬁller aggregates are gradually split with the increase of strain, and thus the released occluded rubber can enhance the in- ternal friction loss [56]. The tand values of 2# and 3# vulcanizates are signiﬁcantly lower than that of 1# vulcanizate, and rise slightly with the increase of strain. This indicates that there are few large aggregates in 2# and 3# vulcanizates, and the generated friction heats are derived from the split of small aggregates. This further indicates that the functionalized groups at the end of macromo- lecular chains immobilize the mobility of the free chain terminals and reduce the friction loss of the chain terminals. These G0-ε% and tand-ε% results are basically consistent with the other published research ﬁnding [56]. occurs at the ﬁller-rubber interface during the stretching [70,71]. The modulus at 300% elongation, tensile strength, tear strength, and lowest permanent set of 2# vulcanizate are the highest in Table 8. Polmanteer [72] and Pal [73] discovered that some prop- erties of sulfur-cured rubbers, such as tensile strength and tear strength, were improved as the quality of silica dispersion increased. This result therefore indicates that the ﬁller dispersion [74], ﬁller-polymer interaction, and external force resistance are improved and the propagation paths of tear crack are lengthened after the reactive blending of A-SSBR-1/silica by two steps. | 3cddafc23df060ca399734e5f6f8a78588485aad74bfcc9f4572834c62216d9b |
| PDF_PAGE:10 | Mechanical properties of all the vulcanizates are shown in Table 8. From Table 8, the Shore A hardness value of 1# vulcanizate is the highest, which is related to the poor silica dispersion in rubber matrix and is in accordance with its highest modulus value in G0-T curve. It is well known that the tensile properties are affected by the size of agglomerates formed by the silica [66,67] and rubber/silica interaction [68,69]. | 0ec177ae7b5ffa9df51abf9188a4b8ee622d5b9566597267c71429d26f69a093 |
| PDF_PAGE:4 | Dynamic mechanical analysis (DMA)-temperature sweep The storage modulus (G0) and internal friction loss (tand) as a function of temperature were measured by a DMTA V dynamic mechanical thermal analyzer (Rheometrics Scientiﬁc Inc., Piscat- away, New Jersey, United States) with rectangular tension mode of deformation. The measurements were carried out at a frequency of 10 Hz, a heating rate of 3 °C/min, and a double strain amplitude of 0.1% over a temperature range of -100 to 100 °C. Each sample was 30 mm in length, 6 mm in width, and 2 mm in thickness. | 3c7d75c0575df9655fea2e5973e0de6e37083b9a7cd395e07cf87ede14f9bd36 |
| PDF_PAGE:9 | Fig. 7. G0-T and tand-T curves of vulcanizates. Table 7 Glass-transition parameters of rubbers. Glass- transition parameter Sample no. SSBR A-SSBR-1 A-SSBR-2 1# pure rubber 1# vulcanizate 2# pure rubber 2# vulcanizate 3# pure rubber 3# vulcanizate Tg (°C) -26.5 -22.4 -25.8 -19.9 -25.1 -19.6 Tand value e 0.269 e 0.417 e 0.400 at 0 °C Tand value e 0.076 e 0.069 e 0.071 at 60 °C | 5b5b97a87f22388a211224d8dbd62648126be43c9ef55af09bc65a1d3e6069a6 |
| PDF_PAGE:4 | Bound rubber content About 2 g rubber compound was cut into small pieces followed by being placed in a steel wire mesh with an average pore diameter of 75 mm and then was dissolved in toluene solvent. Bound rubber content was determined by extracting the unbound materials such as ingredients and free rubbers with toluene for 3 days and acetone for 1 day followed by drying for 2 days at room temperature until a constant mass value. The toluene was changed every 24 h. | a24fd7cda301346cf427ac6a68ce6941ca7e581d6977753f6f07a0842b8b9e73 |
| PDF_PAGE:8 | Fig. 6. DSC curves of A-SSBR-1 pure rubber and SiO2/A-SSBR-1 co-coagulated rubber. Table 5 Bound rubber contents of rubber compounds. Sample no. 1# rubber compound 2# rubber compound 3# rubber compound Bound rubber 14.69 59.52 48.95 content (%) | e9281206b027a360015e7eae68cea08be79115e49ee52b7ee737e88cbb3e3cb1 |
| PDF_PAGE:10 | Table 8 Mechanical properties of vulcanizates. Mechanical parameter Sample no. 1# vulcanizate 2# vulcanizate 3# vulcanizate Shore A hardness 68 60 60 Modulus at 100% 1.7 1.6 1.7 elongation (MPa) Modulus at 300% 4.2 7.3 6.7 elongation (MPa) Tensile strength (MPa) 14.3 17.6 16.0 Elongation at break (%) 593 440 459 Permanent set (%) 18 10 10 Tear strength (KN$m-1) 31.9 38.0 37.4 Compression heat 14.9 8.5 10.2 build-up (°C) 3.7. Relationship between novel chemical structure and properties According to the theory of network elasticity, the hysteresis loss of rubber material is mainly from its free terminals which have no contribution to elasticity and increase the internal resistance. Nagata [77] considered the modiﬁcation of the molecular chain ends was the principal means endowing SSBR with energy-saving properties. This implies both hysteresis loss and heat build-up are decreased via reducing the amount of free chain terminals. In this | 4e2d4a1b0c3dd675bb8dd3ac9c97be9e82b49894ca98a16893c53ab480930fdb |
| PDF_PAGE:7 | This performance is the result of alkoxysilane functionalization on the ends of macromolecular chains, but also can contribute good mechanical properties to the corresponding vulcanizates discussed in Section 3.5. Also by contrast in Table 5, the bound rubber content of 2# rubber com- pound is the highest, which is close to that of 3# and that of 1# is the lowest. This result is directly proportional to the result of end- functionalized efﬁciency; | e5f9deba9de1b31532bbffb6fc20ebfccaef9a1b77ced66f5c3167a8f947fb14 |
