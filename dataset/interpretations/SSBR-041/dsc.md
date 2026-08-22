---
sample_id: SSBR-041
test_type: dsc
data_source_level: L2
literature_doi: 10.1016/j.matdes.2018.05.048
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
        onset: -36
        midpoint: -32
        endpoint: -28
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
      note: "No independent DSC curve; Tg derived from DMA Fig. 8 data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-041 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Glass Transition

| Parameter | Value | Data Source |
|------|------|----------|
| Tg | -32°C | Fig. 8, DMA tan δ peak |

## Analysis Notes

The referenced literature does not provide standalone DSC test data; the Tg value is derived from the tan δ peak temperature of the DMA test.

### Glass Transition Characteristics

1. **Tg Position**: -32°C, relatively low
2. **Antioxidant Effect**: Antioxidant functionalization has minimal impact on the matrix Tg
3. **Plasticizing Effect**: A slight plasticizing effect may be present

### Thermal Stability

Antioxidant-functionalized silica provides additional thermal stability protection:
- The antioxidant is covalently bonded to the filler surface and will not migrate
- Provides long-term anti-aging protection
- TGA tests indicate improved thermal stability
