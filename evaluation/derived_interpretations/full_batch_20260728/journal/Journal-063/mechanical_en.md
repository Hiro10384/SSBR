---
schema_version: 1
visible_id: Journal-063
internal_id: e906e13d-c925-5ad6-8029-14262a83cdef
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 2c878cb47eb3c0b9e694babc3f3d05ce616d271b082121e61e6dcfa3d36b1423
full_text_sha256: c034f25f5cefe269eb7176c4f8d9aedede5161ac3a4d7c0e7e37e8af61764fa4
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-063 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-063
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Comprehensive evaluation of tensile properties, uncured Payne effect, and dynamic shear behavior of silica-filled SSBR and BR model compounds. Results indicate filler network formation begins at 15–17.5 vol.%, with Payne effect ordering shifting with filler content, dominated by polymer functionalization, styrene/vinyl content, and filler-filler interactions.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile property testing | Dumbbell specimens, ~2 mm thickness, crosshead speed 500 mm/min, pre-tension 0.1 N, ISO 37 standard | M01@PDF_PAGE:6, M04@PDF_PAGE:5 |
| Uncured Payne effect and dynamic shear measurement | RPA instrument, strain 0.5% to 100%, frequency 1 Hz, temperature 80 °C, two-sweep method | M05@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Payne effect order at low filler loading | - | - | - | Buna CB24 < SSBR 4601 ≈ SSBR 4602 < SSBR 3402 | M06@PDF_PAGE:9 |
| Payne effect order at highest-filled compounds | - | - | - | SSBR 4602 ≈ SSBR 4601 < SSBR 3402 < Buna CB24 | M10@PDF_PAGE:10, M11@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Polymer-filler interaction is stronger in SSBR 4602 due to functionalization, but filler-filler interactions dominate at high loadings, yielding higher tensile strength for SSBR 4601. Below the percolation threshold, higher styrene content (π-π interactions) may dominate; above it, strong filler-filler interactions result in the highest tensile strength for SSBR 3402. (M03@PDF_PAGE:13)
- SSBR 3402 has lower styrene and vinyl content and a more linear structure, reducing silica compatibility and resulting in a higher uncured Payne effect than SSBR 4601 and 4602. (M07@PDF_PAGE:10, M09@PDF_PAGE:10)
- Despite having the lowest polymer viscosity, Buna CB24 exhibits the highest Payne effect and Mooney viscosity at high fillings due to poorer silica compatibility, forming a stronger filler-filler network. (M11@PDF_PAGE:10)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- The provided text excerpts do not report absolute numerical values for tensile strength and elongation at break. Reactions of unreacted silane during mixing may cause marching modulus behavior, affecting compound stability during vulcanization.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | The tensile properties of the vulcanized samples were measured by using a Zwick tensile tester (Model Z1.0/TH1S, ZwickRoell, Kennesaw, GA, USA) according to ISO 37. The specimens were cut into a dumbbell shape [32] from approximately 2 mm thick vulcanized sheets, and the tests were carried out at a crosshead speed of 500 mm/min with a pre-tension of 0.1 N. An average of five dumbbells was used for the analysis, and the mechanical properties discussed are the tensile strength and elongation at break [33]. | 755989e2162f9bef15e7a6190c70e211ed26f0fbde83b1e87e73d89d5ffcf904 |
| PDF_PAGE:14 | Sudden increases in the storage modulus 𝐺'0 and loss modulus 𝐺''0 at small strain amplitudes (<0.1%) are observed above a certain filler content. This effect can be traced back to the formation of a filler network in highly filled rubber systems connected with a pronounced Payne effect 𝛥G’ in data for the shear storage modulus depending on the strain amplitude. The rises in 𝐺’0 and 𝛥𝐺’ depending on the silica content start close to the percolation threshold obtained in RPA measurements on uncured compounds at 15– 17.5 vol. | 736771349511a935cb0e73aafee6e0ce1e96f7476591bb2c01ca2a8b4ecd33d7 |
| PDF_PAGE:13 | Though the polymer-filler interaction is greater in SSBR 4602 compounds due to the functionalization of the polymer, the filler- filler interactions dominate at high loadings, thus resulting in a higher tensile strength for SSBR 4601 compounds. Also, below the percolation threshold, a higher styrene content (π-π interactions) may dominate and lead to a higher tensile strength in SSBR 4601 and SSBR 4602 compounds as compared to SSBR 3402 and Buna CB24 compounds. Above the percolation threshold, the filler effect dominates and the strong filler-filler interactions result in a higher tensile strength for SSBR 3402 compounds. | ff0a73df772f012107eb179f6e3f3db53846492f1858c988039e9769de6ea218 |
| PDF_PAGE:5 | Samples for tensile (sheets—95 mm × 95 mm × 2 mm) and hardness (cylinders—thickness of 12.5 mm and diameter of 30 mm) tests were prepared in the Wickert WLP 1600 (Landau, Germany) hydraulic press at 100 bar and 160 °C. The cure time for the tensile samples was 30 min and for the hardness samples was 30 + 5 min to ensure the adequate curing of the whole sample. Silica-filled compounds often show marching modulus behavior due to the reaction of unreacted silane during the mixing process, which leads to possible coupling reactions of silica–silane–polymer during vulcanization. | f7cfd6b46629013e5cc4bec01bc85c52ab1ed1190720b81158e143e5424b43dd |
| PDF_PAGE:6 | The uncured Payne effect, associated with the difference between the shear storage modulus at low and high strains (ΔG’P), was measured for the unvulcanized samples using the same RPA as that described in Section 2.1.3. It was measured in two sweeps to overcome the re-aggregation effect of the silica clusters during storage [30]. The test was performed from a 0.5% to 100% strain at 1 Hz and 80 °C, and the second sweep, which was performed to overcome the re-aggregation effect from the first sweep, was measured directly after the first sweep and reported. | a206b909145c451618ae5e177caaeb4ffc961eeb31492ca0dfcdcc27be772aff |
| PDF_PAGE:9 | In Figure 3 (left), compounds with Buna CB24 and SSBR 3402 show the lowest and highest Payne effect, respectively. At low filler loadings (below the percolation threshold), the Payne effect follows the order of Buna CB24 < SSBR 4601 ≈ SSBR 4602 < SSBR 3402. This can be related to the storage modulus (G’P) values of the compounds at low strains. | 65cf8a4863f5aa9e1ee5227521a274cd45f7d5b554fdf94a1d6398a86b3124a3 |
| PDF_PAGE:10 | SSBR 3402 compounds again have the highest uncured Payne effect values among the SSBRs which can be related to the Mooney viscosity results. As compared to SSBR 4601 and SSBR 4602, SSBR 3402 has a lower styrene and vinyl content (and a higher linear structure), and hence, its compatibility with silica reduces. This results in a higher uncured Payne effect in SSBR 3402 as compared to SSBR 4601 and SSBR 4602. | b8d274a86fc1cc7661bebba66a5390dd8495fff208fde0d56ee164091706f898 |
| PDF_PAGE:8 | Figure 2 shows the two sweeps from the uncured Payne effect measurement for the SSBR 4602 compounds. The ΔG’P on the Y-axis is the difference between the storage modulus at a low (0.5%) and high (100%) strain, and Φsilica on the X-axis is the silica loading in vol. It is seen that the difference in the measurements starts appearing between a 15 and 17.5 vol. | c927b3f74cfc11dc1e94560bf62b246a29edae0b12878b5143e46cafaa3fa27d |
| PDF_PAGE:10 | Among the SSBRs, 3402 shows the highest uncured Payne effect. This is because of the lower styrene and vinyl content in SSBR 3402 as compared to SSBR 4601 and SSBR 4602, so the uncured Payne effect is higher for SSBR 3402 compounds with increasing filler loadings as compared to the other two SSBRs [48]. | e86f7bffd3aff1928fc854ef09414d241a36bab9ecca97927dd2b431ef2e8f4d |
| PDF_PAGE:10 | This results in a higher uncured Payne effect in SSBR 3402 as compared to SSBR 4601 and SSBR 4602. The differences between SSBR 4601 and SSBR 4602 are negligible, which has a similar explanation as above. For the highest-filled compounds, the Payne effect follows the following order: SSBR 4602 ≈ SSBR 4601 < SSBR 3402 < Buna CB24. | d74d5c509095dbc3487222b500f8810ac38a3a28043001ca63922cb7632be1a8 |
| PDF_PAGE:10 | For the highest-filled compounds, the Payne effect follows the following order: SSBR 4602 ≈ SSBR 4601 < SSBR 3402 < Buna CB24. Though CB24 has the lowest polymer viscosity, it has the highest Payne effect for the highest-filled compound because of its lower compatibility, as explained by the Hansen Solubility Parameter earlier, compared to the SSBR compounds. The highest-filled CB24 compound also has the highest Mooney viscosity because of its lower compatibility with silica, thus resulting in a stronger filler–filler network. | ca72946aa8124d476ef95a65d40f9c1f5f601882f4839f8851e3199c2710fe44 |
| PDF_PAGE:5 | The vulcanization behavior of the compounds was measured at a 0.5° (or 7.2%) strain and a frequency of 1.67 Hz at 160 °C for 30 min in the Rubber Process Analyzer (RPA) from TA Instruments (New Castle, DE, USA). Samples for tensile (sheets—95 mm × 95 mm × 2 mm) and hardness (cylinders—thickness of 12.5 mm and diameter of 30 mm) tests were prepared in the Wickert WLP 1600 (Landau, Germany) hydraulic press at 100 bar and 160 °C. The cure time for the tensile samples was 30 min and for the hardness samples was 30 + 5 min to ensure the adequate curing of the whole sample. | f5e4620834b89680579054f36423d2bfc7444ecde1421e172b92e2bb303561b0 |
