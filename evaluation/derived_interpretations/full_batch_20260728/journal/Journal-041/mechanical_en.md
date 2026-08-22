---
schema_version: 1
visible_id: Journal-041
internal_id: 752a3051-7c9c-5d18-9618-9e804c70d35a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 60e509c9b4dd008df3e7fe7520ef296fae4ef9cb8af4af97a76042fbd538a277
full_text_sha256: 02fc82332a98d26aecf4f176ed4b86f9867c341571e16d3b5e608adfc4641906
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-041 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-041
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluated the interfacial and mechanical properties of SSBR composites containing graphene oxide-modified silica via dynamic mechanical analysis, static tensile testing, and PF-QNM. Results indicate that incorporating MGO significantly enhanced hardness, modulus, tensile strength, tear strength, and tanδ at 0°C (proxy for wet skid resistance), while reducing tanδ at 60°C (proxy for rolling resistance) and energy loss. However, elongation at break decreased. The strong chemical interface and high aspect ratio of MGO are attributed to improved silica dispersion, constrained polymer chain slippage, and hindered microcrack propagation.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Static Tensile Testing | According to ISO 37:2005 standard, using CTM4104 electrical tensile tester | M06@PDF_PAGE:5 |
| PeakForce Quantitative Nanomechanical Mapping (PF-QNM) | Measure gradient change in Young's modulus to quantitatively evaluate interphase thickness between filler and rubber molecular chains | M11@PDF_PAGE:8 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | SiO2/SSBR | 59 ± 1 | - | Baseline | M01@PDF_PAGE:8 |
| Shore A hardness | GO/SiO2/SSBR | 63 ± 1 | - | Increased vs SiO2/SSBR | M01@PDF_PAGE:8 |
| Shore A hardness | MGO/SiO2/SSBR | 66 ± 1 | - | Increased vs SiO2/SSBR | M01@PDF_PAGE:8 |
| Tensile strength | SiO2/SSBR | 19.1 ± 0.3 | MPa | Baseline | M01@PDF_PAGE:8 |
| Tensile strength | GO/SiO2/SSBR | 20.4 ± 0.2 | MPa | Increased vs SiO2/SSBR | M01@PDF_PAGE:8 |
| Tensile strength | MGO/SiO2/SSBR | 22.7 ± 0.3 | MPa | Increased by 18.8% vs SiO2/SSBR | M01@PDF_PAGE:8, M03@PDF_PAGE:9, M08@PDF_PAGE:9 |
| Elongation at break | SiO2/SSBR | 436 ± 18 | % | Baseline | M01@PDF_PAGE:8 |
| Elongation at break | GO/SiO2/SSBR | 440 ± 22 | % | Increased vs SiO2/SSBR | M01@PDF_PAGE:8 |
| Elongation at break | MGO/SiO2/SSBR | 414 ± 19 | % | Decreased vs SiO2/SSBR | M01@PDF_PAGE:8, M08@PDF_PAGE:9, M09@PDF_PAGE:9 |
| Tear strength | SiO2/SSBR | 38.1 ± 1 | kN/m | Baseline | M01@PDF_PAGE:8 |
| Tear strength | GO/SiO2/SSBR | 39.3 ± 1 | kN/m | Increased vs SiO2/SSBR | M01@PDF_PAGE:8 |
| Tear strength | MGO/SiO2/SSBR | 41.2 ± 1 | kN/m | Higher than other two composites | M01@PDF_PAGE:8, M09@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- Changes in tanδ at 0°C and 60°C serve as proxies for wet skid resistance and rolling resistance, respectively, indicating improved comprehensive energy-saving capability for the MGO/SiO2/SSBR composite. (M02@PDF_PAGE:8, M04@PDF_PAGE:8)
- GO sheets promoted the dispersion of SiO2, thereby reducing mutual friction between fillers, contributing to improved dynamic mechanical properties. (M04@PDF_PAGE:8)
- Increases in 300% modulus and tensile strength are attributed to the strong chemical interface between MGO and rubber molecules; the decrease in elongation at break indicates that rubber molecules were constrained to slip and reorient due to these strong interfaces. (M08@PDF_PAGE:9)
- Higher tear strength is attributable to the introduction of MGO with large aspect ratios and strong interface interactions, which efficiently hindered the propagation of microcracks. (M09@PDF_PAGE:9)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- No direct tire tests were performed; tanδ is used solely as a proxy for wet skid and rolling resistance.
- Decreased elongation at break indicates a trade-off in material ductility.
- Source Table 3 lists the unit for elongation at break as (MPa), likely a typographical error for %.
- PF-QNM derived interface thickness represents a surface/local quantitative measurement and may not fully represent the bulk average.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Table 3 Mechanical property parameters of different SSBR composites. Samples Shore A hardness 100% Modulus （MPa） 300% Modulus （MPa） SiO2/SSBR 59 ± 1 2.9 ± 0.2 12.1 ± 0.1 19.1 ± 0.3 436 ± 18 38.1 ± 1 GO/SiO2/SSBR 63 ± 1 2.6 ± 0.3 12.9 ± 0.1 20.4 ± 0.2 440 ± 22 39.3 ± 1 MGO/SiO2/ SSBR Tensile strength （MPa） Elongation at break （MPa） Tear strength（kN/ m） 66 ± 1 3.5 ± 0.2 15.9 ± 0.2 22.7 ± 0.3 414 ± 19 41.2 ± 1 | 5e0badac0f1e88cb1c5efbf233eb7fcd9f6a5886f4f71f6fa7ec249e40832241 |
| PDF_PAGE:8 | Specifically, tan δ values at 0 ◦C and 60 ◦C were used to predict the wet skid resistance and rolling resistance, respectively [32, 33]. Therefore, DMA was employed to determine the dynamic me­ chanical properties of rubber composites. 8a and Table 2 show that the tan δ values at 0 ◦C of the MGO/SiO2/SSBR composite were increased by 17.3%, while the tan δ values at 60 ◦C decreased by 19.4%, compared with those of the SiO2/SSBR composite. | ebb74055c802d8de8cfc80f974c92adacb5dd128e2f37ef206a8beea092b3126 |
| PDF_PAGE:9 | 10 and Table 3 show the static mechanical properties of different SSBR composites. Compared to the SiO2/SSBR composite, the 300% modulus and tensile strength of the MGO/SiO2/SSBR composite increased by 31.4% and 18.8%, respectively. | 88fd16f9eefe67bb05abf95202449928cba03c9815a6311224443c0050f66e13 |
| PDF_PAGE:8 | 8a and Table 2 show that the tan δ values at 0 ◦C of the MGO/SiO2/SSBR composite were increased by 17.3%, while the tan δ values at 60 ◦C decreased by 19.4%, compared with those of the SiO2/SSBR composite. These results indicate that the wet skid resistance and rolling resistance of the MGO/­ SiO2/SSBR composite improved, and this improvement was attributed to three factors. (1) The GO sheets promoted the dispersion of SiO2, thereby reducing the mutual friction between the fillers. | 153beaee22d1c0b0c3f351c6cc1bb48387902aa6e04a3e24a1676003824c2257 |
| PDF_PAGE:4 | For rubber compounds, the strain range was 0.1–200%, the test frequency was set to 1 Hz, and the test temperature was set to 60 ◦C. For the cured rubber composites, the strain range was 0.1–42%, the test frequency was set to 10 Hz, and the test temperature was set to 60 ◦C. The dynamic mechanical properties of all rubber composites were investigated using a VA3000 dynamic mechanical thermal analyzer (DMTA, METRAVIB | 5a9a4d2c3c294f25f2ac7825304f0b361378f3f79682ed6772887f3f2179785c |
| PDF_PAGE:5 | The static mechanical performance of the rubber composites was char­ acterized using a CTM4104 electrical tensile tester (Shenzhen SANS Test Machine Co., China), according to the ISO 37:2005 standard. The abrasion performance of all the rubber composites was tested using a GT-7012-D DIN abrasion machine (Mingzhu Machinery Co., Ltd., China) in accordance with ISO 4649. The crosslinking densities of the rubber composites were measured by nuclear magnetic resonance (NMR) spectroscopy (VTMR20-010V-1, Suzhou Niumag Corporation, China). | 2fe91740614f3fd288257603061714265b2bb39b6a7a1c6134dfaf8ffe4a8d00 |
| PDF_PAGE:5 | The temperature ranged from −65 to 65 ◦C at a heating rate of 3 ◦C/min. Three samples of each composite were prepared for the DMTA testing. The static mechanical performance of the rubber composites was char­ acterized using a CTM4104 electrical tensile tester (Shenzhen SANS Test Machine Co., China), according to the ISO 37:2005 standard. | 1370cda980294019895f614f1c472628895b30de8a08e7d53a187bdbea381d83 |
| PDF_PAGE:9 | Compared to the SiO2/SSBR composite, the 300% modulus and tensile strength of the MGO/SiO2/SSBR composite increased by 31.4% and 18.8%, respectively. This was attributed to the strong chemical interface between MGO and rubber molecules. How­ ever, the elongation at break of the MGO/SiO2/SSBR composite decreased, indicating that the rubber molecules were constrained to slip and reorient because of the strong chemical interfaces. | 657cccf807193b64a25acbe5be62912fee6b35870c311f98542955cde60b2862 |
| PDF_PAGE:9 | How­ ever, the elongation at break of the MGO/SiO2/SSBR composite decreased, indicating that the rubber molecules were constrained to slip and reorient because of the strong chemical interfaces. In addition, the tear strength of the MGO/SiO2/SSBR composite was higher than those of the other two composites, attributable to the introduction of MGO with large aspect ratios and strong interface interactions, which efficiently hindered the propagation of microcracks. | bdc537b4365cdcb72efd603ef0aca9776ee77902982564f46a90bd75edac62f5 |
| PDF_PAGE:5 | Corporation, France). The test was performed in tensile mode at 10 Hz. The temperature ranged from −65 to 65 ◦C at a heating rate of 3 ◦C/min. | 94e7c1d922ffed7a6a7b354b1268a7aa9a7798d6c07c3d69445483a205f6eb1e |
| PDF_PAGE:8 | To further characterize the interface between the fillers and rubber matrices, the peak force-quantitative nanoscale mechanical (PF-QNM) technique was used to measure the gradient change in the Young’s modulus of different SSBR composites. The thicknesses of the in­ terphases between the filler and rubber molecular chains were evaluated quantitatively [30]. 7 shows that the MGO/SiO2/SSBR composite had the broadest average interface thickness (89.89 ± 7.6 nm) among the three composites. | 4b534abecb17752b6d24f5371a34891888b37130c8afa3d4adadd398ef79e0ec |
| PDF_PAGE:9 | and tanδ is the loss factor. The energy loss of the MGO/ SiO2/SSBR composite was calculated to be 3.38 J/r, which was lower than the calculated 4.39 J/r for the SiO2/SSBR composite. | 425c24b849f3177cd1088b63b6d33a98d16037dcd2dc59233102900421278854 |
