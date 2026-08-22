---
schema_version: 1
visible_id: Journal-059
internal_id: 0347031a-a329-5e22-a903-f6e40a84b7b4
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 71ddbe886698f7b5bf9ca431cd2c36aa5a0527eab751beace15acb8812a2d818
full_text_sha256: 4b7fd3bab012d5dea31f778ca46e02280db69227c40dbc0c05294f072bd016ef
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-059 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-059
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study investigated the effects of molecular weight and functionalization of liquid butadiene rubber (LqBR) processing aids on the mechanical properties, Payne effect, and dynamic viscoelasticity of SSBR/silica compounds. LqBR improved filler dispersion and reduced the Payne effect without deteriorating mechanical properties. Modulus increased and toughness decreased with higher LqBR molecular weight, while abrasion resistance peaked in N-2 and C-2 compounds. C-LqBR exhibited lower Payne effect, Mooney viscosity, and tan δ at 60 °C due to ethoxy-silica surface reactions and crosslinking.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| - | - | - |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Elongation at Break | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 527, 515, 465, 442, 423, 390, 529, 502, 436, 389, 352 | % | Decreased trend with increasing LqBR molecular weight | M01@PDF_PAGE:14 |
| Tensile Strength | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 226, 205, 214, 213, 216, 204, 212, 220, 226, 213, 200 | kgf/cm2 | Remained within 200-226 kgf/cm2 range without significant deterioration | M01@PDF_PAGE:14 |
| Modulus at 100% strain (M100) | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 27.5, 25.0, 28.1, 29.2, 29.9, 33.4, 28, 30.1, 33.8, 35.7, 39.5 | kgf/cm2 | Increased with increasing LqBR molecular weight | M01@PDF_PAGE:14 |
| DIN Abrasion Loss | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 100, 63, 57, 65, 76, 83, 72, 65, 71, 77, 83 | mg | Optimal performance (lowest values) observed in N-2 and C-2 compounds | M01@PDF_PAGE:14, M02@PDF_PAGE:16 |
| Payne Effect (ΔG′) | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 2.34, 1.07, 1.17, 1.32, 1.73, 1.81, 0.8, 0.92, 1.1, 1.43, 1.74 | MPa | All LqBR compounds lower than TDAE; C-LqBR lower than N-LqBR of similar molecular weight | M04@PDF_PAGE:10 |
| Loss Modulus at 0 °C (G″) | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 140, 75, 77, 76, 80, 86, 63, 66, 67, 64, 72 | MPa | LqBR compounds lower than TDAE; C-LqBR lower than N-LqBR | M02@PDF_PAGE:16 |
| tan δ at 60 °C | TDAE, N1, N2, N3, N4, N5, C1, C2, C3, C4, C5 | 0.120, 0.129, 0.150, 0.164, 0.153, 0.130, 0.125, 0.132, 0.144, 0.138, 0.120 | - | Serves as a proxy for rolling resistance; decreased beyond N-3/C-3; generally lower for C-LqBR | M02@PDF_PAGE:16, M01@PDF_PAGE:14 |

## Evidence-Bounded Professional Interpretation

