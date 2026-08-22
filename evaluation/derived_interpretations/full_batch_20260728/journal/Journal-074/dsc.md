---
schema_version: 1
visible_id: Journal-074
internal_id: f068b095-e54b-5cb3-8eac-581afec64bf6
library: journal
document_type: journal_article
interpretation_type: dsc
locale: zh
availability: available
evidence_status: direct_text
source_sha256: b0462e2d9e96c49275dd7c2ea81a5aea252af24688f8c9207b8f85499814e23a
full_text_sha256: 9219bfd37ec7cb31bae394579fe505d4208358f7aa66dc54bdd678adedad5e72
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 9
---
# Journal-074 DSC 热分析专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-074
- **文献库：** journal
- **分析范围：** DSC 方法、玻璃化转变及其他明确报告的量热转变
- **证据状态：** available

## 专业摘要

采用DSC测定环氧化SSBR的玻璃化转变温度（Tg），分析其与环氧度的定量关系及极性变化对链段运动的影响。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 差示扫描量热法（DSC） | Q214 calorimeter, NETZSCH Co.，温度从×40升至60°C，升温速率10 K/min | D01@PDF_PAGE:5, D02@PDF_PAGE:5, D07@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| Tg随反应时间与环氧度的变化趋势 | ESSBR | - | - | 环氧度从0%增至10.09%时，Tg逐渐升高 | D04@PDF_PAGE:9, D08@PDF_PAGE:9, D09@PDF_PAGE:7 |
| Tg与环氧度的数学关系 | ESSBR | - | - | 呈线性关系 | D03@PDF_PAGE:14, D04@PDF_PAGE:9 |
| 模拟Tg与实验值一致性 | ESSBR | - | - | 分子动力学退火计算的Tg与实验值一致 | D04@PDF_PAGE:9 |

## 证据约束下的专业解释

- Tg升高归因于环氧基团引入导致的分子链极性增加。 （D04@PDF_PAGE:9, D08@PDF_PAGE:9）

## 专业边界与限制

- DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。
- 提取文本未列出DSC测得的绝对Tg温度数值，仅描述变化趋势与线性关联。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Fourier transform infrared spectrum (FTIR, VERTEX 80V, Bruker Biospin Co., Germany) with attenuated total reflection (ATR) mode analyzes ESSBR at 400–4000 cm×1. Differential scanning calorimeter (DSC, Q214 calorimeter, NETZSCH Co.) was used to measure the Tg of ESSBR. The sample was heated from ×40 to 60°C with a heating rate of 10 K/min. | cae571cf86193bc030d789d4e71ca24528494e394cbdbd7bbbd95c568828bf58 |
| PDF_PAGE:5 | Differential scanning calorimeter (DSC, Q214 calorimeter, NETZSCH Co.) was used to measure the Tg of ESSBR. The sample was heated from ×40 to 60°C with a heating rate of 10 K/min. The dynamic mechanical properties of SiO2@GO/ESSBR com- posites were measured by dynamic thermomechanical analyzer (DMTA, VA 3000, 01 dB-Metravib). | 10a19378a267a8306d47153883b29cb0d79ef6e8f7845d17fd97d2953b43c451 |
| PDF_PAGE:14 | Both FTIR and 1H NMR indicate that ESSBR has been successfully prepared, and the Tg of ESSBR has a linear relationship with the epoxy degree. Through the DFT calculation of the energy barrier, it is found that the epoxidation of SSBR preferentially occurs on the trans-1,4-butadiene of the main chain, then on the cis-1,4-butadiene, and not on the 1,2-butadiene. | e0dff9e2657bbdba34a77650991f2d119b884f8042f6f65b9319c2f2d1377302 |
| PDF_PAGE:9 | It can be found that the epoxy degree con- tinues to increase from 0% to 10.09% as the reaction time increases, and the reaction rate gradually slows down (see Figure 5d). The Tg of ESSBR from the DSC results (see Figure 5c and d) gradually increases as the epoxy degree increases, which is attributed to the increasing polarity. Besides, Tg of ESSBR calculation from annealing in molecular dynamics has been performed (Supporting Information), and the simulated result is consistent with the experimental value. | db50ee93e8a2a2387076fcc1859e702a309d2a2a480e1c9cd60e02de72d02f16 |
| PDF_PAGE:2 | Solution-polymerized styrene butadiene rubber (SSBR) has the characteristics of low rolling resistance and high wet skid resistance.1–4 SSBR is composed of four repeating units of styrene, cis-1,4-butadiene, trans-1,4- butadiene and 1,2-butadiene. The study shows that since styrene is a large rigid side group, its existence makes the side group volume of the rubber molecular chain larger, which makes the flexibility of the rubber molecular chain worse and the elasticity of the rubber decreases.5 With the increase of 1,2-butadiene content, the flexibility of the rubber molecular chain becomes worse, the internal friction loss increases, the rolling resistance becomes larger, but the wet skid resistance improves. With the increase of cis-1,4-butadiene content, the flexibility of the rubber molecular chain becomes worse, so that the glass transition temperature (Tg) of the rubber increases, and the resilience becomes worse, but its wear resistance becomes good; | 4a9bf3863d6a83a05e24538829fd0175a8b82d58950fe006e6a3e4c4dbefd214 |
| PDF_PAGE:2 | With the increase of cis-1,4-butadiene content, the flexibility of the rubber molecular chain becomes worse, so that the glass transition temperature (Tg) of the rubber increases, and the resilience becomes worse, but its wear resistance becomes good; The tensile strength of the rubber increases with increasing trans-1,4-butadiene content due to its better regularity. SSBR is often used as a tread mate- rial for energy-saving tires after being compounded with silica (SiO2) nanoparticles.6–8 However, the large specific surface area and a large number of hydroxyl groups on the surface of SiO2 will results in a serious aggregation and a poor compatibility with hydrophobic SSBR. | efcc3367f1c28fb43c8379783cc3395bb361df3add13da32d224295f821fbb6c |
| PDF_PAGE:5 | X-ray photoelectron spectros- copy (XPS, AXIS UltraDLD, Britain) was used to measure the content of elements in SiO2@GO and analyze the con- tent of silane coupling agents. Fourier transform infrared spectrum (FTIR, VERTEX 80V, Bruker Biospin Co., Germany) with attenuated total reflection (ATR) mode analyzes ESSBR at 400–4000 cm×1. Differential scanning calorimeter (DSC, Q214 calorimeter, NETZSCH Co.) was used to measure the Tg of ESSBR. | 9b8436a1665210c0044c74237a0bf70e8d03c7c768a1616073a408b81d7bbd2b |
| PDF_PAGE:9 | Among them, Ai, Aj, Ak, Ae,f, and Ag are the normalized area ratios of the peaks corresponding to i, j, k, e, f, and g, respectively. It can be found that the epoxy degree con- tinues to increase from 0% to 10.09% as the reaction time increases, and the reaction rate gradually slows down (see Figure 5d). The Tg of ESSBR from the DSC results (see Figure 5c and d) gradually increases as the epoxy degree increases, which is attributed to the increasing polarity. | bd7d40c9d85259fe92c9ff7f7348b8f13b516335eaf362d21c60781475cd7af9 |
| PDF_PAGE:7 | FIGURE 5 (a) Fourier transform infrared, (b) 1H NMR, and (c) differential scanning calorimeter results of epoxidized solution- polymerized styrene butadiene rubber with reaction time from 0 to 6 h. (d) Glass transition temperature and epoxy degree with reaction time [Color figure can be viewed at wileyonlinelibrary.com] | ada18aad0f04b454f9cbfdb110b4fded312d7d7741052f298164cb5540ced687 |
