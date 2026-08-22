---
schema_version: 1
visible_id: Patent-021
internal_id: 189622a9-91a5-5398-88c8-b0c97695097e
library: patent
document_type: patent
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 9f31fd588b64f78719a6c950108e2bc8a317bfa7fb840f9c0bf172cc7583e4b1
full_text_sha256: e6fa714ba7921084f74fa27b888591b5fa537b84b68f3e860baf11fdf244644d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Patent-021 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Patent-021
- **文献库：** patent
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

专利公开了含端基多官能团官能化弹性体的二氧化硅增强橡胶组合物。通过橡胶工艺分析仪评估了不同配方样品的动态力学性能、回弹率、断裂伸长率及定伸应力，结果表明官能化弹性体可调节填料网络与滞后特性。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 橡胶工艺分析仪动态力学测试 | 应变 10%，频率 1 Hz，温度 60 °C；硫化条件约 14 分钟 / 160 °C | M01@PDF_PAGE:5, M02@PDF_PAGE:5, M04@PDF_PAGE:7, M05@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 储能模量 G' | Control Sample A / Experimental Sample B | 3258 / 3483 | kPa | 实验样品 B 高于控制样品 A | M01@PDF_PAGE:5 |
| 损耗因子 tan delta | Control Sample A / Experimental Sample B | 0.139 / 0.122 | - | 实验样品 B 低于控制样品 A | M01@PDF_PAGE:5 |
| 回弹率 (100 °C) | Control Sample A / Experimental Sample B | 62.8 / 51.4 | % | 实验样品 B 低于控制样品 A | M01@PDF_PAGE:5 |
| 回弹率 (0 °C) | Control Sample A / Experimental Sample B | 66.9 / 54.1 | % | 实验样品 B 低于控制样品 A | M01@PDF_PAGE:5 |
| 断裂伸长率 | Control Sample A / Experimental Sample B | 39 / 574 | % | 实验样品 B 显著高于控制样品 A | M01@PDF_PAGE:5 |
| 300% 定伸应力 | Control Sample A / Experimental Sample B | 6.9 / 6.8 | MPa | 两者基本相当 | M01@PDF_PAGE:5 |
| 储能模量 G' | Control Sample C / Experimental Sample D | 1998 / 1958 | kPa | 实验样品 D 略低于控制样品 C | M03@PDF_PAGE:6 |
| 损耗因子 tan delta | Control Sample C / Experimental Sample D | 0.106 / 0.089 | - | 实验样品 D 低于控制样品 C | M04@PDF_PAGE:7 |
| 回弹率 (100 °C) | Control Sample C / Experimental Sample D | 71.7 / 48.8 | % | 实验样品 D 低于控制样品 C | M04@PDF_PAGE:7 |
| 断裂伸长率 | Control Sample C / Experimental Sample D | 11.3 / 9.3 | % | 实验样品 D 低于控制样品 C | M04@PDF_PAGE:7 |

## 证据约束下的专业解释

