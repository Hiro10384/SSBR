---
schema_version: 1
visible_id: Patent-022
internal_id: d22c5320-5231-585e-9aa4-2af8d143bc45
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6c59fe0f93ccda5558a18d59d000f1314d4440f44b80e1627aaa354606ba7b49
full_text_sha256: eaceffd360d9a9d354bd828196c898c9090d048244d39030a4c4460fb537cf6c
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 9
---
# Patent-022 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-022
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This patent discloses rubber compositions containing melt-grafting functionalized SBR, which improve dry/wet braking and low rolling resistance fuel economy by increasing 300% modulus and 0°C tan δ while decreasing 60°C tan δ. Measurements utilize ARES viscoelasticity, ISO 37 tensile/fracture, and DIN 53505 hardness standards, with tan δ serving as an indirect proxy for tire performance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 300% modulus & tensile strength | ISO 37 standard | M04@PDF_PAGE:9 |
| Hardness | DIN 53505 Shore A | M05@PDF_PAGE:9 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| 300% modulus / tensile strength | Examples 1-4 vs Comparative Example 1 | - | kgf / cm² | Examples 1-4 exhibit higher values than Comparative Example 1 | M01@PDF_PAGE:9, M04@PDF_PAGE:9, M09@PDF_PAGE:9 |
| Fracture energy | Examples 1-4 vs Comparative Example 1 | - | kgf / cm² | Examples 1-4 exhibit higher values than Comparative Example 1 | M01@PDF_PAGE:9, M03@PDF_PAGE:9, M07@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 0 °C tan δ | Examples 1-4 vs Comparative Example 1 | - | - | Examples 1-4 exhibit higher values than Comparative Example 1 | M01@PDF_PAGE:9, M02@PDF_PAGE:9, M08@PDF_PAGE:9, M09@PDF_PAGE:9 |
| 60 °C tan δ | Examples 1-4 vs Comparative Example 1 | - | - | Examples 1-4 exhibit lower values than Comparative Example 1 | M01@PDF_PAGE:9, M02@PDF_PAGE:9, M06@PDF_PAGE:9, M09@PDF_PAGE:9 |
| Hardness | Examples 1-4, Comparative Example 1 | - | Shore A | Measured per DIN 53505 | M05@PDF_PAGE:9, M09@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- tan δ serves as a proxy for tire performance rather than a direct tire test; 0 °C tan δ proxies dry/wet road braking, while 60 °C tan δ proxies rolling resistance and fuel economy. (M01@PDF_PAGE:9, M06@PDF_PAGE:9, M08@PDF_PAGE:9)
- Incorporating melt-grafting functionalized styrene butadiene rubber (MG-SBR with glycidyl methacrylate) increases 300% modulus and 0 °C tan δ while decreasing 60 °C tan δ relative to non-functionalized solution-polymerized SBR, indicating improved tensile strength, wet/dry braking, and low rolling resistance. (M01@PDF_PAGE:9, M05@PDF_PAGE:9)
- This is a patent disclosure; the reported trends describe claimed examples and are not independently verified experimental datasets. (M01@PDF_PAGE:9, M05@PDF_PAGE:9)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Document type is a patent; results represent claimed examples and commercial formulations rather than peer-reviewed independent measurements.
- tan δ and Tg are utilized as indirect proxies for dynamic tire performance; direct tire testing data is absent.
- Specific numerical values for Examples 1-4 and Comparative Example 1 are truncated in the supplied evidence, preventing quantitative extraction.
- Filler specifications (carbon black and silica surface areas) are listed as compositional parameters without accompanying experimental verification data in the provided text.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | [ 0133 ] Referring to results of the foregoing Table 2 , it can be seen that Examples 1 to 4 comprising a melt grafting functionalized styrene butadiene rubber will have improved tensile properties and strength by increasing 300 % modulus , improved braking performance on a dry road surface or a wet road surface by increasing 0 ° C. tand , and improved low fuel consumption properties by decreasing 60 ° C. tan 8 compared to Comparative Example 1 comprising a solution polymerized styrene butadiene rubber which is not function alized by melt grafting . | 63d47fce97cdc0180a4d5131b8471e0e0ba6543200c7729638f050ac0b28aded |
| PDF_PAGE:9 | 2.3 2.3 2.3 2.3 2.3 [ 0131 ] G ' , G " and tan d as viscoelasticity values were measured from -60 ° C. using an ARES measuring device under 0.5 % strain and 10 Hz fre quency . | 1a82da9e51b8ca380af042d58e33670eb82e1f5fe36a018a28d1af5305be784c |
| PDF_PAGE:9 | 300 % modulus exhibits that the higher a numerical value of 300 % modulus is , the more excellent tensile properties and strength of the rubber composition are . Fracture energy exhibits that the higher a numerical value of fracture energy is , the more excellent abrasion resistant performance of the rubber composition is . | a08aa3719ddf489fa1e9002a407399233bf0f2fd4a4cf917a51bcef26f8283f9 |
| PDF_PAGE:9 | [ 0129 ] 300 % modulus values , tensile strength values during 300 % elongation , were measured in accordance with ISO 37 . | efad4f3eac088ab6b5d343f89b726c54056768ab2a3aa3c9ceb32878149abdf4 |
| PDF_PAGE:9 | Comparative Example 1 ple 1 ple 2 ple 3 ple 4 BR ) 20 20 20 5 20 5 20 5 Carbon black ) Silica ) Coupling agent Synthetic oil10 ) Zinc oxide Antiaging agent Vulcanizing agent Accelerator 90 7.2 90 7.2 90 7.2 90 7.2 90 7.2 20 20 20 20 — 2 6 2 6 2 6 2 6 2 6 0.7 0.7 0.7 0.7 0.7 Unit : Parts by weight 1 ) Natural rubber , as rubber obtained from the nature , has chemical name of polyisoprene 2 ) SBR is a solution - polymerized styrene butadiene rubber ( S - SBR ) having a styrene content of 35 % and a content of 25 % of vinyl contained in butadiene , having a Tg of -35 ° C. , and including 37.5 parts by weight of SRAE oil 3 ) MG - SBR - 0.2 is a melt grafting styrene butadiene rubber having 0.2 wt % glycidyl methacrylate ( GMA ) introduced thereinto 4. MG - SBR - 0.5 is a melt grafting styrene butadiene rubber having 0.5 wt % glycidyl methacrylate ( GMA ) introduced thereinto MG - SBR - 1.0 is a melt grafting styrene butadiene rubber having 1.0 wt % glycidyl methacrylate ( GMA ) introduced thereinto MG - SBR - 2.0 is a melt grafting styrene butadiene rubber having 2.0 wt % glycidyl methacrylate ( GMA ) introduced thereinto DBR is butadiene rubber manufactured using a neodymium catalyst 8 Carbon black i? carbon black having a nitrogen adsorption value of 140 m² / g and a CTAB value of 130 m?lg Silica is high dispersibility silica having a nitrogen adsorption value of 175 m² / g and a CTAB value of 160 m?lg 10 ) Synthetic oil is synthetic oil having a total PAHs component amount of 3 wt % or less and a kinematic viscosity of 95 ( 210 ° F. SUS ) and comprising 20 wt % of an aromatic component , 30 wt % of a naphthenic component and 40 wt % of a paraffinic component in a softener TABLE 1 - continued [ 0128 ] Hardness was measured in accordance with DIN 53505 by using Shore A dur | e5b6aea9faea7387c58fc8c7747cca710d41a15fc1e58fcc79d3ead0ee1816ec |
| PDF_PAGE:9 | tan d which exhibits braking characteristics on a dry or wet road surface is , the more excellent braking perfor mance of the rubber composition is . The lower a numerical value of 60 ° C. tand which exhibits rolling resistance is , the more excellent low fuel consumption properties of the rubber composition are . | 6449285dc78945e8a10613394ea5f8c4d6183f3ab7aa04e58824f522059cb2e1 |
| PDF_PAGE:9 | [ 0130 ] Fracture energy values , which mean energy val ues obtained when rubbers are fractured in accordance with ISO 37 , were measured by a method of exhibiting strain energy values obtained when specimens were cut in a tensile testing machine as numerical values . | 5cb189dbeed3f0f2669fec16e4f38c2cd1e97872fbb56dab83bb7f8c2684f0f6 |
| PDF_PAGE:9 | The lower a numerical value of Tg which exhibits braking characteristics on an ice and snow road surface is , the more excellent braking performance of the rubber composition is . The higher a numerical value of 0 ° C. tan d which exhibits braking characteristics on a dry or wet road surface is , the more excellent braking perfor mance of the rubber composition is . | 3ef4535d2cda8bbf518bc009c1a8eed5c7dacd66b164e5a246de1404c1a101f0 |
| PDF_PAGE:9 | ( Shore A ) 300 % Modulus ( kgf / cm² ) Fracture energy ( kgf / cm² ) Tg ( ° C. tan 8 60 ° C. | 17248be0439a98cce347b3e7722b331c9bc2a4b4b220f9258a2eaedea4356cbb |
