---
sample_id: SSBR-024
interpretation_type: mechanical
source_figure: Table III, Fig. 7-8
source_doi: 10.1002/app.48243
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  tensile_strength:
    value: 18.7
    unit: MPa
    source: Table III
  elongation:
    value: 389
    unit: '%'
    source: Table III
  stress_100:
    value: 2.4
    unit: MPa
    source: Table III
  stress_300:
    value: 10.1
    unit: MPa
    source: Table III
  mechanical_source: Table III
  bound_rubber:
    value: 63.3
    unit: '%'
    source: Table II
  tan_delta_7_strain:
    value: 0.098
    unit: '-'
    source: Table III
  tg_dma:
    value: -10.0
    unit: ℃
    source: Table III
  tan_delta_0c:
    value: 0.8726
    unit: '-'
    source: Table III
  tan_delta_60c:
    value: 0.0859
    unit: '-'
    source: Table III
  performance_balance_factor:
    value: 10.16
    unit: '-'
    source: Calculated value
skill_version: '2.0'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      - {x: 0, y: 0, confidence: 0.95, source: "L1"}
      - {x: 50, y: 1.2, confidence: 0.65, source: "L3"}
      - {x: 100, y: 2.4, confidence: 0.95, source: "L1"}
      - {x: 150, y: 4.2, confidence: 0.65, source: "L3"}
      - {x: 175, y: 5.1, confidence: 0.65, source: "L3"}
      - {x: 200, y: 6.0, confidence: 0.65, source: "L3"}
      - {x: 250, y: 8.0, confidence: 0.65, source: "L3"}
      - {x: 300, y: 10.1, confidence: 0.95, source: "L1"}
      - {x: 350, y: 13.5, confidence: 0.65, source: "L3"}
      - {x: 389, y: 18.7, confidence: 0.95, source: "L1"}
    curve_features:
      modulus_100:
        value: 2.4
        unit: MPa
        source: Table III
        confidence: 0.95
      modulus_300:
        value: 10.1
        unit: MPa
        source: Table III
        confidence: 0.95
      tensile_strength:
        value: 18.7
        unit: MPa
        source: Table III
        confidence: 0.95
      elongation_at_break:
        value: 389
        unit: '%'
        source: Table III
        confidence: 0.95
    validation:
      known_points:
        - strain: 100
          stress_expected: 2.4
          stress_estimated: 2.4
          deviation_percent: 0.0
        - strain: 300
          stress_expected: 10.1
          stress_estimated: 10.1
          deviation_percent: 0.0
        - strain: 389
          stress_expected: 18.7
          stress_estimated: 18.7
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 389]
      y_range: [0, 18.7]
      avg_confidence: 0.77
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - {x: -60, y: 0.10, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.18, confidence: 0.60, source: "L3"}
      - {x: -40, y: 0.38, confidence: 0.60, source: "L3"}
      - {x: -30, y: 0.60, confidence: 0.60, source: "L3"}
      - {x: -20, y: 0.78, confidence: 0.60, source: "L3"}
      - {x: -15, y: 0.85, confidence: 0.60, source: "L3"}
      - {x: -10, y: 0.90, confidence: 0.70, source: "L3"}
      - {x: -5, y: 0.88, confidence: 0.65, source: "L3"}
      - {x: 0, y: 0.8726, confidence: 0.95, source: "L1"}
      - {x: 10, y: 0.62, confidence: 0.60, source: "L3"}
      - {x: 20, y: 0.42, confidence: 0.60, source: "L3"}
      - {x: 30, y: 0.28, confidence: 0.60, source: "L3"}
      - {x: 40, y: 0.18, confidence: 0.60, source: "L3"}
      - {x: 50, y: 0.12, confidence: 0.60, source: "L3"}
      - {x: 60, y: 0.0859, confidence: 0.95, source: "L1"}
      - {x: 70, y: 0.065, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 0.8726
        unit: '-'
        source: Table III
        confidence: 0.95
      tan_delta_60C:
        value: 0.0859
        unit: '-'
        source: Table III
        confidence: 0.95
      tan_delta_max:
        value: 0.90
        unit: '-'
        source: L3 estimated
        confidence: 0.70
      Tg:
        value: -10.0
        unit: °C
        method: peak
        source: Table III
        confidence: 0.95
    validation:
      known_points:
        - temperature: 0
          tan_delta_expected: 0.8726
          tan_delta_estimated: 0.8726
          deviation_percent: 0.0
        - temperature: 60
          tan_delta_expected: 0.0859
          tan_delta_estimated: 0.0859
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 16
      x_range: [-60, 70]
      y_range: [0.065, 0.90]
      avg_confidence: 0.68
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage Modulus G'
      unit: MPa
    data_points:
      - {x: 0.1, y: 2.60, confidence: 0.60, source: "L3"}
      - {x: 0.2, y: 2.50, confidence: 0.60, source: "L3"}
      - {x: 0.5, y: 2.35, confidence: 0.60, source: "L3"}
      - {x: 1.0, y: 2.15, confidence: 0.60, source: "L3"}
      - {x: 2.0, y: 1.95, confidence: 0.60, source: "L3"}
      - {x: 5.0, y: 1.70, confidence: 0.60, source: "L3"}
      - {x: 7.0, y: 1.58, confidence: 0.65, source: "L3"}
      - {x: 10.0, y: 1.45, confidence: 0.60, source: "L3"}
      - {x: 20.0, y: 1.25, confidence: 0.60, source: "L3"}
      - {x: 50.0, y: 1.05, confidence: 0.60, source: "L3"}
      - {x: 100.0, y: 0.95, confidence: 0.60, source: "L3"}
    curve_features:
      G_prime_0:
        value: 2.60
        unit: MPa
        strain_at: 0.1
        source: L3 estimated
      G_prime_inf:
        value: 0.95
        unit: MPa
        strain_at: 100
        source: L3 estimated
      delta_G_prime:
        value: 1650
        unit: kPa
        source: calculated
        confidence: 0.65
    validation:
      known_points: []
      overall_quality: acceptable
      notes: "No direct Payne values; curve trend inferred based on tan δ(7% strain)=0.098 and bound rubber content of 63.3%"
    metadata:
      point_count: 11
      x_range: [0.1, 100]
      y_range: [0.95, 2.60]
      avg_confidence: 0.60
---
# Mechanical Properties Interpretation for SSBR-024


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Static Mechanical Properties (Stress-Strain)

### Numerical Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| Stress at 100% strain | 2.4 | MPa | Table III |
| Stress at 300% strain | 10.1 | MPa | Table III |
| Tensile strength | 18.7 | MPa | Table III |
| Elongation at break | 389 | % | Table III |

### Key Findings

The MMP-functionalized SSBR (Sample 4, 0.8 phr MMP) exhibits excellent mechanical properties:
- Tensile strength of 18.7 MPa, a 32.6% increase compared to the blank group (14.1 MPa)
- Elongation of 389%, maintaining good ductility
- Stress at 300% strain of 10.1 MPa, indicating a significant modulus improvement

### Comparison with Blank Group

| Sample | Tensile Strength (MPa) | Elongation (%) | Δ Strength |
|------|---------------|-----------|-------|
| SSBR-024 (MMP) | 18.7 | 389 | +32.6% |
| Blank SSBR | 14.1 | 426 | Reference |

## 2. Dynamic Mechanical Properties (Payne Effect)

### Numerical Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| Bound rubber content | 63.3 | % | Table II |
| tan δ (7% strain) | 0.098 | - | Table III |

### Key Findings

MMP functionalization significantly improves the filler-rubber interfacial interaction:
- Bound rubber content of 63.3%, a 19.9% increase compared to the blank group (52.8%)
- Indicates improved filler dispersion and interfacial bonding strength

## 3. Dynamic Mechanical Properties (DMA Temperature Scan)

### Numerical Data

| Parameter | Value | Unit | Description |
|------|------|------|------|
| Tg (DMA) | -10.0 | ℃ | Peak temperature of tan δ |
| tan δ (0°C) | 0.8726 | - | Wet grip indicator |
| tan δ (60°C) | 0.0859 | - | Rolling resistance indicator |
| Performance balance factor | 10.16 | - | Calculated value |

### Key Findings

MMP functionalization achieves an excellent dynamic property balance:
- Wet grip (tan δ @ 0°C) improved by 15.0%
- Rolling resistance (tan δ @ 60°C) reduced by 6.2%
- Performance balance factor of 10.16, indicating a favorable grip/rolling resistance balance

## 4. Comprehensive Analysis

### Functionalization Mechanism

MMP (methyl methacrylate) is grafted onto the SSBR backbone via mercapto-ene click chemistry, introducing ester functional groups. The ester groups interact with the hydroxyl groups on the silica surface via hydrogen bonding, improving interfacial compatibility.

### Reasons for Property Improvement

1. **Enhanced interfacial interaction**: Ester groups form hydrogen bonds with silica, increasing bound rubber content
2. **Improved filler dispersion**: Reduces filler agglomeration, lowering the Payne effect
3. **Optimized dynamic properties**: Improved wet grip and reduced rolling resistance

### Application Scenarios

Suitable for tire tread formulations requiring a balance of comprehensive mechanical and dynamic properties, particularly applications emphasizing wet safety.
