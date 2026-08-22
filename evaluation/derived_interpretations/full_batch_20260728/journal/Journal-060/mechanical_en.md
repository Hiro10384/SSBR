---
schema_version: 1
visible_id: Journal-060
internal_id: eda90fb4-d162-5c3b-8dcf-83f187efbb00
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6118e938414b198f149d4ac8474e97929cc3b36e67b29b3b0ccb6964c2da7d61
full_text_sha256: 45c4de024f10f4d956ea598f572c3ca07ae2d73d3df35fe757957d365fc1364e
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-060 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-060
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluates liquid butadiene rubber (LqBR) processing aids with varying functional group positions on the mechanical properties, dynamic viscoelasticity, and abrasion resistance of silica-filled rubber compounds. LqBRs significantly enhance low-temperature traction and abrasion resistance by lowering the glass transition temperature (Tg) and improving filler dispersion. Macroscopic mechanical properties correlate strongly with crosslink density, while free chain end count dominates the tan δ at 60 °C.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Payne effect measurement | Uncured compound, strain amplitude 0.28–40.04% | M01@PDF_PAGE:14 |
| Tensile testing | ASTM D 412, dumbbell specimen, crosshead speed 500 mm/min | M12@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | TDAE/NF-LqBR/OF-LqBR/CF-LqBR/DF-LqBR | 184/171/176/172/188 | kgf/cm2 | Explicit source-table values | M07@PDF_PAGE:18 |
| Elongation at break | TDAE/NF-LqBR/OF-LqBR/CF-LqBR/DF-LqBR | 334/325/321/318/316 | % | Explicit source-table values | M07@PDF_PAGE:18 |
| Change in storage modulus (ΔG′) | TDAE, NF-LqBR, OF-LqBR, CF-LqBR, DF-LqBR | 6.54, 5.47, 5.2, 5.04, 4.23 | MPa | All LqBR lower than reference, DF lowest | M01@PDF_PAGE:14 |
| DIN abrasion loss | TDAE, NF-LqBR, OF-LqBR, CF-LqBR, DF-LqBR | 121, 102, 99, 93, 100 | mg | All LqBR lower than reference, CF lowest | M07@PDF_PAGE:18 |
| Loss modulus at 0 °C | TDAE, NF-LqBR, OF-LqBR, CF-LqBR, DF-LqBR | 12.0, 11.5, 11.3, 11.1, 10.7 | MPa | All LqBR lower than reference, DF lowest | M04@PDF_PAGE:19 |
| Tangent delta at 60 °C | TDAE, NF-LqBR, OF-LqBR, CF-LqBR, DF-LqBR | 0.145, 0.158, 0.151, 0.156, 0.142 | - | NF higher than reference, DF lower than reference and lowest | M04@PDF_PAGE:19 |
| Weight loss after extraction | TDAE, NF-LqBR, OF-LqBR, CF-LqBR, DF-LqBR | 16.2, 14.2, 13.7, 13.6, 12.8 | wt% | All LqBR lower than reference, DF lowest | M08@PDF_PAGE:17 |

## Evidence-Bounded Professional Interpretation

