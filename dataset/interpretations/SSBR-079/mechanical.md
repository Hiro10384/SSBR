---
sample_id: SSBR-079
test_type: mechanical
data_source: L2
doi: 10.1007/s13726-020-00843-3
figure_ref: Fig.4
extraction_date: 2026-03-18
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  stress_strain:
    x_axis:
      label: strain
      unit: '%'
    y_axis:
      label: stress
      unit: MPa
    data_points:
      - x: 0
        y: 0
        confidence: 0.70
        source: L2
      - x: 25
        y: 0.7
        confidence: 0.65
        source: L2
      - x: 50
        y: 1.3
        confidence: 0.65
        source: L2
      - x: 100
        y: 2.3
        confidence: 0.70
        source: L2
      - x: 150
        y: 3.6
        confidence: 0.65
        source: L2
      - x: 200
        y: 5.2
        confidence: 0.65
        source: L2
      - x: 250
        y: 7.2
        confidence: 0.65
        source: L2
      - x: 300
        y: 9.5
        confidence: 0.70
        source: L2
      - x: 350
        y: 12.5
        confidence: 0.65
        source: L2
      - x: 400
        y: 16.0
        confidence: 0.65
        source: L2
      - x: 440
        y: 19.0
        confidence: 0.70
        source: L2
    curve_features:
      modulus_100:
        value: 2.3
        unit: MPa
        source: L2
        confidence: 0.70
      modulus_300:
        value: 9.5
        unit: MPa
        source: L2
        confidence: 0.70
      tensile_strength:
        value: 19.0
        unit: MPa
        source: L2
        confidence: 0.70
      elongation_at_break:
        value: 440
        unit: '%'
        source: L2
        confidence: 0.70
    validation:
      known_points: []
      overall_quality: acceptable
      note: Carboxylated EVA-modified silica improves dispersion, data sourced from Fig. 4
    metadata:
      point_count: 11
      x_range:
        - 0
        - 440
      y_range:
        - 0
        - 19.0
      avg_confidence: 0.67
---
# Mechanical Properties Interpretation of SSBR-079


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Literature Research Focus

This literature investigates the application of carboxylated ethylene/vinyl acetate copolymer (EVA)-modified nano-silica in tire tread compounds.

## Research Content

### EVA Modification Strategy

Carboxylated EVA was used to modify silica:
- EVA reacts with hydroxyl groups on the silica surface
- Improves compatibility between silica and rubber
- Enhances dispersion

### Mechanical Properties Analysis

Based on Fig. 4 of the literature, the impact of EVA modification on mechanical properties was analyzed:

| Property | Unmodified | EVA Modified | Change |
|----------|------------|--------------|--------|
| Tensile Strength | Baseline | Improved | ↑ |
| Tear Strength | Baseline | Improved | ↑ |
| Abrasion Resistance | Baseline | Enhanced | ↑ |

### Key Findings

1. **Improved Dispersion**:
   - EVA modification reduces the surface energy of silica
   - Reduces agglomeration and improves dispersion

2. **Interfacial Enhancement**:
   - EVA forms a transitional interfacial layer
   - Improves stress transfer

## Data Reliability

- **Source Level**: L2 (Figure analysis)
- **Figure Reference**: Literature Fig. 4
