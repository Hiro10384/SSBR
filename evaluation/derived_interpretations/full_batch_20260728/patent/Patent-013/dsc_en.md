---
schema_version: 1
visible_id: Patent-013
internal_id: f4ebd9bc-3611-5015-9c07-c6fe130c0858
library: patent
document_type: patent
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: b4ef775d1f60fe9a2989dcd21e73698a4a3d0d88e54490344bb9151115ee0903
full_text_sha256: 290dea526db04fbbb6fbb60b7e191c63f33c49b964517d8c17abe04d57f30c54
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Patent-013 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-013
- **Library:** patent
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Differential scanning calorimetry (DSC) was used to determine the glass transition temperature (Tg) as a peak midpoint at a heating rate of 10°C/min per ASTM D7426. Formulation tables list various functionalized SBRs with Tgs ranging from -23°C to -80°C. Comparative examples blend high/low Tg SBRs or a single low Tg SBR, whereas inventive examples blend two low Tg SBRs, yielding comparable or superior predicted wet, rolling resistance, and snow performance. Patent claims specify Tg1 from -70 to -50°C and Tg2 from -110 to -70°C, with a minimum temperature difference of 10°C.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| DSC Tg Determination | Peak midpoint method, heating rate 10°C/min, according to ASTM D7426 or equivalent | D03@PDF_PAGE:3, D07@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tg of SBR1 | SBR1 | -23 | °C | High Tg reference polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Tg of SBR2 | SBR2 | -73 | °C | Low Tg functionalized polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Tg of SBR3 | SBR3 | -60 | °C | Functionalized polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Tg of SBR4 | SBR4 | -60 | °C | Functionalized polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Tg of SBR5 | SBR5 | -80 | °C | Functionalized polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Tg of SBR6 | SBR6 | -55 | °C | Functionalized polymer | D01@PDF_PAGE:6, D04@PDF_PAGE:6 |
| Predictive tire performance (Wet/RR/Snow) | I-1, I-2 | - | - | Comparable or better compared to C-1 to C-4 | D02@PDF_PAGE:6, D01@PDF_PAGE:6 |
| Patent claim Tg1 range | - | -70 to -50 | °C | Claimed range for first functionalized SBR | D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7 |
| Patent claim Tg2 range | - | -110 to -70 | °C | Claimed range for second functionalized SBR | D08@PDF_PAGE:2, D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7 |
| Patent claim Tg2 - Tg1 difference | - | >= 10 | °C | Minimum temperature difference required by patent | D07@PDF_PAGE:3, D08@PDF_PAGE:2, D09@PDF_PAGE:2, D12@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Blending two functionalized SBRs both with Tg below -50°C provides comparable or superior predictive low-temperature snow performance relative to formulations containing a high Tg SBR, without sacrificing wet traction or rolling resistance. (D02@PDF_PAGE:6)
- Patent claims define a compositional window requiring Tg1 between -70°C and -50°C and Tg2 between -110°C and -70°C, with a minimum separation of 10°C, to balance compound low-temperature flexibility, processability, and overall road performance. (D07@PDF_PAGE:3, D08@PDF_PAGE:2, D09@PDF_PAGE:2, D10@PDF_PAGE:2, D12@PDF_PAGE:7)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- The evidence only contains formulation tables and patent claim Tg range statements, lacking measured DSC curves, actual Tg values for specific samples, or comparisons in the cured state.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Table 1 C-1 C-2 C-3 C-4 I-1 I-2 SBR1 (functionalized, Tg -23°C)1 30 0 0 40 0 0 SBR2 (functionalized, Tg -73°C)2 70 0 0 0 30 0 SBR3 (functionalized, Tg -60°C)3 0 100 0 0 0 0 SBR4 (functionalized, Tg -60°C)4 0 0 100 0 0 0 SBR5 (functionalized, Tg -80°C)5 0 0 0 60 0 20 SBR6 (functionalized, Tg -55°C)6 0 0 0 0 70 80 Hydrocarbon Traction Resin 10 10 10 10 10 10 Petroleum oil 28 28 28 28 28 28 Precipitated silica 90 90 90 90 90 90 Silane coupling agent 9 9 9 9 9 9 Antidegradants 4.8 4.8 4.8 4.8 4.8 4.8 Stearic acid 5 5 5 5 5 5 Sulfur 1.3 1.3 1.3 1.3 1.3 1.3 Zinc oxide 1.8 1.8 1.8 1.8 1.8 1.8 Cure accelerators 4.8 4.8 4.8 4.8 4.8 4.8 25 30 35 | 1eba129c4e0b1bb696638d125bf995d6a81f164b61f42e1a01c3bbcc310a1bfc |
| PDF_PAGE:6 | Samples C1 to C4 were made for comparative purposes to contain 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. The inventive examples, on the other hand, contain a combination of two low Tg functionalized SBRs. [0049] It is observed that a combination of two functionalized polymers, both of which having Tg below -50 °C, provides similar or better predictive properties for Wet, RR and Snow in comparison to 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. | f627b04c9a77876593cc10d83f96131076e37ef5b998422211315906e8d05d1b |
| PDF_PAGE:3 | Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D7426 or equivalent. [0016] A reference to glass transition temperature, or Tg, of a resin is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D6604 or equivalent. [0017] The rubber composition may include from 0 to 40 phr of one or more additional rubbers or elastomers containing olefinic unsaturation. | 916a9860403d73ae5f7fb79f628d565c349fa297ce0b98287ea1225ac253cfa7 |
| PDF_PAGE:6 | 1 Solution polymerized styrene-butadiene rubber, Tg = -23°C, end functionalized with sulfide and alkoxysilane groups as SE SLR 4602 from Trinseo 2 Solution polymerized styrene-butadiene rubber, Tg= -73°C, functionalized, as F1810 from LG Chem. 3 Solution polymerized styrene-butadiene rubber, Tg = -60°C, end functionalized with sulfide and alkoxysilane groups as SE SLR 3402 from Trinseo 4 Solution polymerized styrene-butadiene rubber, Tg= -60°C, end functionalized with aminoalkoxysilane groups, from Goodyear. 5 Solution polymerized styrene-butadiene rubber, Tg= -80°C, end functionalized with aminoalkoxysilane groups, from Goodyear. | a24b779810c3e1ae12c30637c9c78b961f901ec70da010d5b19cf458c4ed1cb5 |
| PDF_PAGE:7 | C-1 C-2 C-3 C-4 I-1 I-2 SBR2 (functionalized, Tg -73°C) 70 0 0 0 30 0 SBR3 (functionalized, Tg -60°C) 0 100 0 0 0 0 SBR4 (functionalized, Tg -60°C) 0 0 100 0 0 0 SBR5 (functionalized, Tg -80°C) 0 0 0 60 0 20 SBR6 (functionalized, Tg -55°C) 0 0 0 0 70 80 | ed465efacda21844548f1ace0707f5086ff2c6092ca8b63f8e04fa57e0e3ede9 |
| PDF_PAGE:6 | Rubber compounds were mixed in a multi-step mix procedures following the compositions given in Table 1, with all amounts in phr. Cured samples were tested for physical properties with results give in Table 2. Samples C1 to C4 were made for comparative purposes to contain 1) a combination of a high and a low Tg functionalized SBR and 2) 100 phr of a low Tg functionalized SBR. | 35efaa0c54cb25f65c8ac80d54cd659c487864e3630198b95b99af9d4751e61f |
| PDF_PAGE:3 | alternatively, Tg2 - Tg1 is at least 15°C, alternatively, Tg2 - Tg1 is at least 20°C. [0015] A reference to glass transition temperature, or Tg, of an elastomer or elastomer composition, where referred to herein, represents the glass transition temperature(s) of the respective elastomer or elastomer composition in its uncured state or possibly a cured state in a case of an elastomer composition. Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10°C per minute according to ASTM D7426 or equivalent. | 732d0b20cd9f247323493ac5b8f29d479611c854f40d7fc85f05563d26d004e4 |
| PDF_PAGE:2 | from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to - 70°C; wherein Tg2 - Tg1 is at least 10°C (i.e. the difference between Tg2 and Tg1 is at least 10°C and Tg2 is higher than Tg1); | 3c39ecabed2f1baa5f0ebd72ef04dbdc849f071e06cc4e03a61a0f2173915354 |
| PDF_PAGE:2 | [0008] There is disclosed a pneumatic tire comprising a vulcanization rubber composition, the vulcanizable rubber composition comprising: from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C; from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to - 70°C; | eaaa43272029b85ba4286da5b9616d9aa737d6e576aa0a301ebdec010fdc0aed |
| PDF_PAGE:2 | from 0 to 50 phr of a hydrocarbon resin; and from 10 to 50 phr of an oil. [0009] The vulcanizable rubber composition includes from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C, and from 10 to 50 phr of a second function- alized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to -70 °C. | 051de9f615dd46b6e4459bef76b118d5bc94c0506420b97b9a73c76ef388c20b |
| PDF_PAGE:4 | The BR preferably has at least a 90 percent cis 1,4-content. [0024] In one embodiment, the additional elastomer is from 10 to 30 phr of a styrene-butadiene rubber with a Tg ranging from -20 to -40°C. In one embodiment, the additional elastomer is an end-functionalized styrene-butadiene rubber with a Tg ranging from -20 to -40°C. | 1f8559db6264ee27721ca15f5b5ac1e41799cc1d585d0fa5120461fe55146b8b |
| PDF_PAGE:7 | from 30 to 90 phr of a first functionalized styrene-butadiene rubber having a glass transition temperature Tg1 ranging from -70 to -50°C; from 10 to 50 phr of a second functionalized styrene-butadiene rubber having a glass transition temperature Tg2 ranging from -110 to -70°C; | 309d0a872451ab5fb374358c717ac9e7a2a2980ac6b1638a133132fad4bdcad5 |
