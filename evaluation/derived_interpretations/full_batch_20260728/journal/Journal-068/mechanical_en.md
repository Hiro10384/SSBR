---
schema_version: 1
visible_id: Journal-068
internal_id: 2bbb7cb1-67d1-537b-ba6b-91c16af41b5b
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3fc0969d02482b6a8ebbec5ab87f991dc2426b8abf191d67400e6feafba8ace1
full_text_sha256: 4bd39a44479a2c6f68c83a9610eb997036df800a81fc95fc3acc72b6caed8773
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-068 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-068
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluates the interfacial role and mechanical performance of functionalized liquid polyisoprene rubber (F-LIR) in SSBR/silica composites. Results indicate that moderate F-LIR additions (2–6 phr) significantly improve filler dispersion, crosslink density, and bound rubber content through end-group silane reactions with silica silanols and co-crosslinking with SSBR chains. Tensile strength, moduli, and tear strength peak at 6 phr. Dynamic mechanical analysis reveals that F-LIR incorporation elevates tan δ at 0 °C (proxy for wet skid resistance), while the 4 phr formulation exhibits the lowest tan δ at 60 °C (proxy for rolling resistance). Excess loading (>4 phr) triggers self-crosslinking and plasticization, reducing effective sulfur content and tensile strength due to stress concentration. Overall, 4 phr F-LIR delivers an optimal balance between mechanical reinforcement and the wet skid/rolling resistance trade-off.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile testing | Room temperature, crosshead speed 500 mm/min, per ASTM D412-16(2021) | M05@PDF_PAGE:7 |
| Dynamic mechanical analysis (strain sweep) | Strain range 0.1%–20%, frequency 10 Hz, temperature 40 °C | M11@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 65/66/66/65/64 | - | Explicit source-table values | M01@PDF_PAGE:12 |
| Modulus at 100% elongation | - | 2.39/2.56/2.58/2.41/1.96 | MPa | Explicit source-table values | M01@PDF_PAGE:12 |
| Modulus at 300% elongation | - | 8.20/10.02/10.91/10.01/7.75 | MPa | Explicit source-table values | M01@PDF_PAGE:12 |
| Tensile strength | - | 18.43/20.45/22.22/22.92/19.38 | MPa | Explicit source-table values | M01@PDF_PAGE:12 |
| Elongation at break | - | 517/496/481/523/534 | % | Explicit source-table values | M01@PDF_PAGE:12 |
| Tear strength | - | 34.88/35.40/36.07/36.54/32.43 | KN/m | Explicit source-table values | M01@PDF_PAGE:12 |
| tan δ at 0 °C | - | - | - | Higher than F-LIR-free sample, comparable across 2/4/6 phr, serving as a proxy for wet skid resistance | M03@PDF_PAGE:14, M06@PDF_PAGE:14, M10@PDF_PAGE:14 |
| tan δ at 60 °C | - | - | - | Lowest for 4 phr sample, serving as a proxy for rolling resistance | M06@PDF_PAGE:14, M10@PDF_PAGE:14 |

## Evidence-Bounded Professional Interpretation

