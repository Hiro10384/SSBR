---
schema_version: 1
visible_id: Journal-068
internal_id: 2bbb7cb1-67d1-537b-ba6b-91c16af41b5b
library: journal
document_type: journal_article
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3fc0969d02482b6a8ebbec5ab87f991dc2426b8abf191d67400e6feafba8ace1
full_text_sha256: 4bd39a44479a2c6f68c83a9610eb997036df800a81fc95fc3acc72b6caed8773
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-068 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-068
- **文献库：** journal
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

本研究利用1H-NMR光谱确认了液体聚异戊二烯橡胶（LIR）经阴离子聚合终止阶段接枝KH-560后的端基官能化效果及主链微观结构。谱图显示顺式-1,4、反式-1,4及3,4-结构的特征质子峰位置保持不变，且在3.5 ppm处出现新的甲氧基硅烷基团信号，证实硅烷成功接枝至分子链末端而未改变主链构型。结合其他表征手段，端基官能化效率约为60%。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H核磁共振波谱 | 仪器 Avance 500 MHz (Bruker)，样品约 20 mg F-LIR 溶解于含 0.03% TMS 的 CDCl3，室温测试 | N07@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 顺式-1,4结构α-CH3质子化学位移 | LIR, F-LIR | 1.64~1.68 | ppm | 峰位归属明确，两样品均保留该特征 | N01@PDF_PAGE:7 |
| 反式-1,4结构α-CH3质子化学位移 | LIR, F-LIR | 1.56~1.62 | ppm | 峰位归属明确，两样品均保留该特征 | N01@PDF_PAGE:7 |
| 3,4-结构c=CH2乙烯基质子化学位移 | LIR, F-LIR | 4.25~4.85 | ppm | 峰位归属明确，两样品均保留该特征 | N02@PDF_PAGE:7 |
| 1,4-结构δ-CH=质子化学位移 | LIR, F-LIR | 4.85~5.15 | ppm | 峰位归属明确，两样品均保留该特征 | N02@PDF_PAGE:7 |
| 1,2-结构特征共振峰 | LIR, F-LIR | - | ppm | 约 5.70 ppm 处未检测到特征峰，表明主链主要为 1,4-与 3,4-构型 | N03@PDF_PAGE:8 |
| 端基官能化效率 | F-LIR | ~60 | % | 结合FT-IR与1H-NMR确认的成功接枝比例 | N09@PDF_PAGE:14, N10@PDF_PAGE:14 |

## 证据约束下的专业解释

