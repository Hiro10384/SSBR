---
schema_version: 1
visible_id: Journal-015
internal_id: 0adf1144-c8ee-573a-9df9-5ac37737122d
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: d1395a824050204d87409dffe4ea92ea1084536c8cef6869d590d42bb24c38b8
full_text_sha256: 5a92392090467c89d5d4d11655bd5ffc7a34f9e12355976fa1454f875afbbac1
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-015 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-015
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluated dynamic mechanical and static mechanical properties of modified silica/SSBR composites via DMTA, RPA, and tensile testing. Results indicate that SiO2-g-MC/SSBR achieves a favorable balance between tan δ at 0 °C and 60 °C, making it suitable for green tires; modified fillers significantly enhance tensile strength, modulus, and reinforcing index (RI) compared to unmodified SiO2 and CB.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Thermal Analysis (DMTA) | VA3000 instrument, tension mode, 10 Hz, strain amplitude 0.1%, temperature range -80 to 80 °C, heating rate 3 °C/min | M10@PDF_PAGE:6, M11@PDF_PAGE:6 |
| Static Tensile Testing | CMT4104 instrument, 25 °C, tensile rate 500 mm/min, average of five parallel samples | M05@PDF_PAGE:6, M08@PDF_PAGE:20 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tan δ at 0 °C | SiO2-g-MC | 1.033 | - | - | M02@PDF_PAGE:14 |
| Tan δ at 60 °C | SiO2-g-MC | 0.084 | - | - | M02@PDF_PAGE:14 |
| Tan δ at 0 °C | CB | 1.032 | - | - | M02@PDF_PAGE:14 |
| Tan δ at 60 °C | CB | 0.105 | - | - | M02@PDF_PAGE:14 |
| Tensile strength | SiO2-g-MC | 20.6±1.5 | MPa | - | M03@PDF_PAGE:16 |
| Tensile strength | SiO2 | 14.7±1.5 | MPa | - | M03@PDF_PAGE:16 |
| Elongation at break | SiO2-g-MC | 415±18 | % | - | M03@PDF_PAGE:16 |
| Elongation at break | SiO2 | 399±23 | % | - | M03@PDF_PAGE:16 |
| Modulus at 100% strain | SiO2-g-MC | 1.8±0.03 | MPa | - | M03@PDF_PAGE:16 |
| Modulus at 300% strain | SiO2-g-MC | 10.9±0.2 | MPa | - | M03@PDF_PAGE:16 |
| Reinforcing index (RI) | SiO2-g-MC | 6.1 | - | - | M03@PDF_PAGE:16 |
| Reinforcing index (RI) | SiO2 | 4.4 | - | - | M03@PDF_PAGE:16 |

## Evidence-Bounded Professional Interpretation

