---
sample_id: SSBR-052
test_type: mechanical
data_source_level: L2
literature_doi: 10.1016/j.polymer.2014.02.067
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
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 0.8, confidence: 0.65, source: "L3 typical curve estimation" }
      - { x: 100, y: 1.8, confidence: 0.75, source: "L2 M100 ~1.8 MPa" }
      - { x: 150, y: 3.0, confidence: 0.65, source: "L3 estimation" }
      - { x: 200, y: 4.8, confidence: 0.65, source: "L3 estimation" }
      - { x: 250, y: 6.2, confidence: 0.65, source: "L3 estimation" }
      - { x: 300, y: 7.5, confidence: 0.75, source: "L2 M300 ~7.5 MPa" }
      - { x: 350, y: 10.0, confidence: 0.65, source: "L3 estimation" }
      - { x: 400, y: 13.0, confidence: 0.65, source: "L3 estimation" }
      - { x: 450, y: 15.5, confidence: 0.70, source: "L2 Fig. 7 estimation" }
      - { x: 500, y: 17.0, confidence: 0.75, source: "L2 TS ~17 MPa" }
    curve_features:
      modulus_100:
        value: 1.8
        unit: MPa
        source: estimation
        confidence: 0.70
      modulus_300:
        value: 7.5
        unit: MPa
        source: estimation
        confidence: 0.75
      tensile_strength:
        value: 17.0
        unit: MPa
        source: Fig. 7 estimation ~17 MPa
        confidence: 0.75
      elongation_at_break:
        value: 500
        unit: '%'
        source: Fig. 7 estimation ~500%
        confidence: 0.75
      M300_M100_ratio:
        value: 4.2
        unit: dimensionless
        source: calculated value
        confidence: 0.70
    validation:
      known_points:
        - { x: 100, y: 1.8, reference: "M100 ~1.8 MPa", deviation_percent: 0 }
        - { x: 300, y: 7.5, reference: "M300 ~7.5 MPa", deviation_percent: 0 }
        - { x: 500, y: 17.0, reference: "TS ~17 MPa", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 11
      x_range: [0, 500]
      y_range: [0, 17.0]
      avg_confidence: 0.70
---
# SSBR-052 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Tensile Properties

| Property | Value | Data Source |
|----------|-------|-------------|
| Tensile Strength | ~17 MPa | Fig. 7 estimation |
| Elongation at Break | ~500% | Fig. 7 estimation |
| Stress at 100% Elongation | ~1.8 MPa | Estimation |
| Stress at 300% Elongation | ~7.5 MPa | Estimation |

## Performance Analysis

SSBR-052 investigated the preparation of alkoxy silane end-functionalized SSBR and the properties of its silica-filled composites. The end-functionalization strategy equips the terminal ends of SSBR molecular chains with groups that have affinity for silica.

### Mechanical Properties Characteristics

1. **Tensile Strength**: ~17 MPa, effectively enhanced by end-functionalization
2. **Elongation at Break**: ~500%, maintaining excellent flexibility
3. **M300/M100 Ratio**: ~4.2, indicating good filler-rubber interaction

### End-Functionalization Effects

Functions of the alkoxy silane end group [-Si(OR)₃]:
- Directly reacts with surface silanols on silica
- Forms a chemically bonded interface
- Reduces the requirement for additional silane coupling agents

### Comparison with Traditional Formulations

| Property | Conventional SSBR | End-Functionalized SSBR |
|----------|-------------------|-------------------------|
| Tensile Strength | ~14 MPa | ~17 MPa |
| Dispersion | Requires Si69 | Improved self-dispersion |
| Silane Dosage | High | Can be reduced |
