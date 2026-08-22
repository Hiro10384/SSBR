---
schema_version: 1
visible_id: Journal-076
internal_id: 65423efc-4fcd-524d-8918-40fc1bf0652b
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 5117de15b9739b869e005c0ca5a9a41792722568769d69f28701a31411ac4ad4
full_text_sha256: cc07e5c4acc545d5e2dbf198b3b938070099a7d3f8ef15464ec54906d4a3679a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-076 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-076
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluates the influence of functionalized solution styrene-butadiene rubber (S-SBR) on the mechanical and rheological properties of silica-filled compounds. RPA and dynamic mechanical testing reveal that combining branched topology with amine or alkoxy silane functionalization significantly enhances polymer-filler interactions, increases bound rubber content, and reduces the Payne effect (ΔG’) and tan δ at 70 °C (proxy for rolling resistance). High-strain storage modulus varies with functional group type and molecular topology, with alkoxy silane functionalized SBR 4 showing the highest contribution to the crosslinked network. Due to elongation limits, S200 substitutes stress at 300% elongation; discrepancies between Payne effect and SAXS trends arise from differing detection size ranges.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic rheology and storage modulus testing | Cured at 160 °C and 100 bar for t90 + 5 min, cooled to 70 °C for 10 min, then measured at 70 °C, 0.56% − 400% strain, 10 Hz | M08@PDF_PAGE:5 |
| Green compound Payne effect measurement | Measured at 100 °C, 0.56% − 400% strain, 1 Hz using RPA 2000 | M09@PDF_PAGE:3 |
| Tensile property testing | Measured S200 (stress at 200% strain), TS, and EB; stress at 300% elongation omitted because elongation did not reach 300% | M03@PDF_PAGE:11 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Stress at 200% strain (MPa) | SBR1-SBR8 | 11.1, 10.7, 9.5, 11.6, 12.3, 13.2, 11.9, 13.5 | MPa | - | M01@PDF_PAGE:12, M03@PDF_PAGE:11 |
| Tensile strength (MPa) | SBR1-SBR8 | 16.2, 15.5, 16.4, 17.7, 16.8, 16.5, 15.5, 18.1 | MPa | - | M01@PDF_PAGE:12 |
| Elongation at break (%) | SBR1-SBR8 | 276, 262, 297, 272, 263, 242, 241, 250 | % | - | M01@PDF_PAGE:12 |
| Storage modulus at 0.56% strain (kPa) | SBR1-SBR8 | 2291, 1619, 1301, 1322, 1909, 1618, 910, 1281 | kPa | - | M06@PDF_PAGE:8 |
| Storage modulus at 100% strain (kPa) | SBR1-SBR8 | 66, 88, 145, 178, 148, 208, 115, 196 | kPa | - | M06@PDF_PAGE:8 |
| Payne effect indicator ΔG’ (kPa) | SBR1-SBR8 | 2226, 1531, 1155, 1144, 1760, 1411, 795, 1085 | kPa | - | M06@PDF_PAGE:8 |
| Tan delta at 70 °C | SBR1-SBR8 | - | - | Branched SBRs show lower tan δ than linear types; alkoxy silane functionalized SBR 3/4 significantly reduce tan δ; branched amine functionalized SBR 7 is lower than non-functionalized SBR 6 | M01@PDF_PAGE:12, M08@PDF_PAGE:5, M11@PDF_PAGE:1 |
| High strain storage modulus (100%) | SBR4 | 178 | kPa | Highest value obtained for alkoxy silane functionalized SBR 4 | M04@PDF_PAGE:8, M06@PDF_PAGE:8 |
| High strain storage modulus (100%) | SBR6 vs SBR5 | 208 vs 148 | kPa | Branched amine functionalized SBR 6 is higher than non-functionalized SBR 5 | M02@PDF_PAGE:8, M06@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Branched SBR chains contain more functional groups per molecule, reacting with silica or forming silica-silane-polymer bonds to yield more bound rubber and stronger polymer-filler interactions. (M01@PDF_PAGE:12, M11@PDF_PAGE:1)
- Alkoxy silane functionalization reduces tan δ more significantly than amine functionalization; the higher number of amine groups in branched SBR accelerates silanization, further reducing tan δ. (M01@PDF_PAGE:12, M11@PDF_PAGE:1)
- Storage modulus at high strain (100%) reflects crosslinks in the rubber matrix, comprising sulfur crosslinking, silica-silane-polymer coupling, and functionalized polymer-silica coupling. (M04@PDF_PAGE:8)
- A plateau at low strain for functionalized SBR 3 and 4 indicates strong filler-polymer interaction prevents filler clusters from breaking easily during deformation, significantly reducing ΔG’. (M05@PDF_PAGE:8)
- Differences exist between the size ranges detected by Payne effect (<2 μm micro-dispersion) and SAXS (nm to hundreds nm); since the exact silica particle size influencing Payne effect is unclear, the measurements detect slightly different ranges, resulting in divergent trends. (M12@PDF_PAGE:9)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Elongation at break did not reach 300%, necessitating the use of S200 instead of stress at 300% elongation.
- Tan δ serves merely as a proxy indicator for rolling resistance rather than a direct tire road test result.
- The exact silica particle size influencing the Payne effect remains unclear, and discrepancies exist between the size ranges detected by Payne effect and SAXS, limiting precise correlation between micro-dispersion and macroscopic rheology.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | Table 6 Tensile properties No 1 2 3 4 5 6 7 8 S200 MPa 11.1 10.7 9.5 11.6 12.3 13.2 11.9 13.5 TS MPa 16.2 15.5 16.4 17.7 16.8 16.5 15.5 18.1 EB % 276 262 297 272 263 242 241 250 Fig. 19 Stress–strain curve of each compound B in one polymer molecule is higher in the branched SBR compared to the linear type. Therefore, the poly- mer–filler interaction is increased by the presence of the functional group B only in the branched type resulting in higher strain curves and higher S200 values. Tan δ (indicator of rolling resistance) It is described in the literature that tan δ between 50 and 70 °C can be used for the indicator of rolling resistance [28]. The tan δ of vulcanized compounds with different types of SBRs is depicted in Fig. 20. In the linear types of SBR, the tan δ of the SBR 1 and SBR 2 compounds is nearly at the same level. This indicates that there is no significant influence of the amine functional group on tan δ. The same tendency can be seen in the result of SBR 3 and 4. But there is a significant decrease of tan δ of the compounds with SBR 3 and 4 compared to those of SBR 1 and 2. This result indicates that the effect of the alkoxy silane functional group is much larger than the amine group. In the branched SBR types, there is a significant difference in the tan δ between amine functionalized SBR 7 and non–functionalized SBR 6. In branched SBR, there is a higher number of amine functional groups in one molecule, therefore, the silanization was accelerated to a higher degree resulting in a reduced tan δ. Comparing the branched SBR and linear SBR, the use of all branched SBRs lead to a lower tan δ. This can be explained by the fact that more bound rubber is formed in branched SBRs. | 7ec3fd024a17068d25d9415a7272d9fd3e115063301f73f69cbd00e1a0d6d09e |
| PDF_PAGE:8 | Fig. 10 Storage moduli at varying strains of silica–reinforced SBR compounds (linear type) The strain sweep data of the compounds with the branched SBRs is depicted in Fig. 11. The same tendency was obtained as for the linear SBRs. The functionalized SBRs 6, 7 and 8 show a lower storage modulus at 0.56% compared to the non–functionalized branched SBR 5. This tendency is seen in ΔG’ as depicted in Table 4. The storage modulus at high strain (100%) of SBR 6, which has an amine–functionalization at the polymer chain ends, is clearly higher than that of SBR 5, which was not observed in the comparison of the linear type SBRs. The amount of amine in one polymer molecule is higher in the branched SBR than that in the linear SBR, therefore, a higher filler–polymer interaction is obtained in the branched SBR resulting in a higher storage modulus at high strain. | b51a161f6899a4a01135ec120178c7ae5b04aa36f4a1451deae45e381b0a4977 |
| PDF_PAGE:11 | Tensile properties Tensile properties are depicted in Fig. 18 and Table 6. S200 (the stress at 200% strain) is depicted instead of the stress at 300% elongation because the elongation did not reach 300%. For the linear SBR-based compounds, there is no clear tendency in S200. However, S200 of SBR 6 and SBR 8 is higher than those of SBR 5 and SBR 7, respectively. ––This phenomenon is also seen in the stress–strain curves depicted in Fig. 19. The stress–strain curve of SBR 6 and SBR 8 are slightly higher than SBR 5 and SBR 7, respectively, which indicates the stronger pol- ymer–filler interaction due to the presence of the func- tional group B in SBR. This tendency is observed only in branched SBRs. The number of the functional group | 3ff14270833c1b6dde22650f2c5e61b128c12e155d9825700e000c6cd42fe69e |
| PDF_PAGE:8 | The storage modulus at high strain (100%) is an indicator for crosslinks in the rubber matrix, because the filler–filler network is already broken down at this strain. These cross–links consist of the sul- fur–crosslinking of the polymer chains, the silica– silane–polymer coupling and the functionalized polymer–silica coupling. As shown in Table 4, the highest storage modulus at 100% was obtained in the compound of alkoxy silane functionalized SBR 4. Comparison with non–functionalized SBR 1, amine Fig. 11 Storage moduli at varying strains of silica–reinforced SBR compounds (branched type) | 715fe98339546070caf3db7b6ad03c2774acf65a7f6cb7207f6ff472a3ea16ac |
| PDF_PAGE:8 | There is a plateau part at the lower strain region of functionalized SBR 3 and 4.This also indicates that the filler clusters cannot be easily broken by the deformation due to the strong filler–polymer interaction. The indica- tor of the filler–filler interaction (ΔG’, the gap of the stor- age moduli at 0.56% strain and that of 100% strain) is summarized in Table 4. The value of ΔG’ is significantly reduced by using functionalized SBR. | 4f5b56772237430d3fb929193c42b9d828058c5ac123d461d318697d534346de |
| PDF_PAGE:8 | Table 4 Storage moduli at low strain and high strain G’ at 0.56% strain kPa 2291 1619 1301 1322 1909 1618 910 1281 G’ at 100% strain kPa 66 88 145 178 148 208 115 196 ΔG’ kPa 2226 1531 1155 1144 1760 1411 795 1085 unit SBR1 SBR2 SBR3 SBR4 SBR5 SBR6 SBR7 SBR8 | 960e44d516f0e4b45ac579da849879ff13ab9e816c96699ca800a3f0bb2e931c |
| PDF_PAGE:7 | Payne effect of the green compounds The Payne effect in filled rubber is the phenomenon of a strain dependent dynamic modulus which decreases with increasing strain [21]. The Payne effect value (the gap of the storage modulus at lower strain and that of higher strain) is known as an indicator for the degree of filler– filler interactions of the filled rubber compounds and it correlates the micro–dispersion [22, 23]. Especially, sil- ica filled compounds show a high Payne effect, because the hydroxy groups at the silica surface create hydrogen bonds between silica particles. | ddce5cbdd25651f7bad7e0de0c1468970bea65c520776bda46aa54244ed2a748 |
| PDF_PAGE:5 | The sam- ples were cured in this device at 100 bar and 160 °C, according to their t90 + 5 min optimum vulcanization time, then the temperature was decreased to 70 °C and kept for 10 min. After that, the measurement was per- formed with at 70 °C, at 0.56% − 400% and at 10 Hz. Tan δ measured at 70 °C at 6% strain and at 10 Hz was used as the indicator of rolling resistance. | 849179f371a63612e522ed3bafed0ad68336e3020d3b760ed0adfeddd72311f8 |
| PDF_PAGE:3 | Green compound properties The Payne effect of the 1st masterbatch was measured by a Rubber Process Analyzer, RPA 2000 of Alpha Technolo- gies, the test condition was 100 °C, 0.56% − 400%, 1 Hz. | df850bdb92f41d0884d45ee101ac52db6dfb6f2007608ea9db10f50ce3e90c89 |
| PDF_PAGE:5 | Bound rubber measurement Bound rubber measurements were done for all green compounds. Physical bound rubber and chemical bound rubber were measured in the following way [16]: 0.2 g of each green compound was immersed in toluene at room temperature for 7 days. After that, the sample was removed from the toluene and dried at 70 °C in the vac- uum oven for 24 h. | 5b62d06f27e49e004e85216e34cc594b4c0d78a91beefa04019f19fe1128e60f |
| PDF_PAGE:1 | Therefore, when one branched polymer chain reacts with silica or creates a silica–silane– polymer bond, more bound rubber can be obtained for the branched than for the linear type. The compound of the SBR with the alkoxy–silane functional group shows lower tan δ compared to the non–functionalized SBR and the amine functionalized SBR compounds. The influence of the type of functionalization of the SBR on tan δ at 70 °C was more significant in branched SBRs than in linear SBRs, due to the before–mentioned effect of the functional group on silanization and bound rubber. | cae94bafeab48a699d87802aebeaff59951648e22cffe540fc75727d32c714d6 |
| PDF_PAGE:9 | The Payne effect of non–functionalized SBR is higher than that of the amine–functionalized SBR. On the one hand, the Payne effect is used as an indicator of micro–disper- sion where the filler size is smaller than 2 μm [23, 26], on the other hand, the resolution limit of SAXS con- tains few nm to hundreds nm [27]. As the exact par- ticle size of silica which influences the Payne effect is not clear, it can be concluded that these two measure- ments detect slightly different size ranges, resulting in different trends. | 50638f3e525e08f3244d34868dec68dfc79c97bb34eb87d63fae2c71ea2d89b7 |
