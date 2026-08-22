---
schema_version: 1
visible_id: Journal-068
internal_id: 2bbb7cb1-67d1-537b-ba6b-91c16af41b5b
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3fc0969d02482b6a8ebbec5ab87f991dc2426b8abf191d67400e6feafba8ace1
full_text_sha256: 4bd39a44479a2c6f68c83a9610eb997036df800a81fc95fc3acc72b6caed8773
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-068 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-068
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

This study utilizes 1H-NMR spectroscopy to confirm the end-group functionalization and backbone microstructure of liquid polyisoprene rubber (LIR) grafted with KH-560 during the termination stage of anionic polymerization. Spectra show preserved characteristic proton peaks for cis-1,4, trans-1,4, and 3,4-structures, alongside a new signal at 3.5 ppm corresponding to methoxysilyl groups, confirming successful terminal grafting without backbone alteration. Combined with complementary techniques, the end-group functionalization efficiency is approximately 60%.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H-NMR spectroscopy | Instrument Avance 500 MHz (Bruker), sample ~20 mg F-LIR dissolved in CDCl3 containing 0.03% TMS, room temperature | N07@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Chemical shift of α-CH3 protons in cis-1,4 structure | LIR, F-LIR | 1.64~1.68 | ppm | Peak assignment clear, retained in both samples | N01@PDF_PAGE:7 |
| Chemical shift of α-CH3 protons in trans-1,4 structure | LIR, F-LIR | 1.56~1.62 | ppm | Peak assignment clear, retained in both samples | N01@PDF_PAGE:7 |
| Chemical shift of vinyl protons in c=CH2 of 3,4-structure | LIR, F-LIR | 4.25~4.85 | ppm | Peak assignment clear, retained in both samples | N02@PDF_PAGE:7 |
| Chemical shift of δ-CH= protons in 1,4-structure | LIR, F-LIR | 4.85~5.15 | ppm | Peak assignment clear, retained in both samples | N02@PDF_PAGE:7 |
| Characteristic resonance for 1,2-structure | LIR, F-LIR | - | ppm | No characteristic peak detected at ~5.70 ppm, indicating backbone predominantly consists of 1,4- and 3,4-configurations | N03@PDF_PAGE:8 |
| End-group functionalization efficiency | F-LIR | ~60 | % | Confirmed successful grafting ratio combining FT-IR and 1H-NMR | N09@PDF_PAGE:14, N10@PDF_PAGE:14 |

## Evidence-Bounded Professional Interpretation

- Comparative 1H-NMR spectra confirm that functionalization agent reactions occur exclusively at the anion active species termini, leaving the polymer backbone microstructure (cis/trans-1,4 and 3,4 ratios) unaltered. (N03@PDF_PAGE:8, N08@PDF_PAGE:7)
- The newly added methoxysilyl signal at 3.5 ppm directly visualizes successful end-group modification, enabling F-LIR to act as a multifunctional interfacial bridge between silica and the rubber matrix. (N01@PDF_PAGE:7, N06@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- NMR qualitatively confirms end-group presence via peak shifts alone; quantitative efficiency relies on combined FT-IR/GPC analysis
- Testing utilized CDCl3 solvent; potential solvent effects on end-group signal resolution were not investigated
- Relaxation time measurements were not performed to derive crosslink molecular weight (Mc)
- Absolute functionality or precise average number of grafted silane groups per polymer chain was not calculated
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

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
