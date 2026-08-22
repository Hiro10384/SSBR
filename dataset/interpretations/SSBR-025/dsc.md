---
sample_id: SSBR-025
interpretation_type: dsc
source_figure: Table 3
source_doi: 10.1002/app.48696
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -8.5
    unit: ℃
    source: Table 3 (DMA)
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
        midpoint: -8.5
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
# SSBR-025 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## 1. Glass Transition

### Numerical Data

| Sample State | Tg (℃) | Source |
|---------|--------|------|
| Composite | -8.5 | Table 3 (DMA) |

### Measurement Conditions

- **Measurement Method**: DMA (tan δ peak temperature)
- **Frequency**: 10 Hz

### Key Findings

The Tg of the DMPA-functionalized SSBR/silica composite is -8.5℃, which is higher than that of the blank group, indicating:
- The formation of silane covalent bonds enhances interfacial bonding
- Polymer chain segment motion is more strongly restricted
- Interfacial layer thickness increases

### Analytical Conclusion

The increase in Tg reflects the strong interfacial interaction brought by the DMPA bifunctional groups (silane + amino), which restricts the mobility of polymer chain segments, consistent with the trend of increased bound rubber content.
