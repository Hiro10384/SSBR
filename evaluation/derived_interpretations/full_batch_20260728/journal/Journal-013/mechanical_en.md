---
schema_version: 1
visible_id: Journal-013
internal_id: 5e8cfe09-1ec2-5a19-9cf7-8b23d8dfe1cc
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: bdeefadc6efa95ae08a8000e5679221b4b285ce1a61f8f1be8b7fde9942249c5
full_text_sha256: 591a27eb118abcf80a3dad843e5dc137c99a1a203344b351ab8ae1146d4b031a
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-013 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-013
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Triazolinedione (TAD) click chemistry was used to introduce reversible hydrogen-bond physical crosslinks into SSBR, constructing a dual-network elastomer. Dynamic mechanical analysis (DMA) shows the bulk glass transition temperature (Tg) remains constant at approximately −60 °C, while a secondary loss peak emerges and shifts to higher temperatures with increasing TAD grafting ratio. Storage modulus increases continuously and sharply with TAD content, exhibiting definite yielding like a rigid plastic at 5.32%. Hydrogen-bond clusters act as sacrificial bonds, dissipating energy through dissociation dynamics and plastic deformation of trapped polymers, thereby significantly improving toughness alongside higher modulus. Atomic force microscopy (AFM) DMT modulus maps and dielectric measurements further confirm microphase-separated structures and the progressive rupture mechanism of the physical network.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Analysis (DMA) | Temperature sweep measuring loss factor (tan δ) and storage modulus (Eʹ) for SSBR and SSBR-TAD-x with varying TAD grafting ratios (up to 5.32%) | M01@PDF_PAGE:2, M02@PDF_PAGE:2, M06@PDF_PAGE:2, M12@PDF_PAGE:3 |
| Tensile Testing at Varied Strain Rates | Measurement of reduced stress f* versus extension ratio λ, comparing SSBR and SSBR-TAD-3.56 | M11@PDF_PAGE:4 |
| Atomic Force Microscopy - DMT Modulus Mapping | Scan size 1 µm × 1 µm characterizing cross-sectional modulus distribution for SSBR-TAD-3.56 and SSBR-TAD-5.32 | M06@PDF_PAGE:2, M07@PDF_PAGE:2, M12@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| DMA Bulk Glass Transition Temperature | - | ≈−60 | °C | Remains almost unchanged compared with neat SSBR | M06@PDF_PAGE:2, M09@PDF_PAGE:3 |
| Secondary Loss Peak / Phase Transition Temperature | SSBR-TAD-x | - | - | Shifts to higher values with increasing TAD grafting ratio | M02@PDF_PAGE:2, M09@PDF_PAGE:3 |
| Storage Modulus (Eʹ) | SSBR-TAD-x | - | - | Continuously and sharply increases with TAD grafting ratio, higher than neat SSBR | M03@PDF_PAGE:4, M05@PDF_PAGE:4 |
| Macroscopic Mechanical Behavior and Toughness | - | - | - | Possesses improved toughness except for higher modulus; at 5.32% grafting ratio behaves like a rigid plastic with definite yielding | M03@PDF_PAGE:4, M05@PDF_PAGE:4, M10@PDF_PAGE:4 |
| Reduced Stress (f*) vs Extension Ratio (λ) | SSBR-TAD-3.56 | - | - | Decreases with λ, attributed to progressive rupture of physical networks | M11@PDF_PAGE:4 |

## Evidence-Bounded Professional Interpretation