- 引入端基多官能团官能化弹性体降低了 tan delta 并改变了回弹与模量响应，表明该化学结构有效调控了二氧化硅填料网络与聚合物基体的界面相互作用。 （M01@PDF_PAGE:5, M04@PDF_PAGE:7）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- 专利实施例数据未提供统计显著性检验或重复测量误差范围
- 部分回弹率数值（如 23 °C 条件下的 582% 与 379%）超出常规物理合理范围，可能为排版或提取异常
- 未报告 DMA 损耗因子与直接轮胎滚动阻力测试的关联
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Properties TABLE 1 Experimental Sample B Material Styrene / butadiene rubber Cis 1,4 - Polybutadiene rubber ? End - Chain multi - functional group functionalized low vinyl polybutadiene elastomer Rubber processing oilº Precipitated silica Silica coupler Fatty acids ? 40 40 60 0 60 20 65 5.2 20 65 5.2 as well RPA ' , cured storage modulus G ’ at 10 % strain , 1 Hertz , 60 ° C. , kPa RPA tan delta at 10 % strain , 1 Hertz , 60 ° C. ( lower is better ) Rebound at 100 ° C. , percent ( higher is better ) Rebound at 23 ° C. , percent ( higher is better ) Rebound at 0 ° C. , percent Elongation at break ( % ) Modulus 300 % ( MPa ) Parts by Weight ( phr ) 3258 3483 0.139 0.122 Control Sample A 62.8 51.4 40 582 66.9 54.1 39 574 6.9 6.8 Rubber Process Analyzer | 1189f62a6f076c3b2bf7401271f0605d027baac65179cb6a35fb7507afe1a669 |
| PDF_PAGE:5 | EXAMPLE II Evaluation of End - chain Multi - functional Group Functionalized Polybutadiene Elastomer in Rubber Composition [ 0058 ] A control rubber composition was prepared and identified as rubber Sample A as a precipitated silica rein forced rubber composition containing synthetic elastomers as a combination of styrene / butadiene rubber and cis 1,4 polybutadiene rubber . [ 0062 ] The following Table 2 illustrates cure behavior and various physical properties of rubber compositions based upon the basic formulation of Table 1 and reported herein as Control Sample A and Experimental rubber Sample B. Where cured rubber samples are reported , such as for the stress - strain , rebound and dynamical mechanical properties values , the rubber samples were cured for about 14 minutes at a temperature of about 160 ° C. | 6651c3918c483e502fb1bedd924d44fa9283b60759b1c2f59ef3f83286686ebd |
| PDF_PAGE:6 | Formulation Used for Evaluation Parts by Weight ( phr ) Material Experimental Control Sample C Sample D 0 Material Cis 1,4 - Polybutadiene rubber Non functionalized high vinyl polybutadiene ? Multi - functional group functionalized high vinyl polybutadiene elastomer ( from this Example III ) 3 Rubber processing oil * 20 80 20 0 80 1 Hertz , 60 ° C. , kPa 20 20 Parts by Weight ( phr ) TABLE 3 Experimental Control Sample C Sample D Cis 1,4 - Polybutadiene rubber Non functionalized high vinyl polybutadiene End - chain multi - functional group functionalized high vinyl polybutadiene ( from this Example III ) Properties 20 80 20 0 80 1998 1958 RPA ' , cured storage modulus G ’ at 10 % strain , | 3491fc994dbcc9aca82d82341d529fab54753f39f8a1ad758fa3f030d2905b9c |
| PDF_PAGE:7 | TABLE 4 - continued Evaluation of rubber compositions ( rubber compounds ) Parts by Weight ( phr ) Experimental Control Sample C Sample D 0.106 0.089 RPA tan delta at 10 % strain , 1 Hertz , 60 ° C. ( lower is better ) Rebound at 100 ° C. , percent ( higher is better ) Rebound at 23 ° C. , percent ( higher is better ) Rebound at 0 ° C. , percent Elongation at break ( % ) Modulus 300 % ( MPa ) 71.7 48.8 9.4 379 11.3 9.3 66.8 44.8 11.2 426 Rubber Process Analyzer prised of ; ( 1 ) about 10 to about 90 phr of a diene - based elastomer containing at least one end - chain multi - functional group of comprised of at least one of said formula ( I ) and formula ( II ) , and ( 2 ) about 90 to about 10 phr of at least one additional diene - based elastomer , and ( B ) about 40 to about 200 phr of rubber reinforcing filler comprised of a combination of precipitated silica and rubber reinforcing carbon black , together with silica | 77c90665607c3d7e8855bd0c01a2e83add1c034b5409ea6889400c8986064538 |
| PDF_PAGE:6 | [ 0071 ] The final polymer ( polybutadiene elastomer ) had a weight average molecular weight ( Mw ) of about 200,000 and a Mooney ( ML1 + 4 ) , 100 ° C. , viscosity of about 45 . [ 0072 ] An Experimental rubber composition was prepared as rubber Samples D as a precipitated silica reinforced rubber composition . Experimental rubber Sample D con tained precipitated silica reinforced synthetic elastomers as a combination of said end - chain functionalized high vinyl polybutadiene rubber ( of this Example III ) and filler rein forcement comprised of precipitated silica . [ 0075 ] The following Table 4 illustrates cure behavior and various physical properties of rubber compositions based upon the basic formulation of Table 3 and reported herein as Control Sample C and Experimental rubber Sample D. Where cured rubber samples are reported , such as for the stress - strain , rebound and dynamical mechanical properties values , the rubber samples were cured for about 14 minutes at a temperature of about 160 ° C. | 11262538007b59c7c9d0e3328cdf255f6dcd68e7ecc0009f2b16911e31d53d9a |