- LqBR improved filler dispersion and reduced the Payne effect without deteriorating mechanical properties; C-LqBR exhibited lower Payne effect and Mooney viscosity due to ethoxy-silica surface reactions and crosslinking. (M02@PDF_PAGE:16, M12@PDF_PAGE:9)
- Modulus increased and toughness decreased with higher LqBR molecular weight; abrasion resistance peaked in N-2 and C-2 compounds, influenced by both crosslink density and toughness. (M02@PDF_PAGE:16, M06@PDF_PAGE:13)
- tan δ at 60 °C acts as a proxy for rolling resistance; decreased beyond N-3/C-3 due to fewer free chain ends; C-LqBR showed lower values due to coupling reactions and improved dispersion. (M08@PDF_PAGE:15, M10@PDF_PAGE:15)
- G″ at 0 °C indicates wet grip performance; LqBR compounds were lower than TDAE due to significant Tg reduction; C-LqBR was lower than N-LqBR due to reduced effective filler volume fraction. (M09@PDF_PAGE:15, M10@PDF_PAGE:15)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Mechanical properties data based solely on laboratory-standard vulcanizate tests without direct tire road test validation
- tan δ at 60 °C is a proxy for rolling resistance, not a direct tire rolling resistance measurement
- Specific crosslink density values were not reported
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:14 | Compound M100 (kgf/cm2) M300 (kgf/cm2) Elongation at Break (%) TDAE 27.5 112 527 226 59,551 −34.8 100 N1 25.0 103 515 205 52,788 −44.9 63 N2 28.1 120 465 214 49,755 −44.0 57 N3 29.2 127 442 213 47,073 −43.2 65 N4 29.9 139 423 216 45,631 −41.9 76 N5 33.4 146 390 204 39,805 −42.4 83 C1 28 107 529 212 56,074 −42.1 72 C2 30.1 118 502 220 55,220 −42.8 65 C3 33.8 139 436 226 49,313 −43.1 71 C4 35.7 152 389 213 41,429 −42.6 77 C5 39.5 163 352 200 35,200 −42.9 83 Table 8. Mechanical properties and DIN abrasion loss of the vulcanizates. Tensile Strength (kgf/cm2) Toughness Compound DIN Abrasion (kgf/cm2) Tg (°C) Loss (mg) | cfb2911b9aec7c1bc9309c35c1a9b41fd0ff0275dc0671eb4295f76f1be0209a |
| PDF_PAGE:16 | Polymers 2021, 13, 850 16 of 18 Figure 10. (a) G″ at 0 °C and (b) tan δ at 60 °C values of the vulcanizates according to the applied processing aids. Table 9. Viscoelastic properties of the compounds according to the applied processing aids. (MPa) Tan δ at 60 °C TDAE −34.8 140 7.06 0.120 N1 −44.9 75 5.92 0.129 N2 −44.0 77 6.00 0.150 N3 −43.2 76 5.53 0.164 N4 −41.9 80 5.32 0.153 N5 −42.4 86 5.50 0.130 C1 −42.1 63 4.63 0.125 C2 −42.8 66 4.94 0.132 C3 −43.1 67 4.95 0.144 C4 −42.6 64 4.43 0.138 C5 −42.9 72 4.85 0.120 This study examined the effect of the molecular weight and modification of LqBR applied as a processing aid to silica‐filled SSBR compounds on physical properties. More‐ over, the properties were compared after controlling the sulfur and accelerator contents to have a crosslink density similar to that of the TDAE oil‐applied compound. LqBR im‐ proved the Payne effect and processability without deteriorating the mechanical proper‐ ties. In particular, C‐LqBR with a functional group showed a lower Payne effect and Mooney viscosity compared to N‐LqBR. N‐LqBR compounds showed lower ΔT values than the TDAE compound by consuming sulfur during vulcanization, whereas C‐LqBR showed a higher ΔT value as the functional group not only was fixed to the silica surface but also formed a chemical bond with the base polymer through a crosslink reaction. As the molecular weight of LqBR increased, the amount of organic matter extracted was re‐ duced because it was more advantageous to the crosslink reaction with the base polymer. In terms of the mechanical properties, the modulus increased and the toughness de‐ creased as the molecular weight of LqBR increased. The abrasion resistance showed opti‐ mum points in the N‐2 and C‐2 compounds. In particular, it was determined that not | 0f545de99aefe2434937d8ebf2dd0cd6aeb85cd5c3112bfc70729bc0d3a7dc8a |
| PDF_PAGE:9 | Polymers 2021, 13, 850 9 of 18 (a) (b) Figure 2. 1H NMR spectra of (a) N‐LqBRs and (b) C‐LqBRs. The Payne effect, as shown in Figure 3 and Table 5, indicates the filler–filler interac‐ tion of the uncured compound, so indicating the degree of filler dispersion [34]. In addi‐ tion, the decrease in storage modulus (G′) according to an increase in strain amplitude is a result of the destruction of the filler network, wherein a larger value of △G′ indicates a stronger filler–filler interaction. | 772beb5742c8a85081d942842d9afbdd5b1f35848411d3260bc410232a5d9abb |
| PDF_PAGE:10 | ΔG′ (0.28–40.04%, MPa) 2.34 1.07 1.17 1.32 1.73 1.81 0.8 0.92 1.1 1.43 1.74 Table 5. The ΔG′ values according to the processing aids applied to the compounds. Compound TDAE N1 N2 N3 N4 N5 C1 C2 C3 C4 C5 | a235aec443d9fd7f8f902c6e27d5ce1c0c65866d08e2d1736312376cd105513c |
| PDF_PAGE:10 | Polymers 2021, 13, 850 10 of 18 Figure 3. Variation in the △G′ values as a function of the molecular weight of LqBR. Table 5. The ΔG′ values according to the processing aids applied to the compounds. Compound TDAE N1 N2 N3 N4 N5 C1 C2 C3 C4 C5 | 16e6536bc35e3de4531c4efdddf4cc4a494197dbf8947f8d5be183e45f92d1f5 |
| PDF_PAGE:13 | The mechanical properties and DIN abrasion loss measurement results are shown in Figures 8 and 9 and Table 8. The abrasion resistance is significantly influenced by the Tg, filler–rubber interaction, and toughness of the polymer [40–43]. LqBR, which has a lower Tg than TDAE oil, showed outstanding abrasion resistance by significantly lowering the Tg of the compound. The crosslink density increased with an increase in the molecular weight of LqBR, while the toughness calculated using the area of the stress–strain curves decreased. Thus, since the two factors affect abrasion resistance, the best abrasion re‐ sistance was confirmed in the N‐2 and C‐2 compounds. | 4c15bd2beb28158e51bb116810a9d840265afe5583ab5bd7d79b5d794d9fda54 |
| PDF_PAGE:13 | Polymers 2021, 13, 850 13 of 18 Figure 7. (a) Weight loss after the extraction and (b) crosslink density of the vulcanizates. Table 7. Weight loss of the vulcanizates after the extraction and crosslink density. Compound TDAE N1 N2 N3 N4 N5 C1 C2 C3 C4 C5 Crosslink density | 80635d3e5f11adf387c8aa035b33b8b3ff75f593b39e6572ffd166a0f8888ab7 |
| PDF_PAGE:15 | In contrast, when most LqBRs reach the molecular weight range that can be bonded to the base polymer, such as N‐3 and C‐3, it is determined that the effect of decreasing the number of chains and chain end is more dominant than the dangling end effect. Therefore, tan δ at 60 °C tended to decrease due to a decrease in the number of LqBR chains from the molecular weight range beyond N‐3 and C‐3. In the case of C‐LqBR, the value of tan δ at 60 °C was lower than that of the N‐LqBR compound, which was attributed to the improvement of silica dispersion and the decrease in chain mobility due to the coupling reaction. | f7e00aa67ccd6ea887596ceba2c4e7c0573e353f184095714a942d13d592dedb |
| PDF_PAGE:15 | Among the viscoelastic proper‐ ties, the storage modulus (G′) value in the low‐temperature region below −10 °C is an indicator of snow traction and is known to improve snow traction at lower values [44,45]. This is because the tire tread can be deformed and adhered to the icy road surface more easily when the G′ value is lower under low‐temperature conditions [46]. The loss modu‐ lus (G″) at 0 °C indicates the wet grip performance of the tire and is known to improve the wet grip performance when its value is higher [47,48]. | a5eea6edb50fb146acca2f48260860e006e3b13b555cfc0a544452e003ac3667 |
| PDF_PAGE:15 | The loss modu‐ lus (G″) at 0 °C indicates the wet grip performance of the tire and is known to improve the wet grip performance when its value is higher [47,48]. In addition, the G″ value is higher when the effective filler volume fraction increases [49]. Tire RR can be calculated using tan δ at 60 °C, which is known to improve fuel efficiency when the value is lower [50]. | 1265fca6ba628355ed1642909449f187ccf0c4bd7b1990bcdbc0f05bef6e5900 |
| PDF_PAGE:5 | A 100 mm (length) × 25 mm (width) dumbbell‐shaped specimen that was prepared according to ATSM D 412 was measured at a speed of 500 mm/min using a universal testing machine (UTM, KSU‐05M‐C, KSU Co., Ansan, Korea) to measure the mechanical properties (tensile strength, modulus, and elongation at break) of vulcanizates. | 6cb0145e48dfeb0fc859d5ce243b0055f5f0c0f8544d2ebca46362ee8edc0ed7 |
| PDF_PAGE:9 | Therefore, all the LqBR‐applied compounds showed a lower Payne effect compared to TDAE, since silica dispersion was improved. In particular, C‐LqBR showed a lower ΔG′ (0.28%–40.04% MPa) result compared to N‐LqBR of similar molecular weight because silica dispersion was improved as the ethoxy group reacted with the silanol group on the silica surface. Moreover, the effect as a plasticizer was better when the molecular weight of LqBR was lower, and the ΔG′ value tended to be lower when there was a functional group. | 2e6a06ffe6e9ff38f709b2a323cce5fefad6df8c46705b0519c12dd4ccaee865 |
