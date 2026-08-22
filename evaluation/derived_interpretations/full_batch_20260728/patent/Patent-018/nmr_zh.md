---
schema_version: 1
visible_id: Patent-018
internal_id: 8510bb8e-f37e-541a-b3f0-62fba006a8d7
library: patent
document_type: patent
interpretation_type: nmr
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 40c0835f0e741f93d35f2cc0fd5a73584d3d71bb991f8d1a8a8a3308e1ace5c8
full_text_sha256: a65aac7b0fca6c961bba19302922b6546be9ee3f8cd24ad326053f4ee2e9f3f4
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Patent-018 NMR 结构与弛豫专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-018
- **文献库：** patent
- **分析范围：** NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息
- **证据状态：** available

## 专业摘要

本专利利用1H-NMR波谱监测丁苯橡胶（SBR）的硫醇-烯聚合类似官能化反应。通过对比反应前后谱图，观察到乙烯基质子信号减弱与芳香族质子信号增强，证实了硫醇试剂成功接枝至聚合物主链。同时，多种含硫配体及中间体的模型化合物亦经CDCl3溶剂在300 MHz下完成结构表征。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 1H-NMR Spectroscopy | CDCl3溶剂，300 MHz频率；使用AIBN或Lucirin引发剂进行硫醇-烯反应；先对模型硫醇进行表征 | N01@PDF_PAGE:16, N02@PDF_PAGE:17, N03@PDF_PAGE:18, N04@PDF_PAGE:18, N05@PDF_PAGE:18, N06@PDF_PAGE:17, N07@PDF_PAGE:17, N08@PDF_PAGE:17, N09@PDF_PAGE:17, N10@PDF_PAGE:18, N11@PDF_PAGE:18, N12@PDF_PAGE:16 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 乙烯基质子信号变化 | SBR弹性体 | - | - | 反应后对比反应前 | N12@PDF_PAGE:16 |
| 芳香族质子信号变化 | SBR弹性体 | - | - | 反应后对比反应前 | N12@PDF_PAGE:16 |
| 模型化合物氢谱化学位移(示例) | 联吡啶硫醇加合物 | 4.55 (s, 2H); 7.33-7.38 (m, 2H) | ppm | - | N03@PDF_PAGE:18 |

## 证据约束下的专业解释

- 氢谱中乙烯基质子信号的同步减弱与芳香族质子信号的增强，直接证实了SBR主链上发生了成功的硫醇-烯聚合类似官能化反应。模型化合物的氢谱数据用于验证硫醇试剂的初始结构，确保接枝反应前的原料纯度。 （N01@PDF_PAGE:16, N02@PDF_PAGE:17, N12@PDF_PAGE:16）

## 专业边界与限制

