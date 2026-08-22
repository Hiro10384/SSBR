---
schema_version: 1
visible_id: Journal-045
internal_id: c0f732d5-98c9-5bc7-8b9f-9d155c0a8002
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 31c889b9ff48bf0be0653382ced0ff793c9b8950e8ecab08c8de50f77de4aea9
full_text_sha256: cadb951975820673956bcb9a169f6ab79b9bda553f62670f9df439086c33941d
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-045 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-045
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

This study employed differential scanning calorimetry (DSC, ASTM E1356-08) to determine the glass transition temperature (Tg) of hydrocarbon resins. Combined with dynamic mechanical data, a fitting model based on the Fox equation was established to quantify the relationship between resin Tg, aromaticity, molecular weight, and the Tg shift and tan delta peak height in rubber blends. Results indicate that lower molecular weight and higher aromaticity/resin Tg significantly increase the blend Tg shift, thereby enhancing SSBR-BR phase compatibility.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential Scanning Calorimetry (DSC) | Resin Tg measurement per ASTM E1356-08 | D03@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Effect of resin Tg on blend Tg shift | - | - | - | Higher resin Tg contributes to increased Tg shift | D01@PDF_PAGE:1, D12@PDF_PAGE:12 |
| Effect of resin molecular weight (Mw) on Tg shift | - | - | - | Lower molecular weight resulted in an elevated Tg shift in the blend | D01@PDF_PAGE:1, D05@PDF_PAGE:1, D12@PDF_PAGE:12 |
| Effect of resin aromaticity on Tg shift | - | - | - | Increased aromaticity contributed to increasing the Tg shift | D12@PDF_PAGE:12 |
| Effect of resin molecular weight (Mz) on tan delta peak height | - | - | - | Decreasing Mz helped to increase the height of the tan delta peak | D12@PDF_PAGE:12 |

## Evidence-Bounded Professional Interpretation

