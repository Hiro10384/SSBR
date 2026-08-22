---
schema_version: 1
visible_id: Journal-038
internal_id: 19db4c29-c4f7-5faf-b45e-71a311693eb0
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6d08798e7bb9b02cf9dee90270c909d2831de7f475f68348f8bcf8ea31accd02
full_text_sha256: 6a547e1688bbe55fcfe53e6d2c2cb68c8b38453b79b92206e18202ceba8aeaf9
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-038 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-038
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study investigated the influence of liquid polybutadiene (LPB) replacing TDAE on the crosslinking network and mechanical properties of SSBR/BR vulcanizates. Results indicate that LPB improves silica dispersion, weakens the critical strain amplitude for the Payne effect, and reduces the tensile strength difference between room temperature and 100°C. Dynamic mechanical analysis shows that tanδ at 0°C and 60°C serve as proxies for wet skid resistance and rolling resistance, respectively. Vinyl groups on LPB participate in sulfur curing, consuming sulfur and increasing the average molecular weight between crosslinks (⟨Mc⟩n) of the matrix, thereby decreasing modulus and torque. Different LPB grades exhibit varying torque responses due to differences in molecular weight and vinyl content. Overall, LPB acts as an eco-friendly plasticizer without compromising the physical and mechanical properties of SSBR/BR.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile testing | Room temperature and 100°C, 500 mm min⁻¹, ASTM D638 | M05@PDF_PAGE:4 |
| Dynamic mechanical analysis (DMA) | Tension mode, 50–100°C, heating rate 3 K min⁻¹, frequency 10 Hz, static strain 5%, dynamic strain 0.25% | M06@PDF_PAGE:4 |
| Payne effect testing (RPA) | Strain sweep 0%–100%, fixed frequency 1 Hz, temperature 60°C | M09@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Hardness | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 68, 64, 66, 66, 69, 72, 69, 73, 75 | Shore A | - | M02@PDF_PAGE:7 |
| DIN abrasion volume | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 0.089, 0.084, 0.086, 0.081, 0.079, 0.075, 0.079, 0.074, 0.072 | cm3 | - | M02@PDF_PAGE:7 |
| 100% modulus | TDAE, AL, AV, L-Sa, L-Sb, L-Sc, V-Sa, V-Sb, V-Sc | 4.8, 4.0, 4.2, 4.2, 4.3, 4.6, 4.5, 4.7, 5.1 | MPa | - | M02@PDF_PAGE:7 |
| tanδ at 0°C and 60°C | - | - | - | High tanδ at 0°C and low tanδ at 60°C correlate with better rolling resistance, wet skid resistance, and tractive force | M01@PDF_PAGE:8 |
| Tensile strength difference (room temp vs 100°C) | TDAE vs LPB | - | - | No significant difference | M11@PDF_PAGE:7 |
| Payne effect critical strain amplitude | LPB vs TDAE | - | - | LPB weakens critical strain amplitude | M12@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Vinyl groups on LPB participate in sulfur curing, consuming sulfur and increasing the average relative molecular weight between adjacent crosslinking points (⟨Mc⟩n) of the matrix rubber, thereby decreasing modulus and torque. (M03@PDF_PAGE:5)
- The Payne effect arises from filler network deformation and bound rubber recovery; LPB improves silica dispersion, weakening the critical strain amplitude for the Payne effect. (M04@PDF_PAGE:4, M08@PDF_PAGE:4, M12@PDF_PAGE:10)
- tanδ values at 0°C and 60°C serve as viscoelastic proxies, correlating respectively with wet skid resistance and rolling resistance performance. (M01@PDF_PAGE:8)
- Torque differences between AL and AV grades are attributed to variations in molecular weight and 1,2-vinyl content, with higher vinyl content and longer chain lengths corresponding to higher torque. (M03@PDF_PAGE:5)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tanδ serves solely as a viscoelastic proxy for tire rolling resistance and wet skid resistance, with no direct tire test data provided.
- Specific tanδ numerical values at 0°C and 60°C are referenced in Table 4 but not explicitly listed in the provided text.
- DMA testing temperature range is limited to 50–100°C, which may not fully capture the complete glass transition or high-temperature behavior.
- Crosslinking density (⟨Mc⟩n) is inferred indirectly from maximum torque rather than directly measured via chemical titration or swelling methods.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:8 | Figure 6 shows the temperature dependence of tanδ for SSBR/BR vulcanizates, and the specific value of tanδj0°C and tanδj60°C are shown in Table 4. The rheological behavior of viscoelastic materials follows time– temperature equivalence principle. The behavior of materials at low temperature is equivalent to that at high frequency (short time), while that at high temperature is equivalent to that at low frequency (long time).[40,41] The dynamic mechanical properties of materials can be expressed by the temperature of loss factor (tanδ). The rolling resistance depends on the tanδ of the range of 50–80°C. The wet skid resistance depends on the tanδ of the range of 20°C to 0°C. From the viscoelastic view, when the rubber material has a high tanδ at 0°C and a lower tanδ at 60°C, the rolling resistance, wet skid resis- tance, and tractive force of the material can reach a great | 7cf693b8a76940094ba759071486a14722f2fe4286a3ba047ea5879151ffa27c |
| PDF_PAGE:7 | TABLE 3 Physical and mechanical properties of SSBR/BR vulcanizates Properties TDAE AL AV L-Sa L-Sb L-Sc V-Sa V-Sb V-Sc Hardness [Shore A] 68 64 66 66 69 72 69 73 75 DIN abrasion volume [cm3] 0.089 0.084 0.086 0.081 0.079 0.075 0.079 0.074 0.072 100% modulus [MPa] 4.8 4.0 4.2 4.2 4.3 4.6 4.5 4.7 5.1 | 5597d4e9dd3fb7f9f5cd014bb704727d11460fef16ad2326fd0d35ca48d2ae33 |
| PDF_PAGE:5 | TDAE was different from LPB which contains side vinyl groups with high reactivity. LPB could crosslink with sulfur and occupy part of sulfur which reacted with matrix rubber. The maximum torque reflected the modulus, which was directly proportional to the density of rubber and inversely proportional to the number average relative molecular weight between two adjacent crosslinking points (⟨Mc⟩n), as shown in Equation (3).[32,33] When LPB consumed part of sulfur, the ⟨Mc⟩n of the polymer chains of the matrix rubber increased, the modulus and the torque decreased. The torque of SSBR/BR compound plasticized by AV was higher than that plasticized by AL. The 1,2-vinyl content and the molecular weight of AL were lower than that of AV (Table 1). Longer chain length and higher 1,2-vinyl | b456431fc2c6eb62f408d888c16f6ccdf7ef1f1c421d739ed523f30510bf434a |
| PDF_PAGE:4 | Payne effect is the complex nonlinear response of filled elastomer to oscillatory load, which is related to the dis- persion of fillers and the interaction between fillers and rubber matrix.[26,27] When the strain was >0.1%, the shear storage modulus (G0) decreased rapidly with the increase of strain. According to the view of the condensed structure, Payne effect can be attributed to the deformation-induced change of material microstructure (the fracture and recovery of weak physical bonds con- necting adjacent fillers).[28,29] It can be seen from Figure 1 that G0 was higher at low strain, due to the exis- tence of bound rubber. | c8bac9c2a9806c54a27d2d80406adca89e34f67b19ba15c8c524773162aee051 |
| PDF_PAGE:4 | The tensile properties at room temperature and 100°C were investigated by using universal tensile testing machine (Z005, Zwick-Roell) and high- and low- temperature servo control tensile testing machine (AI-7000, High-speed Rail Technology Co., Ltd.), carried out with 500 mm min 1, according to ASTM D638. | 59a4d04a4001c8124f636b4f71ce566ede2165b0c09c23d79b73f61d597d7325 |
| PDF_PAGE:4 | Dynamic mechanical properties of the vulcanizates were investigated in tension mode using a dynamic mechani- cal analyzer, DMA (Eplexor 500 N, NETSCH GABO), over a temperature range from 50°C to 100°C at a heating rate of 3 k min 1 at 10 Hz. The specimens were deformed at static strain, dynamic strain, and frequency of 5, 0.25%. | 2ebb3b2aa99ca057f752859eadd88672eaf8983113c25ba83c7f891dae07a54f |
| PDF_PAGE:2 | found that the homopolymer liquid polybutylene rubber (LBR-305) could improve the toughness and viscosity of polylactic acid (PLA).[19] Chen et al. found that the block copolymer liquid isoprene rubber (LIR-390) could improve the fatigue crack growth.[20] Kim D. found that, com- pared to the Treated Distillate Aromatic Extract (TDAE), center-functionalized liquid butadiene rubber (C-LqBR modified with ethoxysilyl group) showed a low Payne effect and Mooney viscosity, and the introduction of functional groups into LqBRs was expected to lower hys- teresis loss caused by the free chain ends of LqBR.[21-23] | 54e068205f4c6534c112f5beb0758a123121ac9e72eb715e7abf4e23ba281423 |
| PDF_PAGE:4 | network of fillers was destroyed, the bound rubber recov- ered to rubber state to participate in deformation, resulting in G0 decreased. The Payne effect of TDAE and two brands of LPB plasticizing SSBR/BR compounds was estimated by Equation (2). | dc32cb5f052892e5f186b105477e2229bc8828cf8a71d70689fbd47d3cd8b2e7 |
| PDF_PAGE:3 | The Payne effect was estimated by relation of storage moduli as a function of strain amplitude measured by a rubber processing analyzer, RPA (2000, Alpha Technolo- gies). The strain sweep test was performed in the strain ranges of 0%–100% with a fixed oscillating frequency of 1 Hz and tested temperature of 60°C. | c9b44bb1ce9661988d3e8264b07029ea4268245852a50f58a235765930b610f9 |
| PDF_PAGE:2 | Salort et al. found that the application of silane-termi- nated liquid polybutadiene could both improve traction indicators and limit the negative hysteresis effect com- monly associated with the use of liquid polybutadiene resins.[24] In this paper, two kinds of LPB, different con- tents of Mn, Tg, viscosity, and 1,2-vinyl, were used to replace TDAE of low content of PAHs to plasticize solu- tion polymerized styrene-butadiene rubber/cis-1,- 4-polybutadiene rubber (SSBR/BR). The influence of LPB on crosslinking network and properties of SSBR/BR were effectively investigated by Payne effect (combined with scanning electron microscope), crosslinking density anal- ysis, physical, and mechanical properties, as well as dynamic mechanical properties. | 08ae0451582de8dd3ae408fe3b426dd71b13946ea3132010ed0993b3d3a17127 |
| PDF_PAGE:7 | Figure 5 shows the tensile strength of SSBR/BR vulcani- zate at room temperature and 100°C. In Figure 5A, it is clearly seen that there was no significant difference in tensile strength of SSBR/BR plasticized by TDAE and LPB. In other words, LPB instead of TDAE as plasticizer did not damage the physical and mechanical properties of SSBR/BR. | 016b0d32fc92fc0e5199168ccf0e2bbbc48601c2bc808306caa98a91d9de7032 |
| PDF_PAGE:10 | The purpose of this work was to study the effect of LPB (a non-polluting chemical plasticizer) as a substitute for TDAE (physical plasticizer containing PAHs) on the crosslinking network and mechanical properties of SSBR/ BR. The results showed that adding LPB could improve the dispersion of silica (weaken the critical strain amplitude for Payne effect) and reduce the difference of tensile strength between room temperature and 100°C. | 8f79ce3deddd6558e70a2981ae689cd01ae545f01bc14f2b279c9e2cd7b7b742 |
