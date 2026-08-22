---
sample_id: SSBR-023
interpretation_type: mechanical
source_figure: Table VII, Fig. 9
source_doi: 10.1002/app.46653
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- dma
data:
  tg_dma:
    value: -7.3
    unit: ℃
    source: Table VII
  tan_delta_0c:
    value: 0.9059
    unit: '-'
    source: Table VII
  tan_delta_60c:
    value: 0.0734
    unit: '-'
    source: Table VII
  performance_balance_factor:
    value: 12.34
    unit: '-'
    source: Calculated value
  bound_rubber:
    value: 67.1
    unit: '%'
    source: Table VII
skill_version: '2.0'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: not_available
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: not_available
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: not_available
        confidence: null
      elongation_at_break:
        value: null
        unit: '%'
        source: not_available
        confidence: null
    validation:
      known_points: []
      overall_quality: poor
      notes: "Static tensile data not provided in the literature; only DMA dynamic mechanical data available."
    metadata:
      point_count: 0
      x_range: [0, 0]
      y_range: [0, 0]
      avg_confidence: 0
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: Dimensionless
    data_points:
      - {x: -60, y: 0.10, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.20, confidence: 0.60, source: "L3"}
      - {x: -40, y: 0.40, confidence: 0.60, source: "L3"}
      - {x: -30, y: 0.65, confidence: 0.60, source: "L3"}
      - {x: -20, y: 0.82, confidence: 0.60, source: "L3"}
      - {x: -15, y: 0.88, confidence: 0.60, source: "L3"}
      - {x: -10, y: 0.92, confidence: 0.65, source: "L3"}
      - {x: -7.3, y: 0.94, confidence: 0.70, source: "L3"}
      - {x: -5, y: 0.92, confidence: 0.65, source: "L3"}
      - {x: 0, y: 0.9059, confidence: 0.95, source: "L1"}
      - {x: 10, y: 0.65, confidence: 0.60, source: "L3"}
      - {x: 20, y: 0.42, confidence: 0.60, source: "L3"}
      - {x: 30, y: 0.28, confidence: 0.60, source: "L3"}
      - {x: 40, y: 0.18, confidence: 0.60, source: "L3"}
      - {x: 50, y: 0.12, confidence: 0.60, source: "L3"}
      - {x: 60, y: 0.0734, confidence: 0.95, source: "L1"}
      - {x: 70, y: 0.055, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 0.9059
        unit: '-'
        source: Table VII
        confidence: 0.95
      tan_delta_60C:
        value: 0.0734
        unit: '-'
        source: Table VII
        confidence: 0.95
      tan_delta_max:
        value: 0.94
        unit: '-'
        source: L3 estimated
        confidence: 0.70
      Tg:
        value: -7.3
        unit: °C
        method: peak
        source: Table VII
        confidence: 0.95
    validation:
      known_points:
        - temperature: 0
          tan_delta_expected: 0.9059
          tan_delta_estimated: 0.9059
          deviation_percent: 0.0
        - temperature: 60
          tan_delta_expected: 0.0734
          tan_delta_estimated: 0.0734
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 70]
      y_range: [0.055, 0.94]
      avg_confidence: 0.68
---
# SSBR-023 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Sample Information

- **Functionalization Reagent**: 3-MPA (3-mercaptopropionic acid)
- **Core Functional Group**: Carboxyl (-COOH)
- **Grafting Process**: Solid-state in situ grafting
- **Grafting Ratio**: 2.6 mol%

## Dynamic Mechanical Properties (DMA Temperature Scan)

### Numerical Data

| Indicator | Value | Unit | Description |
|-----------|-------|------|-------------|
| Tg (DMA) | -7.3 | ℃ | Peak temperature of tan δ |
| tan δ (0℃) | 0.9059 | - | Wet grip indicator |
| tan δ (60℃) | 0.0734 | - | Rolling resistance indicator |
| Performance balance factor | 12.34 | - | tan δ(0℃) / tan δ(60℃) |
| Bound rubber content | 67.1 | % | - |

### Key Findings

1. **Improved wet grip**: tan δ(0℃) increased by 19.3% compared to the control group
2. **Reduced rolling resistance**: tan δ(60℃) decreased by 19.6% compared to the control group
3. **Excellent performance balance**: Simultaneous improvement in wet grip and rolling resistance

### Mechanism Analysis

The solid-state in situ grafting process directly achieves the grafting reaction between 3-MPA and SSBR during the mixing process, avoiding the solvent recovery issues associated with solution methods. The carboxyl functional groups form strong hydrogen bonds with the hydroxyl groups on the silica surface, significantly enhancing the filler-rubber interfacial interaction.

### Comparison with Control Group

| Sample | tan δ(0℃) | tan δ(60℃) | Bound rubber |
|--------|-----------|------------|--------------|
| SSBR-023 (0.8 phr 3-MPA) | 0.9059 | 0.0734 | 67.1% |
| Control group | 0.7594 | 0.0913 | 57.1% |
| Change rate | +19.3% | -19.6% | +17.5% |

## Analytical Conclusion

SSBR-023 utilizes a solid-state in situ grafting process, achieving simultaneous optimization of wet grip and rolling resistance at a 3-MPA loading of 0.8 phr. The bound rubber content increases to 67.1%, indicating a significant enhancement in interfacial interactions.
