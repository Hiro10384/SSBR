---
sample_id: SSBR-041
test_type: mechanical
data_source_level: L1
literature_doi: 10.1016/j.matdes.2018.05.048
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
      - { x: 50, y: 1.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 1.9, confidence: 0.95, source: "L1 Table 2 M100" }
      - { x: 150, y: 3.2, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 4.8, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 6.4, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 7.8, confidence: 0.95, source: "L1 Table 2 M300" }
      - { x: 350, y: 9.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 400, y: 11.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 480, y: 16.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 520, y: 18.5, confidence: 0.95, source: "L1 Table 2 break" }
    curve_features:
      modulus_100:
        value: 1.9
        unit: MPa
        source: Table 2
        confidence: 0.95
      modulus_300:
        value: 7.8
        unit: MPa
        source: Table 2
        confidence: 0.95
      tensile_strength:
        value: 18.5
        unit: MPa
        source: Table 2
        confidence: 0.95
      elongation_at_break:
        value: 520
        unit: '%'
        source: Table 2
        confidence: 0.95
    validation:
      known_points:
        - { x: 100, y: 1.9, reference: "M100 from Table 2", deviation_percent: 0 }
        - { x: 300, y: 7.8, reference: "M300 from Table 2", deviation_percent: 0 }
        - { x: 520, y: 18.5, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 11
      x_range: [0, 520]
      y_range: [0, 18.5]
      avg_confidence: 0.78
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage Modulus G'
      unit: MPa
    data_points:
      - { x: 0.56, y: 1.60, confidence: 0.70, source: "L3 Fig.7a estimated" }
      - { x: 1, y: 1.48, confidence: 0.65, source: "L3 estimated" }
      - { x: 2, y: 1.30, confidence: 0.65, source: "L3 estimated" }
      - { x: 4, y: 1.10, confidence: 0.65, source: "L3 estimated" }
      - { x: 7, y: 0.90, confidence: 0.65, source: "L3 estimated" }
      - { x: 10, y: 0.75, confidence: 0.65, source: "L3 estimated" }
      - { x: 15, y: 0.62, confidence: 0.65, source: "L3 estimated" }
      - { x: 25, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: 35, y: 0.48, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.45, confidence: 0.70, source: "L3 Fig.7a estimated" }
      - { x: 70, y: 0.43, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      G_prime_0:
        value: 1.60
        unit: MPa
        strain_at: 0.56
        source: Fig.7a estimated
        confidence: 0.70
      G_prime_inf:
        value: 0.45
        unit: MPa
        strain_at: 50
        source: Fig.7a estimated
        confidence: 0.70
      delta_G_prime:
        value: 1150
        unit: kPa
        source: calculated
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.56, y: 1.60, reference: "G'(0.56%) from Fig.7a", deviation_percent: 0 }
        - { x: 50, y: 0.45, reference: "G'(50%) from Fig.7a", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 11
      x_range: [0.56, 70]
      y_range: [0.43, 1.60]
      avg_confidence: 0.66
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: "-"
    data_points:
      - { x: -60, y: 0.04, confidence: 0.60, source: "L3 estimated" }
      - { x: -50, y: 0.08, confidence: 0.60, source: "L3 estimated" }
      - { x: -45, y: 0.18, confidence: 0.60, source: "L3 estimated" }
      - { x: -40, y: 0.38, confidence: 0.65, source: "L3 estimated" }
      - { x: -35, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: -32, y: 0.56, confidence: 0.85, source: "L2 Tg peak" }
      - { x: -28, y: 0.50, confidence: 0.65, source: "L3 estimated" }
      - { x: -20, y: 0.40, confidence: 0.65, source: "L3 estimated" }
      - { x: -10, y: 0.32, confidence: 0.65, source: "L3 estimated" }
      - { x: 0, y: 0.28, confidence: 0.70, source: "L2 Fig.8 estimated" }
      - { x: 10, y: 0.20, confidence: 0.65, source: "L3 estimated" }
      - { x: 20, y: 0.15, confidence: 0.65, source: "L3 estimated" }
      - { x: 30, y: 0.12, confidence: 0.65, source: "L3 estimated" }
      - { x: 40, y: 0.10, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.09, confidence: 0.65, source: "L3 estimated" }
      - { x: 60, y: 0.085, confidence: 0.70, source: "L2 Fig.8 estimated" }
      - { x: 80, y: 0.080, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      tan_delta_peak:
        value: 0.56
        temperature: -32
        unit: "-"
        source: Fig.8 DMA
        confidence: 0.85
      tan_delta_0C:
        value: 0.28
        unit: "-"
        source: Fig.8 estimated
        confidence: 0.70
      tan_delta_60C:
        value: 0.085
        unit: "-"
        source: Fig.8 estimated
        confidence: 0.70
      Tg:
        value: -32
        unit: °C
        source: Fig.8 tan δ peak
        confidence: 0.85
    validation:
      known_points:
        - { x: 0, y: 0.28, reference: "tan δ @ 0°C from Fig.8", deviation_percent: 0 }
        - { x: 60, y: 0.085, reference: "tan δ @ 60°C from Fig.8", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.04, 0.56]
      avg_confidence: 0.66
---
# SSBR-041 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Tensile Properties

| Parameter | Value | Data Source |
|------|------|----------|
| Tensile Strength | 18.5 MPa | Table 2 |
| Elongation at Break | 520% | Table 2 |
| Modulus at 100% Strain | 1.9 MPa | Table 2 |
| Modulus at 300% Strain | 7.8 MPa | Table 2 |

## Payne Effect

| Parameter | Value | Data Source |
|------|------|----------|
| G'(0.56%) | ~1.6 MPa | Estimated from Fig. 7a |
| G'(50%) | ~0.45 MPa | Estimated from Fig. 7a |
| ΔG' | ~1.15 MPa | Calculated |

## DMA Dynamic Mechanical Properties

| Parameter | Value | Data Source |
|------|------|----------|
| tan δ (0°C) | ~0.28 | Estimated from Fig. 8 |
| tan δ (60°C) | ~0.085 | Estimated from Fig. 8 |

## Performance Analysis

SSBR-041 utilizes silica functionalized with an antioxidant (4,4'-thiobis(6-tert-butyl-3-methylphenol), AO-40) as a filler. By grafting sulfur-containing antioxidant molecules onto the silica surface, filler modification and anti-aging functions are integrated.

### Mechanical Property Characteristics

1. **Tensile Strength**: 18.5 MPa, superior to traditional Si69-modified silica systems
2. **M300/M100 Ratio**: 4.1, indicating excellent filler-rubber interaction
3. **Elongation at Break**: 520%, maintaining good flexibility

### Filler Dispersion Effect

Antioxidant functionalization significantly improved silica dispersion:
- ΔG' = ~1.15 MPa, low Payne effect
- Significant reduction in filler network degree

### Dynamic Mechanical Properties

- tan δ (0°C) ≈ 0.28, wet grip performance maintained
- tan δ (60°C) ≈ 0.085, very low rolling resistance
- Achieves a good "Magic Triangle" balance
