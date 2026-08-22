---
schema_version: 1
visible_id: Journal-029
internal_id: dc109e21-961d-553c-af63-6b73aa99500a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6a399c98934e28761885c2c927bec1cac0cecd521aee7fcf8aaf4d9a81478f5f
full_text_sha256: 8404056ae36e1cc2bc925008c91e5dab811506142e181cad354f084b51374288
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-029 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-029
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluated the static and dynamic mechanical properties of seven silica/SSBR composites with varying ratios (NC-SSBR, T7-SSBR, B2T5-SSBR to B7-SSBR). Results indicate that introducing coupling agents, particularly BEP/TESPT blends, significantly enhanced tensile strength, modulus, and reinforcement index while reducing tan δ at elevated temperatures, implying lower rolling resistance. BEP effectively improved filler dispersion and promoted crosslink density, demonstrating potential as a traditional coupling agent alternative.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Static tensile testing | CMT4104 tensile machine, ISO 37:2005 specimen geometry | M04@PDF_PAGE:3, M08@PDF_PAGE:3, M12@PDF_PAGE:3 |
| Shore A hardness testing | HPE-II shore A hardness tester | M08@PDF_PAGE:3, M12@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 65 | - | Explicit source-table values | M01@PDF_PAGE:8 |
| Modulus at 100% elongation | - | 1.7 | MPa | Explicit source-table values | M01@PDF_PAGE:8 |
| Modulus at 300% elongation | - | 5.1 | MPa | Explicit source-table values | M01@PDF_PAGE:8 |
| Tensile strength | - | 12.2 | MPa | Explicit source-table values | M01@PDF_PAGE:8 |
| Elongation at break | - | 560 | % | Explicit source-table values | M01@PDF_PAGE:8 |
| Reinforcement index | NC-SSBR, T7-SSBR, B2T5-SSBR, B3T4-SSBR, B4T3-SSBR, B5T2-SSBR, B7-SSBR | 3 ± 0.2, 4.8 ± 0.2, 5.3 ± 0.1, 5.5 ± 0.2, 5.5 ± 0.1, 5.3 ± 0.3, 5.1 ± 0.1 | - | B3T4-SSBR and B4T3-SSBR highest | M01@PDF_PAGE:8, M11@PDF_PAGE:7 |
| tan δ at 7% strain | NC-SSBR vs modified composites | - | - | Coupling agent modification reduces tan δ significantly | M10@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Higher torque difference reflects higher crosslink density, beneficial for achieving excellent mechanical properties; increasing BEP quantity enhances crosslink density (M09@PDF_PAGE:7)
- Synergistic effect of BEP and TESPT improves silica dispersion, thereby enhancing static mechanical performances (M09@PDF_PAGE:7)
- High modulus is a critical requirement in the tire industry, which modified composites satisfy (M09@PDF_PAGE:7)
- NC-SSBR without coupling agent exhibits highest tan δ due to strong mutual friction between silica nanoparticles; coupling agents effectively suppress this phenomenon (M10@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- NC-SSBR exhibits similar hardness to T7-SSBR despite poorer filler dispersion, attributed to lower crosslink density, indicating a complex coupling between dispersion quality and crosslink network effects on hardness.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Table 3 Static mechanical performances of seven kinds of silica/SSBR composites. NC-SSBR T7-SSBR B2T5-SSBR B3T4-SSBR B4T3-SSBR B5T2-SSBR B7-SSBR Shore A hardness 65 ± 3 64 ± 2 60 ± 1 59 ± 1 60 ± 2 60 ± 2 64 ± 3 Elongation at break (%) 560 ± 30 422 ± 27 410 ± 25 394 ± 31 358 ± 27 356 ± 29 334 ± 19 Modulus at 100% (MPa) 1.7 ± 0.2 2.4 ± 0.1 2.4 ± 0.1 2.4 ± 0.1 2.6 ± 0.1 2.5 ± 0.2 2.6 ± 0.1 Modulus at 300% (MPa) 5.1 ± 0.2 11.4 ± 0.2 12.8 ± 0.2 13.2 ± 0.1 14.4 ± 0.1 13.3 ± 0.2 13.2 ± 0.2 Reinforcement index 3 ± 0.2 4.8 ± 0.2 5.3 ± 0.1 5.5 ± 0.2 5.5 ± 0.1 5.3 ± 0.3 5.1 ± 0.1 Tensile strength (MPa) 12.2 ± 2.1 17.8 ± 1.7 19.8 ± 0.9 19.8 ± 2.3 18.8 ± 1.5 17.4 ± 1.1 15.6 ± 1.0 | 3d77e7fb14afd37287882d369ec1ea8aaf76fa82bb1c6989539996cc9771e96b |
| PDF_PAGE:7 | Static mechanical performance The static mechanical performances of all silica/SSBR composites were tested using an electrical tensile tester, and the stress-strain curves, the summarized moduli at 100% and 300% and the calculated rein­ forcement indices, and other parameters are shown in Fig. 7b, and Table 3, respectively. Compared with the NC-SSBR composite, other composites with coupling agents had higher tensile strengths, moduli, and reinforcement indices. | 0ba2d83b35712048275e951d36a7226f35bcd9e9ff38d50d53811b38f2b3b302 |
| PDF_PAGE:3 | For the test con­ dition of the G′ of the silica/SSBR compounds, the strain ranged from 0.28% to 100% at 60 ◦C, while the frequency was set as 1 Hz. After vulcanization, the tan δ of the silica/SSBR composites was tested. For the test condition of tan δ, the strain ranged from 0.28% to 42% at 60 ◦C, while the frequency was set as 10 Hz. | 16be77d20a8163e412370ba95a5dfafe40e36b91eb02f504863507f0e802c207 |
| PDF_PAGE:3 | The silica/SSBR composites were observed using a Tecnai G2 20 transmission electron microscope (FEI Co., Hillsboro, USA) at 200 kV, and the thin samples were prepared by ultramicrotomy at −100 ◦C. The stress-strain curves of silica/SSBR composites were characterized using a CMT4104 tensile machine (SANS Test Machine Inc., Shenzhen, China). Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. | cf29bd1c8eb64653b14eedb0536b38f7eaa1f693b71c881d3403d91257383d0d |
| PDF_PAGE:7 | Composites Part B 202 (2020) 108301 Table 2 Vulcanization data of silica/SSBR compounds. The highest torque (MH) The lowest torque (ML) | 5b6db27a2c51f6f194cc025fcc77b7e7daecb685f4c7700c773f7e8180afd732 |
| PDF_PAGE:1 | In the tire industry, nano-silica is widely used as fillers in the rubber matrix of the treads of “green tires” [1–3]; this is because it can enhance mechanical properties [4–6], reduce the rolling resistance to improve the energy efficiency [7–9], and improve the wet skid resistance [10–12]. | f374eb2905bf288dcf3d3360731c1389f377752311ba6403a4e9fc1c53606e42 |
| PDF_PAGE:3 | For the test condition of tan δ, the strain ranged from 0.28% to 42% at 60 ◦C, while the frequency was set as 10 Hz. An RH-2000 N Goodrich flex­ ometer (Gotech Testing Machines Inc., Dongguan, China) was used to measure the heat build-up of the samples. The columnar samples were regularly pressed on a load of 25 kg at 55 ◦C, and the frequency of pressing was 30 Hz. | 49858de8dd9a0d4284578eb256db821390719729c06f2c757c5b56bb61903caa |
| PDF_PAGE:3 | The stress-strain curves of silica/SSBR composites were characterized using a CMT4104 tensile machine (SANS Test Machine Inc., Shenzhen, China). Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. The shore A hardness of the silica/SSBR com­ posites was characterized by an HPE-II shore A hardness tester (Bareiss Co., Frankfurt, Germany). | 92bf24fc10ed0870a5246d897644e5e69558d8a947151bcecac9444007a566f0 |
| PDF_PAGE:7 | 3.3.3. Vulcanization characteristics An optimal crosslink density is very important to achieve good me­ chanical properties for rubber. The vulcanization characteristics of the silica/SSBR compounds were measured by a vulcameter to obtain the best vulcanization time. Herein, the time (tc,90) at 90% of the torque difference (MH−ML) was used for the vulcanization of the silica/SSBR compound. The tc,90 time (Fig. 6) of NC-SSBR was the longest because the silanol groups on silica could absorb the accelerator that delayed the crosslinking speed. The T7-SSBR had the shortest tc,90 time, and the tc,90 time became longer with increasing BEP amount. We assume that the reaction between the epoxy group of the BEP and the silanol group of silica would generate a new hydroxyl group, which would also hinder the crosslinking speed. The crosslinking density could also be reflected from the torque difference of the vulcanization curve. A higher torque difference generally means a higher crosslink density. From Table 2, we can see that the torque difference of the silica/SSBR composite enhanced with increasing BEP quantity, which may indicate that BEP is beneficial for high crosslink density. SSBR B3T4- 40 12 28 26:42 SSBR B4T3- 41 12 29 33:01 SSBR B5T2- 42 11 31 35:59 SSBR B7-SSBR 50 14 36 39:33 A hardness. The Shore A hardness values of the SSBR composites with mixed BEP and TESPT were lower than those of T7-SSBR and B7-SSBR, which is consistent with the trend of the Payne effect. The NC-SSBR with the worst filler dispersion had similar hardness with T7-SSBR, because its crosslink density was lower. Moreover, the synergistic effect of BEP and TESPT, which allows for better silica dispersion, seemed to also improve the static mechanical performances. In the tire industry, a high modulus | 39a0bd6e7b4fd1c892492c21a1635dbb4505db3f0df42e2b3f4f3f674d65e95b |
| PDF_PAGE:7 | Because the deformation of running tires is more than 5%, the tan δ at 7% strain is accepted for the rolling resistant reflection. The NC-SSBR composite has the highest tan δ due to the absence of a coupling agent, and this certainly causes strong mutual friction between silica nanoparticles when the composite is under ample deformation. Compared with the NC-SSBR composite, the coupling agent–modified composite has a much lower tan δ. | 8c136e0ca0e06783e24515345d7e203b33633ef50bdbd4db93bfdca3c1a6a2a8 |
| PDF_PAGE:7 | Compared with the NC-SSBR composite, other composites with coupling agents had higher tensile strengths, moduli, and reinforcement indices. Among them, the B4T3-SSBR composite had the highest modulus at 300%, while the B3T4-SSBR and B4T3-SSBR composites had the highest reinforcement indices; the B2T5-SSBR and B3T4-SSBR composites had the largest tensile strengths. | d005b2fc71c0ebbbdbbc9a85deeadfe407737666fb60deb3fd669375ee21fc16 |
| PDF_PAGE:3 | Before testing, the samples were cut to certain shape according to ISO 37:2005 specifications. The shore A hardness of the silica/SSBR com­ posites was characterized by an HPE-II shore A hardness tester (Bareiss Co., Frankfurt, Germany). The storage moduli (G′) of silica/SSBR com­ pounds and loss factors (tan δ) of the silica/SSBR composites were measured with the rubber process analyzer RPA 2000 (Alpha Technol­ ogies Co., Akron, USA) in the sinusoidal shear mode. | 9c98f7df1fc7aaed194b73f432dfea85aa572d03965ade502e31243781fc33c5 |
