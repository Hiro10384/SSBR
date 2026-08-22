---
schema_version: 1
visible_id: Journal-004
internal_id: f4eb1c3a-a924-5b5b-af1c-1af776b25a42
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 24bb208b7fe38d33ddf70d4df575e5cf3e90a863bf5fb24e3a7fea3192068f28
full_text_sha256: b8df7b548cbc24a5dcb640c072b1b94c4c821eeefca139776e4e9c973bf01e00
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-004 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-004
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study investigates the structure-mechanical property relationships and antistatic characteristics of SiO2/CB-filled SSBR composites. Through DMA temperature/strain sweeps, tensile/hardness testing, and resistivity measurements, the impact of varying SiO2/CB ratios on curing characteristics, dynamic mechanical behavior, rolling resistance, wet-skid resistance, and conductive networks was systematically evaluated. Results indicate that the 20/50 ratio yields optimal filler dispersion, the lowest Payne effect, and a balanced "magic-triangle" property profile, while the 35/35 ratio represents the antistatic percolation threshold.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic mechanical property (temperature sweep) | VA3000-type DMTA, -100 to 100 °C, 3 °C/min, 10 Hz, 0.1% strain amplitude, tension mode | M03@PDF_PAGE:3 |
| Mechanical properties and hardness | ASTM D638, 25 ± 2 °C, 500 mm/min, dumbbell specimen 25 ± 2 mm, nicked angle tear specimen 100 × 19 × 2 mm, Shore A hardness apparatus | M04@PDF_PAGE:3 |
| Dynamic mechanical property (strain sweep) | RPA2000 rubber process analyzer, 60 °C, strain 0.28 to 42%, 10 Hz | M09@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| t10 (min) | - | 5.0, 4.2, 4.4, 4.3, 4.5 | min | - | M01@PDF_PAGE:5 |
| t90 (min) | - | 8.3, 8.2, 9.2, 11.0, 17.1 | min | - | M01@PDF_PAGE:5 |
| Shore A hardness | - | 68, 68, 65, 65, 64 | - | - | M01@PDF_PAGE:5 |
| Modulus at 300% (MPa) | - | 11.6, 18.3, 15.6, 15.1, 12.8 | MPa | - | M01@PDF_PAGE:5 |
| Tensile strength (MPa) | - | 17.3, 22.8, 22.2, 21.5, 20.3 | MPa | - | M01@PDF_PAGE:5 |
| Elongation at break (%) | - | 356, 378, 409, 454, 402 | % | - | M01@PDF_PAGE:5 |
| Permanent set (%) | - | 4, 8, 15, 20, 16 | % | - | M01@PDF_PAGE:5 |
| Tear strength (KNm-1) | - | 46.6, 48.1, 57.9, 50.7, 46.9 | KNm-1 | - | M01@PDF_PAGE:5 |
| Tg (°C) | - | -30.1, -29.1, -30.5, -29.6, -28.0 | °C | - | M07@PDF_PAGE:6 |
| Tan delta (0 °C) | - | 0.18, 0.23, 0.22, 0.22, 0.21 | - | - | M07@PDF_PAGE:6 |
| Tan delta (60 °C) | - | 0.12, 0.11, 0.11, 0.13, 0.12 | - | - | M07@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- Addition of SiO2 shifts Tg peaks right and widens them. Compared with SSBR/CB, tan delta at 0 °C increases while at 60 °C slightly decreases or remains stable. SSBR/SiO2/CB (20/50) exhibits the largest tan delta at 0 °C and smallest at 60 °C, serving as a proxy for improved wet-skid resistance, lower rolling resistance, and higher wear resistance. (M02@PDF_PAGE:6, M07@PDF_PAGE:6)
- In the 0.28–10% strain range, tan delta values for SiO2/CB composites fall between SSBR/CB and SSBR/SiO2, with the 20/50 ratio showing the minimum due to superior filler dispersion and reduced aggregate breakup. Above 10% strain, SSBR/SiO2 tan delta rises sharply from filler network destruction and interfacial friction, whereas SiO2/CB composites avoid this sharp increase. An appropriate SiO2/CB ratio reduces filler networks and rolling resistance via enhanced polymer-filler interaction and suppressed filler-filler interaction. (M08@PDF_PAGE:6, M10@PDF_PAGE:6, M12@PDF_PAGE:6)
- Surface and volume resistivity are lowest for SSBR/CB due to CB conductive networks. Resistivity increases with SiO2 content, rising one order of magnitude with 15–20 phr SiO2. The 35/35 SiO2/CB ratio marks the percolation threshold for antistatic properties; ratios below 35/35 satisfy antistatic requirements. The 20/50 composite demonstrates a synergistic effect with good dispersion, low heat generation, and balanced magic-triangle properties. (M05@PDF_PAGE:7, M06@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Explicit sample labels mapping to the five numerical series in Tables III and IV are absent from the provided text.
- Abrasion volume data is truncated in the source document, preventing complete extraction.
- Tan delta is used as a proxy for tire performance metrics (wet-skid, rolling resistance) rather than derived from direct tire testing.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | t10 (min) 5.0 4.2 4.4 4.3 4.5 t90 (min) 8.3 8.2 9.2 11.0 17.1 Shore A hardness 68 68 65 65 64 Modulus at 300% (MPa) 11.6 18.3 15.6 15.1 12.8 Tensile strength (MPa) 17.3 22.8 22.2 21.5 20.3 Elongation at break (%) 356 378 409 454 402 Permanent set (%) 4 8 15 20 16 Tear strength (KNm-1) 46.6 48.1 57.9 50.7 46.9 Abrasion volume (cm3 × 1.61 km-1) (Using a new | e737817ce321c7c69351077d3b756e8bc2d23140491feefb165699e230480419 |
| PDF_PAGE:6 | As is depicted in Figure 4 and Table III, the addi- tion of SiO2 powder could make the Tg peaks of SSBR composites move right and become widen. Compared with the SSBR/CB composite, tan d of the SSBR/SiO2 or SSBR/SiO2/CB composites at 0 C increases while tan d at 60 C slightly decreases or doesn’t change so much. Among these, tan d of the composite with SiO2/CB (20/50) at 0 C is the largest and at 60 C is the smallest, which demonstrates the composite has better wet-skid resistance and lower rolling resistance as well as higher wear resistance. | 5df463fd75749e27701c86f0bf11283bb31b44c7d64d7aeefc57e56ab841cb43 |
| PDF_PAGE:3 | Dynamic mechanical property (temperature sweep) was determined by VA3000-type Dynamic Mechani- cal Thermal Analyzer (DMTA), produced by Rheo- metric Scientific, NJ. Testing conditions: the tempera- ture was from -100 C to 100 C, the speed of temperature rise was 3 C/min, the frequency was 10 Hz, and the strain amplitude was 0.1% (operated in the tension mode). | 7ce236d6a9c517e3950265b938d114c636a8b28d06f154f299913b839325045c |
| PDF_PAGE:3 | Mechanical properties were tested at 25 C 6 2 C according to ASTM D638 by CMT4104 electrical ten- sile tester produced by Shenzhen SANS Test Machine, Shenzhen, China, at a tensile rate of 500 mm/min. The test area of the dumbbell-shaped ten- sile specimen is 25 6 2 mm and the nicked angle tear specimen is 100 19 2 mm. Shore A hardness of the vulcanizates was measured with a rubber hardness apparatus produced by the fourth Chemical Industry Machine Factory, Shanghai, China. | e4e01133d4fb26f0ef71ef13bbf50951fdf23ad4f5d5cd47c7cc6d896d640679 |
| PDF_PAGE:7 | As seen from Figure 5, the surface and volume re- sistivity of the SSBR/CB composite is the lowest, which indicates that there are many conductive net- works formed by CB in the SSBR/CB composite. This could also be proved by the analysis results from the dynamic mechanical properties and mor- phology of the composite. The surface and volume resistivity of the composites filled with SiO2/CB less than 35/35 (i.e., from 0/70 to 35/35), exhibit a grad- ual rise with the increasing amount of SiO2 and increase one order of magnitude with increasing 15– 20 phr SiO2. | 6afe6c325693b095a98e1eb1a42a181803ea220890599f1ad65d0a16bef0b52b |
| PDF_PAGE:7 | The mechanical properties of SSBR composites filled with SiO2/CB exhibit the ‘‘synergistic effect.’’ Among these, the composite with SiO2/ CB (20/50) shows good filler dispersion with low heat generation and the ‘‘magic-triangle’’ properties are well balanced. For the SSBR composites with 70 phr fillers, the ratio of SiO2/CB in 35/35 is the percolation threshold for the antistatic property. To satisfy the request of the antistatic property, the ratio of SiO2/CB should be less than 35/35. | e0c9d12c084845ee98db9a99393b86b7ceed63d250a1e671497e3e981f8343b7 |
| PDF_PAGE:6 | Tg ( C) -30.1 -29.1 -30.5 -29.6 -28.0 0.971 Tan d (0 C) 0.18 0.23 0.22 0.22 0.21 0.019 Tan d (60 C) 0.12 0.11 0.11 0.13 0.12 0.008 | d8320aafc35d6f9ae13f3fc08df3a90c8fce5f17f75405f768b108a26d2f13c1 |
| PDF_PAGE:6 | When the exter- nal forces are strong enough to destroy the filler net- works, the interfacial friction between SiO2 particles and the rubber matrix increases sharply, resulting in increasing tan d of the composite. Tan d values of the composites filled with SiO2/CB are between those of the SSBR/CB and SSBR/SiO2 composite in the range of the strain from 0.28% to 10%, among which tan d value of the composite with SiO2/CB (20/50) is the smallest, because the dispersion of fill- ers is good and the breakup of the filler aggregates is less. Furthermore, there is apparently no sharp increase in tan d values of the three SSBR/SiO2/CB composites under the large strain. | a24ce47082391fba8de33433560c5395becc136a9d9f2ad103cc030e7773813f |
| PDF_PAGE:3 | Dynamic mechanical property (strain sweep) was determined by RPA2000 rubber process analyzer, produced by Alpha Technologies, OH. The testing temperature was 60 C, the strain was varied from 0.28 to 42% and the frequency was 10 Hz. | 3dceea634ab39f7dfcd667ea1672fe0034446bc76e8d87aa768fce5accb68988 |
| PDF_PAGE:6 | Tan d values of the composites filled with SiO2/CB are between those of the SSBR/CB and SSBR/SiO2 composite in the range of the strain from 0.28% to 10%, among which tan d value of the composite with SiO2/CB (20/50) is the smallest, because the dispersion of fill- ers is good and the breakup of the filler aggregates is less. Furthermore, there is apparently no sharp increase in tan d values of the three SSBR/SiO2/CB composites under the large strain. It is suggested that the rubber compound with the appropriate ratio of SiO2/CB dual phase fillers, could remarkably reduce filler networks and decrease the rolling re- sistance, owing to the higher polymer-filler interac- tion and lower filler–filler interaction endowed by reaction blending and the silane coupling agent.22 | 724b9699e52a2c4eda8e2d70389a15b895c24da36b3bde2b726b5e8f80d274af |
| PDF_PAGE:6 | Table IV shows that the rolling power loss values of SSBR/SiO2 or SSBR/SiO2/CB composites are lower than those of the SSBR/CB composite, and the rolling power loss value of the composite with SiO2/ CB (20/50) is the lowest, which is in accordance with the trend of tan d in the strain range from 15 to 30% in Figure 3(b), i.e., the larger the tan d value is, the higher the rolling power loss will be. Although the SSBR/SiO2 composite displays large dynamic de- formation, the power loss value and heat generation of this composite are less than those of the SSBR/CB composite, which indicates that adding nano-SiO2 to the SSBR composite could remarkably reduce hyster- esis loss of the composite. In addition, the composite with low rolling power loss and heat generation has high wear resistance,26 as can be seen from Table II. | 0ba1afbf1f31e3125f25ec12eb52e9bf2c111b7ce8829f445c9e116c72688b0e |
| PDF_PAGE:6 | When the strain is larger than 10%, tan d value of the SSBR/SiO2 composite increases sharply with increasing strain, close to the tan d value of the SSBR/CB composite. This is because in spite of bonding with macromolecular chains, SiO2 powder modified by a silane coupling agent, forms obvious filler networks in the rubber matrix. When the exter- nal forces are strong enough to destroy the filler net- works, the interfacial friction between SiO2 particles and the rubber matrix increases sharply, resulting in increasing tan d of the composite. | 40d9f51d1f0294bc68f739cc387c03e749d90a25d26815a80ff724459d079945 |
