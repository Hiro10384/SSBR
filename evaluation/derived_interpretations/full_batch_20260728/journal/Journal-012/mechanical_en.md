---
schema_version: 1
visible_id: Journal-012
internal_id: 94428e23-6866-55ba-9435-1db09c0124b1
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3b47ada982fb28bb17977355f11f11a9275386d6404ef1af6d7649dd48268b1f
full_text_sha256: ddd1e75ac78a87b31d0a7ee463479f94a4d13923c878fbd5abea57efb8d9fdc2
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-012 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-012
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Investigated the effect of Si747 in situ modification temperature on mechanical and viscoelastic properties of SSBR/silica composites. Results show maximum bound rubber at 150°C correlates with highest modulus and lowest elongation; tanδ at 0°C and 60°C optimizes wet grip and rolling resistance balance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile and tear testing | SANS Test Machine, cross-head speed 500 mm/min, standards ISO 37:2011 and ISO 34-1:2010 | M07@PDF_PAGE:4 |
| Shore A hardness testing | Standard ISO 868:2003 | M07@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Modulus at 100% | - | 1.3–1.6 | MPa | Increases then decreases with temperature, peaks at 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Modulus at 300% | - | 8.3–12.5 | MPa | Increases then decreases with temperature, peaks at 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Ratio of modulus at 300% to modulus at 100% | - | 6.38–7.81 | - | Increases then decreases with temperature, peaks at 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Tensile strength | - | 12.7–14.8 | MPa | Fluctuates with temperature, higher near 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Elongation at break | - | 324–439 | % | Decreases then increases with temperature, minimum at 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Tear strength | - | 21.1–24.3 | kN-m-1 | Fluctuates with temperature | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Permanent set | - | 16–24 | % | Fluctuates with temperature | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| Shore A hardness | - | 49–52 | Shore A | Highest at 150°C | M02@PDF_PAGE:12, M05@PDF_PAGE:11 |
| tanδ at 0°C | - | - | - | Highest at 150°C, indicates wet grip | M04@PDF_PAGE:13, M09@PDF_PAGE:13 |
| tanδ at 60°C | - | - | - | Lowest at 150°C, indicates rolling resistance | M04@PDF_PAGE:13, M09@PDF_PAGE:13 |

## Evidence-Bounded Professional Interpretation

