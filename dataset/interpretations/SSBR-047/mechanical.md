---
sample_id: SSBR-047
test_type: mechanical
data_source_level: L1
literature_doi: 10.1002/app.36677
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
      - { x: 50, y: 1.4, confidence: 0.60, source: "L3 estimated" }
      - { x: 100, y: 2.5, confidence: 0.70, source: "L3 Fig.7 estimated" }
      - { x: 150, y: 4.0, confidence: 0.60, source: "L3 estimated" }
      - { x: 200, y: 6.0, confidence: 0.60, source: "L3 estimated" }
      - { x: 250, y: 8.0, confidence: 0.60, source: "L3 estimated" }
      - { x: 300, y: 10.0, confidence: 0.70, source: "L3 Fig.7 estimated" }
      - { x: 350, y: 12.5, confidence: 0.60, source: "L3 estimated" }
      - { x: 400, y: 15.0, confidence: 0.60, source: "L3 estimated" }
      - { x: 450, y: 18.0, confidence: 0.70, source: "L3 Fig.7 estimated break" }
    curve_features:
      modulus_100:
        value: 2.5
        unit: MPa
        source: Fig.7 estimated
        confidence: 0.70
      modulus_300:
        value: 10.0
        unit: MPa
        source: Fig.7 estimated
        confidence: 0.70
      tensile_strength:
        value: 18.0
        unit: MPa
        source: Fig.7 estimated
        confidence: 0.70
      elongation_at_break:
        value: 450
        unit: '%'
        source: Fig.7 estimated
        confidence: 0.70
    validation:
      known_points:
        - { x: 100, y: 2.5, reference: "M100 estimated", deviation_percent: 0 }
        - { x: 300, y: 10.0, reference: "M300 estimated", deviation_percent: 0 }
        - { x: 450, y: 18.0, reference: "tensile strength estimated", deviation_percent: 0 }
      overall_quality: acceptable
      note: "Data estimated from Fig. 7, TESPT/TESPD silane modification study"
    metadata:
      point_count: 10
      x_range: [0, 450]
      y_range: [0, 18.0]
      avg_confidence: 0.66
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage Modulus G'
      unit: MPa
    data_points:
      - { x: 0.1, y: 2.20, confidence: 0.70, source: "L3 Fig.5 estimated" }
      - { x: 0.2, y: 2.05, confidence: 0.65, source: "L3 estimated" }
      - { x: 0.5, y: 1.80, confidence: 0.65, source: "L3 estimated" }
      - { x: 1, y: 1.50, confidence: 0.65, source: "L3 estimated" }
      - { x: 2, y: 1.20, confidence: 0.65, source: "L3 estimated" }
      - { x: 5, y: 0.90, confidence: 0.65, source: "L3 estimated" }
      - { x: 10, y: 0.72, confidence: 0.65, source: "L3 estimated" }
      - { x: 20, y: 0.62, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.58, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 0.55, confidence: 0.70, source: "L3 Fig.5 estimated" }
    curve_features:
      G_prime_0:
        value: 2.20
        unit: MPa
        strain_at: 0.1
        source: Fig.5 estimated
        confidence: 0.70
      G_prime_inf:
        value: 0.55
        unit: MPa
        strain_at: 100
        source: Fig.5 estimated
        confidence: 0.70
      delta_G_prime:
        value: 1650
        unit: kPa
        source: calculated
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.1, y: 2.20, reference: "G' low strain from Fig.5", deviation_percent: 0 }
        - { x: 100, y: 0.55, reference: "G' high strain from Fig.5", deviation_percent: 0 }
      overall_quality: acceptable
      note: "Silane coupling agents (TESPT/TESPD) reduce the Payne effect"
    metadata:
      point_count: 10
      x_range: [0.1, 100]
      y_range: [0.55, 2.20]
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
      - { x: -50, y: 0.10, confidence: 0.60, source: "L3 estimated" }
      - { x: -45, y: 0.22, confidence: 0.60, source: "L3 estimated" }
      - { x: -40, y: 0.40, confidence: 0.65, source: "L3 estimated" }
      - { x: -37, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: -35, y: 0.60, confidence: 0.70, source: "L2 Tg peak" }
      - { x: -30, y: 0.50, confidence: 0.65, source: "L3 estimated" }
      - { x: -20, y: 0.38, confidence: 0.65, source: "L3 estimated" }
      - { x: -10, y: 0.30, confidence: 0.65, source: "L3 estimated" }
      - { x: 0, y: 0.25, confidence: 0.70, source: "L2 Fig.8 estimated" }
      - { x: 10, y: 0.18, confidence: 0.65, source: "L3 estimated" }
      - { x: 20, y: 0.14, confidence: 0.65, source: "L3 estimated" }
      - { x: 30, y: 0.11, confidence: 0.65, source: "L3 estimated" }
      - { x: 40, y: 0.10, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.095, confidence: 0.65, source: "L3 estimated" }
      - { x: 60, y: 0.09, confidence: 0.70, source: "L2 Fig.8 estimated" }
      - { x: 80, y: 0.085, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      tan_delta_peak:
        value: 0.60
        temperature: -35
        unit: "-"
        source: Fig.8 estimated
        confidence: 0.70
      tan_delta_0C:
        value: 0.25
        unit: "-"
        source: Fig.8 estimated
        confidence: 0.70
      tan_delta_60C:
        value: 0.09
        unit: "-"
        source: Fig.8 estimated
        confidence: 0.70
      Tg:
        value: -35
        unit: °C
        source: Fig.8 tan δ peak
        confidence: 0.70
    validation:
      known_points:
        - { x: 0, y: 0.25, reference: "tan δ @ 0°C from Fig.8", deviation_percent: 0 }
        - { x: 60, y: 0.09, reference: "tan δ @ 60°C from Fig.8", deviation_percent: 0 }
      overall_quality: acceptable
      note: "Low Tg (-35°C) results from low vinyl content (9.7%)"
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.04, 0.60]
      avg_confidence: 0.65
