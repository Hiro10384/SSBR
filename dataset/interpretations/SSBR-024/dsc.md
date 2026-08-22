---
sample_id: SSBR-024
interpretation_type: dsc
source_figure: Table III
source_doi: 10.1002/app.48243
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -10.0
    unit: ℃
    source: Table III (DMA)
  thermal_source: DMA measurement
skill_version: '2.0'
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
        onset: null
        midpoint: -10.0
        endpoint: null
        unit: °C
        source: DMA_derived
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
      notes: "Tg derived from DMA measurement (tan δ peak), independent DSC data not provided in the literature"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-024 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been updated to v2.0 format; curve data is pending supplementation.

## 1. Glass Transition

### Numerical Data

| Sample State | Tg (℃) | Source |
|--------------|--------|--------|
| Composite    | -10.0  | Table III (DMA) |

### Measurement Conditions

- **Measurement Method**: DMA (tan δ peak temperature)
- **Frequency**: 10 Hz

### Key Findings

The Tg of the MMP-functionalized SSBR/silica composite is -10.0℃, which is slightly higher than that of the control group (-12.5℃), indicating that functionalization enhances the interaction between polymer segments and the filler.

### Analytical Conclusion

The slight increase in Tg reflects the enhanced interfacial interaction resulting from MMP functionalization; hydrogen bonds formed between ester groups and silica silanol groups restrict the segmental mobility of the polymer.
