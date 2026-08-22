---
schema_version: 1
visible_id: Journal-072
internal_id: a1bebf23-eaa8-541e-bedf-d2eb4f496fc1
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 61e58b2fa87c99148b47f8eb99e108c4c2f8e770264c8f1a277701019e0730f3
full_text_sha256: f8b2c0e3e496c0d347bc7df55c9d17b938ad745ee61fcfb2cf6a4f0fef298e5d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-072 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-072
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The incorporation of onium-grafted polymer (MR) significantly enhances the mechanical properties of silica-filled SSBR composites by suppressing filler networking via hydrogen bonding and strengthening interfacial interactions.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile test | Gotech-AI7000S Testing Machine following ISO 37-2005 | M01@PDF_PAGE:2, M08@PDF_PAGE:2 |
| Dynamic mechanical analysis (DMA) | TA DMA Q800 instrument in tension mode, frequency 3 Hz, heating rate 3 °C/min | M01@PDF_PAGE:2, M03@PDF_PAGE:2, M08@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Modulus change (MR-10 vs MR-0) | MR-10 / MR-0 | +214% | % | Gradually increased compared with control sample | M06@PDF_PAGE:4 |
| Modulus change (TESPT-modified system) | 2 phr MR / 10 phr MR vs MR-0-T | +18% / +64% | % | Increased by 18% with 2 phr MR, increased by 64% when content increases to 10 phr | M09@PDF_PAGE:8, M12@PDF_PAGE:8 |
| Payne effect (elastic modulus G0) | - | - | - | Gradually decreases with increasing loading of MR | M07@PDF_PAGE:4 |

## Evidence-Bounded Professional Interpretation

