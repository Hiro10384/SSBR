---
schema_version: 1
visible_id: Patent-012
internal_id: 1380566d-80ac-54ee-ba06-7628dad10237
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 489636abbb985198ad90402c2658a12f621987b3271292824f4df757291aa5c4
full_text_sha256: 83d14ab47f66c589a2f52150d77b9278bc724befd90a51fcb5f890f3b2b7b8a6
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 7
---
# Patent-012 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-012
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The patent describes viscoelastic, cure, and tensile properties of rubber compositions (Sample 1 and Sample 2). Testing covers storage modulus, tan delta, torque changes, and cure times at specific frequencies, strains, and temperatures, characterized per ASTM D412, DIN 53539, and oscillating disc rheometry. Results indicate differences in modulus, scorch/cure times, and tensile parameters between control and invention samples, with resin addition linked to compatibility and viscoelastic optimization.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile & Elongation Test | Ring sample test based on ASTM D412 or equivalent; cured 10 minutes at 170°C | M03@PDF_PAGE:2, M01@PDF_PAGE:9 |
| Tear Resistance Test | ASTM D4393 variant: 2.5 cm sample width, 5 mm clear Mylar plastic film window inserted; measures interfacial adhesion (N/mm) between co-cured same-material layers | M02@PDF_PAGE:10, M06@PDF_PAGE:10 |
| Strebler Tear Strength Test | According to DIN 53539 or equivalent | M05@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile strength | Viscoelastic/Properties1 | 19.83/20.29 | MPa | Explicit source-table values | M01@PDF_PAGE:9 |
| Elongation at break | Viscoelastic/Properties1/G | 485/610/30 | % | Explicit source-table values | M01@PDF_PAGE:9 |
| Storage Modulus G' (0.83Hz, 100°C, 15% strain) | Sample 1 / Sample 2 | 0.205 / 0.231 | MPa | Invention higher than Control | M01@PDF_PAGE:9 |
| Storage Modulus G' (1Hz, 100°C, 1% strain) | Sample 1 / Sample 2 | 1.723 / 1.295 | MPa | Control higher than Invention | M01@PDF_PAGE:9 |
| Storage Modulus G' (1Hz, 100°C, 50% strain) | Sample 1 / Sample 2 | 0.798 / 0.669 | MPa | Control higher than Invention | M01@PDF_PAGE:9 |
| Tan delta (1Hz, 100°C, 10% strain) | Sample 1 / Sample 2 | 0.100 / 0.098 | - | Control slightly higher than Invention | M01@PDF_PAGE:9 |
| Delta Torque | Sample 1 / Sample 2 | 16.87 / 11.94 | dN-m | Control higher than Invention | M01@PDF_PAGE:9 |
| Scorch Time T25 | Sample 1 / Sample 2 | 2.3 / 3.39 | min | Control faster than Invention | M01@PDF_PAGE:9 |
| Cure Time T90 | Sample 1 / Sample 2 | 6.92 / 11.11 | min | Control faster than Invention | M01@PDF_PAGE:9 |
| 300% Modulus | Sample 1 / Sample 2 | 10.67 / 7.18 | MPa | Control higher than Invention | M01@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- The presence of styrene/alphamethylstyrene resin combined with specific molecular weight characteristics is considered beneficial for viscoelastic properties such as complex modulus, storage modulus, loss modulus, and tan delta, with the degree of compatibility directly determining composition nature. (M04@PDF_PAGE:5)
- Properties including complex modulus, storage modulus, loss modulus, tan delta, and loss compliance are generally well understood in the art and evaluated across varying temperature/frequency/strain conditions. (M07@PDF_PAGE:6)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- The patent lacks filler particle size, dispersion state, or microstructural data
- Tan delta serves only as a high-temperature rolling resistance proxy without direct tire road test validation
- Cure conditions (170°C/10 min) may differ from some industrial standard protocols
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | 15 Table 2 Sample 1 2 Viscoelastic Properties1 G’ (0.83Hz, 100 C, 15% strain), MPa 0.205 0.231 G’ (1 Hz, 100 C, 1% strain), MPa 1.723 1.295 G’ (1 Hz, 100 C, 50% strain), MPa 0.798 0.669 Tan delta (1 Hz, 100 C, 10% strain) 0.100 0.098 20 Cure Properties2 (60 minutes at 150 C) Delta Torque, dN-m 16.87 11.94 T25, min 2.3 3.39 T90, min 6.92 11.11 25 Tensile Properties (Cured 10 minutes at 170 C) 300% Modulus, MPa 10.67 7.18 Tensile Strength, MPa 19.83 20.29 Elongation at Break, % 485 610 30 | 9d8d6d7e80560100bb4d02fe8d889d2e0377e2fcfbfe447e283cb3c1ae7ccc23 |
| PDF_PAGE:10 | A typical cure curve obtained on an oscillating disc rheometer is shown on Page 555 of the 1990 edition of The Vanderbilt Rubber Handbook. 3The tear resistance property (tear strength) determination is conducted for peel adhesion of a sample to another sample of the same material. A description may be found in ASTM D4393 except that a sample width of 2.5 cm is used and a clear Mylar plastic film window of a 5 mm width is inserted between the two test samples. | 95409ae78a20fedcb862a0feff6d99c2e319ce8a56eecc0474b5b7f57465d723 |
| PDF_PAGE:2 | [0010] Tensile strength and/or elongation at break have been determined by a ring sample test based on ASTM D412 or equivalent, percentages are percentages of elongation, respectively strain; tensile strength is stress at break; elon- gation is elongation at break in percent. | 94e2104c59895e022bc49f27bc6de6d09db0394ceb8b0e041b32b0e22da575c3 |
| PDF_PAGE:5 | It is considered that, in one aspect, its glass transition temperature (Tg) characteristic combined with its molecular weight (Mn) and molecular weight distribution (Mw/Mn) provides a suitable compatibility of the resin in the rubber composition, the degree of compatibility being directly related to the nature of the rubber composition. [0051] The presence of the styrene/alphamethylstyrene resin with a rubber blend which contains the presence of the styrene-butadiene elastomer is considered herein to be beneficial because of observed viscoelastic properties of the tread rubber composition such as complex and storage modulus, loss modulus tan.delta and loss compliance at different | 619b2898aa44788877ae35bd9d1eeeac4f21634fc69f4ddde3826ce80d046300 |
| PDF_PAGE:2 | tensile strength is stress at break; elon- gation is elongation at break in percent. [0011] The Strebler tear strength test is according to DIN 53539 or equivalent. | 53546a7f8ce08558bffe9b608cf179720c844d23bcaa17e268eca25999685d5c |
| PDF_PAGE:10 | 3The tear resistance property (tear strength) determination is conducted for peel adhesion of a sample to another sample of the same material. A description may be found in ASTM D4393 except that a sample width of 2.5 cm is used and a clear Mylar plastic film window of a 5 mm width is inserted between the two test samples. It is an interfacial adhesion measurement (pulling force expressed in N/mm units) between two layers of the same tested compound which have been co-cured together with the Mylar film window there between. | 090768d894589be079c74105ffc59ed4897823880b18c2eb8b444097f5a40e11 |
| PDF_PAGE:6 | temperature/frequency/strain as hereinafter generally described. [0052] The properties of complex and storage modulus, loss modulus, tan.delta and loss compliance are understood to be generally well known to those having skill in such art. | 36d02fdba3fcc0fbb3ba8132248eac67022f1534f535bdcfac77e13935ca5f0a |
