---
schema_version: 1
visible_id: Journal-005
internal_id: 8e821787-7dd1-5465-8abf-a0658153e4da
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: e28fbe1ef02848fc71f05c5621655c5f4e8fbf783d75a7a0953dcd581c1adf8a
full_text_sha256: 12d4b44cac869cb91650adc8aab9850c288f18f601e7e7aacd48fa1cb0ff595c
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-005 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-005
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Tensile testing and dynamic mechanical analysis evaluated the mechanical and viscoelastic behaviors of SSBR filled with unmodified silica, directly added SCA, and chemically grafted M-Silica. The M-Silica system exhibited higher tensile strength (21.3 MPa), reduced Payne effect magnitude at room temperature, and lower internal friction in certain temperature ranges. Based on the entanglement-bound rubber model (EBRM), free rotation of interfacial covalent bonds and additional bulk entanglements compensated for reduced bound rubber content, while SCA grafting enhanced adsorbed chain mobility and lowered crosslinking barriers. Filler networks dominated modulus at low temperatures, whereas rubber-filler interactions prevailed at ambient and higher temperatures.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile testing | Room temperature, tensile rate 500 mm min-1, GB/T1040-92 standard, initial length 25 mm, thickness 2 mm | M01@PDF_PAGE:2 |
| Dynamic mechanical analysis (temperature sweep) | Tension clamp, -100 to 100 C, heating rate 3 K/min, frequency 2 Hz | M03@PDF_PAGE:3 |
| Payne effect measurement | Room temperature, dynamic amplitude range 0–5000 lm | M03@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Stress at break (pristine SSBR) | pristine SSBR | 1.13 | MPa | Baseline | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| Stress at break (SSBR/Silica 50 wt %) | SSBR/Silica | 16.3 | MPa | Increased by 13.4 times from pristine SSBR | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| Stress at break (SSBR/M-Silica) | SSBR/M-Silica | 21.3 | MPa | Further improvement over SSBR/Silica | M02@PDF_PAGE:6, M04@PDF_PAGE:6 |
| Magnitude of Payne effect | SSBR/unmodified silica | - | - | Larger, indicating more powerful filler–filler interactions and poor filler–rubber interactions | M06@PDF_PAGE:9 |
| Magnitude of Payne effect (M-Silica) | SSBR/M-Silica | - | - | Decreased, as SCA graft minimized silica–silica interaction | M06@PDF_PAGE:9 |
| Storage modulus (below Tg) | SSBR/unmodified silica | - | - | Largest but drops fastest compared with others | M09@PDF_PAGE:9 |
| Storage modulus (ambient and above) | SSBR/M-Silica | - | - | Higher than SSBR/silica and SSBR/silica/SCA | M08@PDF_PAGE:10 |
| Internal friction | SSBR/M-Silica | - | - | Lower in a certain temperature range compared to pristine silica-filled SSBR | M12@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Based on the entanglement-bound rubber model (EBRM), silica affects rubber properties through a transition zone controlled by entangled bulk rubber with bound rubber; a strong transition zone increases Gc due to strong filler–rubber interaction. (M05@PDF_PAGE:7, M10@PDF_PAGE:7)
- Less bound rubber in M-Silica-filled SSBR induces a more entangled structure in bulk rubber; although interface interaction may be weaker than in pristine silica compounds, more bulk entanglements compensate for reduced bound rubber. (M11@PDF_PAGE:8)
- SCA molecules grafted on silica surface enhanced mobility of adsorbed rubber chains, decreased crosslink reaction barrier, improved dispersity and mechanical properties, and lowered internal friction in certain temperature ranges. (M12@PDF_PAGE:10)
- At low temperatures, segmental motion is frozen and filler–filler interaction mainly contributes to storage modulus; at ambient and higher temperatures, Payne effect weakens and rubber–filler interaction/network dominate. (M07@PDF_PAGE:10, M08@PDF_PAGE:10)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Strain in DMA with temperature is less than 10%, placing dynamic behavior in the linear regime and failing to fully characterize nonlinear viscoelasticity under high strain.
- Payne effect was measured only at room temperature, lacking nonlinear rheological data across different temperatures.
- Bound rubber content is described qualitatively without explicit quantitative values in the evidence.
- The amplitude unit 'lm' appears to be a typographical error, affecting precise strain/amplitude reporting.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | The tensile strength was tested with an SHI- MADZU, AG-20KNG material testing machine (with a 1 kN load cell) at room temperature with tensile rate of 500 mm min-1 according to the GB/T1040-92 standard. The initial length and thickness of samples were 25 mm and 2 mm. | 0e4d4c075aba319d6fd300ecd3b70a77b54b5e4bce6bb419ffe94998be8f811b |
| PDF_PAGE:6 | The stress–strain curves of pristine and the filled SSBR were displayed in Figure 5, Effective enhance- ment in tensile property can be achieved by intro- ducing silica into SSBR as indicated in Figure 5. The stress at break is increased by 13.4 times from 1.13 MPa for pristine SSBR to 16.3 MPa for the filled SSBR with 50 wt % silica. SSBR filled with M-Silica exhibits further improvement in tensile strength which goes up from 16.3 MPa for SSBR/Silica to 21.3 MPa. | ac2acbf0376e90353891d13f58a130450411920867ef149de31284c2a4671da4 |
| PDF_PAGE:3 | The properties were measured by using tension clamp in the temperature range from -100 to 100 C at a heating rate of 3 K/min. The tests were carried out at a frequency of 2 Hz. The Payne effect was measured at room tem- perature in the dynamic amplitude range of 0–5000 lm. | c4e837bef8c2c5ce6a8cd99f4cccb82f7ad61ada07f1f9aee6dd1220534bec19 |
| PDF_PAGE:6 | The stress at break is increased by 13.4 times from 1.13 MPa for pristine SSBR to 16.3 MPa for the filled SSBR with 50 wt % silica. SSBR filled with M-Silica exhibits further improvement in tensile strength which goes up from 16.3 MPa for SSBR/Silica to 21.3 MPa. It is worth noting that improvement in stress of the M-Silica is obviously superior to that of silica and SCA separately added during the com- pounding process as aforementioned. | 50db868695fc680d00cc548e45c077fdc50733e26b02e2ff82ec11f20cdecd75 |
| PDF_PAGE:7 | These phenomena can be described through the entanglement-bound rubber model (EBRM).47 According to EBRM, the silica affects the rubber property through the filler–rubber interac- tion, which is controlled by the entangled bulk rub- ber with bound rubber in a transition zone between the highly immobilized and localized bound rubber and the mobile bulk rubber phases. Because a sin- gle molecule of bound rubber is likely to adsorb on silica surface site, the bound rubber is essentially immobile in this model. The strong transition zone layer produces an increase of Gc, because of the for- mation of strong filler–rubber interaction. | 6b311490133b5236e381c4d87b719b4a05c729b9f2bd781b92d19e82a333139b |
| PDF_PAGE:9 | As shown in Figure 7 and Table IV, the SSBR reinforced by unmodified silica had a larger magnitude of the Payne effect, indicating more powerful filler–filler interactions and accordingly poor filler–rubber inter- actions.49,50 However, when the M-Silica was filled in SSBR, the magnitude of the Payne effect was decreased in that the graft of SCA molecules onto the filler surface minimized the silica–silica interac- tion. As can been observed in Figure 7(b), the loss factor (tan d) shows a typical loss peak, which takes place at the approximately the same dynamic ampli- tude range where the storage modulus is mostly rapidly decreasing. | ee78f55d66d654a316b19eaff86d168203d66cf3693552a28e814a7d97fd7ada |
| PDF_PAGE:10 | Actually, the strain of samples in the dynamic mechanical analysis with temperature is less than 10%, so according to Figure 7 the dynamic behavior within this strain belongs to linear behavior. In the low temperature domain, the segmental motion was frozen and the filler–filler interaction mainly contributes to the stor- age modulus. On the contrary, as the temperature goes up to ambient temperature and above, the Payne effect becomes weaker and weaker.51 At that time, the rubber–filler interaction and rubber net- work dominate the storage modulus. | 933553aa3070f97f23ed34a32224cccb8c0e18a07db798d23a60bb7c07deae1e |
| PDF_PAGE:10 | On the contrary, as the temperature goes up to ambient temperature and above, the Payne effect becomes weaker and weaker.51 At that time, the rubber–filler interaction and rubber net- work dominate the storage modulus. This could course the fact that the SSBR filled with M-Silica exhibits higher modulus than the SSBR/silica and SSBR/silica/SCA in higher temperature. | 3948b1b27e3a6289e2f8735e68c11324063cd56b41e7f92444ef9dae82285341 |
| PDF_PAGE:9 | The dynamic mechanical spectra with temperature of the filled SSBR given in Figure 8 are very enlight- ening. From Figure 8(a), it can be observed that the SSBR filled with unmodified silica shows largest modulus below the glass transition temperature, whereas the modulus drops fastest compared with | 725f7f403a0b2cb918320a864e1cf8101c30b96c567cd780b02a11a8581862fb |
| PDF_PAGE:7 | (11) and (12) are listed in Table IV. Compared with pristine SSBR, SSBR filled with unmodified silica presents major differences in both values of Gc and Ge. These phenomena can be described through the entanglement-bound rubber model (EBRM).47 According to EBRM, the silica affects the rubber property through the filler–rubber interac- tion, which is controlled by the entangled bulk rub- ber with bound rubber in a transition zone between the highly immobilized and localized bound rubber and the mobile bulk rubber phases. | 2619f934b9120cbbfbf6be96dfb2ae3be149bdb265764bb5c65e0f70eac0f05a |
| PDF_PAGE:8 | Less amount of bound rubber in the M-Silica-filled SSBR induces a more entangled structure in which the mobility of rubber chain is hindered for lateral fluctuations by the presence of the neighboring chains. Unlike the bound rubber which is totally immobilized, covalent bonds between M-Silica and rubber matrix can rotate freely, so in the particular interface the interaction with rubber matrix is probably weaker than in pris- tine silica compounds. Distinguished from SSBR/ Silica, although SSBR/M-Silica contains less bound rubber, more entanglements are present in the bulk rubber phases, which compensate for the reduced content of bound rubber. | 63cec0bc032de11cd9e6276d2e5a67f0cf77c94c90d1b1be887e0636864d14f7 |
| PDF_PAGE:10 | Compared with the pristine silica-filled SSBR, the SSBR reinforced by the M-Silica presents not only better filler dispersity and mechanical properties but also lower internal friction in the certain temperature range. The kinetics parameters of the SSBR/M-Silica varied from those of SSBR with pristine silica due to the fact that SCA molecules grafted on the silica surface provoked an enhanced mobility of rubber chain adsorbed onto filler surface and then decreased the barrier of crosslink reaction. This was also proved by the variation of bound rubber content. | a0732618672d2022d7d2248525332eb436d8355017118a1eab42065ed2dcef76 |