- Maximum bound rubber at 150°C strengthens filler-rubber interaction, hindering chain stretching during deformation, which increases modulus and reduces elongation. (M01@PDF_PAGE:12)
- Slight pre-cross-linking above 130°C increases bound rubber content, optimizing tanδ values at 0°C and 60°C. (M06@PDF_PAGE:13)
- tanδ serves as a proxy for tire tread performance rather than direct tire testing. (M04@PDF_PAGE:13)
- In situ modification at 150°C achieves a combination of low rolling resistance and high wet grip. (M11@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tanδ is used as a dynamic mechanical proxy without direct tire validation
- Mechanical trends correlate with bound rubber content, but quantitative analysis of specific interfacial chemical bonds is limited
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:12 | All of the results are consistent with the trend of the bound rubber content (see Table V): the bound rubber content ﬁrst increases with increasing temperature and reaches the maximum at 150 8C and then decreases at 160 8C. For the composite at 150 8C, the highest bound rubber content leads to the highest modulus at 100% and 300%, and the largest ratio of the modulus at 300% to the modulus at 100%, the lowest elongation at break. The reason is that the higher bound rubber content means a stronger ﬁller–rubber interaction, which increases the hindrance when the rubber molecular chains are stretched during the deformation process. | cb1040fb8be0dd04962f8203796fc4f124675498e82392bb34dbcf148b996920 |
| PDF_PAGE:12 | Shore A hardness 50 50 52 49 Modulus at 100%, MPa 1.3 1.4 1.6 1.4 Modulus at 300%, MPa 8.3 9.0 12.5 9.2 Modulus at 300%/modulus at 100% 6.38 6.43 7.81 6.57 Tensile strength, MPa 14.4 12.7 14.8 13.5 Elongation at break, % 439 390 324 397 Tear strength, kN-m-1 22.6 22.8 21.1 24.3 Permanent set, % 24 16 20 16 | 9786a3df1f1ea2dd923bbcfb11872b91777ae4d0ff45d1a15bf1d0c9958cda9c |
| PDF_PAGE:11 | the modulus at 100% and 300% and the ratio of the modulus at 300% to the modulus at 100% ﬁrst increase with increasing temperature from 130 8C to 150 8C and then decrease at 160 8C. Correspondingly, the elongation at break of the composite ﬁrst decreases with increasing temperature from 130 8C to 150 8C, it reaches the minimum, and then it increases at 160 8C. At the same time, the highest elongation at break at 130 8C also results in the largest permanent | 72850391211c2e5e9a7e8b9a93d06c5da12793b521aa77efdb96a7d6a779db7c |
| PDF_PAGE:13 | Tand at 60 8C is commonly used to indicate the rolling resistance of tire tread composites, and a lowervaluedemonstrateslowerrollingresistanceorlessfuelconsumption;tandat08Cisanindication of wet grip of tire tread composites, for which a higher value indicates higher skid resistance.41 Table VII lists tand values at 0 8C and 60 8C of the composites. It is interesting to note that the composite pretreated at 150 8C shows the highest tand value at 0 8C and the lowest tand value at 60 8C; that is consistent with the result of bound rubber content (Table V). | fe1b511b5384df4fc9577baede91a35423ddc35e81b776a581004c9c5192dd8d |
| PDF_PAGE:11 | The mechanical properties of all the composites prepared at different in situ modiﬁcation temperatures are listed in Table VI. The hardnessof the composite pretreated at 150 8C is the highest among the four; the modulus at 100% and 300% and the ratio of the modulus at 300% to the modulus at 100% ﬁrst increase with increasing temperature from 130 8C to 150 8C and then decrease at 160 8C. | 0a057111af6797f7e9099d0aecb906d097e32e667fc73836dd3a6f3a3d1b7b5b |
| PDF_PAGE:13 | Basedontheaboveresults,Si747 canreact withthe SSBRmatrixat atemperature aslow as 130 8C, and the compounding process cannot avoid pre-cross-linking in the case of Si747 if the compounding condition is similar to that applied for TESPT as coupling agent. In general, pre- cross-linking is undesired during the processing stage, whereas slightly pre-cross-linking greatly increases the bound rubber content and leads to higher tand value at 0 8C and the lower tand value at 60 8C of the SSBR/silane–silica composites used for tire treads. | bc5847d7cd3c660fddeed73b0d21f53c4809be608de30635945bc42b56867205 |
| PDF_PAGE:4 | Tensile and tear properties were measured using an electronic tensile machine (SANS Test Machine Co., Ltd., Shenzhen, China) at a cross-head speed of 500 mm/min, according to standards ISO 37: 2011 and ISO 34-1: 2010, respectively. In addition, the Shore A hardness was measured according to ISO 868: 2003. | 89ef061c9b35a9dcd2a51c692eb646815a8fa1319f466f996193c92d97615062 |
| PDF_PAGE:4 | The dynamic mechanical thermal properties of the composites were measured with a VA 3000 dynamic mechanical thermal analyzer (01Db, Metravib Co., Ltd., France). The specimens were tested under the following conditions: 0.1 % tensile strain, 10 Hz, and from-60 8C to 100 8C at 3 8C/ min. | 2692c7523684bcc232b057f8ef387196ebcfb215a401ec512bda5feb78232467 |
| PDF_PAGE:13 | It is interesting to note that the composite pretreated at 150 8C shows the highest tand value at 0 8C and the lowest tand value at 60 8C; that is consistent with the result of bound rubber content (Table V). Therefore, an in situ modiﬁcation temperature of 150 8C improves the viscoelastic properties of the SSBR/silica composite with Si747. | 9feea65d35ca602189a94072c8411af5969e804cb55afb259a41c56b5cdafcfa |
| PDF_PAGE:9 | The corresponding bound rubber contents were measured, and the results are shown in Table V. It is interesting to note that the bound rubber contents (64.1%–67.8%) in SSBR/silica compounds with Si747 are much larger than that of compounds containing TESPT (34.2%).37 The high bound rubber content can be ascribed to the reaction between Si747 and SSBR during the in situ modiﬁcation procedure, which | a3d0f3607ac016d17b298dac71ed2850af57d9f5142c0d715b1e4093fe6faca8 |
| PDF_PAGE:1 | The silane–silica/SSBR compositeswere prepared at differentin situ modiﬁcation temperatures, and the temperature effectson the bound rubber content, ﬁller dispersion,mechanicalproperties, andviscoelastic propertieswere investigated. It reveals that slightly pre-cross-linking between Si747 and SSBR lowers the tand at 60 8C of the SSBR/silane– silica composites, and in situ modiﬁcation at 150 8C achieves a combination of low rolling resistance and high wet grip for silane–silica/SSBR composites. [doi:10.5254/rct.16.84812] | c7f52781cfed85217f859d16ab7ecd00d9dfb89a151ed7a22bba3d69582519ab |
| PDF_PAGE:2 | To explore the underlying reasons, we investigated the reactions between Si747 and silica and between Si747 and SSBR in detail and discuss the effects of heat-treatment temperature on the reactions. In addition, the static and dynamic mechanical properties, bound rubber content, and ﬁller dispersion of the silane–silica/SSBR composites in situ modiﬁed at the temperature range from 130 8C to 160 8C are discussed. This study can provide an improved understanding of the application of Si747 in tire tread to obtain low rolling resistance. | 72aaf20d60e4f4d4bb4a9796d17933f673c94b9baf4f6bedf6b9c07534660376 |