- According to Flory-Huggins theory, polymer compatibility improves at lower molecular weights; DCPD resins achieve high Tg at lower molecular weights, and with appropriate aromatic modification should provide good compatibility compared to higher-molecular-weight hydrocarbon resins. (D09@PDF_PAGE:1)
- Rubber-resin compatibility was quantified according to the Fox equation, and a fitting model demonstrated clear relationships between resin properties, Tg shift, and tan delta peak height. (D01@PDF_PAGE:1, D11@PDF_PAGE:7)
- As the NR proportion decreased, the resin content in the BR phase increased, evidenced by a clear shift in the Tg of butadiene rubber; resin unaccounted for by Tg shift is assumed to exist as an incompatible portion in the blend. (D10@PDF_PAGE:11)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- DSC was used solely to establish baseline Tg for neat resins; blend compatibility assessment relied primarily on DSR/DMA dynamic mechanical data.
- The compatibility fitting model is based on curve-fitting assumptions and does not account for detailed multi-phase interaction complexities.
- Assuming resin unaccounted for by Tg shift exists entirely as an incompatible portion is a simplified assumption.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:1 | In addi- tion, the DSR is applied to assess the Tg shift and tangent delta peak height, providing insight into the compatibility between rubbers and resin. A curve-ﬁtting model was developed for the SSBR–BR–resin system to depict the rela- tionship between these two parameters and the physical and chemical properties of resins, with the selection of res- ins featuring different degrees of aromaticity, Tg, and molecular weight. The ﬁndings indicated that higher Tg increased aromaticity and that lower molecular weight of the resin resulted in an elevated Tg shift in the blend, while lower molecular weight led to an increase in the tangent delta peak height. | 5746f5c74b41ca3020c5ee1f0193944c7089e7e65a66a5d7befe6f1cf7b3de63 |
| PDF_PAGE:11 | Tg shift Aromaticity 30 ¼ a 3 %  ð Þ2 þ þ b 3 %Aromaticity c T 3 g þ þ d 3 Mw f (2) | 6fbfcca6baf10473001548f5d60080172d6cf31d22e84cac246ae10b95025f38 |
| PDF_PAGE:6 | Hydrocarbon resins were obtained from different suppliers and characterized by their molecular weight with gel permeation chromatography, Ring and Ball softening point (ASTM D6493), glass transition temperature (Tg) with differential scanning calorimetry (ASTM E1356-08), and aromaticity, unsaturation, and saturation with an internal proton–nuclear magnetic resonance test (ASTM D5292 except carbon tetrachloride is used as a solvent). The characterization details of polymers and resins used in the study are listed in Table I and Table II. | 6eee184886d119473336f424adb0bad22c49c9499572b5182edd270840f7d7f2 |
| PDF_PAGE:11 | When mixed with SSBR–BR rubber, LX-2600 gave a larger Tg shift and a higher tangent delta peak height than PMR-140 did. This shows that LX-2600 is more compatible with SSBR–BR rubber than PMR-140 is. The two resins have similar Tg values, but they have different molecular weights and percentage aromaticity. | ced0a5eada2f5f4376a1fde78bddca0c6a5b8b496a22d1e9fef755c1ba10400d |
| PDF_PAGE:1 | The ﬁndings indicated that higher Tg increased aromaticity and that lower molecular weight of the resin resulted in an elevated Tg shift in the blend, while lower molecular weight led to an increase in the tangent delta peak height. Our ﬁndings supply insight into the performance of rubber–resin blends and introduce a new screening tool for characterizing these blends in their green state. [doi:10.5254/RCT-D-23-00043] | 2c1b75de43697de0109b6baf73b83f888589589eac115942aab6318bfba0e0f8 |
| PDF_PAGE:10 | Figure 1 As described above, DCPD resins can achieve low molecular weight and high softening point (high Tg). Here, LX-2600 and terpene resin had similar molecular weights, but LX-2600 had a higher Tg, which supplies more impact for wet traction. | 959932101210d8c009a9b2aeccfcdf80a6d47c0727f86afa88fb97c9925304db |
| PDF_PAGE:11 | In this study, two resins with a high softening point (PMR-140 and LX-2600) were used. The DSR measurements (Figure 5) showed that unlike the NR–BR system, SSBR and BR had a certain degree of compatibility, and the addition of resin further increased the compatibility of the two rubber phases, as evidenced by the merging of the two Tg peaks into a single Tg peak after the addition of resin. | c24616523cbb8ae0c248af0749a88429b9282531694e4efd16a8880efb3f2620 |
| PDF_PAGE:13 | In general, the order of the Tg stayed the same for both sets of curves, indicating that DSR can be used for quick screening of uncured compounds to identify the right resins. Another notable difference is that the values of tangent delta gradually increased in the region above Tg by 30–40 C for uncured compounds, as expected. | 6b8fd775c3f37dd399ca29947ac25182e63e0d0d54aa7d8d1f18c018608e8ad0 |
| PDF_PAGE:1 | These materials have been used for a long time at low levels as processing aids, but in the past 15 years, larger amounts have been added to improve performance.1–10 DCPD resins are of particular interest because the structure is more rigid than many other hydrocarbon resins, and thus, a very high Tg can be obtained at lower molecular weights. The Flory–Huggins theory teaches that polymer compatibility will improve at lower molecular weight11; thus, DCPD resins with appropriate aromatic modiﬁcation should provide good compatibility compared with higher-molecular-weight hydrocarbon resins. | ef263475143edd8286da1d65bdb383ebae4e3a47a3253a114fa5886acf2da428 |
| PDF_PAGE:11 | As the ratio of NR to BR changed, the content of resin in each rubber also changed. Most notably, as the proportion of NR decreased, the proportion of resin in BR also increased, as shown by the clear shift in the Tg of butadiene rubber in . It should be noted that in this analysis, there is the assumption that resin that cannot be Figure 2 accounted for by Tg shift occurs as an incompatible portion in the blend. | 0152e16446e7b913b9bad46a9324b557eadcac1f49efd12c52f6e650585cbb3b |
| PDF_PAGE:7 | The quantiﬁcation of rubber–resin compatibility was studied according to the Fox equation, and a ﬁtting model using SAS JMP was developed to show the relationship between resin properties, Tg shift, and tangent delta peak height, derived from the DSR test data. It is important to note that in DSR, Tg can be determined using either the temperature corresponding to the peak of the tangent delta curve or the temperature corresponding to the peak of the loss modulus curve. The peak of the loss modulus reﬂects molecular motion, speciﬁcally the balance between increased viscous behavior and easier deformation. | ea655680175a92912baa5655ee7a79d47ca25dc0bac3b6899bab1e6c80ef6e24 |
| PDF_PAGE:12 | It was seen that increasing aromatic content, resin Table VI Tg, and lowering Mw all contributed to increasing the Tg shift. Meanwhile, decreasing Mz helped to increase the height of the tangent delta peak. These two points also provide the direction for resin development. | 606409501dcff5292057874efe131038878b3c9db9537c0552c482abf692f3e9 |
