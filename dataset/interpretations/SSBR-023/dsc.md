---
sample_id: SSBR-023
interpretation_type: dsc
source_figure: Table VII
source_doi: 10.1002/app.46653
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -7.3
    unit: ℃
    source: Table VII (DMA)
  thermal_source: DMA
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
        midpoint: -7.3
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
      notes: "Tg is derived from DMA measurements rather than DSC; pure DSC data is not provided in the literature"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-023 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format, and curve data is pending addition.

## Sample Information

- **Functionalization Agent**: 3-MPA (3-mercaptopropionic acid)
- **Core Functional Group**: Carboxyl (-COOH)
- **Grafting Process**: Solid-state in situ grafting

## Glass Transition

### Numerical Data

| Sample State | Tg (℃) | Source |
|---------|--------|------|
| Composite (DMA) | -7.3 | Table VII |

*Note: Pure polymer Tg data is not provided in this literature.*

### Key Findings

The Tg measured by DMA is -7.3℃, which falls within the typical range for SSBR composites.

### Analytical Conclusion

The Tg value reflects the impact of 3-MPA grafting on polymer chain segment mobility. Hydrogen bonding between the carboxyl functional groups and silica may cause a slight increase in Tg.
