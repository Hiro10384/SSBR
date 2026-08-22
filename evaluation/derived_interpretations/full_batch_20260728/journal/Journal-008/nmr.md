---
schema_version: 1
visible_id: Journal-008
internal_id: 6a29a230-7160-5944-a514-9749cebb18dd
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 2844b7b3706927466bb4e53fa4849d80d3d44ce6cd12e6dfa17118bdbd5a9e72
full_text_sha256: 559805bbd868b1ccf4fb60e597922b46de29b39ecb10a9dd7f02d854598004f5
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-008 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-008
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

利用1H NMR谱确认了苯乙烯无规分布及端基烷氧基硅烷特征峰，证实了端基与二氧化硅表面的缩合反应。NMR弛豫法测定了交联点间分子量(Mc)，显示端基功能化显著增加了化学交联密度并限制了分子链末端运动。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H核磁共振波谱(1H NMR) | Bruker AV600谱仪，600 MHz，室温(25°C)，CDCl3溶剂。监测苯环质子(6.85-7.40 ppm)及eSi-O(CH3)3质子(3.40-3.60 ppm)。 | N01@PDF_PAGE:3, N09@PDF_PAGE:6, N03@PDF_PAGE:9, N10@PDF_PAGE:3, N08@PDF_PAGE:6 |
| 交联密度(NMR弛豫法) | XLDS-15交叉密度分析仪，磁场强度15 MHz，测试温度80°C。采集64个不同值的弛豫时间数据，按高斯-指数函数拟合。 | N03@PDF_PAGE:9, N04@PDF_PAGE:6, N06@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 物理交联密度 ×10⁻⁵ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 7.64/4.57/6.54/3.18/7.43/4.03 | mol/cm³ | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 化学交联密度 ×10⁻⁵ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | -/4.11/-/5.68/-/4.84 | mol/cm³ | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 交联点间分子量（Mc） | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 12.43/10.95/14.53/10.72/12.78/10.97 | kg/mol | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 交联组分比例 A(Mc) | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 35.49/57.78/46.51/60.08/44.39/58.24 | % | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 弛豫时间 T2 | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 2.12/1.60/2.00/1.44/2.02/1.52 | ms | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 高活动组分比例 A(T2) | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 64.50/41.70/53.30/39.55/55.30/41.78 | % | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 残余偶极相互作用 qM2 ×10⁴ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 62.43/80.49/45.70/84.06/59.12/80.25 | s² | 原文 NMR 弛豫参数表明确数值 | N03@PDF_PAGE:9 |
| 端基功能化效率 | A-SSBR-1/A-SSBR-2 | 71-76 | % | 两种改性胶均达到较高官能化水平 | N10@PDF_PAGE:3, N07@PDF_PAGE:6, N11@PDF_PAGE:12 |
| 3.562 ppm特征峰消失 | SiO2/A-SSBR-1 | - | ppm | 与共凝聚前A-SSBR-1谱图相比，该峰完全消失 | N08@PDF_PAGE:6, N01@PDF_PAGE:3 |
| 弛豫参数A(Mc)与A(T2) | 2# | 最高/最低 | - | 2#的A(Mc)最高，A(T2)最低，对应最大化学键合量和最小可移动组分 | N12@PDF_PAGE:12, N03@PDF_PAGE:9 |

## 证据约束下的专业解释

