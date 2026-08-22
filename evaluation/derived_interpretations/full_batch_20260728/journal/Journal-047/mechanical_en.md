---
schema_version: 1
visible_id: Journal-047
internal_id: e06d21f5-170f-5d4d-8a12-3bc5e2422d4a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 93a43862fd785170ab929422a6dfccdb9812d5786496b2313ca75ec50bc281a5
full_text_sha256: 4ef272becc1512b73e9113d27a7039e025ab1b6f22a3a16c2a81c9d43c054835
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-047 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-047
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Incorporation of a UPy hydrogen-bonded network significantly enhances tensile strength and elongation at break while inducing a low-temperature secondary loss peak in dynamic mechanical spectra, improving chain-friction energy dissipation and low-frequency acoustic damping potential.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Universal material testing machine tensile test | GB/T 528–2008 standard, 1 kN force sensor, tensile rate 500 mm/min, testing temperature 23±2 °C, specimen effective length 25 mm, width 6 mm | M04@PDF_PAGE:4, M12@PDF_PAGE:4 |
| Dynamic mechanical analysis (DMA) | Record main and secondary loss peak tanδmax, characteristic temperature ranges, and corresponding Tg for SBR, HSBR, and UPy-functionalized variants | M02@PDF_PAGE:7, M05@PDF_PAGE:6, M06@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Main loss peak tanδmax | SBR | 0.6287 | - | Baseline control | M02@PDF_PAGE:7 |
| Main loss peak tanδmax | HSBR | 0.8622 | - | Elevated after hydroxyl modification | M02@PDF_PAGE:7 |
| Main loss peak tanδmax | SBR-UPy-1 | 0.7885 | - | 1 mol% UPy content | M02@PDF_PAGE:7 |
| Main loss peak tanδmax | SBR-UPy-2 | 0.8073 | - | 2 mol% UPy content | M02@PDF_PAGE:7 |
| Main loss peak tanδmax | SBR-UPy-3 | 0.9479 | - | 3 mol% UPy content | M02@PDF_PAGE:7 |
| Secondary loss peak tanδmax | SBR-UPy-1 | 0.1220 | - | 1 mol% UPy content | M02@PDF_PAGE:7 |
| Secondary loss peak tanδmax | SBR-UPy-2 | 0.0931 | - | 2 mol% UPy content | M02@PDF_PAGE:7 |
| Secondary loss peak tanδmax | SBR-UPy-3 | 0.0766 | - | 3 mol% UPy content | M02@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- UPy groups self-assemble into a non-covalent network via quadruple hydrogen bonds, restricting chain motion and elevating main loss peak Tg and tanδmax; the secondary loss peak originates from side-chain network motion, showing negative correlation between tanδmax/Tg and UPy content, indicating increased flexibility from long HMDI aliphatic spacers at higher loadings. (M02@PDF_PAGE:7, M06@PDF_PAGE:7, M08@PDF_PAGE:1)
- Storage modulus peaks at 1 mol% UPy, indicating optimal dynamic stiffness via moderate hydrogen bonding; the secondary relaxation peak responds sensitively to low-frequency acoustic waves in the low-temperature region, serving as a proxy indicator for acoustic damping. (M06@PDF_PAGE:7, M08@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- DMA frequency sweep range is limited; temperature-frequency conversion relies on theoretical models such as the Cohen-Turnbull viscosity equation, lacking direct wide-frequency measurement coverage
- tanδ serves only as a proxy for acoustic attenuation and internal friction, without direct bench testing validation for tire rolling resistance or wet grip
- Hardness remains unchanged due to constant styrene content, limiting synchronous optimization assessment across full mechanical property dimensions
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | As a result, the tensile strength and elongation at break of the SBR are enhanced. At a UPy content of 3 mol%, the tensile strength reaches 17.2 MPa, and the elongation at break increases to 515 %. These results indicate that the incorporation of UPy hydrogen-bonding units effectively enhances the mechanical properties of SBR, simultaneously improving both tensile strength and elongation at break. | 3281d0abada6439ae4fe0c6daf3a2a8408b828c6d0eb1d726b3d8a026a6a680e |
| PDF_PAGE:7 | Table 4 Dynamic mechanical parameters of SBR, HSBR and SBR-UPy. Sample Main loss peak tanδmax Secondary loss peak tanδmax Temperature range/oC Main loss peak Tg/oC Secondary loss peak Tg/oC SBR 0.6287 – 45.7 −1.68 – HSBR 0.8622 – 39.9 −1.62 – SBR- 0.7885 0.1220 39.7 10.2 −32.1 UPy- 1 SBR- 0.8073 0.0931 39.8 6.88 −36.3 UPy- 2 SBR- 0.9479 0.0766 39.6 3.18 −42.25 UPy- 3 | 2a724b1b55b35305803be0c8703e19e7d645f9e59a3764b7dacac194751c27fb |
| PDF_PAGE:6 | Meanwhile, as the elongation at break increases, the stress experienced by the sample before fracture gradually rises, resulting in an upward trend in tensile strength. As a result, the tensile strength and elongation at break of the SBR are enhanced. At a UPy content of 3 mol%, the tensile strength reaches 17.2 MPa, and the elongation at break increases to 515 %. | e180485089432cdbfcaaadf0eaa60e3f8426130b71c387e998e7c4807978d397 |
| PDF_PAGE:4 | The mechanical properties of the samples were measured using the AG-20KNG universal materials testing machine manufactured by Shi­ madzu Corporation, Japan. The force sensor selected for the materials testing machine is 1 kN. According to the national standard GB/T 528–2008, the tensile rate is set at 500 mm/min, and the testing tem­ perature is maintained at 23±2 ◦C. | d8d12297c0959bebdbecf7da50f6b47c1ca37932bb16aafa3f6c9705bcfde435 |
| PDF_PAGE:6 | As shown in Fig. 5a, the hardness of SBR did not change significantly after the introduction of hydroxyl groups and UPy-NCO. This is pri­ marily because the hardness of SBR is mainly influenced by the rigid benzene rings, and the styrene content in SBR remained unchanged before and after functionalization. Fig. 5b–d indicate that the 100 % modulus, tensile strength, and elongation at break of functionalized SBR Since SBR has a relatively high loss factor, it can enhance the overall sound absorption performance of the material [61]. Therefore, the dy­ namic viscoelastic properties of SBR, HSBR, and SBR-UPy were inves­ tigated in this study. Fig. 6a presents the tanδ-T curves of SBR, HSBR, and SBR-UPy, and the dynamic mechanical properties data are sum­ marized in Table 4. As shown in Fig. 6a, after introducing the UPy hydrogen bonding system into SBR, a secondary loss peak appears in the low-temperature | 2b3f22ed8fcdffd0897968d57b9abdc5719c9a503d664910d979c32c3cc1e862 |
| PDF_PAGE:7 | 6c shows that the introduction of the hydrogen-bonded crosslinking network enhances the storage modulus of SBR, reaching its highest value when the UPy content is 1 mol%. Given the challenge of measuring dynamic mechanical properties across a wide frequency range and the inherent frequency-dependent nature of acoustic performance, the temperature-frequency conversion of dy­ namic mechanical spectra is essential. By converting the temperature- dependent spectra of dynamic mechanical properties into frequency- dependent spectra, the dynamic mechanical curves shift toward the lower temperature region as the frequency decreases, indicating a translational relationship among the dynamic mechanical curves at different frequencies, as shown in Fig. | 93fd751837b3f95b10cf4ecaf0487062c9e4c4f2e87ce747465ae4839448dc60 |
| PDF_PAGE:10 | butadiene rubber/acrylic rubber blends to improve mechanical, dynamic mechanical, and swelling behavior for oil sealing applications, Polym. 29 (2021) S959–S968, https://doi.org/10.1177/09673911211031351. | 57f3e6932d567dda6f39ad280efb948df0a345aa2202f612c5f6c5a08705b160 |
| PDF_PAGE:1 | The experimental results demonstrated that the introduced non- covalent network significantly improved the mechanical properties of SBR, exhibiting 18.7 % and 32.4 % im­ provements in tensile strength and elongation at break, respectively, relative to the control sample. Enhanced chain interactions elevated the tanδmax value by 41.2 % and the glass transition temperature (Tg) by 8.3 ◦C. The secondary dissipation peak generated by the non-covalent network exhibited superior responsiveness to low- frequency acoustic stimulation, achieving maximum acoustic attenuation coefficients exceeding 0.7 in the 0.4–3 kHz range and 0.9 in the 3–7 kHz range. | 6314479bf85ae40e51e8bd13d352cb984b3feecab9eb42e923911b06ea58c35a |
| PDF_PAGE:1 | By constructing a non-covalent network using 2-ureido-4[1H]-pyrimidinone (UPy) monomers and integrating it into hydroxyl- modified solution-polymerized SBR, a dual-network rubber material containing both covalent and non- covalent bonds was successfully synthesized. The experimental results demonstrated that the introduced non- covalent network significantly improved the mechanical properties of SBR, exhibiting 18.7 % and 32.4 % im­ provements in tensile strength and elongation at break, respectively, relative to the control sample. Enhanced chain interactions elevated the tanδmax value by 41.2 % and the glass transition temperature (Tg) by 8.3 ◦C. | 1778cfe68c19084de1ccc7a810e6ccc60d459b1ec3dc791a0c6f657d3899a671 |
| PDF_PAGE:7 | Given the challenge of measuring dynamic mechanical properties across a wide frequency range and the inherent frequency-dependent nature of acoustic performance, the temperature-frequency conversion of dy­ namic mechanical spectra is essential. By converting the temperature- dependent spectra of dynamic mechanical properties into frequency- dependent spectra, the dynamic mechanical curves shift toward the lower temperature region as the frequency decreases, indicating a translational relationship among the dynamic mechanical curves at different frequencies, as shown in Fig. Based on the viscosity equa­ tion proposed by Cohen and Turnbull (Equation (1)) and the Newtonian viscous fluid equation (Equation (2)), the relationship between tem­ perature and frequency can be derived as follows (Equation (3)) [62]: | edb16054de549b0c322a13e292fbae3b8e1890479cc800b38ec6f4f3722510d9 |
| PDF_PAGE:8 | Where ωs is the reference value determined by Ts. Therefore, when ω1 and ω2 are determined, T1-T2 becomes a constant, and the dynamic mechanical temperature spectrum at ω2 can be obtained by shifting the temperature spectrum at ω1 to the left or right. Furthermore, the general relationship between temperature and frequency for the material can be derived from Equations (3) and (4) as follows (Equation (5)): | 0544cdffbc86167a78492043a09eb94f744a4e7985106c87205c7105a92e9660 |
| PDF_PAGE:4 | According to the national standard GB/T 528–2008, the tensile rate is set at 500 mm/min, and the testing tem­ perature is maintained at 23±2 ◦C. The effective length of the specimen is 25 mm, with a width of 6 mm. | b20de21785e3508881f0132675479eb141975e9993fb0a7d037005d9daf06630 |