- 谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。
- 专利仅依赖定性信号强弱变化，未提供定量积分或确切的取代度数值
- 未报告通过NMR测定的分子量分布、数均/重均分子量或多分散指数
- 小分子模型化合物的谱图无法直接反映高分子量聚合物上的空间位阻或实际接枝效率
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:16 | 0042. To test the reactivity and reaction conditions of the styrene-butadiene rubber in a thiol-ene reaction, some reac tions with a model thiol were made. The chosen thiol was 2-mercaptonaphthalene, from Aldrich. 0043. The properties of the used styrene-butadiene rubber are summarized in Table 1. FIG. 2 shows the 'H-NMR spec trum of the elastomer. | a2c032ad217b1f0a732a1a3f8874d90fed9d09d623a45a5d8c0d49c3e0628070 |
| PDF_PAGE:17 | 2H): 8.56-8.65 (m, 4H) 0064. The styrene butadiene rubber of Example 1 was functionalized with 6-(2,2:6'2"-terpyridin-4-ylsulfanyl) hexane-1-thiol following the procedures of Example 1 for 2-mercaptonaphthalene. 7 shows the "H-NMR of the unfunctionalized elastomer (1) compared to the rubber functionalized with the terpyridine ligand (2), and the terpyridine (3). | 97ee3dcf2bda9df676f45ebf016316fec6c760eb8b5320ffb047dcf187312d99 |
| PDF_PAGE:18 | The solvent of the filtrate was evaporated and the resulting Solid was recrystallized from ethanol/aceton 2:1. 0079 Yield: 60% dark yellow crystals 0080 H-NMR (CDC1/300 MHz): &ppm): 4.55 (s. 2H): 7.33-7.38 (m, 2H); | 971c0c67c265ffcfd7724b898f1f5c15aa7617f6d9fc9431480039c379999a4a |
| PDF_PAGE:18 | The styrene butadiene rubber of Example 1 was functionalized with 4: 4'-(4-mercaptomethylphenyl)-2.2":6. 2"-terpyridine following the procedures of Example 1 for 2-mercaptonaphthalene. 11 shows the "H-NMR of the rubber function alized with the terpyridine ligand (2), and the terpyridine (1). | 4ebfe42700387ffe0d59106f1ee0358f6f0465a4fb60a8290c4a2e90c2617fbd |
| PDF_PAGE:18 | This step was carried out according to the literature procedure G. Zhou, Harruna, II, Macromolecules 2005, 38, 4114. 0084 Yield: 95% I0085 H-NMR (CDC1/300 MHz): &ppm): 3.69 (s. | bf8373d14584bf166a96957b53a922b8328ac300da26d01dc6954c345b9296bd |
| PDF_PAGE:17 | 0059 Yield: 55% light purple 0060 'H-NMR (CDC1/300 MHz): 8ppm): 7.24 (s, CDC13); 7.80-7.86 (m, 2H); | 561da74df4e05ffb53d549fba838710adea8297dfd65710d2c97fe5e2a1b457b |
| PDF_PAGE:17 | 0062 Yield: 35% colorless crystals 0063 H-NMR (CDC1/300 MHz): &ppm): 1.32-1.63 (m, 4H), 1.79-1.88 (m, 4H), 3.63 (q, 2H), 4.7 (t, 2H), 7.24 (s, CDC13): 727-7.32 (m, 2H); 7.78-7.84 (m, 2H); | 501808f659f4b752be34e997a7e1efc824c694edb61e854b3a1e123afa5eef0d |
| PDF_PAGE:17 | Yield: 41% yellow crystals 0054 H-NMR (CDC1/300 MHz): &ppm): 2.10 (s, 4H); 7.24 (s, CDC13); 7.40-7.44 (m, 2H); | 60e0a04f24bb73dd6cb5729270771d39a838863d02a4d20c4920c63277ddf411 |
| PDF_PAGE:17 | Yield: 67% light pink crystals 0057 'H-NMR (CDC1/300 MHz): &ppm): 6.77 (s. 2H): 7.24 (s, CDC13); 7.36-7.38 (m, 2H); | d4ce244b77f44ba7699f50cc0aa2494279c7a44567d4a101fdd02f90882b0077 |
| PDF_PAGE:18 | 0075 Yield: 65% light yellow crystals 0.076 'H-NMR (CDC1/300 MHz): &ppm): 2.41 (s.3H): 7.29-7.37 (m, 4H); 7.87 (td, 2H); | 38fabe557ac9e482477774253954dc07bec8f121b3c6fe45213a29638a61a60f |
| PDF_PAGE:18 | 0084 Yield: 95% I0085 H-NMR (CDC1/300 MHz): &ppm): 3.69 (s. 2H): 7.28-7.38 (m, 4H); 7.81-7.88 (m, 4H); | ff7dbb9a26694f9a8c64a1fe616c9a559492b0ed7ff8a413b9532415125102f8 |
| PDF_PAGE:16 | 5 shows the 'H-NMR spectrum of the elas tomer before (1) and after reaction with the thiol in the pres ence of AIBN (2) and Lucirin (3). Compared to the H-NMR spectrum of the unfunctionalized rubber, there is an increase of the signals for the aromatic protons and a decrease for the vinyl groups after the polymer analogous reaction, confirm ing that the SBR was successfully functionalized with 2-mer captonaphthalene. | 2ed6c9919ba82da08eb1f6a464f161124a2ce826655f377080a6839e138fd13f |
