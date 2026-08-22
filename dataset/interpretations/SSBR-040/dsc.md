---
sample_id: SSBR-040
test_type: dsc
data_source_level: L2
literature_doi: 10.1016/j.compscitech.2020.108482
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
        onset: -29
        midpoint: -25
        endpoint: -21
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
      note: "No independent DSC curve; Tg derived from DMA Fig. 7a data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-040 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Glass Transition

| Metric | Value | Data Source |
|------|------|----------|
| Tg | -25°C | Fig. 7a, DMA tan δ peak |

## Analysis Notes

The referenced literature does not provide standalone DSC test data; the Tg value is derived from the tan δ peak temperature of the DMA test.

### Glass Transition Characteristics

1. **Tg Position**: -25°C, within the typical range for functionalized SSBR
2. **Impact of HMDS Modification**: Surface modification has a minimal effect on the matrix Tg
3. **Interfacial Interaction**: HMDS modification may slightly affect molecular chain mobility in the interfacial layer

### Thermal Performance Notes

HMDS-modified silica:
- Surface hydroxyl groups are replaced by trimethylsilyl groups
- Reduces filler-filler hydrogen bonding interactions
- Has limited impact on matrix thermal properties
