---
schema_version: 1
visible_id: Patent-012
internal_id: 1380566d-80ac-54ee-ba06-7628dad10237
library: patent
document_type: patent
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 489636abbb985198ad90402c2658a12f621987b3271292824f4df757291aa5c4
full_text_sha256: 83d14ab47f66c589a2f52150d77b9278bc724befd90a51fcb5f890f3b2b7b8a6
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Patent-012 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-012
- **Library:** patent
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

The patent specifies glass transition temperatures (Tg) for elastomer components and hydrocarbon resins using differential scanning calorimetry (DSC). Tg is defined as the peak midpoint measured at a 10°C/min ramp rate (rubbers per ASTM D7426, resins per ASTM D6604). Component Tg ranges ensure phase separation ≥25°C to optimize selective compatibility with the polymer matrix and wide-temperature wet/dry tire performance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| DSC Tg Determination (Elastomers) | Peak midpoint method, 10°C/min heating rate, per ASTM D7426 or equivalent | D07@PDF_PAGE:5 |
| DSC Tg Determination (Resins) | Per ASTM D6604 or equivalent | D02@PDF_PAGE:5, D10@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tg(A) Solution SBR | - | -30 to -10 | °C | - | D01@PDF_PAGE:4, D04@PDF_PAGE:5, D08@PDF_PAGE:3, D09@PDF_PAGE:5, D11@PDF_PAGE:1 |
| Tg(B) Natural Rubber/Synthetic Polyisoprene | - | -60 to -70 | °C | - | D01@PDF_PAGE:4, D04@PDF_PAGE:5, D08@PDF_PAGE:3, D11@PDF_PAGE:1 |
| Tg(C) Cis-1,4-Polybutadiene | - | -110 to -90 | °C | - | D01@PDF_PAGE:4, D04@PDF_PAGE:5, D05@PDF_PAGE:1, D06@PDF_PAGE:10, D09@PDF_PAGE:5, D12@PDF_PAGE:5 |
| Tg Hydrocarbon Resin | - | ≥ 20 | °C | - | D02@PDF_PAGE:5 |
| Tg(A) - Tg(B) Minimum Separation | - | ≥ 25 | °C | Required minimum phase separation | D01@PDF_PAGE:4, D02@PDF_PAGE:5, D04@PDF_PAGE:5, D05@PDF_PAGE:1, D06@PDF_PAGE:10, D11@PDF_PAGE:1 |
| Tg(B) - Tg(C) Minimum Separation | - | ≥ 25 | °C | Required minimum phase separation | D01@PDF_PAGE:4, D02@PDF_PAGE:5, D04@PDF_PAGE:5, D05@PDF_PAGE:1, D06@PDF_PAGE:10, D11@PDF_PAGE:1 |
| Tg SBR 1 (Table 1 Example) | Sample 1 / Sample 2 | -20 | °C | Fixed value in example | D03@PDF_PAGE:8 |
| Tg Polybutadiene 2 (Table 1 Example) | Sample 1 / Sample 2 | -108 | °C | Fixed value in example | D03@PDF_PAGE:8 |
| Tg Natural Rubber (Table 1 Example) | Sample 1 / Sample 2 | -64 | °C | Fixed value in example | D03@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- The specified Tg separations (≥25°C between components) are believed to provide selective compatibility with the polymer matrix, advantageous for tires operating in wet and dry conditions across wide temperature ranges. (D01@PDF_PAGE:4, D10@PDF_PAGE:6)
- Functionalized solution-polymerized SBR with alkoxysilane/thiol groups and controlled Tg ensures suitable resin-rubber compatibility directly influencing tread viscoelastic performance. (D07@PDF_PAGE:5, D09@PDF_PAGE:5)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- The patent primarily provides target Tg ranges and Table 1 example values without presenting actual DSC curves or detailed thermodynamic parameters for each component
- Claims cite ASTM D6604 for resin Tg measurement while the description references ASTM D7426, indicating potential method citation inconsistency
- No blend Tg shift data or quantitative miscibility characterization is reported
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | wherein the styrene-butadiene rubber is a functionalized solution polymerized styrene-butadiene elastomer having a glass transition temperature Tg(A) ranging from -30 to -10 °C and having at least one functional group; the natural rubber or synthetic polyisoprene has a Tg(B) ranging from -60 to -70 °C; and the polybutadiene is a cis 1,4 polybutadiene having a Tg(C) ranging from -110 to -90 °C, wherein Tg(A) - Tg(B) ≥ 25 °C, and Tg(B) - Tg(C) ≥ 25 °C; | 86875c3d791a694d56b4e3bd820188fdb2673e12b1ad3c9d02084e671f8f1475 |
| PDF_PAGE:5 | The styrene-butadiene rubber, natural rubber or synthetic polyisoprene, and polybutadiene satisfy the relationships Tg(A) - Tg(B) ≥ 25 °C, and Tg(B) - Tg(C) ≥ 25 °C. [0043] The term "phr" as used herein, and according to conventional practice, refers to "parts by weight of a respective material per 100 parts by weight of rubber, or elastomer." [0044] The rubber composition includes from 5 to 25 phr of a hydrocarbon resin having a Tg greater than or equal to 20 °C. The measurement of Tg for resins is DSC according to ASTM D6604 or equivalent. | aef8dc3639cacd061afd379f6f723b2eb8561a887663c07071ba7b92db802023 |
| PDF_PAGE:8 | Table 1 Sample 1 2 Type Control Invention Styrene-Butadiene Rubber 1, Tg = -20 °C 30 30 Polybutadiene 2, Tg = -108 °C 30 30 Natural Rubber, Tg = -64 °C 40 40 Silica3 70 0 Prehydrophobated Silica4 0 70 Carbon Black 1 1 Oil5 1 1 Silane Coupling Agent6 7 0 45 50 55 | c6686521532875fba3ca677ae1f67d39e69364ee6ea7832b62e35e74a9a1a7c4 |
| PDF_PAGE:5 | the natural rubber or synthetic polyisoprene has a Tg(B) ranging from -65 to -70 °C; and the polybutadiene is a cis 1,4 polybutadiene having a Tg(C) ranging from -110 to -90 °C. The styrene-butadiene rubber, natural rubber or synthetic polyisoprene, and polybutadiene satisfy the relationships Tg(A) - Tg(B) ≥ 25 °C, and Tg(B) - Tg(C) ≥ 25 °C. | 41644344d42f468138dabc35641073e240861ed9de0921d8d8f82d21787f93d2 |
| PDF_PAGE:1 | wherein the polybutadiene is a cis 1,4 polybutadiene hav- ing a Tg(C) ranging from -110 to -90 °C, and wherein Tg(A) - Tg(B) ≥ 25 °C, and Tg(B) - Tg(C) ≥ 25 °C. The rubber composition further comprises 60 to 80 phr of a silica, preferably a prehydrophobated silica; | 3af4ba6adbca38ef1417c1e3d942affc51982851a430f0ec16f48d54e88278bf |
| PDF_PAGE:10 | a) 100 parts by weight of elastomer consisting of 25 to 35 phr of a styrene-butadiene rubber, 25 to 35 phr of a polybutadiene, and 35 to 45 phr of a natural rubber or synthetic polyisoprene, wherein the styrene-butadiene rubber is a functionalized solution polymerized styrene-butadiene elastomer having a glass transition temperature Tg(A) ranging from -30 to -10 °C and having at least one functional group, wherein the natural rubber or synthetic polyisoprene has a Tg(B) ranging from -60 to -70 °C, wherein the polybutadiene is a cis 1,4 polybutadiene having a Tg(C) ranging from -110 to -90 °C, and wherein Tg(A) - Tg(B) ≥ 25 °C, and Tg(B) - Tg(C) ≥ 25 °C; b) 60 to 80 phr of a silica, preferably a prehydrophobated silica; | 5bf8ed2f83a23e5d6c6189d3f9abffc9ef897bbe1a6355707292f8cddd6678c8 |
| PDF_PAGE:5 | Tg is determined as a peak midpoint by a differential scanning calorimeter (DSC) at a temperature rate of increase of 10ºC per minute, according to ASTM D7426 or equivalent. [0039] Suitable styrene-butadiene rubbers functionalized with an alkoxysilane group and a thiol group are available commercially, such as SOL 5360H from Kumho Petrochemical. [0040] Another component of the rubber composition is from about 35 to about 45 phr of natural rubber or synthetic cis1,4-polyisoprene having a Tg ranging from -60 to -70 ºC. | 027e9b512f0cf7c55bb80a6b7248c385152baf2198e0d44d9b2a72d4ce1b6c75 |
| PDF_PAGE:3 | wherein the styrene-butadiene rubber is a functionalized solution polymerized styrene-butadiene elastomer having a glass transition temperature Tg(A) ranging from -30 to -10 °C and having at least one functional group; the natural rubber or synthetic polyisoprene has a Tg(B) ranging from -65 to -70 °C; and the polybutadiene is a cis 1,4 polybutadiene having a Tg(C) ranging from -110 to -90 °C, | f5d609779750397b8ef8f0e78934c4c22305eb28683d442c4da587270aae2723 |
| PDF_PAGE:5 | The BR is characterized, for example, by having at least a 90 percent cis 1,4-content and a glass transition temperature Tg in a range of from -90 to -110 ºC. Suitable polybutadiene rubbers are available commercially, such as Budene® 1223 from Goodyear and the like. [0042] As noted earlier, the styrene-butadiene rubber is a functionalized solution polymerized styrene-butadiene elas- tomer having a glass transition temperature referred to herein as Tg(A) which ranges from -30 to -10 °C; | 5445a8b41a63800e3b69bf5d114e38fba2993f97a46046f4344eec8849b20cb5 |
| PDF_PAGE:6 | This is believed to be advantageous because of the selective compatibility with the polymer matrix and because of a contemplated use of the tire in wet and dry conditions over a wide temperature range. [0054] The glass transition temperature Tg of the copolymer resin is considered herein to be in a range of about 20ºC to about 100ºC, alternatively about 30ºC to about 80ºC, depending somewhat upon the intended use of the prepared tire and the nature of the polymer blend for the tire tread. The measurement of Tg for resins is DSC according to ASTM D6604 or equivalent. | 6a28e650001e37f2a8322b4a09e03d602cdac0bd647f546a0493886232c2c2f8 |
| PDF_PAGE:1 | (57) A rubber composition is disclosed comprising: 100 parts by weight of elastomer consisting of 25 to 35 phr of a styrene-butadiene rubber, 25 to 35 phr of a polyb- utadiene, and 35 to 45 phr of a natural rubber or synthetic polyisoprene, wherein the styrene-butadiene rubber is a functionalized solution polymerized styrene-butadiene elastomer having a glass transition temperature Tg(A) ranging from -30 to -10 °C and having at least one func- tional group, wherein the natural rubber or synthetic polyisoprene has a Tg(B) ranging from -60 to -70 °C, | 6f306d49bcfba26b9db6d8bfb93a046d50e893583e6157b4a848bd0bc3bfdfed |
| PDF_PAGE:5 | [0041] Another component of the rubber composition is from 25 to about 35 phr of cis-1,4 polybutadiene, also known as polybutadiene rubber or polybutadiene (BR). Suitable polybutadiene rubbers may be prepared, for example, by organic solution polymerization of 1,3-butadiene using lithium or neodymium catalysts. The BR is characterized, for example, by having at least a 90 percent cis 1,4-content and a glass transition temperature Tg in a range of from -90 to -110 ºC. | a6c8457de1630b9bf964e561c229dbc88b99281bac3c08abbfab0765cfb4c5a8 |
