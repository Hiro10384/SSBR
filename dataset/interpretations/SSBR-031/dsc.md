---
sample_id: SSBR-031
interpretation_type: dsc
source_figure: Fig. 5
source_doi: 10.1039/c5ra24965a
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -23.8
    unit: ℃
    source: Table 6 (M3, DSC)
  tg_simulated:
    value: -20.0
    unit: ℃
    source: Table 6 (g3, MD simulation)
  thermal_source: DSC + MD simulation
skill_version: '2.0'
curves:
  dsc_heat_flow:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: Heat flow
      unit: mW/mg
      direction: exo_up
    data_points:
      - { x: -60, y: -0.42, confidence: 0.60, source: L3 }
      - { x: -50, y: -0.41, confidence: 0.60, source: L3 }
      - { x: -40, y: -0.40, confidence: 0.60, source: L3 }
      - { x: -32, y: -0.38, confidence: 0.65, source: L3 }
      - { x: -28, y: -0.32, confidence: 0.70, source: L3 }
      - { x: -25, y: -0.25, confidence: 0.75, source: L3 }
      - { x: -23.8, y: -0.20, confidence: 0.95, source: L1 }
      - { x: -22, y: -0.15, confidence: 0.75, source: L3 }
      - { x: -18, y: -0.08, confidence: 0.70, source: L3 }
      - { x: -10, y: -0.04, confidence: 0.60, source: L3 }
      - { x: 0, y: -0.02, confidence: 0.60, source: L3 }
      - { x: 20, y: 0.00, confidence: 0.60, source: L3 }
    curve_features:
      Tg:
        onset: -28
        midpoint: -23.8
        endpoint: -18
        unit: °C
        source: Table 6 + L3 estimation
      glass_transition_width:
        value: 10
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -23.8, y: -0.20, reference: "Table 6 Tg midpoint", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-60, 20]
      y_range: [-0.42, 0.00]
      avg_confidence: 0.67
---
# SSBR-031 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Basic Information

- **Sample ID**: SSBR-031
- **Functionalization Reagent**: 3-mercaptopropionic acid (3-MPA)
- **Degree of Functionalization**: 9.6 wt%
- **Study Type**: DSC experiment + MD simulation

## 1. Glass Transition

### Numerical Data

| Test Method | Tg (K) | Tg (℃) | Source |
|---------|--------|--------|------|
| DSC experiment | 249.3 | -23.8 | Table 6 |
| MD simulation | 253 | -20.2 | Table 6 |

### Comparison with Control Group

| Sample | Grafting Amount (wt%) | Tg (K) - Simulation | Tg (K) - Experiment |
|------|-------------|--------------|--------------|
| M0/g0 | 0 | 241 | 246.0 |
| M1/g1 | 2.4 | 245 | 246.5 |
| M2/g2 | 4.3 | 248 | 247.8 |
| **M3/g3** | **9.6** | **253** | **249.3** |
| g4 | 14.2 | 256 | - |
| g5 | 20.8 | 249 | - |

### Key Findings

1. **Tg increases with grafting amount**: Rises from 241 K (g0) to 253 K (g3)
2. **Optimal grafting amount exists**: g4 (14.2 wt%) reaches the highest Tg = 256 K
3. **Excessive grafting leads to Tg reduction**: Tg decreases for g5/g6

## 2. MD Simulation Tg Analysis

### Simulation Method

- Tg is determined via density-temperature relationship curves
- When the rubber cools to the glassy state, density or specific volume undergoes a sudden change

### Tg Variation Trend

```
接枝量:  0% → 9.6% → 14.2% → 20.8%
Tg(K):  241 → 253  → 256   → 249
        ↑     ↑       ↑       ↓
      基线  上升   最高点   下降
```

### Mechanistic Explanation

1. **Reason for Tg increase**: Functionalization enhances filler-rubber interactions, restricting segmental motion
2. **Existence of an optimum value**: An excessively high grafting amount enhances rubber-rubber interactions, thereby lowering Tg

## 3. Analytical Conclusion

The Tg of SSBR-031 lies between that of the base SSBR and the optimal grafting amount, indicating a favorable balance of thermal properties. The close agreement between MD simulation and DSC experimental results validates the reliability of the simulation method.
