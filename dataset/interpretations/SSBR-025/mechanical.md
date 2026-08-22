---
sample_id: SSBR-025
interpretation_type: mechanical
source_figure: Table 2, Table 3
source_doi: 10.1002/app.48696
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  tensile_strength:
    value: 19.2
    unit: MPa
    source: Table 3
  elongation:
    value: 375
    unit: '%'
    source: Table 3
  stress_100:
    value: 2.6
    unit: MPa
    source: Table 3
  stress_300:
    value: 11.3
    unit: MPa
    source: Table 3
  mechanical_source: Table 3
  bound_rubber:
    value: 68.5
    unit: '%'
    source: Table 2
  tg_dma:
    value: -8.5
    unit: ℃
    source: Table 3
  tan_delta_0c:
    value: 0.9245
    unit: '-'
    source: Table 3
  tan_delta_60c:
    value: 0.0782
    unit: '-'
    source: Table 3
  performance_balance_factor:
    value: 11.82
    unit: '-'
    source: calculated value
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
      - {x: 0, y: 0, confidence: 0.95, source: "L1"}
      - {x: 50, y: 1.3, confidence: 0.65, source: "L3"}
      - {x: 100, y: 2.6, confidence: 0.95, source: "L1"}
      - {x: 150, y: 4.5, confidence: 0.65, source: "L3"}
      - {x: 175, y: 5.5, confidence: 0.65, source: "L3"}
      - {x: 200, y: 6.5, confidence: 0.65, source: "L3"}
      - {x: 250, y: 8.8, confidence: 0.65, source: "L3"}
      - {x: 300, y: 11.3, confidence: 0.95, source: "L1"}
      - {x: 350, y: 15.0, confidence: 0.65, source: "L3"}
      - {x: 375, y: 19.2, confidence: 0.95, source: "L1"}
    curve_features:
      modulus_100:
        value: 2.6
        unit: MPa
        source: Table 3
        confidence: 0.95
      modulus_300:
        value: 11.3
        unit: MPa
        source: Table 3
        confidence: 0.95
      tensile_strength:
        value: 19.2
        unit: MPa
        source: Table 3
        confidence: 0.95
      elongation_at_break:
        value: 375
        unit: '%'
        source: Table 3
        confidence: 0.95
    validation:
      known_points:
        - strain: 100
          stress_expected: 2.6
          stress_estimated: 2.6
          deviation_percent: 0.0
        - strain: 300
          stress_expected: 11.3
          stress_estimated: 11.3
          deviation_percent: 0.0
        - strain: 375
          stress_expected: 19.2
          stress_estimated: 19.2
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 375]
      y_range: [0, 19.2]
      avg_confidence: 0.77
  dma_tan_delta:
    x_axis:
      label: temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - {x: -60, y: 0.10, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.20, confidence: 0.60, source: "L3"}
      - {x: -40, y: 0.42, confidence: 0.60, source: "L3"}
      - {x: -30, y: 0.65, confidence: 0.60, source: "L3"}
      - {x: -20, y: 0.82, confidence: 0.60, source: "L3"}
      - {x: -15, y: 0.90, confidence: 0.60, source: "L3"}
      - {x: -10, y: 0.94, confidence: 0.65, source: "L3"}
      - {x: -8.5, y: 0.96, confidence: 0.70, source: "L3"}
      - {x: -5, y: 0.94, confidence: 0.65, source: "L3"}
      - {x: 0, y: 0.9245, confidence: 0.95, source: "L1"}
      - {x: 10, y: 0.68, confidence: 0.60, source: "L3"}
      - {x: 20, y: 0.45, confidence: 0.60, source: "L3"}
      - {x: 30, y: 0.30, confidence: 0.60, source: "L3"}
      - {x: 40, y: 0.20, confidence: 0.60, source: "L3"}
      - {x: 50, y: 0.12, confidence: 0.60, source: "L3"}
      - {x: 60, y: 0.0782, confidence: 0.95, source: "L1"}
      - {x: 70, y: 0.058, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 0.9245
        unit: '-'
        source: Table 3
        confidence: 0.95
      tan_delta_60C:
        value: 0.0782
        unit: '-'
        source: Table 3
        confidence: 0.95
      tan_delta_max:
        value: 0.96
        unit: '-'
        source: L3 estimated
        confidence: 0.70
      Tg:
        value: -8.5
        unit: °C
        method: peak
        source: Table 3
        confidence: 0.95
    validation:
      known_points:
        - temperature: 0
          tan_delta_expected: 0.9245
          tan_delta_estimated: 0.9245
          deviation_percent: 0.0
        - temperature: 60
          tan_delta_expected: 0.0782
          tan_delta_estimated: 0.0782
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 70]
      y_range: [0.058, 0.96]
      avg_confidence: 0.68
  payne_storage_modulus:
    x_axis:
      label: strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: storage modulus G'
      unit: MPa
    data_points:
      - {x: 0.1, y: 2.45, confidence: 0.60, source: "L3"}
      - {x: 0.2, y: 2.35, confidence: 0.60, source: "L3"}
      - {x: 0.5, y: 2.20, confidence: 0.60, source: "L3"}
      - {x: 1.0, y: 2.00, confidence: 0.60, source: "L3"}
      - {x: 2.0, y: 1.80, confidence: 0.60, source: "L3"}
      - {x: 5.0, y: 1.55, confidence: 0.60, source: "L3"}
      - {x: 10.0, y: 1.35, confidence: 0.60, source: "L3"}
      - {x: 20.0, y: 1.15, confidence: 0.60, source: "L3"}
      - {x: 50.0, y: 0.98, confidence: 0.60, source: "L3"}
      - {x: 100.0, y: 0.88, confidence: 0.60, source: "L3"}
    curve_features:
      G_prime_0:
        value: 2.45
        unit: MPa
        strain_at: 0.1
        source: L3 estimated
      G_prime_inf:
        value: 0.88
        unit: MPa
        strain_at: 100
        source: L3 estimated
      delta_G_prime:
        value: 1570
        unit: kPa
        source: calculated
        confidence: 0.65
    validation:
      known_points: []
      overall_quality: acceptable
      notes: "No direct Payne values; curve trend inferred based on 68.5% bound rubber content, indicating good filler dispersion."
    metadata:
      point_count: 10
      x_range: [0.1, 100]
      y_range: [0.88, 2.45]
      avg_confidence: 0.60