- CB/SSBR composite exhibits the highest tan δ at 60 °C, indicating high rolling resistance. (M01@PDF_PAGE:13, M06@PDF_PAGE:13)
- SiO2-KH590/SSBR composite shows the lowest tan δ at 0 °C, suggesting suboptimal wet skid resistance. (M06@PDF_PAGE:13)
- SiO2-g-MC/SSBR composite demonstrates a balanced tan δ profile (high at 0 °C, low at 60 °C), making it more suitable for green tire production. (M06@PDF_PAGE:13)
- SiO2/SSBR composite has the lowest tensile strength due to large silica agglomerates acting as stress concentration areas. (M04@PDF_PAGE:15, M03@PDF_PAGE:16)
- Modified silica/SSBR composites show homogeneous dispersion and smaller filler size, resulting in remarkable tensile strength and RI values superior to CB/SSBR. (M03@PDF_PAGE:16, M09@PDF_PAGE:16)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- DMTA tan δ serves only as a proxy for rolling resistance and wet grip, without direct tire test data.
- Static tensile tests were conducted only before aging, lacking comparative data on thermo-oxidative aging degradation.
- Reinforcing index (RI) is an empirical ratio and cannot fully capture reinforcement mechanisms under complex stress states.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:13 | Dynamic mechanical properties of SSBR composites In the tire industry, it is widely accepted that loss factor (Tan δ) value at 0 °C and 60 °C from DMTA measurements can be used to evaluate wet skid resistance and rolling resistance of tire materials, respectively [28]. Figure 9 shows the temperature dependence of Tan δ for SSBR composites, and the Tan δ at 0 °C and the Tan δ at 60 °C were summarized in Table 3. It can be found that CB/SSBR composite had the highest tan δ value at 60 °C among SSBR composites, indicating that CB/SSBR composite was of high rolling resistance. | 4015d509910bd5fda9c77503a371393a457522e0b474f5b22c140b959cc3c9bb |
| PDF_PAGE:14 | Figure 9. Temperature dependence of loss factor (Tan δ) for SSBR composites. Table 3. Tan δ at 0 °C and Tan δ at 60 °C for SSBR composites. Samples Tan δ at 0 °C Tan δ at 60 °C SiO2 0.997 0.065 SiO2-KH590 0.821 0.075 SiO2-KH590/MC 1.075 0.086 SiO2-g-MC 1.033 0.084 CB 1.032 0.105 In addition, the Tg values of SSBR composites were measured with DSC in Figure 10. From the view of the microstructure, the mole content of 1,2-butadiene structure in SSBR 2466 is comparatively high (59.5%), and these SSBR composites do not contain rubber filling oil, thus all the SSBR composites have relatively high the Tg values. However, CB/SSBR or the modified silica/SSBR composites have slight higher Tg values than the neat silica/SSBR composite on the whole due to the relatively high cross-linking densities and strong filler-rubber interfacial in CB/SSBR or the modified silica/SSBR composites. | f40a86e7e4875efd6b6884f9d19d6436566b742170e079da0f5877843ad8baea |
| PDF_PAGE:16 | Table 4. The mechanical properties of SSBR composites before aging. Tensile strength Elongation Sample at break (MPa) (%) SiO2-KH590 19.9±1.0 356±12 2.0±0.09 14.3±0.4 7.2 SiO2-KH590/MC 19.3±0.6 398±15 1.8±0.10 10.7±0.3 5.9 Modulus Modulus at 100% at 300% Reinforcing strain (MPa) strain (MPa) index (RI) SiO2 14.7±1.5 399±23 1.9±0.03 8.4±0.1 4.4 SiO2-g-MC 20.6±1.5 415±18 1.8±0.03 10.9±0.2 6.1 | 4261cb65af349f508919cdf8b740f8f983950f5503d74ec83b1baab244b03909 |
| PDF_PAGE:15 | Static mechanical properties of SSBR composites 4.4.1. Experimental analyses Figure 11 presents the stress-strain curves of SSBR composites, and their mechanical properties were listed in Table 4. The results showed that the tensile strength of SiO2/SSBR composite was the lowest in all SSBR composites. | 23c575e5aebb115e7a9bb2e2e4007f58bb60420ea490b0eff1a287a5d7360e70 |
| PDF_PAGE:6 | Then the fracture surface was coated with a thin layer of gold before observation. Mechanical properties test The static mechanical properties of the SSBR composites were performed on electrical tensile instrument (CMT4104, Shenzhen SANS Testing Machine Co., Ltd., China) at 25 °C with a tensile rate of 500 mm/min, and the measurements of five parallel samples were averaged for each data. Rubber Processing Analysis (RPA) The dynamic rheological properties of the SSBR compounds were tested on a RPA 2000 (Alpha Technologies Co., USA), and the strain amplitude was range from 0.1 to 400% at 1 Hz and 60 °C. | 0bfbcbf31040f0a61ed80d12c9302e8eb8197affa0c570aa2a65b29522f583ce |
| PDF_PAGE:13 | It can be found that CB/SSBR composite had the highest tan δ value at 60 °C among SSBR composites, indicating that CB/SSBR composite was of high rolling resistance. For all silica/SSBR composites, SiO2-KH590/SSBR composite had the lowest Tan δ value at 0 °C, meaning that the wet skid resistance of SiO2-KH590/SSBR composite is not very good. While SiO2-g-MC/SSBR composite showed a good balance between wet skid resistance and rolling resistance because of high Tan δ value at 0 °C and low Tan δ value at 60 °C, which means this composite is more suitable for the production of green tire. | 11f5d4a6cf6c3e56ed5d120d26a32fb379d3fb5d9f838b439ed04a946b5235bf |
| PDF_PAGE:19 | To gain a better understanding of protective mechanism of MC in SSBR matrix from the perspective of energy (see Figure 2), the free energies of dissociation reaction for active hydrogens in MC and SSBR were calculated by QM simulation [56]. The energies of different structures at 298 K were listed in Table 6, and the free energy at 298 K (ΔG298 K) determined by equation (4) were collected in Table 7. | 62a1656dcf90a6b808c466957c6c59b47b37c5abd70b4084fb7d2685e5af2a14 |
| PDF_PAGE:20 | Dissociation position 1 2 3 4 5 6 7 8 9 1The symbol “•” stands for radical. St, 1,4-BD, and 1,2-BD represent styrene unit, 1,4-butadiene unit, and 1,2-butadiene unit in SSBR, respectively. Table 7. The free energy of dissociation position for MC and SSBR at 298 K. ΔG298K (kJ·mol-1) 416.53 349.29 355.31 440.09 411.80 338.37 431.63 452.03 333.05 | 876088aa32ac9542e956263aa6d2d8d0656a4e76956958f67ab86ac6bd3fd714 |
| PDF_PAGE:16 | Some researchers consider that the ratio of the tensile stress at 300% elongation to that at 100% elongation, called reinforcing index (RI), could be used to evaluate the reinforcement ability of filler in rubber matrix [28, 71, 72]. A high RI value means that the filler has high reinforcement effect for rubber matrix. As shown in Table 4, the RI values for all the modified silica/SSBR composites were higher than that of SiO2/SSBR composite and superior to that of CB/SSBR | aa31a51f12fdcab9249192843df2b453dc389da315e53633a5d6d62cf1241c7f |
| PDF_PAGE:6 | Dynamic Mechanical Thermal Analysis (DMTA) The dynamic mechanical thermal properties of the SSBR composites were analyzed by a VA3000 DMTA (01 dB Metravib, France) at 10 Hz in the tension mode with the strain amplitude of 0.1%. The test temperature ranged from -80 to 80 °C with the heating rate 3 °C/min. Thermo-Oxidative accelerated aging test The dumb-bell shaped SSBR composites samples were hung in the air-circulating cabinet oven GT-7017-E (Gotech Testing Machines Co., Ltd., China) at 100 ℃ for 48 h and 120 h. | a2ed7cbb0aecd1cb90f60332b44cc9d100c5a6723a8d05587ad462b2e2f70143 |
| PDF_PAGE:6 | Rubber Processing Analysis (RPA) The dynamic rheological properties of the SSBR compounds were tested on a RPA 2000 (Alpha Technologies Co., USA), and the strain amplitude was range from 0.1 to 400% at 1 Hz and 60 °C. Dynamic Mechanical Thermal Analysis (DMTA) The dynamic mechanical thermal properties of the SSBR composites were analyzed by a VA3000 DMTA (01 dB Metravib, France) at 10 Hz in the tension mode with the strain amplitude of 0.1%. The test temperature ranged from -80 to 80 °C with the heating rate 3 °C/min. | e6464e3971354531e48b02408d10543cb0f22a8e53d5a3e62047ef103360b01e |
| PDF_PAGE:20 | Figure 17. The dissociation positions of SSBR and MC. Table 6. The energies of different structures for MC and SSBR. Structures1 E (Hartree) Gcorr 298 K (kcal·mol-1) Gcorr298 K H• -0.496380 0 0 -0.49638 St -310.578928 76.190 0.121416 -310.457512 St• 1 -309.909491 67.082 0.106902 -309.802589 St• 2 -309.936684 68.088 0.108505 -309.828179 1,4-Bd -157.060268 47.610 0.075871 -156.984397 1,4-Bd• 3 -156.417694 40.737 0.064918 -156.352776 1,4-Bd• 4 -156.3846085 40.222 0.064098 -156.3205105 1,2-Bd -157.0544193 49.106 0.078255 -156.9761643 1,2-Bd• 5 -156.385159 38.979 0.062117 -156.323042 1,2-Bd• 6 -156.416442 41.069 0.065448 -156.350994 1,2-Bd• 7 -156.379501 40.170 0.064015 -156.315486 1,2-Bd• 8 -156.372043 40.383 0.064354 -156.307689 MC -876.200161 123.133 0.196225 -876.003936 MC• 9 -875.561338 113.261 0.180493 -875.380845 ACCEPTED MANUSCRIPT Dissociation position 1 2 3 4 5 6 7 8 9 | de661b4f41d1f1d792c7deb9c2c9d1aad64061a12b3410679f54bb51ab011006 |
