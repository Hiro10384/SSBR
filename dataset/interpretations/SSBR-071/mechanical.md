---
sample_id: SSBR-071
test_type: mechanical
data_source: L1
doi: 10.5254/rct.16.84812
tensile:
  tensile_strength_MPa: 21.5
  elongation_at_break_percent: 450
  modulus_100_MPa: 2.6
  modulus_300_MPa: 11.0
hardness:
  shore_A: 66
coupling_agent:
  type: Si747
  loading: used in combination with silica
keywords:
- silane coupling agent
- Si747
- silica-silane reaction
- interfacial coupling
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
      - x: 0
        y: 0
        confidence: 0.95
        source: L1
      - x: 25
        y: 0.8
        confidence: 0.70
        source: L2
      - x: 50
        y: 1.5
        confidence: 0.70
        source: L2
      - x: 100
        y: 2.6
        confidence: 0.95
        source: L1
      - x: 150
        y: 4.3
        confidence: 0.70
        source: L2
      - x: 200
        y: 6.5
        confidence: 0.70
        source: L2
      - x: 250
        y: 8.8
        confidence: 0.70
        source: L2
      - x: 300
        y: 11.0
        confidence: 0.95
        source: L1
      - x: 350
        y: 14.0
        confidence: 0.70
        source: L2
      - x: 400
        y: 17.5
        confidence: 0.70
        source: L2
      - x: 430
        y: 20.0
        confidence: 0.65
        source: L3
      - x: 450
        y: 21.5
        confidence: 0.95
        source: L1
    curve_features:
      modulus_100:
        value: 2.6
        unit: MPa
        source: L1
        confidence: 0.95
      modulus_300:
        value: 11.0
        unit: MPa
        source: L1
        confidence: 0.95
      tensile_strength:
        value: 21.5
        unit: MPa
        source: L1
        confidence: 0.95
      elongation_at_break:
        value: 450
        unit: '%'
        source: L1
        confidence: 0.95
    validation:
      known_points:
        - x: 100
          y_expected: 2.6
          y_actual: 2.6
          deviation_percent: 0
        - x: 300
          y_expected: 11.0
          y_actual: 11.0
          deviation_percent: 0
      overall_quality: excellent
    metadata:
      point_count: 12
      x_range:
        - 0
        - 450
      y_range:
        - 0
        - 21.5
      avg_confidence: 0.80
---
# Mechanical Properties Interpretation of SSBR-071


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Background

SSBR-071 investigates the interfacial coupling mechanism and performance optimization of Si747 silane coupling agent in silica/SSBR composites.

## Tensile Properties Analysis

### Data Source
- **Source Level**: L1 (literature tabular data)
- **Test Standard**: Standard tensile test

### Key Values

| Parameter | Value | Unit |
|------|------|------|
| Tensile strength | 21.5 | MPa |
| Elongation at break | 450 | % |
| Modulus at 100% | 2.6 | MPa |
| Modulus at 300% | 11.0 | MPa |

### Performance Interpretation

Characteristics of Si747-coupled silica/SSBR composites:

1. **High tensile strength**: 21.5 MPa, indicating effective improvement of interfacial bonding by Si747
2. **Good elongation**: 450%, maintaining matrix elasticity
3. **High modulus ratio**: M300/M100 = 4.2, demonstrating excellent reinforcement effect

## Hardness Properties

| Parameter | Value | Unit |
|------|------|------|
| Shore A Hardness | 66 | - |

Moderate hardness, meeting requirements for tire applications.

## Si747 Coupling Mechanism

### Silane Coupling Agent Structure

Si747 is a bifunctional silane coupling agent containing the following structural moieties:
- Alkoxysilyl groups (react with silica)
- Polysulfide bonds or other reactive groups (react with rubber)

### Coupling Reaction Process

```
Step 1: Silane-silica reaction (mixing stage)
Si747-Si(OR)3 + HO-Si(silica) → Si747-Si-O-Si(silica)

Step 2: Silane-rubber reaction (curing stage)
Si747-Sx + rubber double bond → Si747-S-rubber
```

### Interfacial Structure

```
[silica]—O—Si—R—Sx—[rubber chain]
```

## Factors Affecting Coupling Efficiency

### Reaction Temperature

| Stage | Temperature | Primary Reaction |
|------|------|----------|
| Mixing | 140-160°C | Silane-silica |
| Curing | 160-180°C | Silane-rubber |

### Reaction Time

Extending mixing time helps improve coupling efficiency, but processing performance must be balanced.

## Overall Evaluation

SSBR-071 systematically investigates the interfacial chemistry of Si747 silane coupling agent, providing theoretical guidance for optimizing silica/SSBR composites.