- MR incorporation significantly improves composite mechanical properties, outperforming some previously reported styrene-isoprene copolymer or phosphonium ionic liquid modified systems. (M02@PDF_PAGE:5, M11@PDF_PAGE:5)
- Hydrogen bonding between MR and silica weakens particle-particle interactions, suppressing filler networking and alleviating the Payne effect. (M07@PDF_PAGE:4)
- The graft exhibits catalytic effect toward silanization, improving interfacial interaction with bis[3-(triethoxysilyl)propyl]tetrasulfide. (M10@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Covalent modification may yield even better results than MR modification.
- Only relative percentage increases are reported for specific loadings without absolute baseline modulus values.
- Long-term aging or service-condition performance evolution is not evaluated.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | Tensile test is determined using a Gotech-AI7000S Testing Machine following ISO 37-2005. Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. The frequency and heating rate are set as 3 Hz and 3 C min−1, respectively. | 41ec77a0a20126447da66b2cfb3ac90a01d04902472e83e78d01cc7e98b2d147 |
| PDF_PAGE:5 | 1-methylimidazolium methacrylate are increased by 55 and 94%, respectively.30,38 Besides these results, the silica-ﬁlled SSBR with functionalized alkoxysilane groups exhibited good mechanical properties, the modulus is increased by 74%.20 It can be seen from this that the mechanical properties of composites modiﬁed by MR are signiﬁcantly improved, although the covalent modiﬁcation may have even better results.39 | 4e623c215aa49a0da6cd4ee51d30755d93b030e58fd3a3c4e2b53bcd560b5762 |
| PDF_PAGE:2 | Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. The frequency and heating rate are set as 3 Hz and 3 C min−1, respectively. Crosslink density (Ve) of the vulcanizates is determined by an equi- librium swelling experiment based on the Flory–Rehner equation, as described elsewhere.31 Differential scanning calorimetry (DSC) measurement is performed on a NETZSCH Instruments DSC 204 F1 to determine the heat capacity increment (ΔCp) of the com- posite at the glass-transition temperature. | af58548fe3e5b7d54729be24e11c6139e39ce8813480f41290e8d3159fb350ca |
| PDF_PAGE:1 | The previously reported methods include surfactant adsorption,9–12 and the utili- zation of silanes.13–15 Rangsunvigit et al. have modiﬁed silica sur- face by mixing the surfactant cetyltrimethylammonium bromide with silica to improve the mechanical properties.11 An et al. modi- ﬁed silica with long-chain alcohols relied on hydrogen bonding interaction to obtain hydrophobic surface.12 Beside these methods, electron beam or plasma treatment also can improve hydrophobic or hydrophilic nature of silica.16,17 But the aggregation caused by | 71812913ad0cfa134217a5309d94ef2563546894413e6f1b15df4b4209693358 |
| PDF_PAGE:1 | on due to a high density of hydrophilic silanol groups on the surfaces, which hinders the application of silica.6–8 In order to reduce the ﬁller–ﬁller interaction and improve the compatibility between silica and rubber, the surface modiﬁcation of silica has been demonstrated as a practical and effective approach to overcome these problems. The previously reported methods include surfactant adsorption,9–12 and the utili- zation of silanes.13–15 Rangsunvigit et al. have modiﬁed silica sur- face by mixing the surfactant cetyltrimethylammonium bromide with silica to improve the mechanical properties.11 An et al. | 6fc1a4649cbc8bf72c7fc669219f572692b986c75ed71c0e8e1ef6312a112003 |
| PDF_PAGE:4 | As expected, the incorporation of MR leads to remarkably improved mechanical properties. Compared with the control sample (MR-0), the modulus (strain at 300%, sim- ilarly hereinafter) shows gradually increase with the MR adding. For example, the modulus of MR-10 is increased by 214% com- pared with MR-0. | 977e15743fbcc277365fd3a0e116bb63fade08a4955efe875ed9d929e4b483d5 |
| PDF_PAGE:4 | Generally speaking, the silica network structure can exert signiﬁ- cant inﬂuences on the Payne effect. Figure 4 shows the depen- dence of the elastic modulus (G0) on strain, which is employed in monitoring the ﬁller network in the uncured rubber compounds. With increasing loading of MR, G0 gradually decreases, which indicates that the Payne effect is gradually restrained and that the silica networking is suppressed.36 The alleviated Payne effect is due to the weakened interaction among silica particles because of the hydrogen bonding between silica and MR. | 18355e0d0182de2523f7bc7fa7813fb31d5b287638b4d7fe90096732d08930e3 |
| PDF_PAGE:2 | SEM images of the cryogenically fractured surface of the composites are collected on a Hitachi S- 4800 ﬁeld emission scanning electron microscope. Tensile test is determined using a Gotech-AI7000S Testing Machine following ISO 37-2005. Dynamic mechanical analysis (DMA) is performed on a TA DMA Q800 instrument in tension mode. | 64896c7bc9a19fe84436b37235f739b4867fdfc395cafdd5223087d16ac24688 |
| PDF_PAGE:8 | Compared with MR-0-T, the properties of the composites with MR are obviously improved. With only 2 phr MR, the modulus of the composite is increased by 18%. When MR content increases to 10 phr, the modulus is increased by 64%. | 1adcdf44a61ef47376a4f8bdd892c6e4eee9ef4a6df6514c187607e501174e43 |
| PDF_PAGE:1 | Moreover, the graft exhibits catalytic effect toward the silanization, which can improve interfacial interaction in the composites with bis [3-(triethoxysilyl) propyl] tetrasulﬁde. With 2 phr of the graft, the tensile modulus (stress at 300% strain) is increased by 18% and the abrasion loss is decreased by 31%. This study opens a new attempt to improve the ﬁller dispersion and ﬁller–rubber interaction in the composites with onium-bearing polymers. | 4396aa9853302ec0b6b477b0955718802c30a7e89b07261eecd259a01accc678 |
| PDF_PAGE:5 | In addition, the interfacial interaction between ﬁller and matrix is concurrently enhanced. Compared with some previous researches, such that the silica is modiﬁed using the copolymer of styrene and isoprene, the modulus of silica/rubber composites is only increased by 95%.37 The ionic liquids modiﬁed silica could improve the modulus of rubber composites, the moduli of rubber/silica modiﬁed by phosphonium ionic liquid and | ddde007ddf5115fb7e8f036492b89175506288f2d6639637b861f66bf4bbaabf |
| PDF_PAGE:8 | Performance of TESPT-Modiﬁed SBR/Silica Composite by MR The stress–strain curves of the TESPT-modiﬁed composites with different MR loading are compared in Figure 11 and the proper- ties are summarized in Table V. Compared with MR-0-T, the properties of the composites with MR are obviously improved. With only 2 phr MR, the modulus of the composite is increased by 18%. | 0f96212fd241885cd3a644ed074699830b88a05e59e0ea08e3a3ff51620e831b |
