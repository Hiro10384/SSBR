---
schema_version: 1
visible_id: Journal-074
internal_id: f068b095-e54b-5cb3-8eac-581afec64bf6
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b0462e2d9e96c49275dd7c2ea81a5aea252af24688f8c9207b8f85499814e23a
full_text_sha256: 9219bfd37ec7cb31bae394579fe505d4208358f7aa66dc54bdd678adedad5e72
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-074 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-074
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

基于DMTA与拉伸测试评估SiO2@GO/环氧化溶聚丁苯橡胶复合材料的动态与静态力学性能，结合分子模拟揭示环氧度、硅烷偶联剂类型及填料分散对性能的调控机制。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态热机械分析（DMTA） | 拉伸模式，应变振幅0.1%，频率10 Hz，温度从×80升至80°C | M01@PDF_PAGE:5 |
| 电子拉力试验机 | CMT4104，速度500 mm/min，每组样品测试5次取平均 | M01@PDF_PAGE:5, M12@PDF_PAGE:5, M05@PDF_PAGE:8 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 添加SiO2@TESPT@GO体系（B1–B4）的拉伸强度与杨氏模量趋势 | B1–B4 | - | - | 随环氧度增加而升高 | M02@PDF_PAGE:10, M10@PDF_PAGE:10 |
| 添加SiO2@KH550@GO体系（C1–C4）的拉伸强度与断裂伸长率趋势 | C1–C4 | - | - | 拉伸强度整体上升，断裂伸长率整体下降 | M02@PDF_PAGE:10, M10@PDF_PAGE:10 |
| 仅添加SiO2体系（A1–A4）的力学性能变化 | A1–A4 | - | - | 强度与模量先升后降，断裂伸长率先降后升 | M09@PDF_PAGE:9 |
| 模拟回转半径（Rg）与tan δ行为 | 高环氧度体系/60°C | - | - | Rg随拉伸增加、压缩减小；高环氧度在60°C下链尺寸变化能跟上形变过程，导致tan δ最高 | M03@PDF_PAGE:13, M07@PDF_PAGE:13 |

## 证据约束下的专业解释

