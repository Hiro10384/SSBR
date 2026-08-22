---
schema_version: 1
visible_id: Journal-056
internal_id: 62a2e47a-7d2d-5ef0-9d56-d7bc98dd2f90
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 9f203568b2956079179118578e03da467cadd6b765f08f03da649f916c696ab1
full_text_sha256: 99f390da2a30ef088f8f38e7a63c958d09d9efc5e0013a80cd9e149f62d8531f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-056 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-056
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluated the tensile properties, crosslink density, bound rubber content, and abrasion behaviors with wear particle size distributions of four silica-reinforced solution SBRs (STY, STYR, VIN, VINR) across different abrasion testers (CC, Lambourn, DIN, LAT100). Results indicate that tensile strength is primarily governed by elongation at break. The addition of DCPD resin reduced bound rubber content and crosslink density but significantly improved abrasion resistance in Lambourn and LAT100 tests. Abrasion rate rankings varied in correlation with intrinsic material parameters across testers, and laboratory-generated large wear particles (>500 µm) differed markedly from actual road tire wear particles (<200 µm).

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile property testing | Measured 100% to 500% modulus, elongation at break, and tensile strength | M01@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Modulus at 100% elongation | - | 1.55/1.29/1.27/0.99 | MPa | Explicit source-table values | M01@PDF_PAGE:5 |
| Modulus at 300% elongation | - | 5.59/4.39/4.06/2.94 | MPa | Explicit source-table values | M01@PDF_PAGE:5 |
| Tensile strength | - | 22.23/22.55/18.13/14.57 | MPa | Explicit source-table values | M01@PDF_PAGE:5 |
| Elongation at break | - | 648/702/538/472 | % | Explicit source-table values | M01@PDF_PAGE:5 |
| 100% modulus (MPa) | STY | 1.55 | MPa | - | M01@PDF_PAGE:5 |
| Crosslink density (10−5 mol cm−3) | STY | 6.63 | 10−5 mol cm−3 | - | M03@PDF_PAGE:4 |
| CC abrasion rate (mg min−1) | VINR | 15 | mg min−1 | - | M05@PDF_PAGE:5 |
| Lambourn abrasion rate (mg min−1) | STY | 59 | mg min−1 | - | M05@PDF_PAGE:5 |
| DIN abrasion rate (mg min−1) | STYR | 182 | mg min−1 | - | M05@PDF_PAGE:5 |
| LAT100 abrasion rate (mg min−1) | VIN | 69 | mg min−1 | - | M05@PDF_PAGE:5 |
| Wear particles >1000 µm fraction (%) (CC) | STYR | 99.5 | % | - | M06@PDF_PAGE:6 |
| Wear particles >1000 µm fraction (%) (LAT100) | VINR | 37.5 | % | - | M04@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Tensile strength is primarily governed by elongation at break rather than modulus; although STY samples have higher crosslink densities, their superior elongation at break compared to VIN samples is attributed to the higher molecular weight of SSBR1. (M01@PDF_PAGE:5)
- CC abrasion rates correlate positively with crosslink density, where higher crosslink density reduces loss modulus and impairs shock absorption from blade impact; conversely, DIN abrasion rates inversely correlate with bound rubber content, indicating higher bound rubber reduces abrasion. (M05@PDF_PAGE:5)
- In Lambourn and LAT100 tests, DCPD-containing samples (STYR/VINR) exhibited lower abrasion rates despite lower bound rubber and crosslink densities, indicating DCPD significantly enhances abrasion resistance under these conditions. (M05@PDF_PAGE:5)
- The fraction of >1000 µm wear particles in CC tests aligns with elongation at break and tensile strength; lower bound rubber content combined with higher crosslink density tends to generate larger particles, with bound rubber content exerting a greater influence than crosslink density. (M04@PDF_PAGE:10, M06@PDF_PAGE:6, M11@PDF_PAGE:6)
- Laboratory abrasion testers predominantly generate large wear particles >500 µm, which differs significantly from actual road tire wear particles (TRWPs) that are mostly <200 µm. (M04@PDF_PAGE:10, M09@PDF_PAGE:10)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Laboratory abrasion testers (CC, Lambourn, DIN, LAT100) generate wear particle size distributions dominated by >500 µm particles, which fundamentally differ from actual road tire wear particles (TRWPs, typically <200 µm), limiting direct extrapolation of lab data to real-world conditions.
- Abrasion rate rankings for some testers (e.g., Lambourn and LAT100) do not align with conventional mechanical, bound rubber, or crosslink density trends, and missing data for VINR in the DIN test (marked '---') compromises complete parameter comparison.
- The study did not directly measure dynamic mechanical loss factors (tan delta) or conduct real-vehicle/road tire rolling resistance and abrasion correlation tests, relying instead on static tensile properties and bound rubber/crosslink density to indirectly infer energy dissipation mechanisms.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Table 3 summarizes the tensile properties of the four samples. Typically, the tensile properties of cured rubbers are related to their crosslink densities [57–60]. The moduli of samples followed the order of the crosslink density: STY > STYR > VIN > VINR. However, the orders of the elongation at break and tensile strength were the same or slightly different from those of the moduli and crosslink density: STYR > STY > VIN > VINR, with STY and STYR samples swapping orders for the crosslink density. This result indicates that the tensile strength is more influenced by the elongation at break than by the modulus. The elongation at break of the STY samples was greater than that of VIN samples, despite the STY samples having higher crosslink densities. This may be due to the higher molecular weight of SSBR1 than SSBR2. Physical Property STY STYR VIN VINR 100% modulus (MPa) 1.55 1.29 1.27 0.99 200% modulus (MPa) 3.16 2.55 2.34 1.79 300% modulus (MPa) 5.59 4.39 4.06 2.94 400% modulus (MPa) 8.65 6.74 6.54 4.62 500% modulus (MPa) 12.01 9.36 9.52 6.76 Elongation at break (%) 648 702 538 472 Tensile strength (MPa) 22.23 22.55 18.13 14.57 | 62f7eaa7d8917770540c74e9c44a01705c8b8106fe2b55b854722285b1818f3d |
| PDF_PAGE:4 | Table 2 presents the bound rubber contents and crosslink densities of the samples. The bound rubber contents of STY samples (STY and STYR) were approximately 40% lower than those of VIN samples (VIN and VINR), even though SSBR1, used for the STY samples, has a three times higher molecular weight than SSBR2, used for the VIN samples. This discrepancy may be attributable to the higher 1,2-unit contents of SSBR2, known to interact better with silica than styrene and 1,4-unit [54,55]. The bound rubber contents of samples containing DCPD (STYR and VINR) were slightly lower than those of samples without DCPD (STY and VIN), indicating that DCPD prevents the formation of bound rubber. DCPD molecules can interact with the filler and prevent the contact between rubber and filler to reduce the bound rubber formation. | acdf56d91e6859d8138596feec896ba80dcf9c6a4b081796ec3265babdc69e24 |
| PDF_PAGE:4 | Table 2. Bound rubber contents and crosslink densities of the samples. Compound STY STYR VIN VINR Bound rubber content (%) 47.1 46.7 76.0 75.4 Crosslink density (10−5 mol cm−3) 6.63 6.22 5.41 4.85 The crosslink densities of STY samples were higher than those of VIN samples, even though SSBR1 has lower 1,4-unit content (46 wt%) compared with SSBR2 (60 wt%), likely because of the higher molecular weight of SSBR1. In general, the crosslink density of an SBR compound is influenced by the molecular weight and 1,4-unit content [56]. The crosslink densities of samples containing DCPD were 6% and 10% lower than those of samples without DCPD for the STY and VIN samples, respectively, suggesting that DCPD inhibits sulfur-crosslinking reactions. | 6e49ee16212d071f837fc62d84f7d991c4a46b9b68e3f7a93dc76bdf4fc2b43b |
| PDF_PAGE:10 | The size distribution order of wear particles > 1000 µm was STYR (83.0%) > STY (68.4%) > VIN (42.3%) > VINR (37.5%), corresponding to the orders of elongation at break and tensile strength. This suggests that the size distribution of wear particles > 1000 µm generated from the LAT100 abrasion test is related to the elongation at break and tensile strength. Predominant productions of large wear particles > 500 µm from the abrasion testers are very different from the TRWPs on actual roads. | a29e7d1a4a6de610ee81077d1622effce2c60b78e296b040a6d8ddec6938260e |
| PDF_PAGE:5 | Compound Table 4. Abrasion rates depending on the abrasion testers (mg min−1). Abrasion Tester Cut and Chip Lambourn DIN LAT100 STY 92 59 106 7 STYR 78 51 182 3 VIN 70 77 61 69 VINR 15 52 --- 4 The order of the abrasion rate for the CC abrasion test was consistent with that of the crosslink density. This result indicates that a higher crosslink density can result in a higher abrasion rate in the CC abrasion test, attributable to the lower loss modulus associated with higher crosslink density, reducing the ability of the material to absorb shock from the blade impact. However, the order of the abrasion rate for the DIN abrasion test was opposite to that of the bound rubber content. This result implies that higher bound rubber content may lead to reduced abrasion in the DIN abrasion test. The abrasion rate orders for the Lambourn and LAT100 abrasion tests were not consistent with the orders of the bound rubber content, crosslink density, or tensile properties. The abrasion rates of samples containing DCPD (STYR and VINR) in the Lambourn and LAT100 abrasion tests were lower than those of samples without DCPD (STY and VIN), even though the STYR and VINR specimens had lower bound rubber contents and crosslink densities than the STY and VIN samples, respectively. This result indicates that DCPD enhances abrasion resistance in the Lambourn and LAT100 abrasion tests. | 60ce6b5d65aedca8e7a182c47c3931acbc2020338db43725830eedc0789f2770 |
| PDF_PAGE:6 | The size distributions of wear particles of 500–1000 µm for the VIN samples were 4 and 29 times greater than those for the STY samples without and with the resin, respectively. The size distribution of wear particles > 1000 µm exhibited the following order: STYR (99.5%) > STY (93.6%) > VINR (85.6%) > VIN (74.0%), opposite to that of the bound rubber content. Given that the VIN samples had higher bound rubber contents and lower crosslink densities than the STY samples, it can be inferred that lower bound rubber content and higher crosslink density may result in the production of larger wear particles in the CC abrasion test. | 50abdd46f77bda6cff5ea89954254924cd187fdfeb6056940c6970214e28363d |
| PDF_PAGE:1 | The size distributions of wear particles > 1000 µm were 74.0–99.5%, 65.9–93.4%, 7.2–95.1%, and 37.5–83.0% in the CC, Lambourn, DIN, and LAT100 abrasion tests, respectively. The size distributions of wear particles in the Lambourn and LAT100 abrasion tests were broader than those in the other tests, whereas the distributions in the CC abrasion test were narrower. The abrasion patterns and the morphologies and size distributions of wear particles generated by the four abrasion tests varied significantly, attributable to differences in the bound rubber contents, crosslink densities, and tensile properties. | 83f28135b9f16f6aa594b642bbef127a3961db74199b9a0c0fc0ecad49d1a9a5 |
| PDF_PAGE:8 | The wear particles for the STY and STYR samples were mainly distributed in the >1000 µm range (91.1% and 95.1%, respectively), whereas the VIN sample exhibited most wear particles in the 212–500 µm (56.0%) range, followed by the 500–1000 µm range (36.1%). The size distribution of wear particles > 1000 µm for the VIN sample was only 7.2%. This may be due to the low elongation at break and tensile strength. | 72cc6d03ff2d563f132f3baec598a9903beda2c8a5b460e6892c505cde3d2ae9 |
| PDF_PAGE:10 | This suggests that the size distribution of wear particles > 1000 µm generated from the LAT100 abrasion test is related to the elongation at break and tensile strength. Predominant productions of large wear particles > 500 µm from the abrasion testers are very different from the TRWPs on actual roads. In general, most TRWPs present on real roads are smaller than 200 µm, with large TRWPs > 500 µm rarely detected [14–19,61]. | d5757180be8781b9a5b26ac638c73ed9839c81203d53c8ebc94cea38f3f22cdc |
| PDF_PAGE:8 | The size distribution of wear particles > 1000 µm for the VIN sample was only 7.2%. This may be due to the low elongation at break and tensile strength. In general, high friction is applied between the abrasion specimen and drum during the DIN abrasion test, causing rubber chains in the specimen with low elongation at break and tensile strength to break at low strain. | 8d22e556cf1daeed0a81b60bdfd415330786d91b989c5f7f234ad82c31d4aac2 |
| PDF_PAGE:6 | Given that the VIN samples had higher bound rubber contents and lower crosslink densities than the STY samples, it can be inferred that lower bound rubber content and higher crosslink density may result in the production of larger wear particles in the CC abrasion test. However, the size distributions of wear particles > 1000 µm for samples containing the resin were greater than those for the samples without the resin, regardless of the sample type, despite the crosslink densities of samples containing the resin being lower than those of samples without the resin. Hence, the influence of bound rubber content on the wear particle size distribution likely surpasses that of the crosslink density, causing the distribution to shift toward larger particle sizes as the bound rubber content decreases. | 0c9fad94002a09b5e94dd02737cc7dcd6f0eeaa0fb0c1101a4e9e6bd66e9574c |
| PDF_PAGE:14 | 2019, 54, 209–219. Influence of crosslink density on mechanical properties of natural rubber vulcanizates. B 2011, 50, 1460–1469. | b3cbc229f1073992c9db053f6abdbd42bb444f064cec69003dd15d39f0a28e73 |
