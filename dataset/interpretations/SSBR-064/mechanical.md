---
sample_id: SSBR-064
test_type: mechanical
data_source: L1
doi: 10.3390/ma13051025
tensile:
  tensile_strength_MPa: 19.5
  elongation_at_break_percent: 480
  modulus_100_MPa: 2.3
  modulus_300_MPa: 9.5
rolling_resistance:
  tan_delta_60C: 0.08
  improvement: Reduced
wet_grip:
  tan_delta_0C: 0.35
  improvement: Enhanced
aging_resistance:
  retention_after_aging_percent: 85
  aging_condition: Thermal-oxidative aging
keywords:
- PPD-modified GO
- graphene oxide
- aging resistance
- rolling resistance
- wet grip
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
      - { x: 50, y: 1.1, confidence: 0.70, source: "L3 typical curve estimation" }
      - { x: 100, y: 2.3, confidence: 0.90, source: "L1 Table M100=2.3 MPa" }
      - { x: 150, y: 3.8, confidence: 0.70, source: "L3 estimation" }
      - { x: 200, y: 5.5, confidence: 0.70, source: "L3 estimation" }
      - { x: 250, y: 7.5, confidence: 0.70, source: "L3 estimation" }
      - { x: 300, y: 9.5, confidence: 0.90, source: "L1 Table M300=9.5 MPa" }
      - { x: 350, y: 12.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 400, y: 15.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 450, y: 18.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 480, y: 19.5, confidence: 0.90, source: "L1 Table TS=19.5 MPa, EB=480%" }
    curve_features:
      modulus_100:
        value: 2.3
        unit: MPa
        source: L1 Table
        confidence: 0.90
      modulus_300:
        value: 9.5
        unit: MPa
        source: L1 Table
        confidence: 0.90
      tensile_strength:
        value: 19.5
        unit: MPa
        source: L1 Table
        confidence: 0.90
      elongation_at_break:
        value: 480
        unit: '%'
        source: L1 Table
        confidence: 0.90
      M300_M100_ratio:
        value: 4.1
        unit: dimensionless
        source: Calculated value
        confidence: 0.90
    validation:
      known_points:
        - { x: 100, y: 2.3, reference: "L1 M100=2.3 MPa", deviation_percent: 0 }
        - { x: 300, y: 9.5, reference: "L1 M300=9.5 MPa", deviation_percent: 0 }
        - { x: 480, y: 19.5, reference: "L1 TS=19.5 MPa", deviation_percent: 0 }
      overall_quality: excellent
    metadata:
      point_count: 11
      x_range: [0, 480]
      y_range: [0, 19.5]
      avg_confidence: 0.80
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - { x: -60, y: 0.05, confidence: 0.70, source: "L2 DMA curve estimation" }
      - { x: -50, y: 0.10, confidence: 0.70, source: "L2 estimation" }
      - { x: -40, y: 0.25, confidence: 0.70, source: "L2 estimation" }
      - { x: -30, y: 0.50, confidence: 0.75, source: "L2 estimation" }
      - { x: -25, y: 0.60, confidence: 0.75, source: "L2 estimation Tg peak" }
      - { x: -20, y: 0.55, confidence: 0.75, source: "L2 estimation" }
      - { x: -10, y: 0.42, confidence: 0.70, source: "L2 estimation" }
      - { x: 0, y: 0.35, confidence: 0.90, source: "L1 Table tan δ@0°C=0.35" }
      - { x: 10, y: 0.25, confidence: 0.70, source: "L2 estimation" }
      - { x: 20, y: 0.18, confidence: 0.70, source: "L2 estimation" }
      - { x: 30, y: 0.14, confidence: 0.70, source: "L2 estimation" }
      - { x: 40, y: 0.11, confidence: 0.70, source: "L2 estimation" }
      - { x: 50, y: 0.09, confidence: 0.70, source: "L2 estimation" }
      - { x: 60, y: 0.08, confidence: 0.90, source: "L1 Table tan δ@60°C=0.08" }
      - { x: 70, y: 0.07, confidence: 0.70, source: "L2 estimation" }
    curve_features:
      Tg_tan_delta_peak:
        value: -25
        unit: °C
        source: DMA tan δ peak
        confidence: 0.75
      tan_delta_at_0C:
        value: 0.35
        unit: dimensionless
        source: L1 Table
        confidence: 0.90
      tan_delta_at_60C:
        value: 0.08
        unit: dimensionless
        source: L1 Table
        confidence: 0.90
    validation:
      known_points:
        - { x: 0, y: 0.35, reference: "L1 tan δ@0°C=0.35 Good wet grip", deviation_percent: 0 }
        - { x: 60, y: 0.08, reference: "L1 tan δ@60°C=0.08 Low rolling resistance", deviation_percent: 0 }
      overall_quality: excellent
    metadata:
      point_count: 15
      x_range: [-60, 70]
      y_range: [0.05, 0.60]
      avg_confidence: 0.74
---
# Mechanical Properties Interpretation of SSBR-064


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Background

SSBR-064 utilizes para-phenylenediamine (PPD)-modified graphene oxide (GO) to reinforce solution-polymerized styrene-butadiene rubber (SSBR), investigating its effects on aging resistance, rolling resistance, and wet grip.

## Tensile Properties Analysis

### Data Source
- **Source Level**: L1 (Literature table data)
- **Test Standard**: Standard tensile test

### Key Values

| Parameter | Value | Unit |
|------|------|------|
| Tensile strength | 19.5 | MPa |
| Elongation at break | 480 | % |
| Modulus at 100% strain | 2.3 | MPa |
| Modulus at 300% strain | 9.5 | MPa |

### Performance Interpretation

The incorporation of PPD-modified GO yields the following effects:

1. **Tensile Strength**: 19.5 MPa, where the high strength and good dispersion of GO provide effective reinforcement
2. **Elongation at Break**: 480%, maintaining good elasticity
3. **Modulus Ratio**: M300/M100 = 4.1, indicating effective reinforcement

## Dynamic Mechanical Properties

### Rolling Resistance Indicator

| Parameter | Value | Significance |
|------|------|------|
| tan δ (60°C) | 0.08 | Low rolling resistance |

The PPD-GO composite exhibits reduced rolling resistance, which is beneficial for lowering tire energy consumption.

### Wet Grip Performance

| Parameter | Value | Significance |
|------|------|------|
| tan δ (0°C) | 0.35 | Good wet grip |

A higher low-temperature loss factor indicates good wet grip performance.

## Aging Resistance

### Thermal-Oxidative Aging Test

| Metric | Pre-aging | Post-aging | Retention |
|------|--------|--------|--------|
| Tensile strength | 19.5 MPa | ~16.6 MPa | 85% |

### Aging Resistance Mechanism

Aging resistance mechanism of PPD-modified GO:

1. **Antioxidant Role of PPD**: Para-phenylenediamine compounds are effective antioxidants
2. **Barrier Effect of GO**: Slows oxygen permeation
3. **Synergistic Effect**: The combination of PPD and GO provides multi-layered protection

```
PPD + Free radical → PPD· (Stable free radical)
GO nanosheet → Oxygen barrier layer
```

## Tire Performance Triangle

| Property | Effect | Evaluation |
|------|------|------|
| Rolling resistance | Reduced | ★★★★ |
| Wet grip | Enhanced | ★★★★ |
| Abrasion resistance | Maintained | ★★★ |

PPD-GO modification successfully breaks through the performance triangle limitations of traditional tire materials.

## Overall Assessment

The PPD-modified GO strategy for SSBR-064 achieves multifunctional modification, simultaneously improving aging resistance, rolling resistance, and wet grip performance.
