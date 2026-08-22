---
sample_id: SSBR-051
test_type: mechanical
data_source: L2
doi: 10.1016/j.polymer.2010.03.006
figures:
- id: Fig.5
  type: tan_delta
  description: Loss factor temperature scan
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    data_points:
      - { x: -80, y: 0.03, confidence: 0.70, source: "L2 Fig.5 estimated reading (TBCSi-SSBR)" }
      - { x: -60, y: 0.06, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: -50, y: 0.12, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: -40, y: 0.30, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: -35, y: 0.55, confidence: 0.75, source: "L2 Fig.5 estimated reading" }
      - { x: -30, y: 0.78, confidence: 0.75, source: "L2 Fig.5 estimated reading" }
      - { x: -25, y: 0.90, confidence: 0.80, source: "L2 Fig.5 peak ~0.9" }
      - { x: -20, y: 0.82, confidence: 0.75, source: "L2 Fig.5 estimated reading" }
      - { x: -15, y: 0.60, confidence: 0.75, source: "L2 Fig.5 estimated reading" }
      - { x: -10, y: 0.40, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 0, y: 0.22, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 10, y: 0.15, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 20, y: 0.12, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 30, y: 0.10, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 40, y: 0.09, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 50, y: 0.08, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
      - { x: 60, y: 0.07, confidence: 0.70, source: "L2 Fig.5 estimated reading" }
    curve_features:
      Tg_tan_delta_peak:
        value: -25
        unit: °C
        source: Fig.5 TBCSi-SSBR peak
        confidence: 0.80
      tan_delta_max:
        value: 0.90
        unit: dimensionless
        source: Fig.5 ~0.9 (lower than control ~1.2)
        confidence: 0.80
      tan_delta_0C:
        value: 0.22
        unit: dimensionless
        source: L3 estimated from Fig.5
        confidence: 0.70
      tan_delta_60C:
        value: 0.07
        unit: dimensionless
        source: L3 estimated from Fig.5
        confidence: 0.70
      Tg:
        value: -25
        unit: °C
        method: tan_delta_peak
        source: Fig.5
        confidence: 0.80
      peak_broadening:
        description: Peak broadening caused by TBCSi functionalization
        source: Fig.5
    validation:
      known_points:
        - { x: -25, y: 0.90, reference: "tan δ max ~0.9", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-80, 60]
      y_range: [0.03, 0.90]
      avg_confidence: 0.72
---
# Mechanical Properties Interpretation of SSBR-051


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Information

| Parameter | Value |
|------|------|
| Sample ID | SSBR-051 |
| Functionalizing Agent | tert-butylchlorodiphenylsilane (TBCSi) |
| Core Functional Group | Silicon-based |
| Filler System | Carbon black filled |
| Application Scenario | Carbon black-filled SSBR composites |

## Research Background

This study investigates the impact of bulky end-functional groups on the structure and properties of SSBR. Using tert-butylchlorodiphenylsilane (TBCSi) as the functionalizing agent, bulky silicon-based terminal groups were introduced.

## Dynamic Mechanical Analysis (Fig. 5)

### Loss Factor Temperature Scan

| Parameter | Control SSBR | TBCSi-SSBR |
|------|-----------|------------|
| Tg (tan δ peak) | Baseline | Slightly ↑ |
| tan δ max | ~1.2 | ~0.9 |
| Peak Width | Narrow | Broad |

### Key Findings

1. **Bulky Group Effect**
   - TBCSi introduces bulky silicon-based terminal groups
   - Restricts chain-end mobility degrees of freedom
   - Affects molecular chain relaxation behavior

2. **Carbon Black Interaction**
   - Silicon-based groups interact with the carbon black surface
   - May enhance the rubber-carbon black interface
   - Reduced tan δ peak indicates improved interface

3. **Temperature Dependence**
   - Broadening of the loss peak in the Tg region
   - Indicates an increased restricted range of segmental motion
   - Increased interfacial layer thickness

## Static Mechanical Properties

| Property | Control SSBR | TBCSi-SSBR |
|----------|-----------|------------|
| Tensile Strength | Baseline | Slightly ↑ |
| Elongation at Break | Baseline | Slightly ↓ |
| Modulus | Baseline | ↑ |

## Conclusion

Through end-chain bulky silicon-based functionalization, SSBR-051:
- Influences molecular chain dynamic behavior
- Improves interfacial interaction with carbon black
- Provides a reference for end-chain functionalization design
