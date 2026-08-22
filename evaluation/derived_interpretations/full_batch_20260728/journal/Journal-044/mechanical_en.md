---
schema_version: 1
visible_id: Journal-044
internal_id: 6a38dbe0-0e34-5ced-9a83-3c14edb59c16
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3ce1829af1afccb895770b0b466be23d9d9ca50a3c594f737299d6eec4c49a91
full_text_sha256: 633ee4081cb0cf9af3eccd2b09c984e13821c868692471407b44a7986b7b5687
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-044 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-044
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Olefin metathesis modification of solution-polymerized SSBR introduces polar groups that significantly improve silica dispersion, bound rubber content, and crosslink density. Modified SSBR (M-SSBR) exhibits a 38.9% increase in tensile strength, reduced moduli at 100% and 300% strain, substantially increased elongation at break, and higher hardness. Vulcanization time decreases by 54.5%, the Payne effect drops by 60%, and tanδ at 60℃ reduces by approximately 19%, indicating lowered hysteresis and optimized rolling resistance proxies.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile property testing | AI-7000 S tensile tester, ASTM D412-06 standard, jaw separation speed 500 mm/min | M01@PDF_PAGE:3 |
| Filler Payne effect measurement | RPA2000 rubber processing analyzer, strain sweep 0.1% to 100% | M01@PDF_PAGE:3, M04@PDF_PAGE:8 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | SSBR | 14.9 ± 1 | MPa | - | M02@PDF_PAGE:7 |
| Tensile strength | M-SSBR | 20.7 ± 0.5 | MPa | Increased by 38.9% relative to SSBR | M02@PDF_PAGE:7, M09@PDF_PAGE:8 |
| Modulus at 100% strain | SSBR | 4.1 ± 0.2 | MPa | - | M02@PDF_PAGE:7 |
| Modulus at 100% strain | M-SSBR | 3.7 ± 0.2 | MPa | Decreased relative to SSBR | M02@PDF_PAGE:7 |
| Elongation at break | SSBR | 255 ± 15 | % | - | M02@PDF_PAGE:7 |
| Elongation at break | M-SSBR | 338 ± 10 | % | Significantly increased relative to SSBR | M02@PDF_PAGE:7 |
| Bound rubber content | SSBR | 30.4 | % | - | M03@PDF_PAGE:6 |
| Bound rubber content | M-SSBR | 48.7 | % | Increased by 18.3 percentage points relative to SSBR | M03@PDF_PAGE:6, M11@PDF_PAGE:1 |
| Vulcanization time | M-SSBR | 15.37 | min | Reduced by 54.5% relative to SSBR | M05@PDF_PAGE:5, M06@PDF_PAGE:6 |
| Loss factor at 60℃ | M-SSBR | - | - | Reduced by up to 19% relative to SSBR (proxy for rolling resistance) | M08@PDF_PAGE:8, M09@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Introduction of polar groups enhances covalent bonding between rubber and silica, weakening filler adsorption of accelerators, thereby increasing crosslink density and improving mechanical properties. (M03@PDF_PAGE:6, M06@PDF_PAGE:6)
- Polar groups effectively improve silica dispersibility, breaking filler networks and reducing the Payne effect by 60%, indicating reduced hysteresis loss. (M04@PDF_PAGE:8, M11@PDF_PAGE:1, M12@PDF_PAGE:1)
- Silylation reactions reduce silica agglomerates, accelerating vulcanization kinetics and lowering minimum torque (ML), enhancing processing flowability. (M05@PDF_PAGE:5, M06@PDF_PAGE:6)
- Reduced tanδ at 60℃ indicates lower dynamic heat buildup; this metric serves as a rolling resistance proxy reflecting optimized tire energy efficiency. (M08@PDF_PAGE:8, M09@PDF_PAGE:8, M10@PDF_PAGE:8)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Raw data alignment is ambiguous for certain parameters (e.g., SSBR hardness requires inference)
- tanδ serves only as a rolling resistance proxy rather than a direct tire road test metric
- Evaluation is restricted to a single compound formulation lacking multivariate orthogonal experimentation
- Full-temperature dynamic viscoelastic quantitative comparative data are absent
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | Mechanical properties The modulus, tensile strength, and elongation at break of vulcanized rubber were researched by an AI-7000 S tensile tester(GoTech Testing Machines Inc.) according to ASTM D412-06 at a jaw separation speed of 500 mm/min. Payne effect The Payne effect of the compounds was measured by a rub- ber processing analyzer (RPA2000, Alpha, American) at Table 1 Formulation of the compounds Ingredients Function Loading (phr) Loading (phr) SSBR Matrix 100 0 M-SSBR Matrix 0 100 ZnO Activator 3 3 SA Activator 1 1 SiO2 Reinforcement 60 60 Si69 Coupling agent 7 0 4020NA antioxidant 1.5 1.5 PW antioxidant 1 1 S Crosslinking 1.5 1.5 CZ Promoter 1.5 1.5 D Promoter 1.5 1.5 | 38f40c48d77012fcee494271974afdd38f9eb6f4984389131d384c1a4fa4a2c8 |
| PDF_PAGE:7 | Table 4 Mechanical properties of the rubber compounds Sample Tensile strength (MPa) Modulus at 100% strain (MPa) SSBR 14.9 ± 1 4.1 ± 0.2 N/Aa) 255 ± 15 70 M-SSBR 20.7 ± 0.5 3.7 ± 0.2 17.5 ± 0.6 338 ± 10 79 Modulus at 300% strain (MPa) Elongation at Break (%) Hardness | 737a572fa3e0b76fbbd2ea88103304327373e60dfaa16d8b3d82a676d6cb8226 |
| PDF_PAGE:6 | Table 2 Bound rubber of rubber compounds Sample Mn Bound rubber SSBR 403,000 30.4% M-SSBR 275,000 48.7% of the rubber at the early stage of curing becomes better, which showed a positive effect on the rubber vulcanization of the rubber compounds. The ­MH-ML is usually used to indicate the cross-linking degree of rubber demonstrated the cross-linking density of the compounds increases as the rubber after modification. Vulcanized rubber will have better mechanical properties if it had a higher cross-linking degree [62]. | 13a71ec536f4829be04ec85582e5d39c77512355e9065caceeab4f7109efa131 |
| PDF_PAGE:8 | Table 5 Dynamic viscoelastic properties of the rubber compounds Payne effects of rubber compounds The Changes in the storage moduli of the silica-rubber com- pounds as shown in Fig. 4. Difference between the initial G’(0.1% strain) and final G’(100% strain) value is called the Payne effect. The storage modulus G’ value of the SSBR com- pounds is increased compared to that of the M-SSBR compounds at low strain. This strong enhancement in the SSBR case was mainly attributed to the surface of silica-containing hydrophilic silanol groups which have a very strong filler-filler interaction through hydrogen bonding by Van Der Waals force and produces large sizes agglomeration of silica. Under mild strain, there is no harm to the filler network which contributes significantly to the storage modulus as a “hard phase”. According to the increase of the strain, the G’values of compounds rapidly decreased, with the G’ values becoming more similar to each other at a rate of 100%. In particular, the filler network has been broken at high strain, hydrodynamic effect and filler polymer interfaction will predomi- nate which storage modulus is no longer strain-dependent and is relatively stable. We also find that the ∆G’ of the M-SSBR compounds exhibits lower than that of the SSBR compounds owing to the improved silica dispersibility, just 40% of the lat- ter. Furthermore, the loss factor(tanδ) of the rubber compounds depending on the strain as shown in Fig. 5. The loss factor of rub- ber compounds increased steadily with an increase in the strain, and the SSBR compounds show values greater than M-SSBR compounds. This phenomenon occurred due to the increased friction between the rubber chains and the fillers with large defor- mation. Specifically, with the increase of strain, filler netwo | e4ea9f571509d209d9b4efba2bb622af1b705c90123a91c6a6211d33d1d1a7c9 |
| PDF_PAGE:5 | Page 5 of 9 90 Cure characteristics Bound rubber influences the properties of a filled rubber compound such as green strength, viscosity, and vulcani- zation characteristics. As shown in Fig. 3, the vulcani- zation curves show that M-SSBR vulcanizes faster than SSBR, and the ­MH was higher than before modifica- tion. The hydroxyl group on the surface of silica has the function of delaying vulcanization. Due to the silylation reaction between the silyloxy group of M-SSBR and the hydroxyl group of silica, the reduction of silica aggre- gates will help to hence accelerate vulcanization speed and reduce vulcanization time. As shown in Table 3, one can note that, for SSBR, the vulcanization process was yet not completed in 30 min, while the process was completed 1 3 | b6baeca2be5a0043776f9f50c84f2404ff9295b78394a61834e36530b4a7828c |
| PDF_PAGE:6 | Fig. 1 1H NMR of rubber compounds in 15.37 min for M-SSBR, and the time was reduced by 54.5%, this had a positive impact on the efficiency of the rubber vulcanization production process. At the prelimi- nary phase, the sample enters the rheometer chamber and is heated under pressure, the viscosity initially dropping, and the torque exerted on the rotor decreases. The lowest torque is usually labeled as ­ML and it is usually intended as processing properties of rubber vulcanization. The ­ML of M-SSBR is significantly reduced, and the flowability The mechanical properties of the vulcanized rubber are listed in Table 4. However, because silica has a hydrophilic group, it does not mix well with rubber, resulting in some agglomeration phenomena in silica-rubber compounds. This silica aggregation reduces the mechanical proper- ties of the vulcanized rubber. Tensile strength, ­M300%, and Elongation at break also increase because the siloxane of rubber after motivation with hydroxyl produces more covalent bonding, weakening the ability of silica to adsorb vulcanization accelerator, thereby increasing the crosslink density of the silica-rubber compounds. The hardness of the rubber is increased in the presence of the polar group which shoreA value of SSBR is decreased by 9 compared to that of M-SSBR. | 5bbc157d371440f2eea8a984b5fbf59ada1fdb73b0ae9d416a50abf822f716ca |
| PDF_PAGE:3 | The glass transition temperature(Tg) and dynamic viscoe- lasticity of vulcanized rubber were measured by dynamic mechanical analyzer (Q800, TA, American). The condition of temperature sweep were set from − 50℃ to 100℃ with a heating rate of 3℃ ­min−1 under nitrogen atmosphere along with 10 Hz frequency. | 2c08372040c0f10f8376a5e5d38f2af81aeeece645b7962c67007e803ae92306 |
| PDF_PAGE:8 | However, SSBR after modifi- cation shows favorable results in terms of the rolling resistance index(tanδ at 60℃). These results exhibit that polar groups on rubber molecular chains improve the silica dispersion in the composites so that silica is present in them as small particles, which results in lowering the loss modulus value by reducing the hysteresis effect. The value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. | 0425112eba88354a4d4a1a20503978ebed8f90d912ec39a764d62d31f8fa4054 |
| PDF_PAGE:8 | The rubber after modifi- cation composites containing silica as a filler material show a remarkable improvement in their mechanical properties, dynamic viscoelastic properties. The tensile strength increased 38.9% and the value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. These improvements were attributed to the uniform dispersion of silica, siloxane enhanced interfa- cial bonding between the matrix and silica. | facf3420cac8180c52413e5f003f663d1572beb8f79a580d6e6256328d60355a |
| PDF_PAGE:8 | The tensile strength increased 38.9% and the value of tanδ at 60℃ for the M-SSBR relative to that of SSBR is reduced by up to 19%. These improvements were attributed to the uniform dispersion of silica, siloxane enhanced interfa- cial bonding between the matrix and silica. The incorporation of polar groups also greatly improved the storage modulus via the evolution of the filler network and the creation of a crossing network in the composites. | f69bd0696202535543944a7f665445c8fc1d6779253bae75d40f458e18a66319 |
| PDF_PAGE:1 | The modified rubber /silica composites were compared with the compositions where silane coupling agent was separately added in rubber before modification during mixing. Bound rubber content increased 18.3% demonstrated strong polymer-filler interaction after modification of the rubber. Payne effect was measured by rubber process analyzer, which decreased 60% compared with silica/rubber composites before modification showed that polar groups of rubber after modification improved the dispersity of silica effectively. | d77b124edb31428ca28eb42963a3bfa09afebce0116306f6d86c64679e8981fb |
| PDF_PAGE:1 | Bound rubber content increased 18.3% demonstrated strong polymer-filler interaction after modification of the rubber. Payne effect was measured by rubber process analyzer, which decreased 60% compared with silica/rubber composites before modification showed that polar groups of rubber after modification improved the dispersity of silica effectively. In addition, with the agglomeration of silica was reduced which help to accelerate the cure rate and improve the cross-link density in sulfur-cured system. | c53ccc60a1f30e128f5354da447b308f8c7bc3a856f9ca093e28da51750692a8 |
