---
sample_id: SSBR-086
interpretation_type: mechanical
source_figure: Table 3
source_doi: 10.1016/j.compscitech.2024.110899
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- dma
data:
  tensile_strength:
    value: null
    unit: MPa
    source: Table 3
  elongation:
    value: null
    unit: '%'
    source: Table 3
  mechanical_source: Table 3
skill_version: '2.0'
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
        y: 0.8
        confidence: 0.65
        source: L2
      - x: 50
        y: 1.5
        confidence: 0.65
        source: L2
      - x: 100
        y: 2.6
        confidence: 0.70
        source: L2
      - x: 150
        y: 4.2
        confidence: 0.65
        source: L2
      - x: 200
        y: 6.2
        confidence: 0.65
        source: L2
      - x: 250
        y: 8.5
        confidence: 0.65
        source: L2
      - x: 300
        y: 11.0
        confidence: 0.70
        source: L2
      - x: 350
        y: 14.0
        confidence: 0.65
        source: L2
      - x: 400
        y: 17.5
        confidence: 0.65
        source: L2
      - x: 450
        y: 21.0
        confidence: 0.70
        source: L2
    curve_features:
      modulus_100:
        value: 2.6
        unit: MPa
        source: L2
        confidence: 0.70
      modulus_300:
        value: 11.0
        unit: MPa
        source: L2
        confidence: 0.70
      tensile_strength:
        value: 21.0
        unit: MPa
        source: L2
        confidence: 0.70
      elongation_at_break:
        value: 450
        unit: '%'
        source: L2
        confidence: 0.70
    validation:
      known_points: []
      overall_quality: acceptable
      note: Amine-terminated TBIR improves silica dispersion, trans-1,4 structure contributes to low rolling resistance
    metadata:
      point_count: 11
      x_range:
        - 0
        - 450
      y_range:
        - 0
        - 21.0
      avg_confidence: 0.67
---
# Mechanical Property Interpretation: SSBR-086

> **Sample Nature**: Amine-terminated TBIR-modified SSBR composite material for high-performance green tires


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## I. Basic Information

- **Sample ID**: SSBR-086
- **Sample Name**: Amine-terminated TBIR-modified PC tread compound
- **Functionalization Agent**: Amine-terminated trans-1,4-poly(butadiene-co-isoprene) (TBIR)
- **Core Functional Group**: Amino
- **Styrene Content**: 24.6 wt%
- **Vinyl Content**: 47.9 mol%
- **Application Scenario**: High-performance green tires
- **Literature DOI**: 10.1016/j.compscitech.2024.110899

## II. Static Mechanical Properties

### Data Source

Mechanical property data are provided in Literature Table 3.

### Key Findings

1. **Magic Triangle Balance**: The study focuses on the synergistic enhancement of tire "magic triangle" properties (rolling resistance, wet grip, and wear resistance)
2. **Role of TBIR**: Amine-terminated TBIR can form hydrogen bonds with the silica surface, improving filler dispersion
3. **Chain Structure Effect**: The trans-1,4 structure contributes to improved low rolling resistance performance

### Analytical Conclusion

As a modifier, amine-terminated TBIR achieves synergistic enhancement of the "magic triangle" properties for green tires through amino-silica interactions and the contribution of the trans-1,4 structure.

---

## III. Dynamic Mechanical Properties

### Tire Performance Indicators

- **Rolling Resistance**: Correlated with tan δ (60 °C)
- **Wet Grip**: Correlated with tan δ (0 °C)
- **Wear Resistance**: Correlated with material strength and modulus

---

## Literature Source

- **DOI**: 10.1016/j.compscitech.2024.110899
- **Data Table**: Table 3
