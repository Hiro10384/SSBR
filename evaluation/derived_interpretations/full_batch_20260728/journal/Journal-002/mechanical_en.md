---
schema_version: 1
visible_id: Journal-002
internal_id: 03feb04f-2a86-5be1-a02d-0fdebcdd88bb
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: ed0f0ec72e7270860851dac1dbe693a3989a96020887e9aaecd36d52ffc99989
full_text_sha256: 61ce7a294d3a309b584ca53cb0a4a4c629481995744a8b80cd6248638577e8d6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-002 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-002
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study investigates stress relaxation of silica-filled solution-polymerized SSBR in the nonlinear viscoelastic region. Results show that the nonlinear shear relaxation modulus decreases with increasing time and strain. Beyond the characteristic separability time, time-strain separability holds, though this time decreases with higher filler loading while the strain dependence of the damping function strengthens. The Payne effect stems from synergy between matrix entanglement networks and filler network breakdown-reformation. Strain amplification from nondeformable particles explains local matrix strain, with hard fillers exerting minimal influence on bulk polymer dynamics.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Strain sweep test | Frequency 1 s⁻¹, strain amplitude γ 0.01–100%, temperature 150°C | M02@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Trend of nonlinear shear relaxation modulus | - | - | - | - | M10@PDF_PAGE:2 |
| Relationship between characteristic separability time k_k and filler concentration | - | - | - | - | M09@PDF_PAGE:5, M12@PDF_PAGE:5 |
| Strain dependence strength of damping function h(γ) | - | - | - | - | M04@PDF_PAGE:1, M09@PDF_PAGE:5, M12@PDF_PAGE:5 |
| Fitted value of effective volume fraction parameter κ for bound rubber | - | 1.17 | - | - | M11@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- Time-strain superposition breaks down at short times, but beyond the characteristic separability time, the nonlinear shear relaxation modulus can be factorized into separate strain- and time-dependent functions. (M08@PDF_PAGE:2, M09@PDF_PAGE:5)
- Synergy between filler network breakdown-reformation and matrix molecular disentanglement enhances the Payne effect and improves mechanical hysteresis at high strains. (M05@PDF_PAGE:2)
- A strain amplification factor related to nondeformable SiO₂ particles accounts for the local strain of the rubbery matrix; hard particles hardly modify polymer dynamics, and h(γ) is exclusively related to local chain deformation. (M07@PDF_PAGE:1, M12@PDF_PAGE:5)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- The study is limited to the nonlinear viscoelastic region (up to 300% strain) and does not cover broader strain ranges or dynamic cyclic loading conditions.
- Breakdown of time-strain separability at short times limits the model's applicability across all time scales.
- The bound rubber parameter κ was obtained through empirical fitting without direct measurement validation of the actual bound rubber volume fraction.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | SSBR (PR1205) with a styrene content of 25% and a glass-transition temperature of 67 C (based on dynamic mechanical analysis measurements taken with a TA Q800 dynamic mechanical analyzer at 5 C/min) was obtained from Chimei Co. Precipitated SiO2 (Ultrasil VN3 GR) with a speciﬁc surface area of 175 m2/g was obtained from Degussa Co. The average particle size of SiO2 was calculated with a statistical Ferret diameter and was found to be about 27 nm.25 3-Octanoylthio-1-propyltriethoxyl silane, provided by Crompton Co., was used as a coupling agent to facilitate ﬁller dispersion. | 5ee28e9d98b09261a47dde97e8c8f7eca3a241f9b015c7223b002d0b015b4abe |
| PDF_PAGE:2 | To ascertain the linear viscoelastic region of the compounds, the strain sweep test was conducted at a frequency of 1 s 1 with the variation of strain amplitude c from 0.01 to 100%. The stress relaxation experiment was performed in the c range of 1–300%. All rheological properties were measured at 150 C, which was much higher than the glass-transition temperature of SSBR. | ca103b1d571b18fc94f38b9a95abff71d8950dbbd9a7893f1746500d5acdae9c |
| PDF_PAGE:2 | Toothed clamps were used to enhance the friction between the metal plate and the polymeric compos- ite melt. To ascertain the linear viscoelastic region of the compounds, the strain sweep test was conducted at a frequency of 1 s 1 with the variation of strain amplitude c from 0.01 to 100%. The stress relaxation experiment was performed in the c range of 1–300%. | aa4ff9be8bb7ef0f99346cfc54e9a7473c22b986bc89c49351352fb3eff9dd73 |
| PDF_PAGE:1 | ABSTRACT: The stress relaxation of silica (SiO2) ﬁlled solution-polymerized styrene–butadiene rubber (SSBR) has been investigated at shear strains located in the nonlinear viscoelastic regions. When the characteristic separability times are exceeded, the nonlinear shear relaxation modulus can be factorized into separate strain- and time-dependent functions. Moreover, the shear strain dependence of the damping function becomes strong with an increase in the SiO2 volume fraction. | 9baa4cfbef504f6fbf45839eb83b00e347781cb068016ba588a81186b572e115 |
| PDF_PAGE:2 | The Payne effect in ﬁlled elastomers refers to the reduction of the dynamic storage modu- lus with increasing strain amplitude above a critical value. It was found that the Payne effect was pri- marily involved in the entanglement network in the rubbery matrix, and the cooperation between the breakdown-reformation of the ﬁller network and the molecular disentanglement of the matrix resulted in an enhancement of the Payne effect and improved the mechanical hysteresis at high strain amplitudes. In this article, we further probe the shear stress relaxation behavior of SiO2-ﬁlled SSBR in the nonlin- ear viscoelastic regions to examine the applicability of the strain ampliﬁcation concept to the relaxation dynamics of ﬁlled rubbers. | ce32324e6441fd7e9d7a883173821291ee363ca2b18623c1f16723bcd434834b |
| PDF_PAGE:1 | In our previous article,24 we used the concept of strain ampliﬁcation to interpret the Payne effect of JournalofAppliedPolymerScience,Vol.112,3569–3574(2009) V C 2009 Wiley Periodicals, Inc. | ab0d8d64e04c2553a230371f8082df29199fe771c189b9babe072d876256dd63 |
| PDF_PAGE:1 | When the characteristic separability times are exceeded, the nonlinear shear relaxation modulus can be factorized into separate strain- and time-dependent functions. Moreover, the shear strain dependence of the damping function becomes strong with an increase in the SiO2 volume fraction. On the other hand, a strain ampliﬁca- tion factor related to nondeformable SiO2 particles can be applied to account for the local strain of the rubbery matrix. | ce99c927b48ab1ecee43ede27b47c985bce6b7f240e664142b3b5dedb63bdc2c |
| PDF_PAGE:2 | 0) is the linear stress relaxation mod- ulus and kk is the separability time. Figure 2 pro- vides the G(t,c) data, which have been shifted vertically to be superposed on the reference curve at the smallest value of c (1%) located in the linear viscoelastic region. There is a breakdown of time– strain superpositioning at short times. | cb8d8b0d21f7a0bb14dec92f81e513c46087d70daf5033daf182afd4fe367d8b |
| PDF_PAGE:5 | The stress relaxation behavior of SiO2 ﬁlled SSBR compounds has been studied in the nonlinear visco- elastic regions. The time–strain separability of the relaxation modulus beyond kk has been veriﬁed in the medium time region. kk decreases with increases in the ﬁller concentration, and the strain dependence of h(c) become stronger with increasing /. | 218392fa074c90abb442ddbd31f48d58a702475f59f5f279f0a6e0b0d4ec7ff0 |
| PDF_PAGE:2 | Figure 1 shows the nonlinear shear relaxation modu- lus [G(t,c)] at various c values for the compounds with various ﬁller concentrations. It is clear that G(t,c) decreases with increasing time t and c. The nonlinear relaxation of homopolymers generally obeys the principle of time–strain factorability, and h(c) can be determined by the vertical shifting of G(t,c) in the long relaxation time region:26,27 | d9a5dcc006813ed49a80882750442dccfeb0600bf1567970569910bcedb162f3 |
| PDF_PAGE:5 | Here, the parameter k takes into account the effec- tive volume fraction for the particles surrounded by bound rubber. Moreover, eq. (4) can be applied to ﬁt A(/) in Figure 5, and the satisfactory ﬁtting result with k ¼ 1.17 is presented as a solid curve. | 17a08ed83d4428db74237ad1f0af102af9451d97ac0df27933ac928b04bfb164 |
| PDF_PAGE:5 | kk decreases with increases in the ﬁller concentration, and the strain dependence of h(c) become stronger with increasing /. The strain ampliﬁcation effect can also be applied to demon- strate the effect of the SiO2 ﬁller on the nonlinear stress relaxation behavior, and this implies that the presence of the hard particles can hardly modify the dynamics of the polymer. On the other hand, h(c) of the ﬁlled compound is exclusively related to local deformation of polymer chains. | bae621f25576248dbdf163e126c55148da225e49cb28460a68db7a0160d0a05f |