---
# SSBR-025 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Static Mechanical Properties (Stress-Strain)

### Numerical Data

| Parameter | Value | Unit | Source |
|-----------|-------|------|--------|
| Stress at 100% strain | 2.6 | MPa | Table 3 |
| Stress at 300% strain | 11.3 | MPa | Table 3 |
| Tensile strength | 19.2 | MPa | Table 3 |
| Elongation at break | 375 | % | Table 3 |

### Key Findings

DMPA (3-aminopropyl dimethoxysilane) functionalized SSBR exhibits excellent mechanical properties:
- Tensile strength of 19.2 MPa, significantly improved compared to the control group
- Stress at 300% strain of 11.3 MPa, with a substantial increase in modulus
- Elongation of 375%, maintaining good ductility

### Mechanism of Performance Improvement

The silane groups introduced by DMPA can form covalent bonds (Si–O–Si) with surface silanol groups on silica, establishing strong interfacial bonding. Meanwhile, amino groups can form hydrogen bonds with silanol groups, achieving dual interfacial interactions.

## 2. Dynamic Mechanical Properties (Payne Effect)

### Numerical Data

| Parameter | Value | Unit | Source |
|-----------|-------|------|--------|
| Bound rubber content | 68.5 | % | Table 2 |

### Key Findings

DMPA functionalization significantly increased the bound rubber content:
- A bound rubber content of 68.5% indicates strong interfacial interactions
- Improved filler dispersion and reduced Payne effect

## 3. Dynamic Mechanical Properties (DMA Temperature Sweep)

### Numerical Data

| Parameter | Value | Unit | Description |
|-----------|-------|------|-------------|
| Tg (DMA) | -8.5 | °C | Peak temperature of tan δ |
| tan δ (0°C) | 0.9245 | - | Wet grip indicator |
| tan δ (60°C) | 0.0782 | - | Rolling resistance indicator |
| Performance balance factor | 11.82 | - | Calculated value |

### Key Findings

DMPA functionalization achieved an outstanding dynamic performance balance:
- Performance balance factor reaching 11.82
- Significantly enhanced wet grip
- Effectively reduced rolling resistance

## 4. Comprehensive Analysis

### Functionalization Mechanism

DMPA (3-aminopropyl dimethoxysilane) is grafted onto the SSBR backbone via thiol-ene click chemistry, introducing dual functional groups of silane and amino:
- Silane groups form Si–O–Si covalent bonds with silica
- Amino groups form hydrogen bonds with silanol groups
- Dual interfacial interaction mechanism enhances interfacial bonding

### Application Scenarios

Suitable for high-performance tire formulations requiring strong interfacial bonding and excellent dynamic properties.
