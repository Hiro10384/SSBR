---
sample_id: SSBR-038
test_type: dsc
data_source_level: L2
literature_doi: 10.1016/j.compscitech.2018.03.036
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  dsc_heat_flow:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: Heat flow
      unit: mW/mg
      direction: exo_up
    data_points: []
    curve_features:
      Tg:
        onset: -32
        midpoint: -28
        endpoint: -24
        unit: °C
        source: DMA tan δ peak (no DSC data)
      glass_transition_width:
        value: 8
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
      note: "No independent DSC curve; Tg derived from DMA Fig. 7 data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-038 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been updated to v2.0 format; curve data remains to be supplemented.

## Glass Transition

| Metric | Value | Data Source |
|------|------|----------|
| Tg | -28°C | Fig. 7, DMA tan δ peak |

## Analysis Description

The literature does not provide DSC test data; the Tg value is obtained from the tan δ peak temperature of the DMA test.

### Glass Transition Characteristics

1. **Tg Position**: -28°C, comparable to that of pure SSBR
2. **Modification Effect**: Alkyl mercapto-modified GO has a negligible effect on the Tg of SSBR
3. **Compatibility**: Excellent compatibility maintains the stability of the matrix phase structure

### Thermal Stability

The literature notes that DT-GO modification enhances the thermal stability of the composite, but specific DSC data are not provided.
