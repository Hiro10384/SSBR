---
schema_version: 1
visible_id: Patent-011
internal_id: ac83ddfe-3bf9-5264-be85-89e0a006b185
library: patent
document_type: patent
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 06833a37910bcc47d98075048a8c6ff653f7025ae911bd7d409fd651bfef4acb
full_text_sha256: 6448e504934fce9e0783f6f45eee3bad978a744e71c69f2c49a2eaae2c14a6a2
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 1
---
# Patent-011 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-011
- **Library:** patent
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Differential scanning calorimetry (DSC) is referenced to define the melting point of a crystalline polymer component, corresponding to the temperature of peak heat absorption in the melting curve. The patent states that maintaining the melting point at 140°C or lower (more preferably 135°C or lower) achieves sufficient low hysteresis loss and wet grip properties.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential Scanning Calorimetry (DSC) | Record melting curve and determine peak heat absorption temperature | D01@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Preferred upper limit for melting point | - | 140 | °C | Patent recommended range | D01@PDF_PAGE:7 |
| More preferred upper limit for melting point | - | 135 | °C | Patent recommended range | D01@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- The DSC-measured melting peak is utilized as a processing target to tune crystalline polymer thermal behavior; lower melting points are claimed to facilitate reduced dynamic hysteresis and enhanced wet traction. (D01@PDF_PAGE:7)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- Only patent-recommended melting point thresholds are listed without actual sample DSC measured values or complete thermograms
- DSC is solely used to define melting point parameters and does not report glass transition temperature (Tg) or other thermal transitions
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | The melting point is preferably 140°C or lower, more preferably 135°C or lower, since such a melting point achieves sufficient low hysteresis loss property and wet grip property of the resultant crosslinked product. The melting point of the crystalline polymer corresponds to a temperature at which the amount of heat absorbed by crystal melting peaks in a melting curve obtained by means of a differential scanning calorimeter (DSC) . [0038] The weight average molecular weight (Mw) of the crystalline polymer (in terms of polystyrene) determined by GPC is preferably 3.0 3 104 to 1.0 3 106, more preferably 5.0 3 104 to 8.0 3 105, still more preferably 7.0 3 104 to 5.0 3 105, since such a value achieves a good balance between the hardness of the resultant crosslinked product and the processability of the rubber composition. | 7aaeb8977acddc5febeffc0eee84b12ef2060dcff5a2abd227b62a15cf33a834 |
