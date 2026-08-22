---
sample_id: SSBR-030
interpretation_type: mechanical
source_figure: Table 5, Table 6, Fig. 9
source_doi: 10.1039/c4ra09492a
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- payne
- dma
data:
  activation_energy:
    value: 17.7
    unit: kJ/mol
    source: Table 5
  tg_dma:
    value: 0.1
    unit: ℃
    source: Table 6
  tan_delta_max:
    value: 1.3
    unit: '-'
    source: Table 6
skill_version: '2.0'
curves:
  stress_strain:
    x_axis:
      label: strain
      unit: '%'
    y_axis:
      label: stress
      unit: MPa
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: v1.0 data
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: v1.0 data
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: v1.0 data
        confidence: null
      elongation_at_break:
        value: null
        unit: '%'
        source: v1.0 data
        confidence: null
    validation:
      known_points: []
      overall_quality: pending
    metadata:
      point_count: 0
      x_range:
      - 0
      - 0
      y_range:
      - 0
      - 0
      avg_confidence: 0
  dma_tan_delta:
    x_axis:
      label: temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - { x: -60, y: 0.03, confidence: 0.65, source: L3 }
      - { x: -50, y: 0.04, confidence: 0.65, source: L3 }
      - { x: -40, y: 0.06, confidence: 0.65, source: L3 }
      - { x: -30, y: 0.10, confidence: 0.65, source: L3 }
      - { x: -20, y: 0.20, confidence: 0.65, source: L3 }
      - { x: -10, y: 0.55, confidence: 0.65, source: L3 }
      - { x: 0, y: 1.20, confidence: 0.70, source: L3 }
      - { x: 0.1, y: 1.30, confidence: 0.95, source: L1 }
      - { x: 10, y: 0.75, confidence: 0.65, source: L3 }
      - { x: 20, y: 0.40, confidence: 0.65, source: L3 }
      - { x: 30, y: 0.25, confidence: 0.65, source: L3 }
      - { x: 40, y: 0.18, confidence: 0.65, source: L3 }
      - { x: 50, y: 0.14, confidence: 0.65, source: L3 }
      - { x: 60, y: 0.11, confidence: 0.65, source: L3 }
      - { x: 70, y: 0.09, confidence: 0.65, source: L3 }
    curve_features:
      tan_delta_0C:
        value: 1.20
        unit: '-'
        source: L3 interpolated
        confidence: 0.70
      tan_delta_60C:
        value: 0.11
        unit: '-'
        source: L3 interpolated
        confidence: 0.65
      tan_delta_max:
        value: 1.30
        unit: '-'
        source: Table 6
        confidence: 0.95
      Tg:
        value: 0.1
        unit: °C
        method: peak
        source: Table 6
        confidence: 0.95
    validation:
      known_points:
        - { x: 0.1, y: 1.30, reference: "Table 6 tan δ max", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 15
      x_range: [-60, 70]
      y_range: [0.03, 1.30]
      avg_confidence: 0.70
  payne_storage_modulus:
    x_axis:
      label: strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: storage modulus G'
      unit: MPa
    data_points: []
    curve_features:
      G_prime_0:
        value: null
        unit: MPa
        strain_at: 0.28
        source: pending
      G_prime_inf:
        value: null
        unit: MPa
        strain_at: 42
        source: pending
      delta_G_prime:
        value: null
        unit: kPa
        source: v1.0 data
        confidence: null
    validation:
      known_points: []
      overall_quality: pending
    metadata:
      point_count: 0
      x_range:
      - 0.1
      - 100
      y_range:
      - 0
      - 3
      avg_confidence: 0
---
# Mechanical Properties Interpretation of SSBR-030


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data awaits supplementation.

## 1. Dynamic Mechanical Properties (Payne Effect)

### Numerical Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| Activation Energy Ea | 17.7 | kJ/mol | Table 5 |

### Key Findings

The 3-MPA functionalized SSBR (M3, 9.6 wt% modifier) exhibits the highest activation energy:
- Activation energy of 17.7 kJ/mol, representing a 56.6% increase compared to the blank sample (11.3 kJ/mol)
- Indicates a more stable filler-rubber-filler network
- The filler network transitions from "filler-filler" associations to "filler-rubber-filler" connections

### Functionalization Mechanism

3-mercaptopropionic acid (3-MPA) is grafted onto the vinyl groups of the 1,2-polybutadiene side chains of SSBR via thiol-ene click chemistry, introducing carboxyl functional groups. The carboxyl groups form hydrogen bonds with the silanol groups on the silica surface, enhancing interfacial interactions.

## 2. Dynamic Mechanical Properties (DMA Temperature Scan)

### Numerical Data

| Parameter | Value | Unit | Description |
|------|------|------|------|
| Tg (DMA) | 0.1 | ℃ | Peak temperature of tan δ |
| tan δ max | 1.30 | - | Energy dissipation in the glass transition region |

### Key Findings

1. **Significant increase in Tg**: Rises from -5.9°C (blank sample) to 0.1°C, indicating that strong interfacial interactions restrict segmental motion
2. **Increase in tan δ max**: Rises from 1.07 to 1.30, indicating that more polymer chains participate in the glass transition
3. **Mechanistic explanation**: Improved filler dispersion reduces the number of rubber chains "trapped" within filler agglomerates, allowing more chain segments to participate in the transition

### Comparison with Control Groups

| Sample | Tg (℃) | tan δ max | Ea (kJ/mol) |
|------|--------|-----------|-------------|
| SSBR-030 (M3) | 0.1 | 1.30 | 17.7 |
| M2 | -2.7 | 1.19 | 14.2 |
| M1 | -3.9 | 1.11 | 12.8 |
| M0 (Blank) | -5.9 | 1.07 | 11.3 |

## 3. Comprehensive Analysis

### Mechanisms of Performance Improvement

1. **Increased surface energy**: Introduction of carboxyl groups raises the polar component of surface energy from 0.9 mJ/m² to 4.8 mJ/m²
2. **Enhanced adhesion energy**: Filler-rubber adhesion energy (Wrf) increases from 51.2 to 62.1 mJ/m²
3. **Suppression of flocculation**: Filler flocculation driving force (ΔW) decreases from 13.0 to 4.6 mJ/m²

### Application Scenarios

Suitable for green tire tread formulations requiring high interfacial strength, good filler dispersion, and excellent dynamic mechanical performance.
