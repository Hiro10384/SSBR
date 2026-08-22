---
schema_version: 1
visible_id: Journal-027
internal_id: 01d321a9-a9e1-5ede-a132-53e1e87b1ab6
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: e79d393228cf9e93a90c0bcfa17c1362b3a79ae1de762d83aa250b62b79b2a75
full_text_sha256: d192942ed4b4da1668301dea03a4ba13dac7c5a700eed7ea972d42e6bb123380
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-027 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-027
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Incorporating organic amine-modified graphene oxide (PPD-GO) significantly enhances the tensile strength, elongation at break, and thermo-oxidative aging resistance of SSBR composites. A loading of 4 phr yields optimal improvements, while higher contents induce filler agglomeration. Dynamic mechanical analysis reveals increased tanδ at 0 °C (improving wet-skid resistance) and decreased tanδ at 60 °C (reducing rolling loss), alongside a high-temperature shift of the mechanical loss peak.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile test | MTS CMT 6104 universal tensile testing machine, GB/T528-2009 standard, dumbbell-shaped samples, 2 mm thickness, 6 mm width, 25 mm gauge length | M06@PDF_PAGE:4 |
| Dynamic mechanical analysis (DMA) | TA Q800 apparatus, heating rate 3 °C/min, −80 °C to 60 °C, amplitude 15 μm, frequency 1 Hz, sample size 60×12.8×2 mm | M05@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength (before aging) | SSBR/PPD-GO4 | 21.5 | MPa | 29.5% higher than SSBR | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| Elongation at break (before aging) | SSBR/PPD-GO4 | 350 | % | 16.7% higher than SSBR | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| Tensile strength (after aging) | SSBR/PPD-GO4 | - | MPa | ~1.3 MPa higher than SSBR | M01@PDF_PAGE:6, M03@PDF_PAGE:9 |
| Elongation at break (after aging) | SSBR/PPD-GO4 | - | % | Almost equivalent to SSBR | M01@PDF_PAGE:6 |
| tanδ value at 0 °C | SSBR/PPD-GO1 | 0.153 | - | 5.5% increase over SSBR | M04@PDF_PAGE:8 |
| tanδ value trend at 60 °C | - | - | - | Decreased with increasing PPD-GO content | M04@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- PPD-GO exhibits optimal reinforcement at 4 phr; increasing to 5 phr induces filler agglomeration, causing mechanical property degradation. (M01@PDF_PAGE:6, M03@PDF_PAGE:9)
- As a proxy for tire performance, the increased tanδ at 0 °C and decreased tanδ at 60 °C collectively indicate that PPD-GO effectively improves wet-skid resistance while reducing rolling loss. (M02@PDF_PAGE:8, M04@PDF_PAGE:8, M08@PDF_PAGE:1)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Optimal performance is restricted to a 4 phr loading; higher contents induce agglomeration.
- tanδ serves as a proxy for tire performance without direct tire testing validation.
- Thermo-oxidative aging was evaluated under a single condition (90 °C, 96 h).
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | Tensile tests were conducted to evaluate the mechanical properties of SSBR composites. It can be seen from Figure 5 (a) and Table 3 that SSBR/PPD‐GO composites had better mechanical properties than SSBR without PPD. In particular, the tensile strength and the elongation at break of SSBR/PPD‐GO4 were 21.5 MPa and 350%, respectively. When the amount of PPD‐GO reached 5 phr, the mechanical properties of SSBR/PPD‐GO decreased to the values comparable to those for SSBR. This is due to the fact that PPD‐GO agglomerated in the SSBR matrix when the amount of PPD‐GO increased, resulting in a decrease in mechanical properties. In order to investigate the effect of PPD‐GO on the thermo‐oxidative aging resistance, SSBR composites were selected to conduct the thermal‐oxygen aging test at 90 °C for 96 h. After thermal oxygen aging, mechanical properties of rubber will change significantly. In Figure 5(b) and table 3, the elongation at break of SSBR/PPD‐GO composites was almost equivalent to that of SSBR, which showed a slight trend of increasing first and decreasing later. The tensile strength of SSBR/PPD‐GO composites was about 1.3 MPa higher. It was indicated that PPD‐GO can not only significantly improve the mechanical properties of SSBR, but also effectively enhance the aging resistance of SSBR. | b4807dffb29a4bdd130e32c6e82cc81a360888e890977dc1f0c851645dc34dc3 |
| PDF_PAGE:8 | The tanδ value at 0 °C and 60 °C was the indicator for evaluation of high performance rubber tire materials [44]. It can be considered that the larger the tanδ value at 0 °C, the better wet‐skid resistance, and the smaller the tanδ value at 60 °C, the less the rolling loss. As shown in Table 4, the tanδ value of SSBR/PPD‐GO composites at 0 °C was increased. | b50d60391c3e93791163be2fb03c2b98b1d6024f837179fae216f1bc02dc76da |
| PDF_PAGE:9 | PPD‐GO can be considered the good particle to increase the mechanical properties and aging resistance of SSBR. When the content of PPD‐GO was 4 phr, the tensile strength and elongation at break were 21.5 MPa and 350% respectively, which were 29.5% and 16.7% higher than those of SSBR. After aging, the mechanical properties of SSBR/PPD‐GO composites were also better than that of SSBR, in which the tensile strength was about 1.3 MPa higher. | 3449b27dcc73a410ad91cf90cfa975d5fb846ac001106f43988606ab29e06e83 |
| PDF_PAGE:8 | As shown in Table 4, the tanδ value of SSBR/PPD‐GO composites at 0 °C was increased. The tanδ value of SSBR/PPD‐GO1 was 0.153, an increase of 5.5% over that of SSBR. At 60 °C, the tanδ value of SSBR/PPD‐GO composites was decreased with the content of PPD‐GO. | a453684eb4f1becab06548406278106f22148eed9f8ec354cde68441f12334f5 |
| PDF_PAGE:4 | Materials 2020, 13, 1025 4 of 11 Dynamic mechanical analysis (DMA) was carried out on a TA Q800 apparatus (TA Instruments, New Castle, DE, USA) with heating rate of 3 °C/min from −80 °C to 60 °C. The amplitude was 15 μm, and the frequency was 1 Hz. The size of the sample was 60 mm long, 12.8 mm wide and 2 mm thick. Figure 2. Fourier transform infrared (FTIR) spectra of PPD, GO and PPD‐GO Table 2. The FTIR bands assignments | 549b60e2ac10852385f59257d4f2e6f8b38c58a9b8a96c4d3c33365eb985695f |
| PDF_PAGE:4 | Tensile test was conducted on a MTS CMT 6104 universal tensile testing machine (MTS Systems (China) Co., Ltd., Shanghai, China) according to the standard of GB/ t528‐2009. The samples were cut into a dumbbell shape with thickness of 2 mm, width of 6 mm and the middle standard length of 25 mm. Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) was carried out on a NETZSCH STA449F3 Jupiter instrument (NETZSCH, Bavaria, Germany) with the heating rate of 10 °C /min from 40 °C to 800 °C. | 7b5f60f29c1b6a912c845528e736b5a31ab2b7643684877bdd829c1973d444f8 |
| PDF_PAGE:2 | The wet‐skid resistance of the composites increased, and the rolling loss decreased by about 10% when GO was added with a volume fraction of 0.6%. Chengpeng Li [19] modified natural rubber with graphene and found that the tensile strength of natural rubber increased by 9% when the addition of graphene accounted for only 0.07% of the volume fraction. Song [20] found that the thermal conductivity of styrene‐butadiene rubber composites increased by about 20% when the addition amount of graphene was only 5% of the mass fraction, which far exceeding that of carbon black and other fillers of the same amount. | 64c24383231f4f8f861d7745f489d28d2cc41a69a9cf7b62e1d1875636eb132a |
| PDF_PAGE:1 | The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. The tanδ values of SSBR composites showed that it had a good effect on improving the wet‐skid resistance and reducing the rolling loss of SSBR by adjusting the content of PPD‐GO. In particular, with the addition of 4 phr GO, SSBR was effectively improved in mechanical properties, aging resistance, wet‐skid resistance and low rolling loss. | 7d47b8c197a272208f0082f3d34ff1e20c23b60d0babd46e70fe798cabb49335 |
| PDF_PAGE:10 | Polymer 2008, 49, 5276–5283. Morphology and mechanical properties of rubber toughened amorphous polyamide/mmt nanocomposites. Macromolecules 2009, 43, 615–624. | 8b6577f8c49288e0196cd46fc3e6288ff4e5ebe05a6c2aa3e7e1b0c25d15693a |
| PDF_PAGE:11 | 2016, 74, 1–13. Why tanδ of poly (butyl acrylate) and poly (ethyl acrylate) with little double bonds are becoming asymmetric? Polymer 2014, 55, 4720–4727. | 3bd65d10500fbd2b672a555035aa802d09a614800f1831f5e7d123bd7c51da31 |
| PDF_PAGE:11 | Polymer 2014, 55, 4720–4727. Softening dynamics of polymer blends and composites investigated by differentia spectra of dynamic mechanical analysis. 2017, 37, 2504–2509. | be93b20977f199d278811a0c21fd6c2dc6cf31c08995c10ecd1e5bf05948ba2a |
| PDF_PAGE:1 | Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. | c83276edfbf23b7a8634d6aaa6128b4a2e56291d54c6d1981ed2231fe2b39fff |