- 1H-NMR谱图对比证实，功能化试剂的反应仅发生在阴离子活性种末端，聚合物主链微观结构（顺式/反式-1,4及3,4-比例）未发生改变。 （N03@PDF_PAGE:8, N08@PDF_PAGE:7）
- 3.5 ppm处新增的甲氧基硅烷信号直接可视化了端基修饰的成功，使F-LIR能够作为二氧化硅与橡胶基体间的多功能界面桥连剂。 （N01@PDF_PAGE:7, N06@PDF_PAGE:3）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- NMR仅通过特征峰位移定性确认端基存在，定量效率需依赖FT-IR/GPC联合分析
- 测试溶剂为CDCl3，未考察不同氘代溶剂对端基信号解析的潜在影响
- 未进行弛豫时间测量以推导交联点间分子量（Mc）
- 未提供绝对官能度或每个分子链平均接枝硅烷基团数量的精确计算
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | The resonance peaks were observed at 1.64~1.68 ppm and 1.56~1.62 ppm, which belonged to the methyl protons in a-CH3 of the Cis-1,4-structure and Trans-1,4-structure respectively. The 1H-NMR spectra of F-LIR and LIR were different at the chemical shift value of e3.4~3.5 ppm, which pertained to the methyl protons in -Si-(O-CH3)3. Compared with the latter, an absorption peak appeared at 3.5 ppm after end-modified LIR, visualizing successful attaching of silicon–methoxy groups to the end of the LIR. | 26600de520834eb04453545a36c64324a1e72fe0a1634c09b5870a3af3169868 |
| PDF_PAGE:7 | The 1H-NMR spectra of LIR and F-LIR are shown in Figure 3a,b. The peak was displayed at 4.85~5.15 ppm, which was assigned to the resonance peak in d-CH= of the 1,4-structure. In addition, the resonance peaks indicated at 4.25~4.85 ppm were attributed to the vinyl protons in c=CH2 of the 3,4-structure. | 9b5c526a65b1bb4180d4d2b2ee292569e9e3b5d7a5b2b3b996bd4d4817728e2c |
| PDF_PAGE:8 | Furthermore, no characteristic resonance corresponding to the 1,2-structure was detected at approximately 5.70 ppm, indicating that the polymer predominantly consisted of 1,4- and 3,4-configurations. These data indicated that after the addition of the functionalization agents, the microstructure of the main chains did not change, but only the additive reaction occurred at the end of the anion active species. The combined FT-IR and 1H-NMR results confirmed the successful end-functionalization of LIR by KH-560. | dff14c04ac90d954a0bf78d703a4b5e3915062ed4c7c95c1de540df7d5898ff7 |
| PDF_PAGE:1 | Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR) were used to confirm the successful introduc- tion of silyl groups at the chain ends of liquid polyisoprene. The optimal loading of F-LIR in SSBR was evaluated through bound rubber content, dynamic mechanical analysis, and mechanical performance testing. The results demonstrated that F-LIR improved the tensile strength, modulus at 300% elongation, and bound rubber content of SSBR composites. | 28e31723dcfa12bc56a1d34176d57acb3008cad50181eadd00ce97a69fa6993c |
| PDF_PAGE:1 | This study aimed to synthesize functionalized liquid polyisoprene rubber (F-LIR) and evaluate its role in improving the interfacial interaction between silica and solution styrene–butadiene rubber (SSBR). F-LIR was synthesized by introducing an alkoxysilane-containing functionalizing agent at the termination stage of an- ionic polymerization. Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR) were used to confirm the successful introduc- tion of silyl groups at the chain ends of liquid polyisoprene. | 58c9409b7736319715edf2e8cd59239b4e8a330630d4e4477cb1ac70bc6ccd1e |
| PDF_PAGE:3 | As a result, F-LIR acts as a multifunc- tional interfacial bridge between silica and the rubber matrix. The chemical structure and functionalization efficiency of F-LIR were characterized using Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR). Furthermore, the effects of F-LIR on curing behavior, filler dispersion, bound rubber con- tent, crosslink density, mechanical properties, and dynamic mechanical performance of SSBR/silica composites were systematically investigated to determine the optimal loading level and clarify the underlying reinforcement mechanism. | 367d0ebd179797a2f52e55ed9d8da2a9f05323acf3472088c3469227e608a09a |
| PDF_PAGE:5 | The end-functionalization efficiency of F-LIR was analyzed by 1H nuclear magnetic resonance (Avance 500 MHz, Bruker Corp., Fällanden, Switzerland). About 20 mg of F-LIR was dissolved in CDCl3 containing 0.03% TMS at room temperature. | e2fe8cef54c6851b1a062f526ffab99226d67b8296334ff3125ee597d089e7be |
| PDF_PAGE:7 | The anion polymerization method was adopted in the synthesis of polymer process. The critical step of the reaction was to add KH-560 agents to the end of the anion polymer- ization to inactive the anion active species at 40 ◦C for 1 h, which would determine whether the alkoxysilane groups were successfully attached to the end of LIR. The successful end- functionalization of LIR and the functionalization efficiency were characterized by FT-IR and 1H-NMR. | 02aa6ccde467656fecd1506231fede6fc9d544d9788d417b22bbf6d4154630ce |
| PDF_PAGE:14 | FT-IR, 1H-NMR, and GPC analyses confirmed the successful introduction of silyl groups onto the chain ends of LIR without altering the microstructure of the polymer backbone, and an efficiency of ~60% was achieved. Incorporation of F-LIR enhanced silica dispersion and filler–rubber interfacial interactions in SSBR composites. The reactive F-LIR not only acted as a plasticizer but also participated in co-crosslinking with the matrix, reducing the Payne effect and improving bound rubber content, curing behavior, and mechanical properties. | ef9f289f441d74c21cec2eda280b6265460c1ff731613f30f1f4eedd0fd6ff75 |
| PDF_PAGE:14 | Functionalized liquid polyisoprene rubber (F-LIR)-containing terminal alkoxysilane groups was successfully synthesized through end-group functionalization during anionic polymerization. FT-IR, 1H-NMR, and GPC analyses confirmed the successful introduction of silyl groups onto the chain ends of LIR without altering the microstructure of the polymer backbone, and an efficiency of ~60% was achieved. | 95e3ba6f11af7bc5edbdc4447af5235829b3da0a0b4fa3913dc81430f40b69de |
| PDF_PAGE:3 | More importantly, the alkoxysilane groups introduced at the chain end can re- act with silanol groups on the silica surface, thereby strengthening filler–rubber interfacial interactions and suppressing silica aggregation. As a result, F-LIR acts as a multifunc- tional interfacial bridge between silica and the rubber matrix. The chemical structure and functionalization efficiency of F-LIR were characterized using Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR). | 222c63665e4828fd2f2009f013748ffb77e9801684e2533b7129fd640dae110f |
| PDF_PAGE:5 | 2.5.2. 1H-NMR | 06e00e6c870f9ed0a8e1a72cde87561b32cdf2a8c7baf9fdee075c0529449ae2 |
