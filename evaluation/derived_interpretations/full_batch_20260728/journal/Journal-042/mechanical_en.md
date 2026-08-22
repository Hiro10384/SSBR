---
schema_version: 1
visible_id: Journal-042
internal_id: 18a5c99c-f823-5da9-b6c7-3e42fef13e8a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 7e75af503c1455a8e3e03c32c5006063a8e4478b624f9ae83c94fdbe28622703
full_text_sha256: cef6d0c6ba8b23723c48b664502aed697c2d5243f3ecaa4673bdbd759334f706
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-042 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-042
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Incorporating epoxidized SSBR (ESSBR-x) as an interfacial compatibilizer significantly improves the modulus, hardness, and tear strength of SS/silica composites. It reduces tan δ at 60°C (proxy for rolling resistance) by suppressing dynamic filler network breakdown, while increasing tan δ at 0°C (proxy for wet grip). Higher epoxidation levels enhance crosslinking density and network rigidity but prolong cure times and monotonically reduce elongation at break.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile Test | Zwick Roell Z005 electronic tension testing machine, ambient temperature, extension speed 500 mm/min, standard GB/T 528-2009 | M07@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Enhancement of SS/ES-5 relative to SS | SS/ES-5 | 128% / 25% / 21% | % | Modulus at 300% increased by 128%, ultimate stress by 25%, tear strength by 21% | M01@PDF_PAGE:7 |
| Tensile strength and modulus trend of SS/ES-15 relative to SS | SS/ES-15 | - | - | Tensile strength nearly same as SS, modulus consistently improved with increasing epoxidation | M01@PDF_PAGE:7, M10@PDF_PAGE:7 |
| Change in tan δ at 0°C | SS/ES-x | - | - | Substantially increased compared to SS | M05@PDF_PAGE:7 |
| Cure characteristic changes | SS/ES-x | - | - | t10 and t90 prolonged compared to SS; ML and MH depend on rubber/filler networks and interactions | M12@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- Enhanced modulus and hardness are associated with increased crosslinking density from reactions between silica silanol and ESSBR-x epoxy groups, forming giant crosslinks. (M09@PDF_PAGE:7, M10@PDF_PAGE:7)
- Increasing epoxidation constrains and rigidifies the network structure, resulting in a monotonically decreased breaking strain. (M10@PDF_PAGE:7)
- tan δ at 60°C serves as a proxy for rolling resistance; its reduction primarily stems from decreased hysteresis loss due to suppressed breakdown and reformation of the filler network under dynamic strain. (M03@PDF_PAGE:7, M04@PDF_PAGE:7)
- tan δ at 0°C acts as a proxy for wet grip and safety; its substantial increase indicates remarkable improvement in anti-wet-slip performance. (M05@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tan δ values serve only as rheological proxies for tire rolling resistance and wet grip; no direct road or tire drum test data are provided.
- Improvements in modulus, hardness, and tear strength come at the cost of monotonically decreasing elongation at break, indicating a mechanical trade-off.
- High epoxidation levels (e.g., SS/ES-30) exacerbate phase separation, potentially limiting further interfacial modification benefits from adding ESSBR-x.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | There- fore, the tensile strength of SS/ES-15 is nearly the same with SS, though the modulus is consistently improved with the increase of epoxidation of ESSBR-x. And for SS/ES-5, the modulus at 300%, ultimate stress and tear strength of the rubber composites are increased by 128%, 25%, and 21% respectively when compared to those of SS. From DMA measurements, the storage modulus of the composites at around 25°C exhibits same tendency with tensile modulus (Figure S8). | 8b4420b51257efe88b8f6455790a36d08e49f626fa91e6edcf288c342b2dad98 |
| PDF_PAGE:4 | Dynamic mechanical analysis (DMA) was conducted on a TA DMA Q800 instrument under a tensile mode with a dynamic strain of 0.1%. The samples were scanned from °80 to 80°C with a heating rate of 3°C/min, and the frequency was 10 Hz. | c7f1d022f1b44fc56a49f7540197be5e553374b3518aaeafd4d8716c5e3dac25 |
| PDF_PAGE:7 | It has been reported that a 20% decrease in the rolling resistance of tire would lead to a 3%–5% reduction in fuel consumption and CO2 emis- sions.[45] In essence, the hysteresis loss is mainly due to the breakdown and reformation of the filler network under the dynamic strain, which generally can be charac- terized by the value of tan δ at around 60°C. And a lower tan δ means a lower rolling resistance. As shown in Figure 6B, the tan δ at around 60°C is decreased signifi- cantly for SS/ES-x compared to that of SS. | 0c2250bfaceaabdd23e7c9e9d23e16e616da353e7ca8ca17ad3ce7ef52b5db72 |
| PDF_PAGE:7 | As shown in Figure 6B, the tan δ at around 60°C is decreased signifi- cantly for SS/ES-x compared to that of SS. Particularly, tan δ for SS/ES-15 at around 60°C is decreased by about 21% with respect to SS. Tan δ value is determined by the ratio between the filler network that are broken down/ reconstituted and that remain unchanged during dynamic deformation.[46] As revealed above, the silica agglomerates are prominently suppressed by the addition of ESSBR-x. | 2c8e7aff568b590daaefe7d21b93d9b96859e861e095330dd40c8ddc839ac05d |
| PDF_PAGE:7 | The dynamic mechanical property is of great impor- tance for tire engineering in terms of safety and energy conservation. And in fact, the safety and energy conserva- tion of the tires are closely related to the viscoelasticity of the rubber, and they can be evaluated by the tan δ at around 0 and 60°C, respectively.[43,44] As shown in Figure 6B (detailed data in Table S6), the tan δ for SS/ES-x at around 0°C is substantially increased compared to that of SS, meaning the remarkable improvement of wet grip. | a035395150d5c7c9b949c405e6fe04b23e45138814491eb50760a0499a736240 |
| PDF_PAGE:7 | The stress–strain curves, tear strength and Shore A hardness of SS and SS/ES-x are shown in Figure 5, and the detailed mechanical properties are tabulated in Table S5. The SS has an ultimate strength of 22.7 MPa and elongation at break of 899%. With the increase of epoxy level for ESSBR-x, the modulus and hardness are significantly improved, and the elongation at break is monotonically decreased. | da7bbb5e5120a6708c541fc4fc6fe7a6e13e16f87eb381b99b054379a1402373 |
| PDF_PAGE:4 | The physical and mechanical properties of vulcani- zates were obtained by the following methods. Tensile test was performed on a Zwick Roell Z005 electronic ten- sion testing machine at ambient with an extension speed of 500 mm/min, according to GB/T 528-2009. Resilience of SS and SS/ES-x samples were measured by the RB 3000 type rebound machine based on GB/T 1681-2009. | f95cf87cf9e8aa69683dc6c66afa6ea483ab910c513c3d4d8344b9ea8f229df2 |
| PDF_PAGE:7 | From DMA measurements, the storage modulus of the composites at around 25°C exhibits same tendency with tensile modulus (Figure S8). In addition, the depen- dence of loss factor (tan δ) on temperature for SS and SS/ES-x are displayed in Figure 6A, which can demon- strate the compatibility between the SSBR and ESSBR-x. The peak of tan δ for SS occur at a temperature of around °41°C, due to the bulk segmental relaxation of SSBR. | afce1a178a68ed5d39566c49ee3f3cddfee4e1548fcf9e9a797488a88790d4e2 |
| PDF_PAGE:7 | The SS has an ultimate strength of 22.7 MPa and elongation at break of 899%. With the increase of epoxy level for ESSBR-x, the modulus and hardness are significantly improved, and the elongation at break is monotonically decreased. The enhanced modulus and hardness are associated with the increased crosslinking density (Figure S7), since the reaction between silanol of silica and epoxy of ESSBR-x allows silica to be giant crosslinks in the composites. | 5f31842fe46b0eefdc8bf3fc26880ac973e4f5b042bac2e176df7e829508641a |
| PDF_PAGE:7 | The enhanced modulus and hardness are associated with the increased crosslinking density (Figure S7), since the reaction between silanol of silica and epoxy of ESSBR-x allows silica to be giant crosslinks in the composites. Besides, with the increasing of epoxidation level of ESSBR-x, the network structure of SS/ES-x would become more constrained and rigid due to the reaction between silanol of silica and epoxy of ESSBR-x, resulting in a decreased breaking strain. There- fore, the tensile strength of SS/ES-15 is nearly the same with SS, though the modulus is consistently improved with the increase of epoxidation of ESSBR-x. | 1051d3c7a15fb3aab54bed9d327964728fe986cde411353ae04b9ab45795e0e1 |
| PDF_PAGE:8 | As a result, remarkable decrease in rolling resis- tance, together with largely increased abrasion resistance and wet traction are realized in the rubber composites containing ESSBR. By incorporation of 20 phr of ESSBR- 15, the wet grip is improved by 40%, and DIN abrasion and rolling resistance are reduced by 38% and 21% respectively without obvious sacrifice of the mechanical properties. We envisage that this study provides an | 6f4fc5d1e3861d6b276914170aba2d653cb1c99e57febf9002e36384bbe36246 |
| PDF_PAGE:6 | When compared to those of SS, the t10 and t90 of SS/ES-x are pronged, which maybe because the little epoxy would react with the accelerator during the compounding process. ML and MH, relating to the shear modulus of the compounds and vulcanizates respectively, are mainly dependent on the rubber network, filler net- work and filler/rubber interaction. ESSBR-x functions as interfacial compatibilizer to promote the silica dispersion | c8aa35f61046619ed3ae726d1891c0dc8a5de543d32d7e6ab83c990ab409df36 |
