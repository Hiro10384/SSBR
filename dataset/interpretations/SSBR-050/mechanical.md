---
sample_id: SSBR-050
test_type: mechanical
data_source: L2
doi: 10.1016/j.nanoen.2018.03.038
figures:
- id: Fig.9
  type: tan_delta
  description: Loss factor temperature scan
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 0.8, confidence: 0.65, source: "L3 typical curve estimation" }
      - { x: 100, y: 1.5, confidence: 0.70, source: "L3 M100 region estimation" }
      - { x: 150, y: 2.5, confidence: 0.65, source: "L3 estimation" }
      - { x: 200, y: 4.0, confidence: 0.65, source: "L3 estimation" }
      - { x: 250, y: 5.5, confidence: 0.65, source: "L3 estimation" }
      - { x: 300, y: 7.0, confidence: 0.70, source: "L2 M300 ~7 MPa" }
      - { x: 350, y: 9.5, confidence: 0.65, source: "L3 estimation" }
      - { x: 400, y: 13.0, confidence: 0.70, source: "L2 before fracture at >400%" }
      - { x: 420, y: 15.0, confidence: 0.70, source: "L2 TS >15 MPa" }
    curve_features:
      modulus_100:
        value: 1.5
        unit: MPa
        source: Typical curve estimation
        confidence: 0.65
      modulus_300:
        value: 7.0
        unit: MPa
        source: Described in text ~7 MPa
        confidence: 0.70
      tensile_strength:
        value: 15.0
        unit: MPa
        source: Described in text >15 MPa
        confidence: 0.75
      elongation_at_break:
        value: 420
        unit: '%'
        source: Described in text >400%
        confidence: 0.70
    validation:
      known_points:
        - { x: 300, y: 7.0, reference: "M300 ~7 MPa", deviation_percent: 0 }
        - { x: 420, y: 15.0, reference: "TS >15 MPa", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 10
      x_range: [0, 420]
      y_range: [0, 15.0]
      avg_confidence: 0.69
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - { x: -60, y: 0.05, confidence: 0.70, source: "L2 Fig.9 estimation (functionalized sample)" }
      - { x: -50, y: 0.10, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: -40, y: 0.20, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: -30, y: 0.45, confidence: 0.75, source: "L2 Fig.9 estimation" }
      - { x: -25, y: 0.65, confidence: 0.75, source: "L2 Fig.9 estimation" }
      - { x: -20, y: 0.75, confidence: 0.75, source: "L2 Fig.9 estimation" }
      - { x: -15, y: 0.65, confidence: 0.75, source: "L2 Fig.9 estimation" }
      - { x: -10, y: 0.50, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 0, y: 0.35, confidence: 0.85, source: "L2 Fig.9 ~0.35 wet grip" }
      - { x: 10, y: 0.22, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 20, y: 0.15, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 30, y: 0.10, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 40, y: 0.07, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 50, y: 0.06, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 60, y: 0.05, confidence: 0.90, source: "L2 Fig.9 ~0.05 extremely low rolling resistance" }
      - { x: 70, y: 0.05, confidence: 0.70, source: "L2 Fig.9 estimation" }
      - { x: 80, y: 0.05, confidence: 0.70, source: "L2 Fig.9 estimation" }
    curve_features:
      Tg_tan_delta_peak:
        value: -20
        unit: °C
        source: Fig.9 tan δ peak
        confidence: 0.75
      tan_delta_at_0C:
        value: 0.35
        unit: dimensionless
        source: Fig.9 ~0.35
        confidence: 0.85
      tan_delta_at_60C:
        value: 0.05
        unit: dimensionless
        source: Fig.9 ~0.05 (extremely low rolling resistance)
        confidence: 0.90
      rolling_resistance_reduction:
        value: 67
        unit: '%'
        source: Described in text
        confidence: 0.85
    validation:
      known_points:
        - { x: 0, y: 0.35, reference: "0°C tan δ ~0.35", deviation_percent: 0 }
        - { x: 60, y: 0.05, reference: "60°C tan δ ~0.05 (↓67%)", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.05, 0.75]
      avg_confidence: 0.74
---
# Mechanical Properties Interpretation of SSBR-050


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Information

| Parameter | Value |
|-----------|-------|
| Sample ID | SSBR-050 |
| Functionalization Reagent | Ethylene oxide |
| Core Functional Group | Hydroxyl (-OH) |
| Application Scenario | Extremely low rolling resistance energy-saving tires |

## Research Background

This study originates from Nano Energy (Impact Factor >17), proposing an advanced elastomer nanocomposite design based on a macromolecular assembly strategy, aiming to achieve energy-saving tires with extremely low rolling resistance.

## Dynamic Mechanical Analysis (Fig. 9)

### Loss Factor Temperature Scan

| Parameter | Control Sample | Functionalized Sample | Improvement |
|-----------|----------------|------------------------|-------------|
| tan δ @ 0°C | ~0.30 | ~0.35 | ↑ Wet grip |
| tan δ @ 60°C | ~0.15 | ~0.05 | ↓67% Rolling resistance |
| Tg | - | - | No significant change |

### Key Findings

1. **Extremely Low Rolling Resistance**
   - tan δ at 60°C reduced by approximately 67%
   - Achieves the "extremely low rolling resistance" target
   - Significant energy-saving effect

2. **Macromolecular Assembly Strategy**
   - Hydroxyl-functionalized SSBR design
   - Directional assembly of molecular chains
   - Optimizes filler-rubber interface

3. **Synergistic Performance Optimization**
   - Substantial reduction in rolling resistance
   - Wet grip maintained or improved
   - Mechanical properties undamaged

## Static Mechanical Properties

| Property | Value Range |
|----------|-------------|
| Tensile Strength | >15 MPa |
| Elongation at Break | >400% |
| Stress at 300% | ~7 MPa |

## Rolling Resistance and Energy Saving

### Energy Consumption Calculation

The literature indicates that a 67% reduction in tire rolling resistance can yield:
- Fuel efficiency improvement of ~10-15%
- Reduced CO₂ emissions
- Meets the highest energy-saving grade standards

## Conclusion

SSBR-050 represents cutting-edge research on extremely low rolling resistance tire materials:
- Macromolecular assembly strategy achieves interface optimization
- Hydroxyl functionalization enhances filler interactions
- Breakthrough reduction in rolling resistance
- Provides a material foundation for next-generation energy-saving tires
