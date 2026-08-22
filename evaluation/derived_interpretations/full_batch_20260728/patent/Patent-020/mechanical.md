---
schema_version: 1
visible_id: Patent-020
internal_id: 659eed99-e943-52be-bb74-66e39368f0ea
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: d9feb1807a01dd2effa5dfba00f0ca9e12f1f9f42a9a2c498d3cb3e66cecc1e2
full_text_sha256: e94fdc923e15e85f3146df9eb9afa3a175b7a1e2c6481d559ab042402eff9c3e
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Patent-020 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-020
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

该专利实施例报道了含沉淀法白炭黑与官能化SBR/顺丁橡胶共混物的轮胎胎面胶配方及性能。实验测定了未硫化与硫化态的动态力学性能、拉伸强度、定伸应力、回弹值、硬度及磨耗体积损失，数据表明该体系在保持高模量与强度的同时具备预期的低滚动阻力与湿抓地力平衡特征。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态流变测试（RPA） | 未硫化G'：0.83 Hz, 100°C, 15%应变；硫化G'：11 Hz, 40°C, 1%应变；tan delta：11 Hz, 40°C, 1%应变 | M01@PDF_PAGE:5, M05@PDF_PAGE:5 |
| 静态力学与回弹测试 | Instron自动测试系统测定拉伸与模量；Zwick仪器测定0°C、23°C、100°C回弹值；ASTM/DIN磨耗仪测定相对体积损失 | M02@PDF_PAGE:5, M03@PDF_PAGE:5, M05@PDF_PAGE:5 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | - | 18.3 | MPa | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 断裂伸长率 | - | 335 | % | 原文表格明确数值 | M01@PDF_PAGE:5 |
| 邵氏 A 硬度 | 23° C./100° C. | 64/63 | - | 原文表格明确数值 | M03@PDF_PAGE:5 |
| 硫化储能模量 (G') | Experimental | 5.2 | MPa | - | M01@PDF_PAGE:5 |
| 300%定伸应力 | Experimental | 15.8 | MPa | - | M01@PDF_PAGE:5 |
| 回弹值 (0°C) | Experimental | 15 | - | 越低越有利于预测的湿地抓地力 | M03@PDF_PAGE:5 |
| 回弹值 (23°C) | Experimental | 40.1 | - | - | M03@PDF_PAGE:5 |
| 回弹值 (100°C) | Experimental | 70.3 | - | 越高越有利于预测的低滚动阻力 | M03@PDF_PAGE:5, M04@PDF_PAGE:5 |
| DIN磨耗相对体积损失 | Experimental | 108 | - | - | M03@PDF_PAGE:5 |

## 证据约束下的专业解释

- 未形成超出结构化结果的附加机理判断。

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 专利文本中硫化条件描述不完整（仅显示截断句），无法确认具体硫化曲线或正硫化时间。
- 磨耗测试单位未在证据中明确标注，仅记录数值108。
- 回弹值与tan delta被原文标记为预测性代理指标，非直接整车轮胎路试数据。
- 仅提供单一实验组数据，缺乏统计偏差或对照配方对比。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | TABLE 2 Properties Experimental RPA Uncured G', 0.83 Hz, 100° C., 15% strain (MPa) O.34 Cured G', 11 Hz, 40°C., 1% strain (Mpa) 5.2 Tan delta, 11 Hz, 40°C., 1% strain O. 114 ATS’, stress-strain Tensile strength (MPa) 18.3 Elongation at break (%) 335 300% modulus, ring, (MPa) 15.8 a microstructure comprised of about 93 to about 98 percent cis 1.4-isomeric units, about 1 to about 3 percent trans 1,4-isomeric units and about 0.3 to about 1 percent vinyl 12-content; a number average molecular weight (Mn) in a range of from about 200,000 to about 400,000 with a heterogeneity index (Mw/Mn) in a range of from about 1.5 to about 2, and a Tg in a range of from about -100 to about -109° C.; | fc8458fcf500527f82f5b8e5c33f16eafd9162a7a4e4e1b3f00bd63b8e137542 |
| PDF_PAGE:5 | TABLE 1. Material Parts by Weight (phr) Non-productive mixing Functionalized SBR rubber 82 Specialized cis 1,4-butadiene rubber 18 Microcrystalline wax 1.5 Fatty acid 3 Naphthenic rubber processing oil 25 Zinc oxide O.S Rubber reinforcing carbon black (N330) 4 Precipitated silica 8O Silica coupling agent 8 Antidegradant 2 Productive mixing Sulfur 1.6 Accelerators' 4.5 Zinc oxide 1.25 Antidegradant 0.75 Functionalized SBR as a solution polymerization prepared styrenebutadiene rubber func tionalized with an alkoxysilane group and functional group comprised of a thiol group and having a Tg in a range of from about -30° to about -10°C, as SLRSE4602 TM. 'Polybutadiene rubber having a microstructure comprised of about 93 to about 98 percent cis 14-isomeric units, about 1 to about 3 percent trans 14-isomeric units and about 0.3 to about 1 percent vinyl 12-content; a number average molecular weight (Mn) in a range of from about 230,000 to about 250,000 with a heterogeneity index (MwMn) in a range of from about 1.5/1 to about 2.1, and a Tg in a range of from about -104°C. to about -109°C., as CB25 TM from Lanxess, Rel. Vol. Loss 108 'Rubber process analyzer instrument (e.g. Rubber Process Analyzer RPA2000) 'Automated Testing System instrument by Instron for determining ultimate tensile strength, ultimate elongation, modulii, etc., of rubber samples 0049. While certain representative embodiments and details have been shown for the purpose of illustrating the invention, it will be apparent to those skilled in this art that various changes and modifications may be made therein with out departing from the spirit or scope of the invention. What is claimed is: 1. A pneumatic tire circumferential tread of a rubber com position comprised of based upon parts by weight per 100 parts by we | b79a3be0c767da1c29d29f17602fa628659040330500e1a5bc6b3e4f107158eb |
| PDF_PAGE:5 | non-productive mixing stage (NP-2) in an internal rubber mixer for about 5 minutes to a temperature of about 160° C. with further addition of ingredients. The rubber mixture was then mixed in a third non-productive mixing stage (NP-3) in an internal rubber mixer for about 4 minutes to a temperature of about 150°C. without further addition of ingredients. The resulting rubber mixture was then mixed in a productive mixing stage (PR) in an internal rubber mixer with sulfur and sulfur cure accelerator(s) being added for about 3 minutes to a temperature of about 110°C. The rubber composition was dumped from each mixer and sheeted out and cooled to below 50° C. between each of the non-productive mixing steps and prior to the productive mixing step. TABLE 2-continued Properties Experimental Rebound value(Zwick) 0° C. (lower is better for predictive beneficial wet traction 15 for a tire tread) 23° C. 40.1 100° C. (higher is better for predictive lower tire rolling 70.3 resistance contributed by a tire component, for example a tire tread) Shore A Hardness 23° C. 64 100° C. 63 DIN Abrasion Rel. Vol. Loss 108 | 08ec559fe32d3d549180252f8be083d1b3a47b3ee2176f6dcdfd3ecc9bc43539 |
| PDF_PAGE:5 | (lower is better for predictive beneficial wet traction 15 for a tire tread) 23° C. 40.1 100° C. (higher is better for predictive lower tire rolling 70.3 resistance contributed by a tire component, for example a tire tread) Shore A Hardness | 85120fe86dc5ac907d3c17ee6f1b7fd63e4883fcc7ada0376c2910b8dc991200 |
| PDF_PAGE:5 | 'Rubber process analyzer instrument (e.g. Rubber Process Analyzer RPA2000) 'Automated Testing System instrument by Instron for determining ultimate tensile strength, ultimate elongation, modulii, etc., of rubber samples | 44642bfb891d176e6f6f9764b67a0b11182fbfb097effee35dd289bff1169916 |