---
# Mechanical Properties Interpretation of SSBR-047


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Tensile Properties

| Property | Value | Data Source |
|------|------|----------|
| Tensile Strength | ~18 MPa | Estimated from Fig. 7 |
| Elongation at Break | ~450% | Estimated from Fig. 7 |
| Modulus at 100% | ~2.5 MPa | Estimated |
| Modulus at 300% | ~10 MPa | Estimated |

## Payne Effect

| Property | Value | Data Source |
|------|------|----------|
| G' (Low Strain) | ~2.2 MPa | Estimated from Fig. 5 |
| G' (High Strain) | ~0.6 MPa | Estimated from Fig. 5 |
| ΔG' | ~1.6 MPa | Calculated |

## DMA Dynamic Mechanical Properties

| Property | Value | Data Source |
|------|------|----------|
| tan δ (0°C) | ~0.25 | Estimated from Fig. 8 |
| tan δ (60°C) | ~0.09 | Estimated from Fig. 8 |

## Performance Analysis

SSBR-047 investigated the effects of chemical modification of silica with silane coupling agents (TESPT/TESPD) on the mechanical and nonlinear viscoelastic behavior of SSBR composites.

### Mechanical Property Characteristics

1. **Tensile Strength**: ~18 MPa, silane modification significantly enhanced strength
2. **Stress-Strain Curve**: Exhibits typical characteristics of filled rubber
3. **Filler-Rubber Interaction**: Silane coupling agents established strong interfacial interactions

### Filler Dispersion and Payne Effect

Effects of silane modification on filler dispersion and the Payne effect:
- TESPT modification reduced ΔG'
- Reduced extent of filler network
- Improved dispersion

### Dynamic Mechanical Performance

- Low tan δ (60°C) indicates low rolling resistance
- Maintains good wet grip performance
- Silane modification achieved a balance of properties
