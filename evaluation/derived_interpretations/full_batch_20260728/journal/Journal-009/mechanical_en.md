---
schema_version: 1
visible_id: Journal-009
internal_id: 6c019fc8-3b3b-583a-aaa9-26fcfc21513a
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 8fd2eeb939553bde43789d839f880076064fd79a9d731a8fe4d779f115758a44
full_text_sha256: 856b2575564a392c6b5c39c03ab99761ec5f4cad00dabe38fcf8869aff20e60d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-009 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-009
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Covalent grafting of DPES groups onto the SBDR matrix significantly improves carbon black dispersion and interfacial interaction. With increasing DPES content, tensile strength, elongation at break, and bound rubber content rise simultaneously while the Payne effect diminishes. Dynamic mechanical analysis indicates synergistic optimization of wet skid resistance and rolling resistance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile and tear property testing | CMT 4104 electrical tensile instrument, following ISO 37-2005 and ISO 34/1-1994 protocols | M03@PDF_PAGE:5 |
| Dynamic mechanical thermal analysis | VA 3000 dynamic mechanical thermal analyzer, tension mode, rectangular specimen (12mm×12mm×1mm), temperature range −80 °C to 80 °C, heating rate 3 °C/min, frequency 1 Hz | M03@PDF_PAGE:5 |
| Strain-sweep experiments | Rubber Process Analyzer 2000 rheometer at 60 °C and 1 Hz in a strain range from 0.28% to 400% | M05@PDF_PAGE:5, M03@PDF_PAGE:5 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Minimum torque / Maximum torque | CB/SBDR–0 | 20.4 / 45.7 | Nm | Baseline sample | M01@PDF_PAGE:15 |
| Minimum torque / Maximum torque | CB/SBDR–2 | 21.1 / 54.5 | Nm | Contains 1.9 wt% DPES | M01@PDF_PAGE:15, M08@PDF_PAGE:16 |
| Minimum torque / Maximum torque | CB/SBDR–5 | 22.1 / 57.3 | Nm | Contains 5.1 wt% DPES | M01@PDF_PAGE:15 |
| Bound rubber content | CB/SBDR-0 | 13.5 | wt % | Baseline | M06@PDF_PAGE:12, M07@PDF_PAGE:12 |
| Bound rubber content | CB/SBDR-2 | 19.1 | wt % | Contains 1.9 wt% DPES | M06@PDF_PAGE:12, M07@PDF_PAGE:12, M08@PDF_PAGE:16 |
| Bound rubber content | CB/SBDR-5 | 26.9 | wt % | Contains 5.1 wt% DPES | M06@PDF_PAGE:12, M07@PDF_PAGE:12, M01@PDF_PAGE:15 |
| Tensile strength / Elongation at break increase | CB/SBDR-5 vs SBDR-0 | 43.8 / 11.6 | % | Significant increase compared to SBDR-0 | M02@PDF_PAGE:15, M04@PDF_PAGE:15 |
| Loss factor at 0 °C | SBDR vulcanizates | - | - | Increases with an increase in DPES content | M08@PDF_PAGE:16, M10@PDF_PAGE:16 |
| Decrease in loss factor at 60 °C | SBDR-2 / SBDR-5 | 18.3 / 30.8 | % | 1.9 wt% and 5.1 wt% DPES led to decreases in tanδ | M08@PDF_PAGE:16, M09@PDF_PAGE:16 |
| Payne effect indicator (G∞'–G0') | CB/SBDR vulcanizates | - | - | Decreased with increasing DPES content | M12@PDF_PAGE:15 |

## Evidence-Bounded Professional Interpretation

