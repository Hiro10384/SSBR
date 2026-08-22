---
schema_version: 1
visible_id: Journal-051
internal_id: 8be1b1df-4c8b-5302-8301-fcd10a1becd1
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: b76784dae56dc3c25534e52c8f11d214eb19f3dd36c731ec8bfda1692dc949cf
full_text_sha256: 38403b5e4c3d71defb69dfa32749a74cffa478c8824c291fb832f5dd4ede3393
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-051 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-051
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Polydopamine-modified silica grafted with epoxidized elastomer (ESSBR) significantly improves filler dispersion and interfacial interaction with the rubber matrix. Increasing ESSBR grafting enhances tensile and tear strength, while stronger interfacial constraints reduce elongation at break. Dynamic mechanical analysis confirms a weakened Payne effect and elevated tanδ peaks, indicating improved dispersion. Trends in tanδ at 0°C and 60°C reflect optimized wet traction and rolling resistance proxies.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Static mechanical property testing | GoTech-AI-7000-MGD universal testing machine, ISO 37-2005 standard | M04@PDF_PAGE:3 |
| Dynamic rheological property analysis | RPA2000 rubber process analyzer, 60°C, 1 Hz | M04@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | ESBR/SiO2@ESSBR-10 vs ESBR/SiO2 | - | - | Increased by 43.9% compared to unmodified composite | M01@PDF_PAGE:5, M06@PDF_PAGE:1, M07@PDF_PAGE:1, M11@PDF_PAGE:7 |
| Tear strength | ESBR/SiO2@ESSBR-10 vs ESBR/SiO2 | - | - | Increased by 24% compared to unmodified composite | M01@PDF_PAGE:5, M06@PDF_PAGE:1, M07@PDF_PAGE:1, M11@PDF_PAGE:7 |
| Elongation at break | ESBR/SiO2@ESSBR-10 vs ESBR/SiO2 | - | - | Decreased by 21.8% compared to unmodified composite | M01@PDF_PAGE:5, M06@PDF_PAGE:1, M07@PDF_PAGE:1, M11@PDF_PAGE:7 |
| Interfacial tension (γij) | SiO2/ESBR, SiO2@ESSBR/ESBR | 62.54, 7.85 | mN/m | Significantly reduced after ESSBR modification | M05@PDF_PAGE:4 |
| Work of adhesion (Wij) | SiO2/ESBR, SiO2@ESSBR/ESBR | 45.87, 69.54 | mN/m | Significantly increased after ESSBR modification | M05@PDF_PAGE:4 |
| Tanδ at 0°C (strain 7%) | ESBR/SiO2, ESBR/SiO2@ESSBR-2.5, ESBR/SiO2@ESSBR-5, ESBR/SiO2@ESSBR-7.5 | 0.193, 0.205, 0.206, 0.227 | - | Proxy for wet traction; rises with ESSBR grafting amount | M02@PDF_PAGE:6, M08@PDF_PAGE:6, M09@PDF_PAGE:6, M10@PDF_PAGE:6 |
| Tanδ at 60°C (strain 7%) | ESBR/SiO2, ESBR/SiO2@ESSBR-2.5, ESBR/SiO2@ESSBR-5, ESBR/SiO2@ESSBR-7.5 | 0.082, 0.080, 0.079, 0.078 | - | Proxy for rolling resistance; shows decreasing/stable low trend with ESSBR grafting | M02@PDF_PAGE:6, M03@PDF_PAGE:6, M08@PDF_PAGE:6, M10@PDF_PAGE:6 |
| Initial storage modulus (G') and Payne effect | - | - | - | Unmodified shows strong filler network and pronounced Payne effect; ESSBR modification lowers initial G' and weakens Payne effect | M03@PDF_PAGE:6, M11@PDF_PAGE:7, M12@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- ESSBR was covalently grafted onto polydopamine-modified silica surfaces, enhancing interfacial interactions and improving dispersion. Strengthened interface restricts polymer chain slip under external force, boosting tensile and tear strength while reducing elongation at break. (M01@PDF_PAGE:5, M06@PDF_PAGE:1, M11@PDF_PAGE:7)
- The tanδ peak reflects filler dispersion. Coating SiO2 with ESSBR increases the tanδ peak, indicating improved dispersion consistent with RPA analysis. Enhanced interfacial compatibility shifts Tg to higher temperatures, thereby increasing tanδ at 0°C and wet grip performance. (M09@PDF_PAGE:6, M10@PDF_PAGE:6, M12@PDF_PAGE:6)
- In the tire industry, tanδ serves as a proxy for rolling resistance and wet traction. Increasing ESSBR content raises tanδ at 0°C, enhancing wet grip, while changes at 60°C influence rolling resistance assessment. (M03@PDF_PAGE:6, M08@PDF_PAGE:6, M10@PDF_PAGE:6)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tensile strength, tear strength, and elongation at break are reported only as relative percentage changes compared to the unmodified composite; absolute values are absent.
- Tanδ is used as a proxy for tire performance metrics (rolling resistance, wet traction) rather than direct tire testing.
- Dynamic mechanical analysis conditions (10 Hz frequency, 0.1%/0.5% strain) differ from typical service conditions, limiting direct extrapolation to real-world tire dynamics.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | TABLE 4 \| Rheology performance of different ESBR/SiO2@ESSBR composites. MH-­ ML/ dN·m tc10/ min tc90/ min ML/ dN·m MH/ dN·m Sample ESBR/ SiO2 3.15 19.81 2.23 23.21 20.98 ESBR/ SiO2@ ESSBR-­2.5 2.92 16.54 2.28 25.47 23.12 2.71 15.62 2.33 26.17 23.84 ESBR/ SiO2@ ESSBR-­5 ESBR/ SiO2@ ESSBR-­7.5 2.66 14.80 2.40 28.89 26.49 tear strength increase with rising ESSBR content. The im- provement in tensile and tear strength is primarily attributed to the superior dispersion of SiO2@ESSBR compared to SiO2. When the ESSBR content reaches 10%, enhanced interfacial interactions between the filler and rubber molecular chains become the key factor driving further mechanical property enhancement. Elongation at break decreases with increas- ing ESSBR content, exhibiting an opposite trend to tensile strength. As the interface interaction between SiO2@ESSBR and ESBR intensifies, the slip of polymer chains under ex- ternal force is restricted, thereby reducing the elongation at break of the composite material. Compared to ESBR/SiO2, the tensile strength and tear strength of ESBR/SiO2@ESSBR-­10 increased by 43.9% and 24%, respectively, while the elongation at break decreased by 21.8%. | 604d3ffa190cf8888540146c5627fe53e216e18117b232e49fb6f87ddf2a2497 |
| PDF_PAGE:6 | TABLE 5 \| Tanδ values at a strain of 7%, temperatures of 0°C and 60°C, and Tg of different ESBR/SiO2@ESSBR composites. Tanδ at a strain Tanδ at 0°C Tanδ at Sample of 7% 60°C Tg (°C) ESBR/SiO2 0.410 0.193 0.082 −31.1 ESBR/ SiO2@ ESSBR-­2.5 0.403 0.205 0.080 −29.2 ESBR/ SiO2@ ESSBR-­5 0.401 0.206 0.079 −28.1 0.398 0.227 0.078 −27.0 ESBR/ SiO2@ ESSBR-­7.5 | 02255fad06a6204d90f143cbc49feb2ee1653be23424603c55292a75e15ff68d |
| PDF_PAGE:6 | ESBR. The strain dependence of the storage modulus (G′) and loss factor (Tanδ) for the ESBR/SiO2@ESSBR composite is shown in Figure 4. Due to filler agglomeration, the strong filler network within the rubber results in a highly strain-­ dependent G′ with a high initial value. When strain reaches a critical threshold, G′ decreases rapidly with increasing strain—a phenomenon known as the Payne effect. As shown in Figure 4a, the initial G' of ESBR/SiO2 exhibits the high- est value with a pronounced Payne effect, indicating poor dispersion of unmodified SiO2 and a strong filler-­filler net- work. Following ESSBR modification, the Payne effect in the composite markedly diminishes, with improved SiO2 disper- sion and enhanced interfacial interactions between SiO2 and ESBR. As ESSBR content increases, the initial G′ value of the ESBR/SiO2@ESSBR composite continues to decrease. This occurs because improved SiO2 dispersion weakens the filler-­ filler network, thereby reducing the G′ value. composites with different ESSBR contents exhibit little differ- ence. The energy loss in the composite primarily stems from the viscosity of macromolecular chains, making the filler-­filler net- work difficult to disrupt. As strain increases, the filler network gradually decomposes, and friction between fillers becomes the main source of energy loss. Unmodified SiO2 exhibits poor dispersion in ESBR/SiO2, resulting in a strong filler-­filler net- work and a sharp increase in Tanδ with increasing strain. As ESSBR content increases, SiO2 dispersion improves, reducing the strain dependence of Tanδ. In the tire industry, Tanδ at 7% strain is closely correlated with the rolling resistance of rubber compounds [7, 31, 32]. Table 5 demonstrates that the organically hybridized SiO2@ESSBR material reduce | 9c4c6ed3ab0a4196fbca50fac59bbeb5a75492da79c0bc335a00630ccac9a94e |
| PDF_PAGE:3 | Mechanical property testing was conducted on a GoTech-­AI-­7000-­MGD universal testing machine in accordance with the ISO 37-­2005 standard. The dynamic rheo- logical properties of the rubber compounds were analyzed using an RPA2000 rubber process analyzer (Alpha Technologies, USA) at 60°C and 1 Hz. Dynamic mechanical analysis of the compos- ites was performed in tension mode over a temperature range of −65°C to 65°C, with a heating rate of 2°C/min, a dynamic strain of 0.1%, a static strain of 0.5%, and a constant frequency of 10 Hz. | 6b6bf051dcafa76660274f5bb0f642accf543d9c137d0c72eee6d05c5d3926c9 |
| PDF_PAGE:4 | TABLE 3 \| Interfacial tension and work of adhesion date of the components. Interfacial tension, γij Work of adhesion, Wij (mN/m) Sample (mN/m) SiO2/ESBR 62.54 45.87 SiO2@ESSBR/ESBR 7.85 69.54 Water Glycol Total (γ) Dispersion component (γd) Polar component (γp) 4 of 9 Journal of Applied Polymer Science, 2026 | c57944d791f95474a27907b7e25b5abc0b75c91a552ec16e9046118758711d3d |
| PDF_PAGE:1 | The results show that ESSBR was successfully grafted onto the polydopamine-­modified silica surface through covalent bonds, enhancing the interfacial interactions between the filler and the rubber matrix while improving hydrophobicity and dispersibility. With an increase in the grafting amount of ESSBR, the tensile strength and tear strength of the rubber compos- ites improved, the Payne effect weakened, rolling resistance decreased, and wet skid resistance enhanced. Compared to ESBR/ SiO2 composites, the tensile strength, tear resistance, and wet skid resistance increased by 43.9%, 24%, and 27%, respectively, while rolling resistance decreased by 7.31%. | 952f19e25acc2f23f8996b0d0f928710d5d06e7e6e0b8a11850aa5faf05433d6 |
| PDF_PAGE:1 | With an increase in the grafting amount of ESSBR, the tensile strength and tear strength of the rubber compos- ites improved, the Payne effect weakened, rolling resistance decreased, and wet skid resistance enhanced. Compared to ESBR/ SiO2 composites, the tensile strength, tear resistance, and wet skid resistance increased by 43.9%, 24%, and 27%, respectively, while rolling resistance decreased by 7.31%. This study provides an effective strategy for designing high-­performance rubber materials for environmentally friendly green tire treads. | cb7b2d2c11cc4886bf08b76ab7c13b9425f847709c0f18832bf171220bf990a5 |
| PDF_PAGE:6 | In the tire in- dustry, higher Tanδ at 0°C correlates with better wet traction, while lower Tanδ at 60°C indicates reduced rolling resistance. As ESSBR content increases, Tanδ at 0°C rises, enhancing the composite's wet grip performance. The Tanδ area calculated by integration over the −20°C to 20°C range exhibits the same trend. | a4487f0c3a956be3fdd6645ca49e2157f0138095ac031913b9d5cfa676bfec16 |
| PDF_PAGE:6 | As ESSBR content increases, Tanδ at 0°C rises, enhancing the composite's wet grip performance. The Tanδ area calculated by integration over the −20°C to 20°C range exhibits the same trend. Enhanced interfacial compatibility shifts the glass tran- sition temperature (Tg) to higher temperatures, thereby in- creasing Tanδ values at 0°C. | 93a39489d0134bcbd3604299d5b6bb6e36e9b8844419367d88e237901a190699 |
| PDF_PAGE:6 | After coat- ing SiO2 surfaces with ESSBR, the Tanδ peak of ESBR/SiO2@ ESSBR composites increases, indicating improved filler disper- sion. This aligns with RPA analysis conclusions. In the tire in- dustry, higher Tanδ at 0°C correlates with better wet traction, while lower Tanδ at 60°C indicates reduced rolling resistance. | 72d2f9f1246fe2a6395dd33f8bb36d158fa8310ccd0e3e741619aa536e8153cf |
| PDF_PAGE:7 | The modified composite exhib- ited increased crosslinking density, a weakened Payne effect, and reduced vulcanization time. Compared to the ESBR/SiO2 composite, the tensile strength, tear resistance, and wet skid resistance were improved by 43.9%, 24%, and 27%, respectively, while the rolling resistance was reduced by 7.31%. SEM analy- sis revealed uniform filler dispersion and enhanced interfacial | c827e7c4ddb955b437e9c29096a43480944ff2ab83e3defd0cc2e72016441b6e |
| PDF_PAGE:6 | The peak of Tanδ re- flects filler dispersion. Since ESBR/SiO2 exhibits the lowest Tanδ peak, it demonstrates the poorest filler dispersion. After coat- ing SiO2 surfaces with ESSBR, the Tanδ peak of ESBR/SiO2@ ESSBR composites increases, indicating improved filler disper- sion. | 7576439b306f1a11afb0fb6c8548066fadcf027ceaf491d9b9ccc1f87469ce1f |
