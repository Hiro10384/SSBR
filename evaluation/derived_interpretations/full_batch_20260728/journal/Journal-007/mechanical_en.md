---
schema_version: 1
visible_id: Journal-007
internal_id: f7960a66-2399-5d5b-9b1b-f0905b8b14f2
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: d12d753f9dc1292aef1f7ef6e4272942dea294c1f1f272329785b26db4c00d8b
full_text_sha256: e86265aee3bf787a5347d90160241ca744be0c9fbddd4427c734ad121cdedeb5
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-007 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-007
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Dynamic mechanical properties of SSBR and its cocoagulated composites were evaluated via RPA strain sweeps and bound rubber extraction. Results indicate that storage modulus decreases with increasing strain (Payne effect), while tan δ rises with strain and carbon black content at low strains and stabilizes for silica-only systems at high strains. Higher bound rubber content correlates with stronger filler-polymer interactions, and the cocoagulation process effectively weakens the filler network, reducing internal friction and energy dissipation.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Strain-sweep experiment | 60°C, 1 Hz, strain range 0.28–100% | M04@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Storage modulus (G') variation with strain | - | - | - | Decreases with increasing strain | M05@PDF_PAGE:6 |
| tan δ change at low strain (<10%) | - | - | - | Increases with increasing strain | M01@PDF_PAGE:7 |
| tan δ variation with carbon black (CB) content (strain <20%) | - | - | - | Increases with increasing CB content | M08@PDF_PAGE:7 |
| tan δ behavior of silica-only vulcanizates at high strain (>30%) | - | - | - | Tends to remain constant | M12@PDF_PAGE:7 |
| Bound rubber content | - | 29.83–38.58 | % | Varies among different samples | M03@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- The Payne effect originates from the breakage and recovery of weak physical bonds within the filler network; a stronger filler network leads to a more pronounced Payne effect. (M02@PDF_PAGE:6, M05@PDF_PAGE:6)
- tan δ serves as a proxy for energy loss and compression heat buildup; lower values indicate reduced internal friction. (M09@PDF_PAGE:10, M11@PDF_PAGE:7)
- The N-series nanocomposites exhibit a weaker filler network and fewer intact bonds compared to the C-series, thereby reducing energy loss and compression heat buildup. (M11@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | Tan d is the ratio of the dissipation modulus (G00) to G0, and thus, both tan d and G00 are used to evaluate the energy loss per loading cycle and are proportional to the breakage rate of bonds. In addition, the breakage rate is proportional to the number of intact bonds, and it increases with increasing strain.25 From the tan d–e% curves in Figure 4, one can see that the changing trends of the tan d–e% curves for the two series of nanocomposites were similar. All of the tan d values increased with an increase in the strain of less than 10%; | 62c839d5549eedfbf73bb4340595d186ea0ad83bafd7922e847b145a97c43fac |
| PDF_PAGE:6 | The Payne effect is also directly cor- related with the strength of the filler network structure in the rubber matrix.22 With increasing strain, the filler network in the rubber is more compact, and the decrease in G0 value is more pronounced; that is, there is a larger difference in the G0 values between the initial and final strain (DG0) and a more remark- able Payne effect. The fundamental viewpoints proposed by Ulmer23 and Huber24 to understand the Payne effect were that | 4ccf4598c02039b7b02a0cdbce95be1345e5a25d40174615b2110e16010225d7 |
| PDF_PAGE:6 | Bound rubber content (%) 33.79 38.58 30.65 33.12 31.48 36.42 29.83 30.54 | 4247bd06b8078fe03f48166ab26b73662bfdd4e7767b826e2362d5876be5c519 |
| PDF_PAGE:3 | Strain–sweep experiments were performed on a rubber process analyzer RPA 2000 (Alpha Technologies Co., Akron, OH) to measure the dynamic mechanical properties of vulcanizates, that is, the dependences of the storage modulus (G0) and loss factor (tan d) on the shear strain. The experiment was carried out at 60 C with a test frequency of 1 Hz and a strain deformation from 0.28 to 100%. | 7b4c4267df7b4a48c4def5592eedd50241b16d3cbfe667aff682332185bc165e |
| PDF_PAGE:6 | As shown in Figure 4, all of the G0 values of the vulcanizates decreased with increasing strain; this was the famous Payne effect.21 The Payne effect usually depends on the filler content in the rubber compound material and essentially comes from deformation-induced microscopic structural modulation involv- ing the breakage and recovery of weak physical bonds between filler aggregates or clusters. The Payne effect is also directly cor- related with the strength of the filler network structure in the rubber matrix.22 With increasing strain, the filler network in the rubber is more compact, and the decrease in G0 value is more pronounced; | 931d70969903e783010f3222fa1d539e88024c2899931967b03989f46b25a4f9 |
| PDF_PAGE:3 | The bound rubber contents were determined by the extraction of the unbound materials, such as the ingredients and free rub- bers, with toluene for 3 days and acetone for 1 day followed by drying for 2 days at room temperature until a constant mass value was reached. The toluene was changed every 24 h. The weights of the samples before and after the extraction were measured, and the bound rubber contents were calculated according to the following equation:14 | 65aff8b0e8240140d56236d01608ed00a7252b2ca98b41323b8e7d95a64df5f3 |
| PDF_PAGE:1 | In addition, the N-SSBR/SiO2/CB–rubber compounds’ high bound rubber contents implied good filler–polymer interactions. Compared with SSBR filled with silica/CB, the N-SSBR filled with these fillers exhibited better flex fatigue resistance and a lower Payne effect, internal friction loss, compression permanent set, compression heat buildup, and power loss. The nanocomposites with excellent flex fatigue resistance showed several characteristics of branched, thick, rough, homogeneously distributed cross-sectional cracks, tortuous flex crack paths, few stress concentration points, and obscure interfaces with the matrix. | d7cdae978bc4f3647a1366761e3bd9e67684be745f00840d0e0d2bb1976097ef |
| PDF_PAGE:7 | In Figure 4, it also can be seen that in the strain range of less than 20%, all of the tan d values of the vulcanizates increased with increasing CB content. This indicated that the internal fric- tion of the rubber filled with CB was higher than that of the rubber filled with silica. All of the tan d values of the vulcani- zates containing CB showed maxima at low strain, and these values were higher than those of the vulcanizates only filled with silica because the breakage and recovery of the weak physi- cal bonds of the CB particles needed a large energy loss. | db9fa46e99a3d0d98445c733599bfac5fe7135c4b51b7a3815034a7ae303b922 |
| PDF_PAGE:10 | The results of the low compression heat buildup values for the N series of nanocomposites were in accordance with the low tan d values displayed in the previous section on the dynamic mechanical properties. Nevertheless, the advantages for the N series of nanocomposites turned out to be inconspicuous with the decreasing silica/CB ratio; this demonstrated that an improvement in the silica dispersion by our cocoagulation tech- nique was easier to realize at high silica contents. | f14ac6a6d0f5e86a4e547f6e6fc4d694b3f7d5710a322e46f2d0db51556689d8 |
| PDF_PAGE:10 | the stress was removed after repeated dynamic compression, the macromolecular chains’ elastic recovery for the C series of nanocomposites with poor filler dispersion and weak filler– polymer interaction could not be achieved rapidly; this mani- festing as the high compression permanent set values. The results of the low compression heat buildup values for the N series of nanocomposites were in accordance with the low tan d values displayed in the previous section on the dynamic mechanical properties. | 9a3d0a9dec3416536621439336a0b5cbaf0bfd775969b717ea5af1443fcb4869 |
| PDF_PAGE:7 | In addition, the entrapped rubbers occluded in the microagglomerates were released to enlarge the effective vol- ume of the free molecular chain segments; this led to an increase in the internal friction loss. Compared with the C series of nanocomposites, the N series of nanocomposites all had lower tan d values, and this indicated that the stronger interfacial inter- action, weaker filler network, and lower intact bond number were favorable for decreasing the interfacial slippage and internal friction among the macromolecular chains and reduced the energy loss from the breakage of filler aggregates28,29 to achieve a decrease in the internal friction heat buildup. | 9c960b5696fd4cccb50ea16e8435774e83dd97ee94ef48ae6a6f7f540a2da23f |
| PDF_PAGE:7 | However, the tan d values of the vulcanizates filled only with silica were apt to be constant when the strain exceeded 30%. This was because these vulcani- zates with many filler networks still had a certain amount of intact bonds, and this led to no decrease in the energy loss with increasing strain. In this strain region, the secondary structures of the silica particles were destroyed,26,27 and the degree of this destruction was in accordance with the decrease in the energy loss produced by filler–macromolecule viscous stress. | cde1587d5bace072c0a5cd3c2546d4c084c9a8415327ff3996ceaa907d259af9 |
