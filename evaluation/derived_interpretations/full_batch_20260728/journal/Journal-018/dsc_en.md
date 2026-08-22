---
schema_version: 1
visible_id: Journal-018
internal_id: ed699ca8-6905-5cff-b8e0-dfa6376dca73
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 69de0511fd24421855fe3f0e78ad444badf0d5ff811bf2869537371a215254d9
full_text_sha256: 03ebfa1c91518bc1fbefe109a9db21db94757dde295f95a565fee348e274145d
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-018 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-018
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Differential scanning calorimetry (DSC) determined the glass transition temperature (Tg) of soft segment domains, finding a pure elastomer Tg of -22.81°C. Tg is tunable via 1,2-butadiene content and molecular weight, decreasing as molecular weight increases.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential Scanning Calorimetry (DSC) | - | D04@PDF_PAGE:7, D07@PDF_PAGE:14, D10@PDF_PAGE:10, D11@PDF_PAGE:13 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Glass transition temperature (Tg) of pure elastomer | - | -22.81 | °C | Lower than the typical range for traditional HTSSBR (-25~-15°C) | D04@PDF_PAGE:7, D05@PDF_PAGE:11, D07@PDF_PAGE:14 |
| Relationship between Tg and molecular weight | - | - | - | Tg decreases with increasing molecular weight | D02@PDF_PAGE:15 |
| Tg tunability | - | - | - | Soft segment domain Tg can be controlled by varying 1,2-butadiene content | D08@PDF_PAGE:20 |

## Evidence-Bounded Professional Interpretation

- Soft segment domain Tg can be tuned independently of hard segments, indicating the macromolecular assembly strategy effectively decouples low-temperature flexibility from high-temperature mechanical stability. (D02@PDF_PAGE:15, D08@PDF_PAGE:20)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- DSC reflects only bulk thermal transitions and cannot directly quantify the extent of nanoscale phase separation or specific hard segment domain sizes.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | calorimetry (DSC), has a higher tan δ at 0°C than traditional materials. Hard segments | b8e392867a260910a7b6501a98cb3cd3af28b1409297dc7522d70bf01820eb44 |
| PDF_PAGE:15 | elevated Tg.[26] The Tg was found to decrease with increasing molecular weight, unlike | 064a88f058ee05a91209aa00b35137b425ab107bb6bd5c4203c9565763677d85 |
| PDF_PAGE:14 | the hard segments. 3e, DSC results from −60 to 60°C for a variety of | 290ab67c1a4da0ef6e8e6736d79a32fb94864068ece8cae45fb8c0917f2b2f2d |
| PDF_PAGE:7 | glass transition temperature is -25~-15°C measured by differential scanning | 30bc8823feb805f9391816b609ff244e451f8d431bda0bf5b0d3c2b6b5acb915 |
| PDF_PAGE:11 | 14.78%, respectively, and the glass transition temperature was found to be -22.81°C | 5353801f037cfccf51510fb50d0753bc4861e001edacf7992ed86686d42572e0 |
| PDF_PAGE:7 | 60°C, respectively. HTSSBR has a glass transition temperature that can be adjusted | 547c29444fcd174d0039c49bb46e74c1f3baa3bcadf4d8734c208b33c99fa369 |
| PDF_PAGE:14 | elastomer specimens indicated that the glass transition temperature (Tg) of the pure | 5b287f5b207c0b56f65dfbad8c863746f3d3ec47b304aa27ce4dcff822342532 |
| PDF_PAGE:20 | Tg of the soft segment domains could be controlled by varying the 1,2-butadienen and | 0d160ac578b0e69de5e8e70e8ecd7dfa14382f8c6b27a78eee46fd61bbe334de |
| PDF_PAGE:22 | a) FT-IR spectra, b) XRD spectra, and c) TEM images of the elastomers with different ratios of soft segments to hard segments. d) Particle size distribution of the hard segments in samples of 100:50. e) DSC curves of the elastomers with different ratios of soft segments to hard segments. | f45bf1f8fe08b1d8ca53ae40808f6d8f4c7191c2eb3ace1248ee2a20a85c9529 |
| PDF_PAGE:10 | ultramicrotome (Leica EMUC7), TEM (JEOL JEM3010), DSC | 2c6b17d48652bf351da9e097b5ff81b3d7a436ffba801354475af3b53a33dfd7 |
| PDF_PAGE:13 | the elastomer were analyzed by thermogravimetric analysis (TGA) and DSC. | 0fad92045699e9cf3ba72bd198ffe74f967e6e55272c1ed61fc3c84ee91e6f8b |
| PDF_PAGE:14 | keeping with the DSC results. The reduction in the loss peak area is due to the | adf172440feade7cf4585178ce76588a8aaca58bbdc03f5a623cef32a7f9af2d |
