---
schema_version: 1
visible_id: Journal-036
internal_id: ffe8a73f-8228-57bc-a64d-87f44954a8f6
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 4b4b90a1204ea5f8fd761d7d5795f7a03f3bbeeb1aad52e11b1f86f7d1e741bc
full_text_sha256: 2d637db39c10384c1e087f6c844fdee4f920f335182e1ee6d561db7441dd1b9d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-036 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-036
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Dynamic mechanical thermal analysis, tensile testing, dynamic rheology, and heat build-up experiments evaluated the mechanical and dynamic properties of rGO-g-SiO2/SSBR composites. The composite with 1.5% filler loading exhibited optimal comprehensive static and dynamic mechanical characteristics, showing significantly enhanced tensile strength, reinforcing index, and glassy storage modulus, alongside increased loss factor at 0°C and decreased loss factor at 60°C with reduced heat build-up. Strong interfacial interactions and optimized filler dispersion weakened the filler network, restricting molecular chain motion and lowering dynamic hysteresis loss.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic Mechanical Thermal Analysis (DMTA) | Temperature sweep (glassy to rubbery region) | M05@PDF_PAGE:8, M07@PDF_PAGE:9 |
| Uniaxial Tensile Testing | Measure tensile strength and elongation at break | M03@PDF_PAGE:8, M04@PDF_PAGE:8, M12@PDF_PAGE:9 |
| Dynamic Rheological Testing | Strain sweep to evaluate Payne effect and elasticity modulus (G0) | M09@PDF_PAGE:8 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Loss factor (tan δ) change at 0°C | 1.5%-rGO-g-SiO2/SSBR | +119.7% / +118.2% | % | Compared with rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR | M01@PDF_PAGE:9, M07@PDF_PAGE:9 |
| Reinforcing Index (RI) change | 1.5%-rGO-g-SiO2/SSBR | +168.7% / +138.4% | % | Compared with rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR | M02@PDF_PAGE:8, M04@PDF_PAGE:8 |
| Tensile strength change | 1.5%-rGO-g-SiO2/SSBR | +150.4% / +133.9% | % | Compared with rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR | M03@PDF_PAGE:8, M06@PDF_PAGE:8 |
| Storage modulus (E0) in glassy region | 1.5%-rGO-g-SiO2/SSBR | Highest | - | Higher than rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR | M05@PDF_PAGE:8 |
| Elasticity modulus (G0) trend | Various SSBR composites | Decreases significantly | - | Decreases at critical strain (Payne effect) | M09@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Strong interfacial interactions restrict molecular chain motion, shifting the glass transition toward higher temperatures and increasing the tan δ value at 0°C, serving as a proxy for improved wet skid resistance. (M07@PDF_PAGE:9)
- Improved filler dispersion and a weaker filler-filler network reduce stress concentration regions and dynamic hysteresis loss at 60°C, thereby enhancing rolling resistance performance and lowering heat build-up. (M06@PDF_PAGE:8, M07@PDF_PAGE:9, M08@PDF_PAGE:9, M11@PDF_PAGE:11)
- Enhanced reinforcing efficiency and static mechanical properties stem from increased filler-polymer interactional area and optimized filler loading at 1.5%. (M03@PDF_PAGE:8, M04@PDF_PAGE:8, M10@PDF_PAGE:11)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tan δ values are used as proxies for wet skid resistance and rolling resistance rather than direct tire performance tests.
- Specific quantitative data for Ebinding, FFV, and RPA measurements are referenced in supplementary materials but not explicitly provided in the main text.
- Molecular dynamics (MSD) simulation predictions are cited to support experimental observations but lack detailed numerical correlation in the provided evidence.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | In fact, it is well known that the loss factor (tan δ) values at 0 and 60°C can be used to separately evaluate the wet skid resistance and rolling resistance of tire rub- ber materials.[34] The higher value at 0°C and the lower value at 60°C for tan δ represents a better performance for wet-skid resistance and rolling resistance, which are the key factors for manufacturing rubber tires. Here, 1.5%-rGO-g-SiO2/SSBR shows promising data, with the loss factor increasing by 119.7% and 118.2% at 0°C and decreasing by 21.9% and 20.0% at 60°C, respectively, com- pared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, as shown in Figure 9B,D. | ccb787d07365992429dacd8b1b678254196054af0c2bf30e4e069adf5c6a3586 |
| PDF_PAGE:8 | The reinforcing index[6] (RI, modulus at 100% divided by the modulus at 300%) was used to directly reflect the reinforcing ability of the fillers in the rubber matrix, and the results are shown in Figure 8C. Similarly, the RI for rGO-g-SiO2/SSBR is higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. Additionally, the RI for 1.5%- rGO-g-SiO2/SSBR is determined to be 168.7% and 138.4% higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, respectively. | 4633407357dddb1a41e7c8f749b176c5f3f1d481b2a9a67005d5c4c8af5fa96c |
| PDF_PAGE:8 | As shown in Figure 8B, the tensile strength of x-rGO-g-SiO2/SSBR is enhanced due to the improvement in dispersion and the increase in the interactional area between the fillers and polymer. The tensile strength results are also in agreement with the Ebinding and FFV data given in Table S1. Especially for 1.5%-rGO-g-SiO2/ SSBR, the tensile strength is separately increased by 150.4% and 133.9% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. | eb4c8756d500d6a9597cfb8bbeb449dbad2a72b9c856a92b13776d93ac75abad |
| PDF_PAGE:8 | Additionally, the RI for 1.5%- rGO-g-SiO2/SSBR is determined to be 168.7% and 138.4% higher than that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, respectively. The tensile strength and RI results indicate that rGO-g-SiO2 improves the reinforcing effi- ciency of fillers and increases the mechanical properties. Among the SSBR composites, the 1.5%-rGO-g-SiO2/SSBR possesses the optimal static mechanical properties. | 53febf4e352b8ccf4c6ae5968256fc41e857671853db82c6131f98de05a949ce |
| PDF_PAGE:8 | The influence of different fillers on the dynamic mechanical properties of the rGO/SiO2/SSBR, rGO-T/ SiO2-K/SSBR and x-rGO-g-SiO2/SSBR was studied by dynamic mechanical thermal analysis (DMTA). As shown in Figure 9A,C, the storage modulus (E0) decreases with increasing temperature since the molecular chains turn from a glassy state into a rubbery state. The move- ment of molecular chains is highly restricted on the filler surface, which has an intensified effect on the dynamic behavior.[33] The E0 for x-rGO-g-SiO2/SSBR shows a higher value than that for rGO/SiO2/SSBR and rGO-T/ SiO2-K/SSBR in the glassy region, and the highest E0 is obtained for 1.5%-rGO-g-SiO2/SSBR. | 7b6f525ebca73dc9eb9a94f5a25cbb951b2c53662039724bb647739231b8329d |
| PDF_PAGE:8 | The tensile strength results are also in agreement with the Ebinding and FFV data given in Table S1. Especially for 1.5%-rGO-g-SiO2/ SSBR, the tensile strength is separately increased by 150.4% and 133.9% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/SSBR. On the one hand, rGO-g-SiO2 improves the dispersion of fillers in the SSBR matrix and a weaker filler-filler network is obtained, as characterized by RPA, which reduces the regions of stress concentration. | b0f8b4af572d1bb8e6a29a16b4c6c3838b49a0e1d22b572f5360a718806cecee |
| PDF_PAGE:9 | Here, 1.5%-rGO-g-SiO2/SSBR shows promising data, with the loss factor increasing by 119.7% and 118.2% at 0°C and decreasing by 21.9% and 20.0% at 60°C, respectively, com- pared with that for rGO/SiO2/SSBR and rGO-T/SiO2-K/ SSBR, as shown in Figure 9B,D. These results can be explained by the strong interfacial interaction limiting the movement of molecular chains that promotes the glass transition temperature toward a higher tempera- ture, which increases the value of tan δ at 0°C.[35] Mean- while, the positive dispersion of rGO-g-SiO2 in the SSBR matrix prevents the aggregation of rGO and SiO2, which reduces the dynamic hysteresis loss at 60°C.[23] The activ- ity of the molecular chains verifies the prediction based on the MSD in Data S4.3. | 58e66398a928b02c5f1771fc02d1ec9acc7d5da5445899fe907076bf640ebe1d |
| PDF_PAGE:9 | As a proof of the concept, the interfacial interaction and the dynamic mechanical properties of rubber com- posites were also investigated by a heat build-up experi- ment, in which heat is mainly generated by filler-filler friction.[36] As shown in Figure 10A, the x-rGO-g-SiO2/ SSBR shows a lower heat build-up. The heat build-up for 1.5%-rGO-g-SiO2/SSBR is decreased by 28.9% and 19.7% compared with that for rGO/SiO2/SSBR and rGO-T/SiO2- K/SSBR, respectively. | f1f08cce8e2ef66188f5ae3a841c7e224c92caa67e433aeaaffb00fa40c6c77c |
| PDF_PAGE:8 | Figure 7 shows the dynamic rheological properties of var- ious SSBR composites, which were applied to examine the filler-filler network in the SSBR matrix. The value of the elasticity modulus (G0) significantly decreases when the strain reaches a certain value. This phenomenon is called the “Payne effect,” which is due to the destruction of the filler-filler network and the release of trapped and caged molecular chains.[32] | 25628d1a4bf6aaac70c390edc3a10c99f2141fcb210d1c299b233d3ff582e8e2 |
| PDF_PAGE:11 | Furthermore, the 1.5%-rGO-g-SiO2/ SSBR composite shows optimal comprehensive proper- ties. The tensile strength and thermal conductivity of 1.5%-rGO-g-SiO2/SSBR are enhanced by 168.7% and 114.0%, respectively. This composite also shows better wet-skid resistance, wear resistance and thermal con- ductivity properties. | 1699d006fdaa93a594da351fe5a8b61feddfc776954bbf78a9facc66eac853c9 |
| PDF_PAGE:11 | These results are attributed to a diminished filler-filler network and stronger filler-rubber interfacial interaction in rGO-g- SiO2/SSBR, which is consistent with the MD simula- tion predictions. Furthermore, the 1.5%-rGO-g-SiO2/ SSBR composite shows optimal comprehensive proper- ties. The tensile strength and thermal conductivity of 1.5%-rGO-g-SiO2/SSBR are enhanced by 168.7% and 114.0%, respectively. | 9fae31f47258c7f7b1c074958b0734a3aee333c08f5cf26367d88768f9beb07b |
| PDF_PAGE:9 | FIGURE 8 (A) Stress–strain curves for solution polymerized styrene butadiene rubber (SSBR) composites; (B) tensile strength and elongation at break for SSBR composites; (C) modulus and RI for SSBR composites | a2370a8e6d771cafb408ed01b17ac57a22abfa0693305bd1eb866d8fdac33791 |