- LqBR acts as a lubricant in the matrix, consuming sulfur and reducing crosslink density, thereby lowering modulus. (M03@PDF_PAGE:17)
- Functionalized LqBRs with coupling reactions enhance filler-rubber interaction, improving abrasion resistance compared to NF-LqBR. (M07@PDF_PAGE:18)
- Free chain end count dominates tan δ at 60 °C; reducing free chain ends decreases hysteresis loss. (M09@PDF_PAGE:19)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tan δ at 60 °C serves only as a proxy for rolling resistance/hysteresis, not direct tire road test data.
- Tg values listed in mechanical tables lack explicit distinction between DSC and DMA origins, creating definitional overlap.
- No TEM morphological data is provided to directly validate microscopic filler dispersion structures.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:14 | Polymers 2021, 13, 2698 14 of 23 Compound TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR Peak torque (N-m) 28.1 30.6 29 28.9 25.8 The Payne effect presented in Figure 5 and Table 6 indicates the filler–filler interac- tion of the uncured compound. A decrease in the storage modulus (G′) with increasing strain amplitude is a result of the destruction of the filler network. The larger the ΔG′ value, the stronger the filler–filler interaction [34]. Compound TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR ΔG′ (0.28–40.04%, MPa) 6.54 5.47 5.2 5.04 4.23 Figure 5. Storage modulus (G′) of the uncured compounds according to the applied processing aids. | e47fd1d00273b00b0cef9ecab674bdafe8321a0a7b32a7fb8c37e210e5c0203f |
| PDF_PAGE:18 | Polymers 2021, 13, 2698 18 of 23 Figure 8. Stress–strain curves of the vulcanizates according to the applied processing aids. Table 9. Mechanical properties and DIN abrasion loss of the vulcanizates. To predict the tire performance, the viscoelastic properties of tread compounds can be measured in the laboratory with excellent correlation. Among the viscoelastic proper- ties, the storage modulus (G′) value in the low-temperature region below −10 °C is an indicator of snow traction, and the lower the value, the better the snow traction [46,47]. This is because the tire tread can be deformed and adhered to the icy road surface more easily when the G′ value is lower under low-temperature conditions [48]. The value of the loss modulus (G″) at 0 °C, which is used as an indicator of the tire wet traction, is known | 5144dd0265cd2a28cd6feba11b454e7012524c3ca7d8a13da1dfd3720cc866e1 |
| PDF_PAGE:17 | The mechanical properties and DIN abrasion loss measurement results are shown in Figure 8 and Table 9, respectively. It is known that the modulus at 300% elongation (M300) in the stress–strain curves is highly correlated with the crosslink density [20]. LqBR gen- erally acts as a lubricant between the base polymer chains to facilitate slippage and de- crease the modulus owing to a decrease in the crosslink density value by consuming sul- fur. | 5ab250af2ac6bd87a788daca414e945ddf8c57da94a7e7b36f289bca6ab9c234 |
| PDF_PAGE:19 | Table 10. Viscoelastic properties of the compounds according to the applied processing aids. Compound TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR Tg (°C) −40.0 −43.2 −43.5 −43.1 −42.3 G′ at −30 °C (MPa) 172 154 155 148 147 G″ at 0 °C (MPa) 12.0 11.5 11.3 11.1 10.7 Tan δ at 60 °C 0.145 0.158 0.151 0.156 0.142 The number of free chain ends N/A 2 1 2 0 In the case of the value of G″ at 0 °C, all LqBR compounds showed lower values than the TDAE compound, which is inferred to be due to the decrease in the Tg of the vulcani- zates. In addition, as confirmed from the previous Payne effect results, it is considered that all functionalized LqBRs exhibited lower values of G″ at 0 °C than NF-LqBR because the effective filler volume fraction lowered as the silica dispersion was improved. | 30ce2f7dc355165db57091a9ee99427d201142ee1cc3172e37504e4814b2b19d |
| PDF_PAGE:20 | Types of Processing Aids Payne Effect TDAE oil (Reference) M B M M M M NF-LqBR M M B G W G OF-LqBR G G M G B G CF-LqBR G G M E B E DF-LqBR E E E G G E E: Excellent, G: Good, M: Moderate, B: Bad. W: Worst. 4. Conclusions Table 11. Effect of the functional group position of F-LqBR on the performance of silica-filled rubber compounds. Extraction Resistance M300 Abrasion Resistance Tan δ at 60 °C G′ at −30 °C The effects of the functional group position and number of the free chain ends of LqBRs applied as processing aids to silica-filled rubber compounds on the physical prop- erties and hysteresis of the compounds were investigated in this study. | 0516ce400eeff853e007d3e5b82cb2914086452a774ef61ff73c415b57b684c2 |
| PDF_PAGE:15 | Due to the fact that LqBRs, which have higher molecular weights than TDAE oils (molecular weight < 500 g/mol), possess higher viscosity, high peak torque values were obtained in the first stage of the mixing process, as shown in Figure 4 and Table 5. As a result, all compounds to which the LqBR was applied showed improved silica dispersion and a lower Payne effect, as com- pared to the compound with TDAE oils. In particular, OF-LqBR and CF-LqBR showed lower ΔG′ (0.28–40.04%, MPa) values than NF-LqBR, which has a similar molecular weight because of the improved dispersion, as the ethoxy group modifies the silica sur- face. | b44ec9f40883a74143912f4157136eb095a2bb0a076b46deed7fd80e56f833ad |
| PDF_PAGE:18 | Compound TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR M100 (kgf/cm2) 46 45 49 45 49 M300 (kgf/cm2) 164 156 164 161 178 Elongation at break (%) 334 325 321 318 316 Tensile strength (kgf/cm2) 184 171 176 172 188 DIN abrasion loss (mg) 121 102 99 93 100 Compound Tg (°C) −40.0 −43.2 −43.5 −43.1 −42.3 Table 9. Mechanical properties and DIN abrasion loss of the vulcanizates. In general, it is known that abrasion resistance is significantly affected by the Tg of the polymer and the filler–rubber interaction [41–44]. In addition, Seo et al., reported that, in silica-filled compounds, the abrasion resistance according to the macrostructure (linear- shaped SBR versus star-shaped SBR) of the polymer was better with the star-shaped SBR with advantageous silica dispersion [45]. The LqBR, which has lower Tg than TDAE oils, showed excellent abrasion resistance in all compounds by lowering the compound Tg. In addition, F-LqBRs that are capable of the coupling reaction increased the filler–rubber in- teraction and showed improved abrasion resistance, as compared with the NF-LqBR com- pounds. The CF-LqBR compound exhibited superior abrasion resistance, as compared with the OF-LqBR compound, as the silica dispersion improved, which was confirmed in the previous Payne effect result. DF-LqBR has excellent silica dispersion and high filler– rubber interaction. However, the degree of improvement in the abrasion resistance was small, as compared to that of OF-LqBR and CF-LqBR owing to the high Tg of DF-LqBR. Consequently, the Tg of the LqBR, in addition to the silica dispersion improvement and the increase in the filler–rubber interaction, is considered to be the most important factor influencing the abrasion resistance of compounds to which LqBRs are applied. | 72efd7ef0a906039a30c8877de57436714661d97ab46edab1b176c7d735ccb9c |
| PDF_PAGE:17 | Polymers 2021, 13, 2698 17 of 23 Table 8. Weight loss of the vulcanizates after extraction and crosslink density. Compound. TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR Weight loss after the extraction (wt%) 16.2 14.2 13.7 13.6 12.8 Weight loss after the extraction in 10phr of TDAE oil and LqBRs (%) 100 41.2 26.5 23.5 0 Crosslink density (10−4 mol/g) 1.65 1.50 1.58 1.54 1.76 | 48cfcd3982f7aa039f691659173ffe4104ecea9dcc2c11b8f387b8031e1302d2 |
| PDF_PAGE:19 | Polymers 2021, 13, 2698 19 of 23 Figure 9 and Table 10 show the results of the dynamic viscoelastic properties of the compounds to which TDAE oils or LqBRs are applied. All LqBR compounds showed lower values of G′ at −30 °C than the TDAE compound, regardless of the functional group position. This is because LqBRs with low Tg lowered the Tg of the compounds and in- creased the flexibility of the compounds at low temperatures. Figure 9. Tan δ curves of the vulcanizates according to the applied processing aids. Table 10. Viscoelastic properties of the compounds according to the applied processing aids. Compound TDAE NF-LqBR OF-LqBR CF-LqBR DF-LqBR Tg (°C) −40.0 −43.2 −43.5 −43.1 −42.3 G′ at −30 °C (MPa) 172 154 155 148 147 G″ at 0 °C (MPa) 12.0 11.5 11.3 11.1 10.7 Tan δ at 60 °C 0.145 0.158 0.151 0.156 0.142 The number of free chain ends N/A 2 1 2 0 As shown in Table 10, the value of tan δ at 60 °C showed a tendency to decrease as the number of the free chain ends of LqBRs was decreased. NF-LqBR showed a higher value of tan δ at 60 °C than the TDAE compound because the dangling chain ends after | 9eb819160056b4f929777e1572f9bdc630d2cc4a0b60abc01faf35e275e6d9a6 |
| PDF_PAGE:20 | Polymers 2021, 13, 2698 20 of 23 vulcanization of NF-LqBR act as free chain ends. CF-LqBR showed a lower value of tan δ at 60 °C than NF-LqBR, as the chain mobility was decreased by the coupling reaction. However, the value was still higher than that of the TDAE compound because of the free chain ends of both ends. In contrast, OF-LqBR and DF-LqBR showed lower values of tan δ at 60 °C than CF-LqBR because the number of free chain ends was decreased, as the chain ends were fixed to the silica surface. In particular, DF-LqBR showed a lower value than the TDAE compound because the occurrence of hysteresis was the least, owing to the absence of free chain ends. From these results, it is concluded that the effect of the free chain ends of LqBRs is dominant in increasing the values of tan δ at 60 °C in the com- pounds to which LqBR is applied. Table 11 shows the tendency of the change in the physical properties of the com- pound according to the position of the functional group of LqBRs and the number of free chain ends. Table 11. Effect of the functional group position of F-LqBR on the performance of silica-filled rubber compounds. Extraction Resistance M300 Abrasion Resistance Tan δ at 60 °C G′ at −30 °C | c6d8030642d901ee51d93104a8f5df29a8bef53f1639ab0ca5b3b8bb7c4fda2d |
| PDF_PAGE:21 | Mc (mol/g) Average molecular weight between crosslink points ν (mol/g) Crosslink density νr Volume fraction of rubber in the swollen gel at equilibrium Vs (cm3/mol) Molar volume of solvent ρ (g/cm3) Density of the rubber sample χ Polymer–solvent interaction parameter wdry Weight of the dry sample wfiller Weight of the filler in the dry sample wswollen Weight of the swollen sample ρrubber Density of the rubber ρsolvent Density of the solvent ν0 Molar volume of the solvent ẟp Solubility parameter of the polymer ẟs Solubility parameter of the solvent t10 (min:s) Scorch time t90 (min:s) Optimum cure time Tmin (N·m) Minimum torque Tmax (N·m) Maximum torque △T (N·m) Delta torque (Tmax–Tmin) M100 (kgf/cm2) Modulus at 100% elongation M300 (kgf/cm2) Modulus at 300% elongation Tg (°C) Glass transition temperature G′ (MPa) Storage modulus G″ (MPa) Loss modulus Tan δ Tangent delta | efafb04d1d88f9ff9e20baf2f76d697f63fe39b24708a233b59aa6da4d9c25e1 |
| PDF_PAGE:5 | A 100 mm (length) × 25 mm (width) dumbbell-shaped specimen that was prepared according to ATSM D 412 was measured at a speed of 500 mm/min using a universal testing machine (UTM, KSU-05M-C, KSU Co., Ansan, Korea) to measure the mechanical properties (tensile strength, modulus, and elongation at break) of the vulcanizates. | 433295c4b2d9707ed0e33febb16b4ee83cb3bfba4d1bfcad884d6054fa1f92ab |
