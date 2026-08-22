---
schema_version: 1
visible_id: Journal-063
internal_id: e906e13d-c925-5ad6-8029-14262a83cdef
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 2c878cb47eb3c0b9e694babc3f3d05ce616d271b082121e61e6dcfa3d36b1423
full_text_sha256: c034f25f5cefe269eb7176c4f8d9aedede5161ac3a4d7c0e7e37e8af61764fa4
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-063 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-063
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Reports bulk glass transition temperatures for four polymers via DSC and correlates them with dynamic shear analysis of temperature effects on filler network load-bearing capacity (ΔG’). Indicates that bulk Tg differences become less critical near SSBR Tg, while filler connectivity dominates at elevated temperatures.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| DSC glass transition temperature determination | Data reported from Table 1 | D01@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Polymer Tg (DSC) | SPRINTAN® 4601 / SPRINTAN® 4602 / SPRINTAN® 3402 / BUNA CB24 | −25 / −25 / −62 / −107 | °C | Decreases with lower styrene/vinyl content and BR structural changes | D01@PDF_PAGE:3 |

## Evidence-Bounded Professional Interpretation

- As temperature increases, faster desorption of filler from the polymer surface may contribute to the decrease in ΔG’. Near 0 °C (where SSBR 4602 and 4601 approach their Tg), differences in microstructure and bulk Tg become less important for load-bearing capacity. (D02@PDF_PAGE:16, D04@PDF_PAGE:16)
- At 60 °C, BR compounds maintain higher ΔG’ values, indicating that filler connectivity is the determining factor rather than bulk Tg differences. (D03@PDF_PAGE:16)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- DSC only reflects the bulk polymer glass transition and cannot directly characterize filler-polymer interfacial dynamics or bound rubber layer behavior. The original analysis did not fully consider the temperature-frequency dependence of ΔG’.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Table 1. Selection of polymers and their properties. Polymer SPRINTAN® Functionalization Yes, for carbon ML1 + 4 (100 4601 SPRINTAN® 4602 SPRINTAN® 3402 BUNA CB24 black Yes, for silica Yes, for silica No °C)/MU 50 63 70 44 Density/g/cm3 0.934 0.935 0.925 0.91 Styrene/% 21 21 15 - Vinyl/% 63 63 30 - 1,4-cis/% - - - 98 Molecular Weight Low Low High High Tg (DSC)/°C −25 −25 −62 −107 | 2d28ed3fe8be92d91576d81429986ef97545fcf095efad0662137ff8ce3eac74 |
| PDF_PAGE:16 | The temperature-frequency dependence of 𝛥𝐺′ is not considered in the original picture, assuming that filler-filler interactions control the filler network. Along this line, another possible mechanism contributing to the decrease in Δ𝐺’ might be the faster rate of desorption of the filler from the polymer surface as the temperature increases [60]. Note that, with an increasing temperature, the load- bearing capacities Δ𝐺’ amount to nearly equal levels for the SSBRs, possibly indicating that differences in microstructure and bulk Tg become less important. | 1ee458f96d71fe406ac88b1ec064aff6290441e570d38ad3b9c9cc336c316ba0 |
| PDF_PAGE:16 | Note that, with an increasing temperature, the load- bearing capacities Δ𝐺’ amount to nearly equal levels for the SSBRs, possibly indicating that differences in microstructure and bulk Tg become less important. However, there are still higher Δ𝐺’ values for BR compounds at 60 °C, supporting the explanation that the higher connectivity of filler is most relevant in this case. | c42a0a9cc970fbe20723427e4459e0b8699ac9c1d328841322812f3c24ff705a |
| PDF_PAGE:16 | 𝐷 at 0 °C, where the SSBR samples 4602 and 4601 approach their Tg. This finding is probably related to the fact that the filler network in BR is really strong, resulting in a filler network with many bridges in Buna CB24 composites. | 05e261531219bac35776853342686a19359c1f1190941f058daaaf3807356f16 |