- 1H NMR谱中3.562 ppm处烷氧基硅烷峰的消失证实了A-SSBR-1的eSi(OCH3)3基团与二氧化硅表面eSi-OH基团发生了缩合反应，形成了直接的二氧化硅-橡胶化学键。 （N08@PDF_PAGE:6, N01@PDF_PAGE:3, N03@PDF_PAGE:9）
- 端基功能化与二氧化硅的缩合反应限制了大分子链末端的自由运动，导致交联密度增加和界面键合增强，这与结合胶含量数据一致。 （N12@PDF_PAGE:12）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- NMR弛豫测试在80°C（高于Tg）下进行，忽略了分子间偶极相互作用，可能低估了填料-橡胶动态约束的整体贡献。
- 端基功能化效率通过峰面积比间接计算得出，依赖于特定的化学计量假设和积分准确性。
- 未报告GPC衍生的分子量分布，仅依赖弛豫法估算Mc，无法全面表征多分散性对网络结构的影响。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | 1H nuclear magnetic resonance (1H NMR) The characteristic groups including functionalized end-groups of polymers were tested by 1H NMR measurement carried out on a Bruker AV600 high-resolution NMR spectrometer (Bruker Cor- poration, Bremen, Germany) with a frequency of 600 MHz at room temperature (25 °C). The polymer samples were dissolved in CDCl3 in a 5 mm NMR tube. | b6ae5721dc434d8a1d78dca8582a8251bd4217a5c8d73da82118120d25306f6d |
| PDF_PAGE:8 | Crosslink density To further study the ﬁller-polymer interaction, the data of 1H NMR relaxation parameters measured by a NMR crosslink density analyzer are listed in Table 6. 1H NMR relaxation is produced by intermolecular and intramolecular magnetized-dipole interaction [49]. | c4e721ce9c2f905c6e1f853c80d9c91df969c62779e1ec36921905410920138d |
| PDF_PAGE:9 | Table 6 Relaxation parameters of rubbers. Sample no Parameter Physical XLD × 10-5a Chemical XLD × 10-5b (mol/cm3) (mol/cm3) 1# rubber compound 7.64 e 12.43 35.49 2.12 64.50 62.43 1# vulcanizate 4.57 4.11 10.95 57.78 1.60 41.70 80.49 2# rubber compound 6.54 e 14.53 46.51 2.00 53.30 45.70 2# vulcanizate 3.18 5.68 10.72 60.08 1.44 39.55 84.06 3# rubber compound 7.43 e 12.78 44.39 2.02 55.30 59.12 3# vulcanizate 4.03 4.84 10.97 58.24 1.52 41.78 80.25 a Physical crosslink density. b Chemical crosslink density. c Molecular weight between crosslinking points. d Percentage of crosslinking fractions. e Relaxation time. f Percentage of high-mobile fractions. g Residual dipolar interaction. A(Mc)d A(T2)f qM2 × 10⁴g Mc T2 (s2) (kg/mol) (%) (ms) (%) | 26c53ed2764dc2ca9363fa8fbcd4bd767278f4420d60fd8e56db18d8188648b5 |
| PDF_PAGE:6 | In addition, 1H NMR spectrum of SiO2/A-SSBR-1 co-coagulated rubber is depicted in Fig. 2 (d) to investigate whether the Table 2 Structural parameters of SSBR and A-SSBR. Parameter Compound no. SSBR A-SSBR-1 A-SSBR-2 Mn g/mola 140,852 180,685 173,457 Mw g/molb 199,189 255,700 235,843 Polydispersity index ac 1.41 1.42 1.36 Styrene content (%) 19.4 20.7 18.5 Vinyl contentd (%) 48.5 49.0 50.7 a Number-average molecular weight. b Weight-average molecular weight. c Ratio of weight-average molecular weight to number-average molecular weight. d Content of 1, 2-butadiene structure. | 4fa5acba2af5af4c0f880e70f4b612017f3cc6596e80e06709f81fb64a2690ca |
| PDF_PAGE:6 | SBenzene-H, SAlkoxysilane-H, St%, Mn, MS, and E represent the peak area of hydrogen atoms of benzene, peak area of hydrogen atoms of alkoxysilane, styrene content, number-average molecular weight of polymer, molecular weight of styrene, and end-functionalized ef- ﬁciency, respectively. Moreover, “5” and “9” are respectively the hydrogen atom numbers of benzene and alkoxysilane, i.e., eSie (OCH3)3, and “2” implies the two functionalized ends of macro- molecular chains. The calculated values of end-functionalized ef- ﬁciency are shown in Table 3. In addition, 1H NMR spectrum of SiO2/A-SSBR-1 co-coagulated rubber is depicted in Fig. 2 (d) to investigate whether the | 7418e53beafa96748092b9ba10ad8304c2c0ec3f25fc92ad1ed381d05cce869c |
| PDF_PAGE:4 | Crosslink density (XLD) XLD measurements were carried out on a XLDS-15 crosslink density analyzer and NMR spectrometer (IIC Innovative Imaging Corporation, Blieskastel, Germany) with a magnetic ﬁeld intensity of 15 MHz at 80 °C. Rubber sample with a length of 8 mm and a diameter of approximately 5 mm was placed into a glass tube for the measurement. Totally 64 measurements at different values were carried out for determining the relaxation time. | fb0bf29c2b36320dba2ff5a1d0b6e4bd2df1a3f8fd2cc240aea66b96d6d7a14e |
| PDF_PAGE:6 | functionalized polymer macromolecular chains are chemically bounded to the silica particles through eSieOeSie bonds, which in turn decrease the amount of macromolecular chains’ free ends. In this way, there are chemical bondings rather than conventional physical adsorption between A-SSBR and silica after adding silica to rubber matrix and condensation reaction at high temperature. The eSieOeSie(CH2)3e bonds herein play a role in linking silica and rubber matrix. This particular kind of ﬁller-polymer interaction can be beneﬁcial to the improvements of A-SSBR/SiO2 composites’ comprehensive performances. 3.1.2. 1H NMR characterization and end-functionalized efﬁciency of A-SSBR After extracted by boiling ethanol solvent for 72 h, SSBR, A- SSBR-1, and A-SSBR-2 rubber samples were measured by 1H NMR, which spectra are shown in Fig. 2 (a)e(c) respectively. Table 3 End-functionalized efﬁciency values of SSBR and A-SSBR. Sample no. SSBR A-SSBR-1 A-SSBR-2 End-functionalized 0 75.5 71.0 efﬁciency (%) condensation reaction between A-SSBR-1 and silica is carried out. Compared NMR spectrum of A-SSBR-1 (Fig. 2 (b)) with that of SiO2/ A-SSBR-1 (Fig. 2 (d)), it can be seen that the two curves are similar except for the peak at 3.562 ppm in Fig. 2 (b), indicating that the e Sie(OCH3)3 groups of A-SSBR-1 disappear after the addition of silica powder. This only is caused by the condensation reaction between eSie(OCH3)3 groups of A-SSBR-1 and eSieOH groups of silica un- der the condition as described in Section 2.3.2, similarly according to the reported mechanism [40]. Thus, it demonstrates that the condensation reaction occurs and the silica-rubber chemical bondings are achieved. | 8a56e1e37d1512469875a8dcc858c508e00786d85d93cabc0b559d5da79ab528 |
| PDF_PAGE:6 | 2 (a)e(c) spectra exhibit no signal peak in the chemical shift of 6.20-6.85 ppm, indicating that the styrene units are randomly distributed rather than block-copolymerization for these three rubbers [39]. Also from Fig. 2 (a)e(c) spectra, in the chemical shift of about 3.562 ppm, i.e. | ca8110bdc4a886843d3b1df72b6c6b6ba6af80cb465fcd9a5c89b0b4cb8467c3 |
| PDF_PAGE:6 | For each group in 1H NMR spectra, the ratio of its signal peak area to its hydrogen atom number is equivalent. According to this principle, the ratio of the number of chain ends containing trimethoxyl-silylpropyl to total chain ends namely the end- functionalized efﬁciency therefore can be calculated by the ratio of the peak areas of benzene-H to alkoxysilane-H from the 1H NMR spectra, and the related equation is listed as follows: SBenzene-H=SAlkoxysilane-H ¼ ð5 × St% × Mn=MSÞ=ð9 × 2 × EÞ (2) 3.1.4. EDS characterization SSBR, A-SSBR-1 and A-SSBR-2 samples were heated in an alumina crucible at 600 °C for 6 h, and then the residues were measured by EDS characterization. The data for Si element content are listed in Table 4. From Table 4, the Si element contents of the two A-SSBR samples are much higher than that of SSBR sample; the Si element contents of A-SSBR-1 sample is slightly higher than that of A-SSBR-2 sample. This result is in accordance with the end- functionalized efﬁciency calculated by 1H NMR. The high Si element content of A-SSBR sample implies that it can only be derived from CPTMO-functionalized end groups, but low Si element content of SSBR sample can only be from impurities, conﬁrming the grafting reaction of CPTMO onto the ends of macromolecular chains of A-SSBR. | 16cdd573420e808b756d02cb1fcb9595c538035b8f4f90f1aea68e9805593f4a |
| PDF_PAGE:3 | 1H NMR (CDCl3): d ¼ 6.85-7.40 (aromatic proton in each random-copolymerized styrene unit), 6.20-6.85 (aromatic proton in each block-copolymerized styrene unit), 5.50-5.60 (aCHe pro- ton in each 1, 2-butadiene structural unit), 5.37-5.50 (eCHa and aCHe proton in each 1, 4-butadiene structural unit), 4.79-4.99 (aCH2 proton in each 1, 2-butadiene structural unit), and 3.40-3.60 ppm (proton in eSie(OCH3)3) [33-36]. FTIR (KBr): 3080-3020 (CeH stretching vibration peak of ben- zene), 1495-1453 (skeleton vibration peak of benzene ring), 968 (CeH bending vibration peaks of polybutadiene’s trans-1,4 struc- tures), 910 (CeH bending vibration peaks of polybutadiene’s vinyl structures), 728 (CeH bending vibration peaks of polybutadiene’s cis-1,4 structures), 1178 and 1090-1020 cm-1 (eSieOeC stretching vibration peaks) [37]. Thereafter, co-coagulated SiO2/A-SSBR-1 was prepared through a successive process of adding 5 hr (parts per hundred of rubber) silica powder to rubber solution, stirring and reﬂux at 85 °C for 3 h, Table 1 Amounts of all the used chemicals. Chemical Compound no. | 50fe8feadc809ad530e0319bf9121f0770b4b48b6edcf3e41954fa8dab196b06 |
| PDF_PAGE:12 | SSBRs with alkoxysilane-functionalization at two ends of macromolecular chains (A-SSBRs) were successfully synthesized, and were characterized by 1H NMR, FTIR, and EDS, respectively. The end-functionalized efﬁciency reaches 71-76%. | 55ad934539cb29b44d4f701fd033e7b8988265bd24728f99d09dcc3f557d9543 |
| PDF_PAGE:12 | The end-functionalized efﬁciency reaches 71-76%. The ﬁller-polymer interaction and silica dispersion can be signiﬁcantly improved by using A-SSBR as matrix. As a result, SiO2/A-SSBR composites exhibit low viscosities, good ﬂowabilities, low energy consumptions in process, high bound rubber contents, good mechanical properties, short relaxation times, low internal friction loss and heat build-up, as well as high wet skid resistance and low rolling resistance. | 5e45684ff6939e3b855b1ba1d86f57adb946ac0cb0b73afd680d8a317786e8bd |