- End-group silanes of F-LIR react with silica surface silanols and co-crosslink with SSBR, strengthening polymer-filler interfacial interactions and suppressing filler flocculation, thereby enhancing tensile strength and moduli at low loadings (0–6 phr). (M01@PDF_PAGE:12, M08@PDF_PAGE:1)
- At F-LIR contents exceeding 4 phr, combined self-crosslinking and plasticization effects induce stress concentration and reduce effective sulfur content, leading to decreased tensile strength. (M01@PDF_PAGE:12)
- tan δ values serve solely as indirect proxies in this work; 4 phr F-LIR achieves an optimal balance between wet skid and rolling resistance by optimizing filler networking and interfacial bonding. (M03@PDF_PAGE:14, M06@PDF_PAGE:14, M10@PDF_PAGE:14)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tested F-LIR loadings are capped at 8 phr, leaving higher concentrations unexplored
- Dynamic mechanical characterization is restricted to a single temperature (40 °C) strain sweep
- tan δ data functions solely as an indirect proxy without direct tire tread validation
- Plasticization and self-crosslinking effects at high F-LIR concentrations limit further potential for tensile strength enhancement
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | Table 3. Mechanical properties of SSBR/silica composites with different F-LIR contents. Title 1 0 phr 2 phr 4 phr 6 phr 8 phr Tensile strength (MPa) 18.43 20.45 22.22 22.92 19.38 Modulus at 100% (MPa) 2.39 2.56 2.58 2.41 1.96 Modulus at 300% (MPa) 8.20 10.02 10.91 10.01 7.75 Elongation at break (%) 517 496 481 523 534 Tear strength (KN/m) 34.88 35.40 36.07 36.54 32.43 Shore A hardness 65 66 66 65 64 It is well established that improved silica dispersion and stronger filler–polymer inter- actions positively affect the mechanical properties of vulcanizates, such as tensile strength and modulus at 100% and 300% elongation. The SSBR vulcanizates containing 6 phr F-LIR exhibited the highest tensile strength and stress at given elongation, indicating that this loading facilitated silica dispersion, reduced filler–filler networking, and enhanced inter- facial interactions. With increasing F-LIR content, tensile strength initially increased and reached a maximum at 6 phr, then decreased at higher loadings. At low F-LIR loadings (0–6 phr), the improved tensile strength can be attributed to stronger polymer–filler inter- actions: F-LIR participated in co-crosslinking with SSBR chains and reacted with surface silanol groups on silica, enhancing crosslink density and suppressing filler flocculation. At higher F-LIR contents (>4 phr), the combined effects of self-crosslinking and plasticiza- tion contributed to stress concentration and reduced effective sulfur content, leading to a decrease in tensile strength. The 300% modulus and the 100% modulus showed a trend consistent with tensile strength, and reached a maximum at 4 phr. The 300% modulus reflects the crosslinking density of vulcanized rubber. The ratio of 300% to 100% modulus, an indicator of polymer–filler interfacial streng | a83da9775448a264f78ed7e0cb77286a665ca98c4e7e2dc5ed318858a381d196 |
| PDF_PAGE:11 | The mechanical properties of the vulcanizates are shown in Figure 6 and Table 3. The Shore A hardness exhibited a slight variation with increasing F-LIR loading. When the content of F-LIR is 2 and 4 phr, the Shore A hardness value is relatively high, reaching 66 Shore A. | 6d94d1ab695a4009dcc191a310c185d46e420fd7c48c4324037f85d96a29c33a |
| PDF_PAGE:14 | Higher tan δ values at 0 ◦C are favorable for improved wet skid resistance, whereas lower tan δ values at 60 ◦C correspond to lower rolling resistance. The vulcanizates containing F-LIR exhibited higher tan δ values at 0 ◦C than the vulcanizate without F-LIR, suggesting improved wet skid resistance. Moreover, the tan δ values at 0 ◦C were comparable for the samples containing 2, 4, and 6 phr F-LIR. | 9fa6a95d328e8973968f8a3bc26175a36af9ade6c282f6e7d197bce846c39bc2 |
| PDF_PAGE:10 | Table 2. Vulcanization properties of SSBR/silica compounds with various F-LIR loadings at 160 ◦C. Title 1 0 phr 2 phr 4 phr 6 phr 8 phr T10 (min) 0.83 1.29 1.7 1.77 1.53 T90 (min) 26.63 28.93 29.08 28.49 26.46 ML 6.27 4.51 4.23 4.09 3.91 MH 34.64 30.16 28.62 27.71 26.35 MH-ML 28.37 25.65 24.39 23.62 22.44 Figure 5. (a) Strain-dependent storage modulus (G′) of SSBR/silica composites containing different amounts of F-LIR at 40 ◦C and 10 Hz. (b) Bound rubber content of uncured SSBR/silica composites. (c) Crosslink density of SSBR/silica composites determined by equilibrium swelling. | 3a98acc1ba2c9ce4d129116519d763979665c5386bc9b2c3d30a50c76012895d |
| PDF_PAGE:7 | The tensile testing was analyzed by using tensile tester (GOTECH Testing Machines Co., Ltd., Taichung City, Taiwan) in accordance with ASTMD412-16(2021) [37] at room temperature. The measurements were carried out at a crosshead speed of 500 mm/min. The tensile strength, elongation at break, stresses at 100% and 300% strain were obtained from the stress–strain curve. | d1e0bfcc998c4d90c87c39f46c078da8cc369c3325ef61b914d002ff07be71af |
| PDF_PAGE:14 | Moreover, the tan δ values at 0 ◦C were comparable for the samples containing 2, 4, and 6 phr F-LIR. However, the vulcanizate containing 4 phr F-LIR exhibited the lowest tan δ value at 60 ◦C, indicating the lowest rolling resistance among all F-LIR-containing samples. Overall, the incorporation of 4 phr F-LIR effectively improved silica dispersion, weakened filler networking, and enhanced filler–rubber interfacial interactions, thereby achieving an improved balance between wet skid resistance and rolling resistance. | badcf3560e38b1c10a0e87bac08d110a368604d52325e03675f9d1b9d3853737 |
| PDF_PAGE:1 | Fourier transform infrared spectroscopy (FT-IR) and proton nuclear magnetic resonance spectroscopy (1H-NMR) were used to confirm the successful introduc- tion of silyl groups at the chain ends of liquid polyisoprene. The optimal loading of F-LIR in SSBR was evaluated through bound rubber content, dynamic mechanical analysis, and mechanical performance testing. The results demonstrated that F-LIR improved the tensile strength, modulus at 300% elongation, and bound rubber content of SSBR composites. | 28e31723dcfa12bc56a1d34176d57acb3008cad50181eadd00ce97a69fa6993c |
| PDF_PAGE:1 | The optimal loading of F-LIR in SSBR was evaluated through bound rubber content, dynamic mechanical analysis, and mechanical performance testing. The results demonstrated that F-LIR improved the tensile strength, modulus at 300% elongation, and bound rubber content of SSBR composites. These enhancements are attributed to the reaction between the silyl groups of F-LIR and surface hydroxyl groups of silica, together with the co-crosslinking interaction between F-LIR and SSBR. | 8ec877e2cf257f346d857d6a6eef7ded36d29236a4d5f1559497ec45118e3170 |
| PDF_PAGE:14 | The reactive F-LIR not only acted as a plasticizer but also participated in co-crosslinking with the matrix, reducing the Payne effect and improving bound rubber content, curing behavior, and mechanical properties. Vulcanizates containing 4 phr F-LIR exhibited the best overall performance, with optimal tensile strength, modulus, and interfacial reinforcement while maintaining a favorable balance between wet skid and rolling resistance. These results demonstrate that F-LIR is an effective multifunctional additive and a promising strategy for high-performance green tire materials. | 99ed3ae1225b5dd995f50267efc7cbb82a9fc903b5c30a6e33772b5603ef525b |
| PDF_PAGE:14 | The tanδ values at 0 ◦C and 60 ◦C are closely related to the wet skid resistance and rolling resistance of tire tread compounds, respectively. Higher tan δ values at 0 ◦C are favorable for improved wet skid resistance, whereas lower tan δ values at 60 ◦C correspond to lower rolling resistance. | 4239f4dac32b81bc01aafe3aaa7676652128b579f992048d276fb4ddd28ca238 |
| PDF_PAGE:7 | and the frequency was 10 Hz. For the strain sweep, the strain range was from 0.1% to 20% at 10 Hz and the temperature was 40 ◦C. The elastic modulus, loss modulus and tanδ were acquired through these two kinds of sweep. | 1047daab910366b736211e7723ebe3ab5dd2ddbd0bbae5d37b2b436424bfdfc1 |
| PDF_PAGE:16 | Effects of cashew nut shell liquid as a plasticizer on cure characteristics, processability, and mechanical properties of 50: 50 NR/EPDM blends: A comparison with paraffin oil. 2007, 106, 2696–2702. [CrossRef] 14. | cc195147ddce64dbba53f87449b6f0b2d349d7ac7c94fd32a4f65b1696637cbc |
