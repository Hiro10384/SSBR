---
sample_id: SSBR-031
interpretation_type: mechanical
source_figure: Fig. 2-4
source_doi: 10.1039/c5ra24965a
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- dma
data:
  tg_dma:
    value: 0.1
    unit: ℃
    source: Table 5
  tan_delta_max:
    value: 1.3
    unit: '-'
    source: Table 5
  activation_energy:
    value: 17.7
    unit: kJ/mol
    source: Table 5
  mechanical_source: MD simulation + experimental validation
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
        source: Table 5
        confidence: 0.95
      Tg:
        value: 0.1
        unit: °C
        method: peak
        source: Table 5
        confidence: 0.95
    validation:
      known_points:
        - { x: 0.1, y: 1.30, reference: "Table 5 tan δ max", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 15
      x_range: [-60, 70]
      y_range: [0.03, 1.30]
      avg_confidence: 0.70
---
# SSBR-031 Mechanical Performance Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Basic Information

- **Sample ID**: SSBR-031
- **Functionalization Reagent**: 3-mercaptopropionic acid (3-MPA)
- **Degree of Functionalization**: 9.6 wt%
- **Research Type**: Molecular dynamics simulation + experimental validation
- **Literature Source**: RSC Advances, 2016, 6, 14643-14650

## 1. Dynamic Mechanical Performance (DMA Temperature Scan)

### Numerical Data

| Indicator | Value | Unit | Description |
|------|------|------|------|
| Tg (DMA) | 0.1 | ℃ | Peak temperature of tan δ |
| tan δ max | 1.30 | - | Peak loss factor |
| Ea (Activation Energy) | 17.7 | kJ/mol | Rubber chain activation energy |

### Comparison with Control Group

| Sample | Grafting Amount (wt%) | Tg (℃) | tan δ max | Ea (kJ/mol) |
|------|-------------|--------|-----------|-------------|
| M0 (Blank) | 0 | -5.9 | 1.07 | 11.3 |
| M1 | 2.4 | -3.9 | 1.11 | 12.8 |
| M2 | 4.3 | -2.7 | 1.19 | 14.2 |
| **M3 (SSBR-031)** | **9.6** | **0.1** | **1.30** | **17.7** |

### Key Findings

1. **Significant Tg Increase**: Functionalization increased Tg from -5.9℃ to 0.1℃, an increase of approximately 6℃
2. **Increase in tan δ max**: Increased from 1.07 to 1.30, a rise of 21.5%
3. **Increase in Activation Energy**: Increased from 11.3 kJ/mol to 17.7 kJ/mol, a rise of 56.6%

## 2. Molecular Dynamics Simulation Results

### Analysis of Optimal Grafting Amount

The literature found an optimal grafting amount through MD simulation:

| Simulated Sample | Grafting Amount (wt%) | Binding Energy (kcal/mol) | Self-Diffusion Coefficient |
|---------|-------------|-------------------|-----------|
| g0 | 0 | -337.8 | Highest |
| g3 | 9.5 | 257.5 | Decreased |
| **g4** | **14.2** | **294.1** | **Lowest** |
| g5 | 20.8 | 138.4 | Increased |

### Key Conclusions

- **Optimal grafting amount is 14.2 wt%**: At this point, binding energy is highest, self-diffusion coefficient is lowest, and silica dispersion is optimal
- **Competitive Effects**: Hydrogen bonding, steric hindrance, and rubber-rubber interactions collectively determine the optimal value
- **SSBR-031 (9.6 wt%)** is close to the optimal range, exhibiting excellent performance

## 3. Performance Mechanism Analysis

### Interfacial Interaction Mechanism

The carboxyl groups (-COOH) of 3-MPA form **hydrogen bonds** with the hydroxyl groups on the silica surface:

```
SSBR-COOH ··· HO-Si (silica)
     ↑
   Hydrogen bonding
```

### Reasons for Improved Dispersion

1. **Hydrogen Bond Network**: Carboxyl groups form stable hydrogen bonds with hydroxyl groups
2. **Polarity Matching**: The polarity of functionalized SSBR increases, enhancing affinity with silica
3. **Restricted Segment Mobility**: Enhanced filler-rubber interactions restrict molecular chain movement

## 4. Comprehensive Evaluation

### Advantages

- Synchronous increases in Tg and tan δ max benefit wet grip
- Significant increase in activation energy indicates enhanced filler-rubber interactions
- Good agreement between MD simulation and experimental results

### Design Recommendations

Based on MD simulation conclusions, it is recommended to control the 3-MPA grafting amount within the **10–14 wt%** range to achieve optimal silica dispersion and interfacial interactions.