- A dual-crosslink network combining covalent bonds and microphase-separated hydrogen-bond clusters was constructed. The unchanged bulk Tg indicates that most urazole groups form multiplets and assemble into clusters without significantly perturbing SSBR segmental motions. (M05@PDF_PAGE:4, M09@PDF_PAGE:3)
- Hydrogen-bond clusters serve as sacrificial bonds during stretching; their dissociation dynamics and the plastic deformation of trapped polymers jointly dissipate energy, conferring high toughness alongside increased modulus. (M08@PDF_PAGE:3, M10@PDF_PAGE:4)
- tan δ is used strictly as a proxy for thermal relaxation and microphase separation behavior, with no direct tire performance testing reported. (M01@PDF_PAGE:2, M02@PDF_PAGE:2)
- AFM-DMT modulus maps and dielectric α*-relaxation fitting (Arrhenius behavior) collectively confirm the microphase-separated hard domain structures and their dissociation mechanism independent of chain segmental motion. (M06@PDF_PAGE:2, M07@PDF_PAGE:2, M08@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Explicit numerical values for storage modulus, toughness, and exact transition temperatures are not provided in the main text and are referenced only in Supporting Information Tables S4 and S3.
- AFM-DMT measures localized surface or near-surface modulus distributions, which may not fully represent the bulk material's macroscopic mechanical response.
- tan δ serves strictly as a proxy for relaxation behavior and lacks direct validation against macroscopic tire performance metrics.
- Strain-rate dependent tensile data is described qualitatively, with no quantitative master curve parameters or time-temperature superposition details provided in the excerpt.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | This was verified by the continuous blue-shifts of the absorption peak at ≈1700 cm−1, ascribed to CO stretching vibrations in TAD, with increasing TAD grafting ratio in Fourier transform infrared spec- troscopy (Figure S1, Supporting Information). To evaluate the thermal relaxation behavior of the samples, dynamic mechanical analysis (DMA) was conducted. The tempera- ture dependence of the loss factor (tan δ) and storage mod- ulus (Eʹ) of SSBR and SSBR-TAD-x are shown in Figure 1a,b. | 68c6e08c5f062e8df37eaf21e85325b246c8b3d4309dcc0b2904a9dcd08ab798 |
| PDF_PAGE:2 | To evaluate the thermal relaxation behavior of the samples, dynamic mechanical analysis (DMA) was conducted. The tempera- ture dependence of the loss factor (tan δ) and storage mod- ulus (Eʹ) of SSBR and SSBR-TAD-x are shown in Figure 1a,b. When the TAD grafting ratio increases to 2.75% (mole per- cent of double bonds), SSBR-TAD-x has two distinct loss peaks. | 3251168ab24c6f37e23e699035268e3f6aeb6da08c579d63cbdaa57f714e26f1 |
| PDF_PAGE:4 | With increasing TAD grafting ratio, the modulus continuously and sharply increases. When the TAD grafting ratio is 5.32%, the sample behaves like a rigid plastic and exhibits definite yielding, which is attributed to the highly effi- cient reinforcement of the hard domains. Compared with the neat SSBR, except for a higher modulus, SSBR- TAD-x possesses improved toughness. | 7c505fdbc95b1e6a497708c5bd74174de982afe3371d55eb73d88988a755bb3a |
| PDF_PAGE:2 | In addition, reported diene rubbers with sacrificial bonds are limited to certain pre-functionalized rubbers, like butadiene–styrene–vinyl pyridine rubber and epoxidized natural rubber. Reversible triazolinedione (TAD) click chemistry was first introduced into polymers by Du Prez and co-workers.[14] TAD-based modification of polydienes was early reported in the 1970s.[15,16] The reaction was demonstrated to be ultrafast and catalyst-free and to occur at room temperature.[14–16] In addition, the pendant urazole groups on TAD- functionalized polydienes form intermolecular and intramolecular hydrogen bond interactions, which gave rise to intense investigation of the related properties, such as elasticity, changes in solubility, thermal behavior, and tensile strength.[17–22] Inspiringly, TAD click chem- istry enables the construction of sacrificial bonds in diene rubbers via modification of pre-crosslinked polydienes with unchanged covalent networks, which has not been previously reported. | 17ce49c698e95ba568db39e025d4c57aa104da0d9cc199cf5612dadea9fb78c7 |
| PDF_PAGE:4 | As demonstrated above, a dual-crosslink network with physical crosslinks of microphase-separated clusters based on hydrogen bonds was successfully constructed in SSBR, as schematically shown in Figure 3a. The typical stress–strain curves of SSBR and SSBR-TAD-x are depicted in Figure 3b, and the mechanical properties are summa- rized in Table S4 in the Supporting Information. With increasing TAD grafting ratio, the modulus continuously and sharply increases. | e793c69b3abda060881b92989e4ed8707acee910098ce4389a527f5e9e66f5a3 |
| PDF_PAGE:2 | The first is the glass transition of the SSBR bulk segment at ≈−60 °C. The additional peak at higher tem- perature may indicate a microphase separation in SSBR- TAD-x. Derjaguin–Muler–Toporov (DMT) modulus maps of SSBR-TAD-3.56 and SSBR-TAD-5.32 were measured by atomic force microscopy, as shown in Figure 1c,d. | c20da18f2200f3e51c457f2309b75436dd19b0091066d7315285f2d87414cf59 |
| PDF_PAGE:2 | Derjaguin–Muler–Toporov (DMT) modulus maps of SSBR-TAD-3.56 and SSBR-TAD-5.32 were measured by atomic force microscopy, as shown in Figure 1c,d. The cor- responding phase images are presented in Figure S2 in the Supporting Information. The microphase-separated structures are visually confirmed. | e43871299955b3a7ddec33ee5e56d7992bd0641e2eac5473ce7f85f27bbeee8b |
| PDF_PAGE:3 | The fitting curves and calculated parameters are shown in Figure S3c and Table S3 in the Supporting Information, respectively. The temperature values at which the relaxation times reach 100 s, i.e., the dielectric Tg, show good agreement with DMA values for all the investigated samples (Table S3, Supporting Infor- mation). The α*-relaxation is well fitted by the Arrhe- nius function, suggesting that this process should not be ascribed to the segmental motions of the trapped poly- mers.[26] Moreover, segmental motion of these polymers requires the dissociation of the hydrogen bondings.[27] | 05370579845db4673f4f679e916d01cd82c2393192f824ac92c511ddcb99b9ab |
| PDF_PAGE:3 | transition at higher temperature, as demonstrated in DMA. With increasing TAD grafting ratio, the second transition temperature shifts to higher values. The Tg of the SSBR bulk in SSBR-TAD-x remains almost unchanged compared with neat SSBR, suggesting that most of the urazole groups form multiplets and further assemble into clusters. | 9f98d222569f8cb4dd12566c00b0935ecc9dd73bbb829df345a9afa5ef1f6a5f |
| PDF_PAGE:4 | Compared with the neat SSBR, except for a higher modulus, SSBR- TAD-x possesses improved toughness. This is because the clusters based on hydrogen bonds in SSBR-TAD-x can serve as sacrificial bonds during stretching; and both the plastic deformation of the trapped polymers and the dis- sociated dynamics of hydrogen bonds dissipate energy. | da4f7fce700e706af4287dca9d368e35d4e5807e5f2769123d1595ff36610e89 |
| PDF_PAGE:4 | The dynamic behavior of the modified SSBR under deformation was further revealed by tensile tests at varied strain rate (Figure S4, Supporting Information).[28] The reduced stress f* of SSBR is almost invariable with extension ratio λ, indicating that there is little effect of nonpermanent entanglements. While the f* of SSBR-TAD-3.56 decreases with λ, which is attributed to the progressive rupture of physical net- works. A master curve based on f* at intermediate times is derived from the stress–strain curves. | 04a867dd2867bb39f6597bf9c5fe2b630de2dac2c0763bdd9b0bd9343b23e8eb |
| PDF_PAGE:3 | Dependences of a) tan δ and b) E′ on temperature for SSBR and SSBR-TAD-x. c) Log DMT modulus maps of the cross-section of SSBR-TAD-3.56 and d) SSBR-TAD-5.32; scan size 1 µm × 1 µm. | e38ed3f956a0758e22f0eea10c131f749502c5413dd1e39eb88fa53b70a71299 |
