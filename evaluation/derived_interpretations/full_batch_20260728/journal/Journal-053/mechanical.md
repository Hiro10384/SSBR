---
schema_version: 1
visible_id: Journal-053
internal_id: 6b7d3f3c-d201-5652-87d6-78c4d8dab3ae
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 3df60d691f881ca224dee1f9b32584ddd4faff57eec13d49ed66f219d7c54e7c
full_text_sha256: ec8b89a3c7557b5c9388078676f2dc05d4bcd6e77771ce6bc8df24213a1ad505
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-053 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-053
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

本文研究了SSBR与不同BR类型（BR-363与功能化BR-884）共混物对复合材料动态力学性能、应力应变行为及轮胎性能指标的影响。结果表明，BR的功能化是主导因素，能显著改善填料相互作用并降低60°C下的tan δ（滚动阻力代理），而玻璃化转变温度(Tg)主导了共混物的整体动态力学行为。由于BR添加量较低（10-30 phr），SBR相占主导，BR对湿抓地力指标的影响不明显。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 动态力学分析(DMA) | 张力模式, GABO EPLEXOR测振仪, 150 N测力头, DIN 53513标准, 试样尺寸50×10×2 mm | M08@PDF_PAGE:4 |
| 应力-应变测试 | Zwick Z1.0拉伸机, ISO 37 Type 2哑铃型试样, 十字头速度500 mm/min, 预张力0.1 N, 5个试样平均值 | M02@PDF_PAGE:4, M03@PDF_PAGE:4, M06@PDF_PAGE:6 |
| Payne效应测试 | 频率1 Hz, 温度60 °C, 延迟1分钟, 未硫化应变范围0.56–100%, 硫化应变范围0.56–40% | M09@PDF_PAGE:4 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| - | - | - | - | - | - |

## 证据约束下的专业解释

