---
sample_id: SSBR-045
test_type: mechanical
data_source_level: L1
literature_doi: 10.1002/app.29646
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
      - { x: 50, y: 1.3, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 2.3, confidence: 0.95, source: "L1 Table 1 M100" }
      - { x: 150, y: 3.8, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 5.8, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 8.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 10.5, confidence: 0.95, source: "L1 Table 1 M300" }
      - { x: 330, y: 12.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 360, y: 13.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 380, y: 14.2, confidence: 0.95, source: "L1 Table 1 break" }
    curve_features:
      modulus_100:
        value: 2.3
        unit: MPa
        source: Table 1
        confidence: 0.95
      modulus_300:
        value: 10.5
        unit: MPa
        source: Table 1
        confidence: 0.95
      tensile_strength:
        value: 14.2
        unit: MPa
        source: Table 1
        confidence: 0.95
      elongation_at_break:
        value: 380
        unit: '%'
        source: Table 1
        confidence: 0.95
    validation:
      known_points:
        - { x: 100, y: 2.3, reference: "M100 from Table 1", deviation_percent: 0 }
        - { x: 300, y: 10.5, reference: "M300 from Table 1", deviation_percent: 0 }
        - { x: 380, y: 14.2, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 380]
      y_range: [0, 14.2]
      avg_confidence: 0.80
  payne_storage_modulus:
    x_axis:
      label: strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: storage modulus G'
      unit: MPa
    data_points:
      - { x: 0.1, y: 1.80, confidence: 0.70, source: "L3 Fig.2 estimated" }
      - { x: 0.2, y: 1.70, confidence: 0.65, source: "L3 estimated" }
      - { x: 0.5, y: 1.50, confidence: 0.65, source: "L3 estimated" }
      - { x: 1, y: 1.25, confidence: 0.65, source: "L3 estimated" }
      - { x: 2, y: 1.02, confidence: 0.65, source: "L3 estimated" }
      - { x: 4, y: 0.82, confidence: 0.65, source: "L3 estimated" }
      - { x: 6, y: 0.72, confidence: 0.65, source: "L3 estimated" }
      - { x: 8, y: 0.65, confidence: 0.65, source: "L3 estimated" }
      - { x: 10, y: 0.60, confidence: 0.70, source: "L3 Fig.2 estimated" }
      - { x: 15, y: 0.55, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      G_prime_0:
        value: 1.80
        unit: MPa
        strain_at: 0.1
        source: Fig.2 estimated
        confidence: 0.70
      G_prime_inf:
        value: 0.60
        unit: MPa
        strain_at: 10
        source: Fig.2 estimated
        confidence: 0.70
      delta_G_prime:
        value: 1200
        unit: kPa
        source: calculated
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.1, y: 1.80, reference: "G'(0.1%) from Fig.2", deviation_percent: 0 }
        - { x: 10, y: 0.60, reference: "G'(10%) from Fig.2", deviation_percent: 0 }
      overall_quality: good
      note: "stress relaxation study, τ₁~50 s fast relaxation, τ₂~500 s slow relaxation"
    metadata:
      point_count: 10
      x_range: [0.1, 15]
      y_range: [0.55, 1.80]
      avg_confidence: 0.66
---
# Mechanical Properties Interpretation of SSBR-045


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Tensile Properties

| Property | Value | Data Source |
|----------|-------|-------------|
| Tensile Strength | 14.2 MPa | Table 1 |
| Elongation at Break | 380% | Table 1 |
| Modulus at 100% Strain | 2.3 MPa | Table 1 |
| Modulus at 300% Strain | 10.5 MPa | Table 1 |

## Stress Relaxation Characteristics

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Relaxation Time τ₁ | ~50 s | Fig. 4 |
| Relaxation Time τ₂ | ~500 s | Fig. 4 |
| Relaxation Amplitude (100% strain) | ~15% | Fig. 3 |

## Payne Effect

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| G'(0.1%) | ~1.8 MPa | Estimated from Fig. 2 |
| G'(10%) | ~0.6 MPa | Estimated from Fig. 2 |
| ΔG' | ~1.2 MPa | Calculated |

## Performance Analysis

SSBR-045 is a standard silica/SSBR composite, with the literature focusing on its stress relaxation behavior and filler network dynamics.

### Mechanical Property Characteristics

1. **Tensile Strength**: 14.2 MPa, typical level for silica-filled SSBR
2. **M300/M100 Ratio**: 4.6, indicating strong filler-rubber interaction
3. **Elongation at Break**: 380%, moderate level

### Stress Relaxation Behavior

The literature systematically investigated the stress relaxation characteristics:
- Two processes exist: fast relaxation (τ₁ ~50 s) and slow relaxation (τ₂ ~500 s)
- Fast relaxation is associated with molecular chain rearrangement
- Slow relaxation is associated with filler network restructuring

### Filler Network Dynamics

- The Payne effect indicates the presence of a significant filler network
- Stress relaxation experiments reveal the reversibility of the filler network
- Network breakdown-reformation is a dynamic equilibrium process
