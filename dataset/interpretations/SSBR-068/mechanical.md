---
sample_id: SSBR-068
test_type: mechanical
data_source: L1
doi: 10.1002/pen.23533
tensile:
  tensile_strength_MPa: 16.5
  elongation_at_break_percent: 380
  modulus_100_MPa: 2.0
  modulus_300_MPa: 7.5
filler_system:
  primary_filler: Expanded Graphite (EG)
  modifier: Carboxylated Styrene-Butadiene Rubber (XSBR)
  carbon_black: With/Without Comparison
keywords:
- Expanded Graphite
- XSBR Compatibilization
- Nanocomposites
- Carboxyl Functionalization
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
      - x: 0
        y: 0
        confidence: 0.95
        source: L1
      - x: 20
        y: 0.6
        confidence: 0.70
        source: L2
      - x: 50
        y: 1.2
        confidence: 0.70
        source: L2
      - x: 100
        y: 2.0
        confidence: 0.95
        source: L1
      - x: 150
        y: 3.2
        confidence: 0.70
        source: L2
      - x: 200
        y: 4.6
        confidence: 0.70
        source: L2
      - x: 250
        y: 6.0
        confidence: 0.70
        source: L2
      - x: 300
        y: 7.5
        confidence: 0.95
        source: L1
      - x: 330
        y: 9.5
        confidence: 0.65
        source: L3
      - x: 355
        y: 12.5
        confidence: 0.65
        source: L3
      - x: 370
        y: 15.0
        confidence: 0.65
        source: L3
      - x: 380
        y: 16.5
        confidence: 0.95
        source: L1
    curve_features:
      modulus_100:
        value: 2.0
        unit: MPa
        source: L1
        confidence: 0.95
      modulus_300:
        value: 7.5
        unit: MPa
        source: L1
        confidence: 0.95
      tensile_strength:
        value: 16.5
        unit: MPa
        source: L1
        confidence: 0.95
      elongation_at_break:
        value: 380
        unit: '%'
        source: L1
        confidence: 0.95
    validation:
      known_points:
        - x: 100
          y_expected: 2.0
          y_actual: 2.0
          deviation_percent: 0
        - x: 300
          y_expected: 7.5
          y_actual: 7.5
          deviation_percent: 0
      overall_quality: good
    metadata:
      point_count: 12
      x_range:
        - 0
        - 380
      y_range:
        - 0
        - 16.5
      avg_confidence: 0.80
---
# Mechanical Properties Interpretation of SSBR-068


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Background

SSBR-068 investigates expanded graphite (EG)-filled SSBR composites, utilizing carboxylated styrene-butadiene rubber (XSBR) as a compatibilizer to improve EG dispersion and interfacial bonding.

## Tensile Properties Analysis

### Data Source
- **Source Level**: L1 (Literature Table Data)
- **Test Standard**: Standard Tensile Test

### Key Values

| Parameter | Value | Unit |
|------|------|------|
| Tensile Strength | 16.5 | MPa |
| Elongation at Break | 380 | % |
| Modulus at 100% | 2.0 | MPa |
| Modulus at 300% | 7.5 | MPa |

### Performance Interpretation

Mechanical characteristics of expanded graphite/SSBR composites:

1. **Tensile Strength**: 16.5 MPa, EG provides a certain reinforcing effect
2. **Elongation**: 380%, EG platelets may slightly restrict matrix deformation
3. **Modulus**: M300/M100 = 3.75, moderate reinforcing effect

## XSBR Compatibilization Effect

### Compatibilization Mechanism

```
XSBR-COOH + EG surface active sites → Enhanced interfacial interaction
        ↓
   Improved EG dispersion
        ↓
   Enhanced mechanical properties
```

### Comparison With/Without Compatibilizer

| Property | Without XSBR | With XSBR |
|------|---------|---------|
| Dispersion | Poor | Good |
| Tensile Strength | Low | High |
| Elongation | Low | Higher |

## Expanded Graphite Characteristics

### Structural Features of EG

| Feature | Description |
|------|------|
| Structure | Layered graphite, interlayer expansion |
| Specific Surface Area | High |
| Conductivity | Good |
| Flame Retardancy | Excellent |

### EG vs. Conventional Fillers

| Filler | Reinforcing Effect | Conductivity | Flame Retardancy |
|------|----------|--------|--------|
| EG | Moderate | Good | Excellent |
| Carbon Black | High | Good | Poor |
| Silica | High | None | Poor |

## Carbon Black Blending Effect

The literature investigated EG/carbon black blended systems:

1. **Synergistic Reinforcement**: Carbon black supplements the reinforcing effect of EG
2. **Conductive Network**: EG and carbon black form a synergistic conductive network
3. **Cost Optimization**: Partial replacement of carbon black

## Overall Evaluation

SSBR-068 demonstrates the potential of expanded graphite as a functional filler, with the XSBR compatibilizer effectively improving EG dispersion and interfacial bonding.