- BR的功能化是主导影响因素，改善了橡胶-填料相互作用，从而提高了动态和机械性能，降低了60°C下的tan δ（滚动阻力实验室预测指标），同时保持0°C下的tan δ（湿抓地力预测指标）与非功能化BR相似。 （M04@PDF_PAGE:8）
- 共混物的Tg主导动态力学行为，Tg升高导致回弹率下降；BR的功能化对tan δ的影响大于Tg的作用。 （M04@PDF_PAGE:8, M11@PDF_PAGE:7）
- BR添加量仅为10-30 phr，SBR相仍占主导地位，因此BR的贡献可能因添加量过低而无法清晰显现，这解释了为何预期中BR-884的高乙烯基含量和高Tg未能显著提升湿抓地力指标。 （M05@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- BR添加量较低（10-30 phr），SBR相占主导，限制了BR对性能影响的独立评估
- tan δ仅作为实验室预测代理指标，非直接轮胎路试数据
- 仅测试了一种SSBR（SBR-4602），结果推广性受限
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | 3.6. Dependence of payne effect on SSBR content Fig. 6 shows the dependence of the Payne effect on the SSBR content. The Payne effect for uncured samples depends on the SSBR content and on the type of BR (as explained above). The Payne effect for cured samples decreases with increasing SSBR content and is lower for BR-884. This is an effect of the functionalization. 3.7. Shore a hardness The dynamic properties of the compounds may primarily depend on the Tg (Table 1). To proof this, the Tg values of the blends were calcu­ lated according to the Fox equation (Equation (1)) [24]: 1 Tg = w1 Tg1 + w2 Tg2 Equation 1 Where w1, w2: weight fraction of polymer 1 and 2. Tg1, Tg2: Tg of polymer 1 and 2. Fig. 8 compares the rebound values at 25 ◦C and at 60 ◦C with the calculated Tg values. There is a clear dependence with the rebound decreasing with increasing Tg. This phenomenon can be expected, as lower Tg indicates a higher elasticity at temperatures distant from the glass transition. Therefore, the Tg appears to be the dominating factor for the rebound. The DMA loss factor tan δ vs. temperature curves (see Fig. 9) show the same dependency: The damping performance is influenced by Tg, a higher SSBR content leads to a shift of the tan δMax to higher tempera­ tures; clear differences between the shapes of the peaks were found for the blend partners BR-363 and BR-884: the blends with higher amount of BR-363 (left) show a broader and lower tan δ-maximum than the blends with BR-884 (right). | 01f3d4f1b18e5e14f73c7a868d54207a94b8c66f71b1375d9b401825816ff551 |
| PDF_PAGE:4 | The tensile machine operates at a crosshead speed of 500 mm/min and a pre-tension of 0.1 N is applied. The average of five dumbbells were used for the analysis. The following parameters were analyzed: Modulus at 100% strain (M100) in MPa, Modulus at 200% strain (M200) in MPa, Modulus at 300% strain (M300) in MPa, Tensile Strength at the maximal possible strain (σb) in MPa and elon­ gation at break (sb) in %. | 027b3e22847f2ad6a788c2fa6db1397bcc3d0f9acbcf821d807a2aa976d0e82c |
| PDF_PAGE:4 | Stress-strain behavior The tensile stress-strain behavior of the vulcanized rubber samples was analyzed using the Zwick Tensile Tester Z1.0 (ZwickRoell, Ulm, Germany). As test specimens, type 2 dumbbells were used according to the ISO 37 standard [18]. The tensile machine operates at a crosshead speed of 500 mm/min and a pre-tension of 0.1 N is applied. | 699c8eb9fae96f1b20de8a95fa8eaadf8f344504ac52909f10fa0e2c5588f643 |
| PDF_PAGE:8 | Table 7 Performance of various SSBR/BR blends on tire performance indicators as determined by DMA. Compound Blend tan δ at 0◦C tan δ at 60◦C 4602/363 70/30 0,359 0117 80/20 0,429 0124 90/10 0,524 0110 4602/884 70/30 0,353 0107 80/20 0,422 0110 90/10 0,527 0112 Ref. 100/0 0,726 0130 resistance lab predictor tan δ (60 ◦C) showed a remarkable advantage (lower values) for the composites comprising BR-884 at BR contents > 20 phr. In summary, the functionalization is the dominating influencing parameter in this study. The presence of the functionalization improves the rubber-filler-interaction. This leads to better dynamic and mechan­ ical properties of the model tread compound: The reinforcement index is increased and the tan δ at 60 ◦C, as lab predictor for the tire rolling resistance, is reduced while the tan δ at 0 ◦C, as lab predictor for wet grip, is similar to the non-functionalized BR. Furthermore, the Tg of the whole blend compound dominates the dynamic-mechanical behavior, as expected. In the case of BR, the functionalization has the dominating influence on the tan δ, the effect of Tg plays a minor role. The authors have no affiliation with any organization with a direct or indirect financial interest in the subject matter discussed in the manuscript. Acknowledgement The authors are grateful to Trinseo Deutschland GmbH for the sci­ entific and financial support. References [1] Europees Parlement, Co2-emissies door auto’s: feiten en cijfers [Online]. Available: https://www.europarl.europa.eu/news/nl/headlines/society/20190313STO312 18/co2-emissies-van-auto-s-feiten-en-cijfers-infografiek. [2] European Commission, Reducing CO2 emissions from passenger cars [Online]. Available: https://ec.europa.eu/clima/policies/transport/vehicles/cars en#tab-0-0. [3] R. Rauline, Comp | cd82e007e970fd87ab86d213cedcce75bcad23a0391e9464936ac76290a8c346 |
| PDF_PAGE:6 | 3.8. Stress-strain behavior The tire performance indicator (Table 7) tan δ at 0 ◦C for the wet grip shows that the wet grip performance seems to be improved with increasing SSBR content. In comparison, the different BR types do not have any significant influence. This finding does not fit to the expecta­ tion that the higher vinyl content and Tg of BR-884 would lead to a better wet performance indicator. One important aspect has to be considered: BR is added only with amounts of 10–30 phr. This means that the SBR phase is still the dominating one, the contribution of BR might not be clearly visible due to too low amounts. On top of this, an addition of 10 | cd7c2e242995b9de50258435a27c48f77212d99e54ede50bbce4348a930b30fe |
| PDF_PAGE:6 | Fig. 7 and Table 6 show the stress-strain behavior of the different SBR/BR blend compounds. The presence of BR in general leads to a decrease in the moduli at higher strain which was expected due to its Fig. 5. Payne effect of cured samples (0,56%–40%) at 60 ◦C. | b9d7eb499d8242d6fc9fa5025702472beb31184f74e520889fbb1f77e108ebf6 |
| PDF_PAGE:2 | Maghami et al. [10] tested two functionalized SBRs, namely SPRIN­ TAN™ SLR 4602 (SBR-4602) and Buna VSL VP PBR 4003. The first polymer is chain-end modified and the second one has carboxyl groups along the entire main chain for improved polymer-filler interaction. The polymers show both a high chemically bound rubber content compared to the non-functionalized reference compound, which means that they have a high polymer-filler interaction. Noticeably, the two functional­ ized SSBRs show a lower hardness, tensile strength and elongation at break related to those properties of the non-functionalized reference compound. Nevertheless, the tan δ at 60 ◦C (as passenger car tire rolling resistance indicator [12]) of the cured modified polymers were around 15% lower than the unmodified polymer, as measured at 6% strain. Moreover, the results of the rebound resilience test show the same behavior. The results of the rebound test are exactly the opposite to the values of tan δ. Hence, it shows that the addition of functional groups at the non-polar polymer chain improves the compatibility with the polar silica. Therefore, the functionalization of SSBR leads to a lower rolling resistance of the passenger car tire tread [11]. The functionalized SBR-4602 is blended with both the unfunction­ alized BR-363 and functionalized BR-884 in three ratios: 90/10, 80/20 and 70/30 (Table 2). To reinforce the compounds, precipitated silica in combination with a bifunctional organosilane and carbon black were used in all blends. The silica ULTRASIL® 7000 GR (U7000GR, granules as dosage form) is a highly dispersible filler, with a specific surface area (CTAB [13]) of 160 m2/g. Since silica is hydrophilic and the used polymers are hydrophobic an additional coupling agent (bis(triethoxysilylpropyl)di | 8adba383a36233197f489fb5788b288b9313d3d978404fbd098a7c4da31cde86 |
| PDF_PAGE:4 | Dynamic mechanical analysis (DMA) The Dynamic Mechanical Analysis (DMA) of the vulcanized rubber samples is performed in tension mode in the DMA GABO EPLEXOR of Netzsch Ger¨atebau GmbH (Selb, Germany) with a force-measuring head of 150 N according to DIN 53513 [21]. The test specimens are 50 mm long and 10 mm wide with a thickness of 2 mm. | f0df874fe9513c13c8005c22f595833802e4c0e462e503a443b2f4dd8d68dfec |
| PDF_PAGE:4 | The test is performed at 1 Hz and 60 ◦C with 1 min delay between sweeps. The Payne effect for the unvulcanized mixtures is measured from 0.56 to 100% strain. For the Payne effect of the vulcanized composites, the strain is set from 0.56 to 40% strain due to force limitations of the device. | a350e1a8a10d345e968ed5734dcead911f12acb69f69ed0c409b9468a96fd30d |
| PDF_PAGE:7 | The tire performance indicator tan δ at 60 ◦C for the rolling resis­ tance shows the expected tendency: An increase in SSBR content leads to higher tan δ values at 60 ◦C (with the exception of the BR-363-sample with a blend ratio of 90/10), indicating a worse rolling resistance. The blends with BR-884 show an even lower rolling resistance indicator than those with BR-363. | e1d9fb4c512d050ef6dfa1403b73423d8721bd6278c47d30501b35bf26a13fbe |
| PDF_PAGE:7 | The SBR-4602/ BR-884 samples show advantages in stress-strain behavior vs. BR-363 as blend partner. The rebound (25 ◦C) showed clear decrease with rising compound-Tg by rising SSBR content in the blend, but no clear differ­ ences between the blend partners BR-363 and BR-884. | bdc33ff8ac44cdb71698383f5d7bf9f6fd8c0a9a758f86a64bafb0867e698b74 |
| PDF_PAGE:3 | Vulcanization The vulcanization behavior of the compounds was measured at a frequency of 1.67 Hz and 0.5◦strain at 160 ◦C for 20 min in the Rubber Process Analyzer (RPA) of ALPHA Technologies (Hudson, Ohio, USA). Hence, t95 was determined which is the time where 95% of the maximum cure torque is reached. To evaluate the hardness and tensile properties, the raw mixture was vulcanized in a two mm thick rectan­ gular mould in the Wickert WLP 1600 (Landau, Germany) hydraulic press at 100 bar and 160 ◦C according to the determined optimum cure time t95. | 3522ced1925fae6aff4ed8ae95aa4584e56359a469c2ca2140ee6f9064dd53d4 |
