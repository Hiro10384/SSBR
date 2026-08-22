---
schema_version: 1
visible_id: Journal-003
internal_id: d4db7d54-5ddf-564e-874a-e1695b2bf079
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 7a3d1d8e425e0fc175249aed3cb687dab664d9e44f1fe0a5e5acad4ec0842511
full_text_sha256: abe43f3763f4805a1977eb030e9b383bb8dae3efb785fd4573763cdf5408182a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-003 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-003
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

End-capping with large-volume groups (TBCSi) minimally affects vulcanization kinetics but significantly enhances carbon black dispersion. Modified T-SSBR composites exhibit superior tensile strength, elongation at break, resilience, and lower compression heat build-up, attributed to restricted chain-end mobility reducing internal friction. Dynamic mechanical analysis confirms that end-group immobilization suppresses the Payne effect and optimizes the tan δ balance for wet skid (0 °C) and rolling resistance (60 °C).

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic mechanical property (strain sweep) | Temperature 60 °C, strain 0.28% to 42%, frequency 10 Hz | M03@PDF_PAGE:3 |
| Dynamic mechanical property (temperature sweep) | Temperature -100 °C to 100 °C, heating rate 3 °C/min, frequency 10 Hz, strain amplitude 0.1% | M11@PDF_PAGE:3 |
| Tensile and hardness testing | Tensile rate 500 mm/min (ASTM D638), Shore A hardness apparatus | M12@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | A1/A2/A3/A4 | 75/71/73/74 | - | Explicit source-table values | M05@PDF_PAGE:6 |
| Modulus at 300% elongation | A1/A2/A3/A4 | 12.9/12.6/13.3/12.3 | MPa | Explicit source-table values | M05@PDF_PAGE:6 |
| Tensile strength | A1/A2/A3/A4 | 15.5/17.3/19.0/18.2 | MPa | Explicit source-table values | M05@PDF_PAGE:6 |
| Elongation at break | A1/A2/A3/A4 | 351/384/413/414 | % | Explicit source-table values | M05@PDF_PAGE:6 |
| Permanent set | A1/A2/A3/A4 | 8/5/5/8 | % | Explicit source-table values | M05@PDF_PAGE:6 |
| Compression heat build-up | A1/A2/A3/A4 | 15.1/11.0/12.5/13.5 | °C | Explicit source-table values | M05@PDF_PAGE:6 |
| Glass transition temperature (Tg) | A1 | -21.6 | °C | - | M02@PDF_PAGE:5 |
| Glass transition temperature (Tg) | A2 | -24.6 | °C | - | M02@PDF_PAGE:5 |
| Glass transition temperature (Tg) | A3 | -19.5 | °C | - | M02@PDF_PAGE:5 |
| Glass transition temperature (Tg) | A4 | -20.9 | °C | - | M02@PDF_PAGE:5 |
| tan δ (0 °C) | A2 | 0.25 | - | - | M02@PDF_PAGE:5 |
| tan δ (60 °C) | A2 | 0.07 | - | - | M02@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- TBCSi end-groups exert minimal influence on scorch (t10) and optimum cure (t90) times, yielding similar vulcanization characteristics across compounds. (M01@PDF_PAGE:5)
- A1 exhibits the highest Shore A hardness (75), attributed to inferior carbon black dispersion relative to T-SSBR variants. (M01@PDF_PAGE:5, M05@PDF_PAGE:6)
- T-SSBR composites (A2-A4) demonstrate markedly improved tensile strength, elongation at break, and tear strength compared to baseline SSBR (A1), correlating with enhanced CB dispersion. (M01@PDF_PAGE:5)
- Higher molecular weight in A3 yields superior tensile strength, elongation, and 300% modulus versus A2. (M01@PDF_PAGE:5)
- Despite comparable structural parameters, A3 outperforms A4 in tensile strength, modulus, and tear strength due to stronger chain-end immobilization promoting molecular orientation under stress. (M05@PDF_PAGE:6)
- T-SSBR formulations show significantly higher resilience and lower compression heat build-up than A1, reflecting reduced internal friction from immobilized chain terminals. (M05@PDF_PAGE:6)
- Dynamic cutting resistance ranks A1 > A4 > A3 > A2; A1's rapid stress relaxation facilitates external force buffering, linking performance to both relaxation kinetics and molecular weight. (M05@PDF_PAGE:6)
- Strain-sweep tan δ profiles reveal A1 peaks near 10% strain due to CB aggregate breakdown, whereas A2-A4 rise steadily, indicating stable dispersion and reduced terminal chain friction. (M06@PDF_PAGE:5)
- Payne effect magnitude (ΔG0) follows A1 > A4 > A3 > A2, confirming optimal CB dispersion in A2 and A3 matrices. (M09@PDF_PAGE:4)
- A2-A4 exhibit lower tan δ at 60 °C and higher hysteresis at 0 °C relative to A1, indicating favorable trade-offs for tire rolling resistance and wet-skid resistance. (M06@PDF_PAGE:5, M07@PDF_PAGE:5, M10@PDF_PAGE:5)
- End-capped chain segments increase segmental transforming resistance from frozen to high-elastic state, elevating Tg in A3 versus A1 despite similar composition. (M10@PDF_PAGE:5)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Dynamic mechanical tan δ data serve as proxies for tire rolling resistance and wet-skid performance rather than direct full-scale tire tests.
- Stress relaxation measurements were conducted at fixed high strain (70%) and elevated temperature (100 °C), which may not fully replicate service conditions.
- Morphological conclusions rely on thin-section TEM at -100 °C, potentially introducing cryogenic preparation artifacts.
- Comparative rankings assume constant filler loading and processing history across all compounds.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | The data in Table 4 show that the scorch time (t10) and optimum cure time (t90) of A1eA4 composites are similar, which indicates that TBCSi lying at the end of molecular chain has little effect on the vulcanizing characteristics of SSBR. The hardness of A1 is the high- est, which is related to the poor CB dispersion in SSBR. The tensile strength, elongation at break and tear strength of T-SSBR (A2eA4) composites are markedly higher than those of SSBR (A1), owing to better CB dispersion in T-SSBR matrix. Compared with A2, A3 with higher molecular weight displays larger tensile strength, elongation at break and modulus at 300%. The tensile strength, modulus at | c86fdecb94f58c288284b69174be74f9d25c2c4b95600d3ff6c34eca05dafa1b |
| PDF_PAGE:5 | Fig. 6. Tan d versus Temperature curves of T-SSBR/CB and SSBR/CB composites. Table 3 Tg and tan d of T-SSBR/CB and SSBR/CB composites. Compound no. A1 A2 A3 A4 Tg °C -21.6 -24.6 -19.5 -20.9 tan d (0 °C) 0.24 0.25 0.33 0.29 tan d (60 °C) 0.10 0.07 0.08 0.08 | 25024743278284ccb894c982da6bbc6b5066e19e7ddeee02c0e62615dfdbc925 |
| PDF_PAGE:3 | Dynamic mechanical property (strain sweep) was determined by RPA2000 Rubber Process Analyzer, produced by Alpha Technologies Co. The testing temperature was 60 °C, the strain was varied from 0.28% to 42% and the frequency was 10Hz (vulcanizates). Dynamic mechanical property (temperature sweep) was deter- mined by VA3000 Dynamic Mechanical Thermal Analyzer, produced by 01dB-Metravib, France. | 5de783ae0dd2662a4e93e4880b77b97812cfe603365a439d05c73563837089c4 |
| PDF_PAGE:4 | STBH and SSBH respectively stand for the peak area of 10 H in TBCSi- benzeneand 5H inSSBR-benzene;Mnstandsfor thenumber-average molecular weight of the polymer; Ms stands for the molecular weight of Styrene; St% represents styrene content. The end-capping efﬁ- ciency, calculated by the upper formula, is shown in Table 1. 3.2. Stress relaxation 3.4. Dynamic mechanical properties 3.4.1. Strain-sweep spectra G0w3% and tan dw3% curves of T-SSBR/CB and SSBR/CB composites are shown in Fig. 5. | f17a661ad746b767480cec3a662014feb5eb0eeac770555777d82e30ee298d91 |
| PDF_PAGE:6 | Table 4 Vulcanizing and mechanical properties of T-SSBR/CB and SSBR/CB composites. Compound no. A1 A2 A3 A4 t10 (m:s) 4:47 4:09 4:05 4:29 t90 (m:s) 7:41 7:17 7:55 8:16 Shore A Hardness 75 71 73 74 Tensile strength (MPa) 15.5 17.3 19.0 18.2 Modulus at 300% (MPa) 12.9 12.6 13.3 12.3 Elongation at break (%) 351 384 413 414 Permanent set (%) 8 5 5 8 Tear strength (KNm-1) 32.8 33.7 33.1 32.9 Resilience (%) 31 47 40 38 Dynamic cutting resistance (g) 4.77 5.52 5.29 5.17 Compression heat build-up (°C) 15.1 11.0 12.5 13.5 Compression permanent set (%) 2.71 1.43 1.66 2.02 300% and tear strength of A3 are bigger than those of A4 although the structural parameters of A3 and A4 are similar, which illustrates that the remarkable immobilization of chain ends creates a greater degree of orientation in the force ﬁeld, so the mechanical properties of TS-SSBR are superior to those of TB-SSBR [29]. The resilience of T- SSBR (A2eA4) is signiﬁcantly higher than that of SSBR (A1), and the compression heat build-up is lower than that of A1. This is consistent with the lower internal friction of T-SSBR. With regard to the dynamic cutting resistance A1 is the best, followed by A4, A3 and A2 in sequence. The dynamic cutting resis- tance is related to both stress-relaxation properties and molecular weight. A1 composite with the shortest stress-relaxation time is easy to buffer the stress when suffering external forces, which is | 78badb81de413bd9fa1b90b6d8b1cd91deca1580e3aa3dce000e21110ad698ef |
| PDF_PAGE:5 | T-SSBR than that in SSBR. This reveals that T-SSBR with 3-5 styrene unit and TBCSi at the end of molecular chains could enhance the adsorption to CB surface and improve CB dispersion in the rubber matrix. Fig. 5 (b) displays that tan d of A1 increases with increasing 3% and presents one peak at about 10% strain, while A2eA4 are basi- cally rising steadily. This may be because the larger CB aggregatesin A1 composite are easy to breakdown at high 3%, leading to the decrease in G0 of A1 composite, and then tan d of A1 composite increases again after 20% strain. Due to good CB dispersion, the internal friction of A2eA4 composites mainly results from the fric- tion loss of molecular chains with increasing 3%. Compared with tan d of A1, that of A2eA4 composites are smaller, which indicates large-volume functional groups at the end of molecular chains immobilize the mobility of the free chain terminals and reduce the friction loss of the chain terminals. The tan d of T-SSBR presents A2<A3<A4 under the same strain, which indicates that the immo- bilization effect of TS-SSBR is the most signiﬁcant, leading to the remarkable decrease in the internal friction. a good correlation with the rolling resistance of tires. On the other hand, it has been widely believed that the hysteresis at low temperature, related to the high-frequency nature of the dynamic strain involved in the skid process, is of importance. Therefore, lower tan d at higher temperature (60 °C) and higher hysteresis at lower temperature (0 °C) will be favorable for both rolling resis- tance and wet-skid resistance [27]. The temperature dependence of tan d and Tg of four kinds of SSBR composites with a constant frequency are shown in Fig. 6 and Table 3. | f8a33bcc88be64c36813c673ab71f0ab528ece6531b1e8af8f3cf5073eee1080 |
| PDF_PAGE:5 | Therefore, lower tan d at higher temperature (60 °C) and higher hysteresis at lower temperature (0 °C) will be favorable for both rolling resis- tance and wet-skid resistance [27]. The temperature dependence of tan d and Tg of four kinds of SSBR composites with a constant frequency are shown in Fig. 6 and Table 3. | 25d02923c61fbffbe5d3bf46ff3b34c3a89ca3d1617aea23ef8efc3e946ffc84 |
| PDF_PAGE:3 | Stress relaxation was determined by RPA2000 Rubber Process Analyzer, produced by Alpha Technologies Co. The temperature was 100 °C, the strain was 70%, the preheat time was 300s and the test time was 120s. The stress-relaxation time (i.e., the time needed for the stress to decrease to 0.368 of the initial stress under constant strain and temperature) was determined. | bcc4d33a12b7a160243fd8a4632858e34ac0fd1c5f54a3d070b55432d2b374b8 |
| PDF_PAGE:4 | The stress-relaxation curves and time of T-SSBR/CB and SSBR/CB compounds are shown in Fig. 3 and Table 2. Fig. 5 (a) shows that the decreasing amplitude (DG0) of G0 with increasing strain (3%) is A1> A4> A3> A2. This indicates that Payne effect of A1 is the highest, thatof A2 is the lowest and thatof A3 is close to that of A2 [25,26], which illustrates that CB disperses better in | 4b955b38c0f4f0852068e3f3594c35f8bd6b2031167b290a05808638b2ed4283 |
| PDF_PAGE:5 | 6 and Table 3, Tg of A2 is the lowest, which is related to its low St and Bv content. The structural parameters of A3 and A1 are similar, however, Tg of A3 is higher than that of A1, which shows that the molecular chain ends with large-volume functional groups could increase the trans- forming resistance of the chain segments from frozen state to high elastic state. Tan d values of A2eA4 are higher than those of A1 at 0 °C and lower than those of A1 at 60 °C (i.e., the wet-skid resistance and rolling resistance of A2eA4 are superior to those of A1). | cee9d972ae9a2443ba3380282fb6d446632594306cbbbf03c5b0411f64f564ed |
| PDF_PAGE:3 | Dynamic mechanical property (temperature sweep) was deter- mined by VA3000 Dynamic Mechanical Thermal Analyzer, produced by 01dB-Metravib, France. Testing conditions: the temperature was from -100 °C to 100 °C, the speed of temperature rise was 3 °C/min, the frequency was 10Hz and the strain amplitude was 0.1% (operated in a rectangular tension mode). | d9de2fcf5a0d62e6a89b7d7d193c94b206dc3c33bf6d2562d3892293a781bdad |
| PDF_PAGE:3 | Mechanical properties were measured according to ASTM D638 by CMT4104 Electrical Tensile Tester produced by Shenzhen SANS Test Machine Co., Ltd. China, at a tensile rate of 500 mm/min. Shore A hardness of the vulcanizates was measured with a rubber hard- ness apparatus produced by the 4th Chemical Industry Machine Factory Shanghai, China. | 7eca6b0ee52a7f36d54380f3bd0fe6d0a8cbe544bccd57049e51650c5b44fabc |
