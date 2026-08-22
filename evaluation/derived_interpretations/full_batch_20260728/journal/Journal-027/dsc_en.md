---
schema_version: 1
visible_id: Journal-027
internal_id: 01d321a9-a9e1-5ede-a132-53e1e87b1ab6
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: e79d393228cf9e93a90c0bcfa17c1362b3a79ae1de762d83aa250b62b79b2a75
full_text_sha256: d192942ed4b4da1668301dea03a4ba13dac7c5a700eed7ea972d42e6bb123380
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-027 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-027
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Synchronous thermal analysis (TGA-DSC) demonstrates that amino groups on PPD-GO scavenge free radicals generated during thermal-oxidative degradation. This shifts the maximum degradation rate temperature of the primary rubber chain breakdown stage upward by approximately 10 °C and markedly reduces the exothermic peak intensity, thereby substantially improving the composite's thermo-oxidative stability.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Thermogravimetric-differential scanning calorimetry (TGA-DSC) | NETZSCH STA449F3 Jupiter instrument, heating rate 10 °C/min, 40 °C to 800 °C, oxygen/air atmosphere | D01@PDF_PAGE:4, D02@PDF_PAGE:7, D05@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Maximum degradation rate temperature (primary stage) | SSBR/PPD-GO | - | °C | 10 °C higher than SSBR | D02@PDF_PAGE:7 |
| Exothermic peak intensity during degradation | SSBR vs SSBR/PPD-GO | - | - | More pronounced for SSBR than SSBR/PPD-GO | D02@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Amino groups on the PPD-GO surface scavenge free radicals produced during thermal-oxidative degradation, delaying the primary breakdown of rubber chains, evidenced by shifted degradation onset and reduced exothermic effects. (D02@PDF_PAGE:7)
- Incorporation of PPD-GO significantly enhances the thermo-oxidative stability of SSBR composites. (D03@PDF_PAGE:1, D04@PDF_PAGE:1)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- Testing was conducted under pure oxygen/air atmosphere, which may differ from complex real-world service environments.
- Analysis focuses exclusively on thermal degradation kinetics; glass transition temperatures (Tg) were not extracted or reported from the DSC curves.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | Tensile test was conducted on a MTS CMT 6104 universal tensile testing machine (MTS Systems (China) Co., Ltd., Shanghai, China) according to the standard of GB/ t528‐2009. The samples were cut into a dumbbell shape with thickness of 2 mm, width of 6 mm and the middle standard length of 25 mm. Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) was carried out on a NETZSCH STA449F3 Jupiter instrument (NETZSCH, Bavaria, Germany) with the heating rate of 10 °C /min from 40 °C to 800 °C. | 7b5f60f29c1b6a912c845528e736b5a31ab2b7643684877bdd829c1973d444f8 |
| PDF_PAGE:7 | tensile strength (Mpa) after aging 6.3 ± 0.3 elongation at before aging 301 ± 19 break (%) after aging 194 ± 26 3.3 The Thermal Properties of SSBR Composites Table 3. Mechanical properties SSBR composites before and after aging Sample SSBR PPD-GO1 PPD-GO2 PPD-GO3 PPD-GO4 PPD-GO5 before aging 16.6 ± 0.3 17.6 ± 0.2 18.6 ± 0.4 20.3 ± 0.4 21.5 ± 0.5 18.3 ±0.4 7.3 ± 0.4 7.6 ± 0.5 6.6 ± 0.3 7.5 ± 0.5 7.9 ± 0.3 375 ± 18 364 ± 14 350 ± 5 319 ± 2 384 ± 20 225 ± 4 193 ± 13 181 ± 8 166 ± 2 224 ± 23 The synchronous thermal analysis of SSBR composites was tested under oxygen atmosphere. The content of PPD‐GO was 4 phr. In Figure 6a, the TGA curve of SSBR composites was mainly divided into two stages. The first stage was from 200 °C to 440 °C, which mainly attributed to the primary degradation of rubber chains. The second stage was from 440 °C to 600 °C，which attributed to the further degradation of rubber and thermal oxidation degradation of carbon black. In the first stage, the temperature corresponding to the maximum degradation rate of SSBR/PPD‐GO was 10 °C higher than that of SSBR. This is because some of the free radicals generated in the thermal oxygen degradation process were captured by the amino group on PPD‐GO [6]. Figure 6b showed the DSC curve of SSBR/PPD‐GO. The exothermic peak of SSBR in the whole degradation process was more obvious than that of SSBR/PPD‐GO, indicating that the PPD‐GO effectively slowed down the thermal oxygen degradation of SSBR. | 69e1218e7db9488e527f5b66f17da13184ff66993b928c7ed85e8a66fd1269cd |
| PDF_PAGE:1 | Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. The dynamic mechanical analysis (DMA) of SSBR composites showed that the mechanical loss factor (tanδ) peak moved to high temperature with the content of PPD‐GO. | c83276edfbf23b7a8634d6aaa6128b4a2e56291d54c6d1981ed2231fe2b39fff |
| PDF_PAGE:1 | The structure of modified GO (PPD‐GO) was characterized by Fourier transform infrared spectroscopy (FTIR), X‐ray diffraction (XRD) and Raman spectroscopy. Mechanical tests showed that the mechanical properties of SSBR before and after aging were improved by adding PPD‐GO. The results of thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) indicated that SSBR/PPD‐GO obtained good thermo‐oxidative stability. | cb89a8bda9bcdab250260645f46f5cda00accd7c4c1de1ba41218253130a22ef |
| PDF_PAGE:7 | Thermogravimetric‐differential scanning calorimeter synchronization analysis (TGA‐DSC) curves of SSBR and SSBR/PPD‐GO under air atmosphere. (a) The TGA curve; (b) The DSC curve. | 52f70d07df85cf5317d996b4a9f84377d5865ff5d4dd8ca0ec1db28691f09fcd |
