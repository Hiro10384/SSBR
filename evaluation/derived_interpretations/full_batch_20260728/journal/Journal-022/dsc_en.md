---
schema_version: 1
visible_id: Journal-022
internal_id: 93191a56-9e7e-586d-ae57-2c5da51f735c
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 10aa7c17ec469c978c536f247a81c31badd353ed8cfc51bfe341a8ff514292dc
full_text_sha256: fdb2ab1734a703dbb14bca424e6d71e086a6ba4d07b4289139ba26aa4b507690
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Journal-022 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-022
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

DSC thermal analysis reveals that grafting different functional groups significantly affects the glass transition temperature (Tg) of SSBR. Grafting polar hydroxyl groups causes a substantial Tg increase, flexible alkyl chains partially offset intermolecular interactions leading to a moderate Tg rise, while low-polarity siloxane groups have negligible impact on Tg. The significant Tg elevation in vulcanized composites is attributed to the restriction of rubber chain motion by an interfacial “glass polymer layer”.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential scanning calorimetry (DSC) | Mettler-Toledo DSC instrument under nitrogen atmosphere at a heating rate of 10 °C min⁻¹ from 80 to 160 °C | D01@PDF_PAGE:2, D02@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tg change of SSBR-g-MPL70 | SSBR-g-MPL70 | - | - | Significantly increased compared to neat SSBR | D03@PDF_PAGE:3, D04@PDF_PAGE:3 |
| Tg change of SSBR-g-MUA70 | SSBR-g-MUA70 | - | - | Slightly higher than neat SSBR, increase lower than MPL70 | D04@PDF_PAGE:3, D06@PDF_PAGE:3 |
| Tg change of SSBR-g-MPTES70 | SSBR-g-MPTES70 | - | - | No significant change compared to neat SSBR | D06@PDF_PAGE:3 |
| Tg change of silica/F-SSBR vulcanizates | Silica/F-SSBR vulcanizates | - | - | Significantly increased compared to silica/SSBR vulcanizate | D05@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- The significant Tg increase in SSBR-g-MPL70 is attributed to grafted polar hydroxyl groups enhancing intermolecular interactions. (D03@PDF_PAGE:3, D04@PDF_PAGE:3)
- Flexible alkyl side chains introduced in SSBR-g-MUA partially offset intermolecular interactions, moderating the Tg rise. (D06@PDF_PAGE:3)
- Due to the low polarity of siloxane groups, the Tg of SSBR-g-MPTES70 did not change significantly compared to SSBR. (D06@PDF_PAGE:3)
- The significant Tg elevation in vulcanized composites is attributed to the restriction on movement of rubber chains by the “glass polymer layer” at the silica interface. (D05@PDF_PAGE:8)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- The DSC heating range (80–160 °C) may not capture critical low-temperature transitions relevant to cold-weather performance.
- The source states Tg was measured using DSC thermograms but does not specify whether onset, midpoint, or inflection point criteria were applied.
- Measurements performed on neat polymers/vulcanizates may mask complex interfacial dynamics present in filled composite systems.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | All polymers were run in tetrahydrofuran at 30 °C with a rate of 1.0 mL min 1. Linear polystyrene standards were used for calibration. Diﬀerential scanning calorimetry (DSC) was carried out on a Mettler-Toledo DSC instrument at a heating rate of 10 °C min 1 from 80 to 160 °C. | 984663a68c3ce47772649e4289bc22d8823c3f2b5ec4530fd0ef02b90b2fb75e |
| PDF_PAGE:2 | Diﬀerential scanning calorimetry (DSC) was carried out on a Mettler-Toledo DSC instrument at a heating rate of 10 °C min 1 from 80 to 160 °C. All the samples were measured under nitrogen atmo- sphere. The weight loss values of silica/F-SSBR compounds were measured using a Q5000-TA instrument from 40 to 750 °C under nitrogen atmosphere. | 7f1fba838871c40ec55295801031b2c3c23875ed39956d6a5e647ac072f5e232 |
| PDF_PAGE:3 | The glass transition temperature values of SSBR and F-SSBRs were measured using DSC thermograms, and the results are shown in Fig. The Tg values of F-SSBRs with diﬀerent func- tional groups exhibited diﬀerent variation trends. The Tg of SSBR-g-MPL70 increased signicantly owing to the graed polar hydroxyl groups. | 32ef8210130761d2d08f7a70eea9b77321cdb56e17517e28439cdb7bc643eec9 |
| PDF_PAGE:3 | The Tg of SSBR-g-MPL70 increased signicantly owing to the graed polar hydroxyl groups. The Tg of SSBR-g-MUA70 was slightly higher than that of SSBR; its increased range was lower than that of SSBR-g-MPL70. | 968f994fc0a87b9a36dcd721345c0c4f2e036b08c0cdad4eff3358b2fbdc783c |
| PDF_PAGE:8 | 8(C) and Table S6†). As listed in Table S6,† the Tg values of the silica/F-SSBR vulcanizates increased signicantly compared with that of the silica/SSBR vulcanizate owing to the restriction on movement of the rubber chains by the “glass polymer layer”.53,54 | 5c995bc9acbae7c372d33ecbd7e2901dbbd20824f479dd5655926e0f828f9072 |
| PDF_PAGE:3 | its increased range was lower than that of SSBR-g-MPL70. This was because the introduction of exible alkyl side chains partially oﬀset the intermolecular interactions within SSBR-g-MUA. Moreover, because of the low polar of siloxane groups, the Tg of SSBR-g-MPTES70 did not change signicantly compared with that of SSBR. | a608c0c5c289f13358fb2f82cda8b3d2dd6b676d307b826b0a296235cdb07541 |
| PDF_PAGE:3 | 2 DSC curves of SSBR and F-SSBRs. | 4e62ac81a6fa5bf5aa0e9d3931139c54e542cc693245c87b72c95be7dcea4ffd |