- 环氧基团与硅烷偶联剂的存在促进了SiO2和GO的分散，抑制团聚。 （M04@PDF_PAGE:11, M07@PDF_PAGE:13, M10@PDF_PAGE:10）
- 硫化过程中TESPT的二硫键断裂，与橡胶链形成交联网络，物理分离GO片层并阻止SiO2团聚。 （M04@PDF_PAGE:11, M07@PDF_PAGE:13）
- 分子模拟可作为洞察填料增强聚合物动态力学性能机制的有力工具。 （M11@PDF_PAGE:2）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 提取证据中未提供拉伸强度、杨氏模量和断裂伸长率的具体数值，仅包含相对趋势与模拟代理指标，限制直接定量对比。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | The dynamic mechanical properties of SiO2@GO/ESSBR com- posites were measured by dynamic thermomechanical analyzer (DMTA, VA 3000, 01 dB-Metravib). The tensile mode with a strain amplitude of 0.1% was performed at 10 Hz, and the temperature was raised from ×80 to 80°C. The mechanical properties were measured by an electric tensile testing machine (CMT4104, Shenzhen SANS Test Machine Co.) with a speed of 500 mm/min. | ac6b96e57cc395a42210976f55fcd43456b5b1027b9ed7d0a23f39ec05e62082 |
| PDF_PAGE:10 | For the sys- tems adding SiO2@TESPT@GO (B1–B4), both the tensile strength and Young's modulus of composites increase with increasing the epoxy degree. For the systems adding SiO2@KH550@GO (C1–C4), the tensile strength shows an overall upward trend with the increase of the epoxy degree, and the elongation at break shows an overall downward trend. In comparison, when TESPT is used as a silane coupling agent, both the tensile strength and Young's modulus are higher. | 331f3e22bf235d4476f496cb781cdd66485a69ce0953bb821af6be444b9a2afb |
| PDF_PAGE:13 | FIGURE 11 (a) Cyclic tensile stress–strain curve obtained by simulation, (b) tan δ, (c) gr and (d) mean square distance (MSD) of epoxidized solution-polymerized styrene butadiene rubber composites as a function of time at 0°C and 60°C. The no epoxidation, low epoxidation and high epoxidation respectively represent 0, 20 and 36 epoxy groups on a single chain in simulation [Color figure can be viewed at wileyonlinelibrary.com] | d00d683689c5e5d794bbe3384afdc6162f3825a22db3f339c943f0adf694f819 |
| PDF_PAGE:11 | size compared to Figure 9a, indicating that epoxidation can greatly improve the SiO2 dispersion in the rubber matrix.31,32 Comparing Figure 9c and Figure 9d, it is found that the dispersion effect of SiO2@TESPT@GO is better than that of SiO2@KH550@GO. This is consistent with the research results of mechanical properties, which further proves that in the vulcanization process of TESPT, the disulfide bond in TESPT breaks and forms a cross-linking system with the rubber chain to separate the GO sheets and prevent the agglomeration of SiO2. | 808c0bffdf8153dde020dd756a3e66b6e4917884ef7a2e59a0423fee03902f27 |
| PDF_PAGE:8 | However, the peak area at 4.96 ppm (g) corresponding to the end of 1,2-butadiene hardly changes as the reaction progresses. This further verifies DFT calculation results, that is, 1, 2-butadiene is not epoxidated due to the high energy barrier (ΔG = 19.625 kcal/mol). When the reaction time is 6 h, there is a set of obvious spikes around 3.70 ppm (h), which correspond to the hydroxyl group after decomposi- tion of the epoxy group.49 Therefore, when the reaction temperature is 40°C, the reaction time should be con- trolled within 5 h to ensure as few side reactions as | 780d816b6858e063b37ce5e58e71372e3028d47d1b7ac66693f93fa5fa483877 |
| PDF_PAGE:8 | ΔG is the difference between the energy of the TS or product and the energy of the reactant. The energy barrier of cis-1,4-butadiene is 1.4 kcal/mol higher than that of trans-1,4-butadiene. The energy barrier of 1,2-butadiene is 6.611 kcal/mol higher than that of trans- 1,4-butadiene. | 1aa460e6fac25f17be71dd8c4dfb4d414a136f76e44c0f3b5c6089fdf958d9b5 |
| PDF_PAGE:13 | That is, Rg increases with stretching and decreases with compres- sion (0–250, 500–750 ps for compression, 250–500, 750– 1000 for stretching). Except the system with high epoxi- dation at 60°C, Rg of the other systems shows an overall upward trend over time, and the trend to decrease with compression is not obvious. This indicates that the change of the polymer chain size of high epoxidation system at 60°C can keep up with the process of stretching and compression, which explains why the tan δ is the highest. | b88effcd74727f7944aaf6f74d35a0e57116da76f2bcef7fe038cbabba06e3c5 |
| PDF_PAGE:5 | Differential scanning calorimeter (DSC, Q214 calorimeter, NETZSCH Co.) was used to measure the Tg of ESSBR. The sample was heated from ×40 to 60°C with a heating rate of 10 K/min. The dynamic mechanical properties of SiO2@GO/ESSBR com- posites were measured by dynamic thermomechanical analyzer (DMTA, VA 3000, 01 dB-Metravib). | 10a19378a267a8306d47153883b29cb0d79ef6e8f7845d17fd97d2953b43c451 |
| PDF_PAGE:9 | The mechanical properties of ESSBR composites are shown in Figure 7. The tensile strength and Young's modulus of SSBR after epoxidation are improved com- pared with the system without epoxidation. For the sys- tems with only SiO2 (A1–A4), both the strength and Young's modulus show a trend of increasing first and then decreasing, while the elongation at break first decreases and then increases. | a6715e2192fed898ea9a91ecd42e1bf5668febe00d9cc94339d0962ed6d89b2c |
| PDF_PAGE:10 | However, an excessively high epoxy degree will lead to excessive polarity of the SSBR molecule, which is not conducive to the dispersion of the filler. For the sys- tems adding SiO2@TESPT@GO (B1–B4), both the tensile strength and Young's modulus of composites increase with increasing the epoxy degree. For the systems adding SiO2@KH550@GO (C1–C4), the tensile strength shows an overall upward trend with the increase of the epoxy degree, and the elongation at break shows an overall downward trend. | 971fe00bd5637e9b577c604851336beffc3092804c2541832cab5c1747d649d7 |
| PDF_PAGE:2 | Through the reaction force field study, it was found that compared with bis-[3-(triethoxysilyl)pro- pyl]-tetrasulfide, amine-based silane coupling agent improved the interface strength and reduced energy consumption. Dong et al.22 compared the composite models of polyvinyl alcohol mixed with GO and tris(hydroxymethyl) aminomethane (TRIS)-functionalized GO through molecular dynamics simulations, and found that TRIS-functionalized GO and polyvinyl alcohol had higher binding energy, thereby improving the mechanical properties. Therefore, molecular simulation has the poten- tial to be a powerful tool to gain insight into the mecha- nism of dynamic mechanical properties of filler-reforced polymers. | 31e97d5c44838636c38291770167f77c48bc9a652e8c159835e149e5d2689cc4 |
| PDF_PAGE:5 | The mechanical properties were measured by an electric tensile testing machine (CMT4104, Shenzhen SANS Test Machine Co.) with a speed of 500 mm/min. Each sample was tested five times and then averaged. Transmission electron microscope (TEM, JEM-2100, JEOL Ltd.) was used to observe the dispersion and morphology of filler in SSBR matrix.31,32 | 67cd6c74036db76a6d25786f107e2993c2cc18cfbf7aa8aa8e9d2fef26b48a79 |
