---
schema_version: 1
visible_id: Journal-001
internal_id: be3c24ef-7a65-5a77-93c7-5443ec982087
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 6eac26b30729b5db825ec1a2f50618c4bc6c75281c4874c435d8968d2e03c997
full_text_sha256: b6dd6dd0fa2b43f96509d0710a01034da6555a4f55e5850e10874980042dc2f4
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-001 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-001
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study systematically evaluates the mechanical properties of SSBR and co-coagulated N-SSBR filled with nanosilica at varying styrene and vinyl contents. Results indicate that higher vinyl enhances tear strength while higher styrene reduces elongation at break. The co-coagulation process significantly improves filler dispersion, reduces the Payne effect and internal friction, and increases tensile strength, tear strength, and modulus at 300%.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile testing | 25±2°C, ASTM D638, 500 mm/min | M01@PDF_PAGE:3 |
| Hardness testing | Shore A hardness apparatus | M01@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Shore A hardness | - | 56, 56, 57, 57, 56, 56 | - | - | M04@PDF_PAGE:6 |
| Modulus at 300% | - | 3.5, 3.7, 3.9, 4.6, 3.1, 3.7 | MPa | - | M04@PDF_PAGE:6 |
| Tensile strength | - | 9.8, 10.7, 10.3, 11.9, 8.9, 10.3 | MPa | - | M04@PDF_PAGE:6 |
| Elongation at break | - | 535, 522, 538, 489, 472, 455 | % | - | M04@PDF_PAGE:6 |
| Permanent set | - | 6, 4, 6, 4, 6, 6 | % | - | M04@PDF_PAGE:6 |
| Tear strength | - | 20.3, 21.5, 23.7, 25.5, 20.1, 22.2 | - | - | M04@PDF_PAGE:6 |
| Payne effect (ΔG') | N-SSBR/SiO2 vs SSBR/SiO2 | lower | - | N-SSBR/SiO2 lower than SSBR/SiO2 | M09@PDF_PAGE:6 |
| tan δ at 0°C | YK-2-1/YK-2-2 vs YK-1-1/YK-1-2 | higher | - | YK-2 series higher than YK-1 series | M05@PDF_PAGE:5 |
| Internal friction tan δ | YK-3-1/YK-3-2 vs others | higher | - | YK-3 series slightly higher than other series | M07@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Higher styrene content in the YK-3 series restricts macromolecular chain deformation and orientation under tensile stress, resulting in lower elongation at break. (M03@PDF_PAGE:6)
- Higher vinyl content in the YK-2 series enhances chain tear resistance, leading to increased tear strength. (M06@PDF_PAGE:5)
- N-SSBR/SiO2 nanocomposites exhibit higher tensile, tear strength, and modulus at 300% compared to conventional SSBR/SiO2, alongside reduced Payne effect and internal friction. (M10@PDF_PAGE:8)
- Tan δ at 0°C serves as a wet-skid resistance proxy; the YK-2 series shows higher values due to hindered chain relaxation caused by high vinyl content. (M05@PDF_PAGE:5)
- Elevated tan δ in the YK-3 series reflects increased internal friction arising from severe interactions among rigid styrene groups under strain. (M07@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Mechanical properties were tested at a single temperature (25±2°C) and strain rate (500 mm/min), limiting assessment of dynamic or low-temperature performance.
- Tan δ is used as a proxy for wet-skid resistance and internal friction rather than direct tire testing.
- Payne effect evaluation relies on small-strain storage modulus differences, which may not fully capture large-deformation network behavior.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | The mechanical properties of all vulcanizates were measured at (25 6 2)8C according to ASTM D638 with a CMT4104 electrical tensile tester (SANS, Shenzhen, China) at a tensile rate of 500 mm/min. The Shore A hardness of the vulcanizates was meas- ured with a rubber hardness apparatus made by the 4th Chemical Industry Machine Factory (Shanghai, China). | 4f09b110e9c2055223feff741eaf1adc5b15bd8dc10d38b91c30017a196c36ee |
| PDF_PAGE:3 | Transmission electron microscopy (TEM) photo- graphs of the microstructures of organically modi- ﬁed silica-SSBR composites were performed on an H-800-1 transmission electron microscope (Hitachi Corp., Tokyo, Japan), with an acceleration voltage of 200 kV. The mechanical properties of all vulcanizates were measured at (25 6 2)8C according to ASTM D638 with a CMT4104 electrical tensile tester (SANS, Shenzhen, China) at a tensile rate of 500 mm/min. | f9a21b452ae8b9dd415ada14daae847318e8c77ac88f31df8f1847fd75020101 |
| PDF_PAGE:6 | It can be seen from Table II that YK-3-1 and YK-3- 2 have slightly lower elongation at break than other two series of samples. It is possibly because higher styrene content of YK-3 leads to difﬁcult deforma- tion and orientation of its macromolecular chains under tensile stress so that YK-3-1 and YK-3-2 samples are ruptured at lower elongation. | 5c116a581a4bf98ece7e331080a761b9a40959ad30b7936a043ccefb2a262355 |
| PDF_PAGE:6 | Shore A hardness 56 56 57 57 56 56 Modulus at 300%c (MPa) 3.5 3.7 3.9 4.6 3.1 3.7 Tensile strengthd (MPa) 9.8 10.7 10.3 11.9 8.9 10.3 Elongation at breake (%) 535 522 538 489 472 455 Permanent setf (%) 6 4 6 4 6 6 Tear strengthg (KNm21) 20.3 21.5 23.7 25.5 20.1 22.2 | 54b3867daa005e19073d9b0522725e6c8c5c4678721039a28d6552514fdce1b0 |
| PDF_PAGE:5 | From Figure 4, it can be seen that the glass-transi- tion temperature and tan d values at 0 °C (i.e., wet- skid resistance) of YK-2-1 and YK-2-2 are higher than those of corresponding YK-1-1 and YK-1-2, respectively. It is possibly because YK-2 has higher vinyl content than YK-1 so the macromolecular chains are hard to relax. | 47123e71ea0f77874b5cb7f7c944971228797954cfd8fd733c1200a709218d5a |
| PDF_PAGE:5 | The data in Table II shows that, YK-2-1 and YK-2- 2 have relatively higher tear strength than other two series of samples. It is possibly because higher vinyl content of YK-2 leads to increasing chain tear resist- ance so that YK-2-1 and YK-2-2 samples need more strength to be torn. | a7c2c0f664cea00d1f639520ba323ce650a53127b5cf4caaa994272d1ad0d852 |
| PDF_PAGE:7 | Figure 6 also shows that the tan d values (i.e., in- ternal friction loss values) of YK-3-1 and YK-3-2 are slightly higher than the other two series of samples. It is possibly because higher styrene content of YK-3 leads to severe friction among these rigid groups under a certain strain. | c36c7e975a7d88063cfa33bd5d31c451bd4a4cee0594bc99b530c2a55170b62d |
| PDF_PAGE:5 | G0 versus T and tan d versus T curves of four vul- canizates (YK-1-1, YK-1-2, YK-2-1, and YK-2-2) are shown in Figure 4. | 49039b3e94d73d581de48c0aa48e077e0b51460d6bb81d98a7acc23518e8c3ed |
| PDF_PAGE:6 | Figure 5 shows that, compared with SSBR/SiO2 nanocomposites, the DG0 (the difference value between G0 in 0.28 and 100% of the strain) of N- SSBR/SiO2 nanocomposites are lower (i.e., a lower Payne effect).16 Payne effect usually is the measure- ment of the three-dimensional network construction for the ﬁller-ﬁller interaction and polymer-ﬁller interaction. The lower Payne effect manifests the | b6d45f9a8b4e5f0ce5c3e38a63808bc3b95c35f090c93c0476851917c64db5e5 |
| PDF_PAGE:8 | The tensile strength, tear strength, and modulus at 300% of the N-SSBR/SiO2 nanocomposites are all slightly higher than those of SSBR/SiO2 nanocompo- sites. Moreover, the N-SSBR/SiO2 nanocomposites have lower Payne effect and internal friction loss values. | 1f7593e1bd9625e0a1b498cd3a14c8896d9f26ff8d98e546f65a850bf9635f8a |
| PDF_PAGE:4 | Figure 3 G0 T and tan d T curves of crude rubbers and co-coagulated rubbers: (a) YK-1/YK-1-0, (b) YK-2/YK- 2-0, and (c) YK-3/YK-3-0. | d137850452360fb9ea32386846e7962b61b8dbb0fdb7cd3892b95d0533bf6319 |
| PDF_PAGE:5 | Figure 4 G0 T and tan d T curves of SSBR/SiO2 and N-SSBR/SiO2 nanocomposites: (a) YK-1-1/YK-1-2 and (b) YK-2-1/YK-2-2. | d3d16ffd13fb738df9cfd439545fbbcf9860f4d7a93fd99e2da34223f30df884 |