- Enhancements in tensile strength and elongation at break can be ascribed to strong covalent interactions between CB and the SBDR matrix and wide dispersion of CB particles, leading to excellent stress transfer. (M01@PDF_PAGE:15, M04@PDF_PAGE:15)
- A higher loss factor at 0 °C serves as a proxy for wet skid resistance, indicating that functionalization by introducing DPES groups along the backbone improves wet skid resistance. (M08@PDF_PAGE:16, M10@PDF_PAGE:16)
- Lower values of the loss factor at 60 °C serve as a proxy for lowered rolling resistance, attributed to strengthened interaction between CB and the DPES-functionalized rubber matrix as a result of covalent bond formation. (M08@PDF_PAGE:16, M09@PDF_PAGE:16)
- Decreased (G∞'–G0') indicates wider dispersion of CB; higher DPES content leads to more covalent bonds at the interface, causing breakage of CB aggregates, increased distance between particles, and reduced particle interaction. (M12@PDF_PAGE:15)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- The loss factor (tan δ) is used as a proxy for wet skid resistance and rolling resistance rather than direct tire testing.
- Tensile strength and elongation at break are reported only as percentage increases relative to the baseline, without absolute values.
- Full mechanical datasets are referenced in supplementary tables S3-S5 and Figures 10-12, which are not included in the provided source text.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:15 | Samples Minimum torque Maximum torque (Nm) (Nm) CB/SBDR–0 20.4 45.7 25.3 13.1 CB/SBDR–2 21.1 54.5 33.4 9.1 CB/SBDR–5 22.1 57.3 35.2 7.1 3.5 Mechanical properties of CB/SBDR vulcanizates TABLE 3. Vulcanization characteristics of CB in different SBDR compounds Torque difference Optimum cure time (Nm) t90 (min) The mechanical properties of CB/SBDR vulcanizates with different DPES contents are summarized in Table S4, and the representative stress–strain curves are illustrated in Figure 11. We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. The enhancements in tensile strength and elongation at break can be ascribed to the strong covalent interactions between CB and the SBDR matrix and the wide dispersion of CB particles, leading to excellent stress transfer | b6bd07cf094611a57480e7ed992e26b2078cdaaa58f3bb7deebc3c9625f2d772 |
| PDF_PAGE:15 | The mechanical properties of CB/SBDR vulcanizates with different DPES contents are summarized in Table S4, and the representative stress–strain curves are illustrated in Figure 11. We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. | 16517b8f78e3c1b06882fa48c7053d35e0a2b9ef1de1689a05fdb3a46600bc7b |
| PDF_PAGE:5 | Tensile and tear properties were determined using a CMT 4104 electrical tensile instrument (Shenzhen SANS Test Machine Co., Ltd., Shenzhen, China) by following the ISO 37-2005 and ISO 34/1-1994 protocols, respectively. Dynamic mechanical thermal analysis was conducted using a VA 3000 dynamic mechanical thermal analyzer (01 dB-Metravib Co., France)by using a rectangular specimen (12mm×12mm×1mm) and operating the analyzer in tension mode. The test temperatures ranged from −80 °C to 80 °C and the heating rate was 3 °C/min−1at a frequency of 1Hz. | 593a107b350eec8b3ddae0f8572e8ace90013efb22a6d7fd2e926b5c6a783dbd |
| PDF_PAGE:15 | We observed that the tensile strength and elongation at break of the vulcanizates increased simultaneously with increasing DPES content. For example, 5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of 43.8% and 11.6%, respectively, compared with the SBDR-0 vulcanizate. The enhancements in tensile strength and elongation at break can be ascribed to the strong covalent interactions between CB and the SBDR matrix and the wide dispersion of CB particles, leading to excellent stress transfer | 733a6dd22cc08e84b0882efea4a57b19b438af044c35ada66524e50d34e5469e |
| PDF_PAGE:5 | Contents of bound rubber were determined by extraction of unbound free rubbers with toluene for 5 days and drying in a vacuum at 60 °C in an oven to maintain a constant weight. Weights of the samples before and after the extraction were measured and the bound rubber contents were calculated.33 Strain-sweep experiments were performed with a Rubber Process Analyzer 2000 rheometer (Alpha Technologies, USA) at 60 °C and1 Hz in a strain range from 0.28% to 400%. The cure characteristics of the CB/SBDR compounds were studied by a MR-C3 rotorless rheometer (Beijing Ruida Chenyu Instrument Co., China) at 150 °C and a test frequency of 1.67 Hz. | 5b31de1cc5fde2bd079f24bf0f5626b287ebb13a3c2d1c90f8663a8dcc5aaa99 |
| PDF_PAGE:12 | Additionally, the bound rubber contents in CB/SBDR-0, CB/SBDR-2 and CB/SBDR-5 compounds were 13.5 wt %, 19.1 wt % and 26.9%, respectively. The bound rubber content increased dramatically with increasing DPES content in SBDR. This was in accordance with expectation based on the strong covalent bond mechanism presented above. | e5d8e8e67ad4e996bd360ff481cf1c91a3b380e3aa0bf0ab4508b69b3e24011c |
| PDF_PAGE:12 | On the basis of these results, we concluded that the SBDR was successfully grafted onto the surface of CB with covalent bonds. Additionally, the bound rubber contents in CB/SBDR-0, CB/SBDR-2 and CB/SBDR-5 compounds were 13.5 wt %, 19.1 wt % and 26.9%, respectively. The bound rubber content increased dramatically with increasing DPES content in SBDR. | ae802474119daf07add5d9b3c172018bcc7260b5a0ecf58d4d33ba1b380a9a40 |
| PDF_PAGE:16 | Figure 12 shows that the value of the loss factor at 0 °C for SBDR vulcanizates increased with an increase in DPES content, indicating that the functionalization of a rubber matrix by introducing DPES groups along its backbone improves wet skid resistance. The values of the loss factor at 60 °C for SBDR-2 and SBDR-5 vulcanizates were lower than that of SBDR-0, suggesting lowered rolling resistance. For example, 1.9 wt % and 5.1 wt % DPES in SBDR led to 18.3% and 30.8% decreases in the value of tanδ at 60 °C, respectively (Table S5). | e9a414c534156f5cf0a4c057ffa55e95be4fbdff73879391e61949aa3094d9b5 |
| PDF_PAGE:16 | The values of the loss factor at 60 °C for SBDR-2 and SBDR-5 vulcanizates were lower than that of SBDR-0, suggesting lowered rolling resistance. For example, 1.9 wt % and 5.1 wt % DPES in SBDR led to 18.3% and 30.8% decreases in the value of tanδ at 60 °C, respectively (Table S5). This observation can be attributed to the strengthened interaction between CB and the DPES-functionalized rubber matrix as a result of the formation of covalent bonds. | 11915322bb42e7b7a0319e662bdbf7be9efb1286aee83a45791b3c690fa2f110 |
| PDF_PAGE:16 | contents are shown in Figure 12. The loss factor, tanδ , at 0 °C and 60 °C is particularly relevant to the design of the tread rubber of green tires from the standpoints of safety and fuel consumption.40-43 A higher loss factor at 0 °C and lower loss factor at 60 °C impart higher wet skid resistance and lower rolling resistance, respectively. Figure 12 shows that the value of the loss factor at 0 °C for SBDR vulcanizates increased with an increase in DPES content, indicating that the functionalization of a rubber matrix by introducing DPES groups along its backbone improves wet skid resistance. | 640404eb2042ba92a31dc0ea59dbb96e0e26fd97bc06c34847d6ebc484486e2f |
| PDF_PAGE:5 | Transmission electron microscopy (TEM) for ultramicrotomed samples was conducted on a Tecnai G2 20 S-Twin electron microscope (FEICompany, USA) operated at an accelerating voltage of 200 kV. Small-angle X-ray scattering (SAXS) measurement was performed at various distances by using a Xeuss 2.0 and employing Cu Kα radiation from a PW 1830 X-ray generator (Philips Healthcare, USA). Contents of bound rubber were determined by extraction of unbound free rubbers with toluene for 5 days and drying in a vacuum at 60 °C in an oven to maintain a constant weight. | cdce002f6f7d646f36b219f2c7f1309f596b1e817e4fb2ddc4de09fe6b26f47c |
| PDF_PAGE:15 | Page 14 of 20 The strain amplitude dependence of the storage modulus (G’) of CB/SBDR vulcanizates with different DPES contents is shown in Figure 10. G’ was nonlinear and decreased with strain. A high plateau value G0’was observed at lower strain amplitudes and a low plateau value G∞’ was observed at higher strain amplitudes in every sample. (G∞’–G0’) is generally used to characterize the contributions of filler networks to the elastic modulus, commonly known as the Payne effect.38 The values of (G∞’–G0’), as shown in Table S3, decreased with increasing DPES content, indicating that a wider dispersion of CB in the SBDR matrix was obtained by increasing the content of DPES in the rubber matrix.38 We offer an explanation for this phenomenon: a higher DPES content leads to a higher number of covalent bonds at the interface, which causes the breakage of CB aggregates. The distance between CB particles is then increased and the interaction between CB particles is reduced, leading to a lower Payne effect. By analyzing the results of TEM, SAXS, and rubber process analysis, we concluded that the enhanced CB–rubber interaction and improved CB dispersion in SBDR vulcanized composites can be attributed to the DPES groups along the polymer backbones. TABLE 3. Vulcanization characteristics of CB in different SBDR compounds | ff280e7beeb27ced92f77fca28649ce93d4804523dca5f67c339b35f89757a7c |
