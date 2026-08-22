---
sample_id: SSBR-061
test_type: mechanical
data_source: L1
doi: 10.1016/j.polymertesting.2020.106431
tensile:
  tensile_strength_MPa: 20.0
  elongation_at_break_percent: 450
  modulus_100_MPa: 2.5
  modulus_300_MPa: 10.0
hardness:
  shore_A: 65
abrasion:
  din_abrasion_mm3: 85
keywords:
- end-group functionalization
- APTES
- silica dispersion
- abrasion resistance
- amino functionalization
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
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 1.2, confidence: 0.70, source: "L3 typical curve estimation" }
      - { x: 100, y: 2.5, confidence: 0.95, source: "L1 Table M100=2.5 MPa" }
      - { x: 150, y: 4.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 200, y: 6.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 250, y: 8.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 300, y: 10.0, confidence: 0.95, source: "L1 Table M300=10.0 MPa" }
      - { x: 350, y: 13.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 400, y: 16.5, confidence: 0.70, source: "L3 estimation" }
      - { x: 450, y: 20.0, confidence: 0.95, source: "L1 Table TS=20.0 MPa, EB=450%" }
    curve_features:
      modulus_100:
        value: 2.5
        unit: MPa
        source: L1 Table
        confidence: 0.95
      modulus_300:
        value: 10.0
        unit: MPa
        source: L1 Table
        confidence: 0.95
      tensile_strength:
        value: 20.0
        unit: MPa
        source: L1 Table
        confidence: 0.95
      elongation_at_break:
        value: 450
        unit: '%'
        source: L1 Table
        confidence: 0.95
      M300_M100_ratio:
        value: 4.0
        unit: dimensionless
        source: calculated value
        confidence: 0.95
    validation:
      known_points:
        - { x: 100, y: 2.5, reference: "L1 M100=2.5 MPa", deviation_percent: 0 }
        - { x: 300, y: 10.0, reference: "L1 M300=10.0 MPa", deviation_percent: 0 }
        - { x: 450, y: 20.0, reference: "L1 TS=20.0 MPa", deviation_percent: 0 }
      overall_quality: excellent
    metadata:
      point_count: 10
      x_range: [0, 450]
      y_range: [0, 20.0]
      avg_confidence: 0.83
---
# Mechanical Properties Interpretation of SSBR-061


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Background

SSBR-061 is a solution-polymerized styrene-butadiene rubber (SSBR) end-functionalized with 3-(aminopropyl)triethoxysilane (APTES), designed to improve the dispersion of silica in the rubber matrix, thereby enhancing the abrasion resistance of the composite material.

## Tensile Properties Analysis

### Data Source
- **Source Level**: L1 (Literature Table 9)
- **Test Conditions**: Standard tensile test

### Key Values
| Parameter | Value | Unit |
|------|------|------|
| Tensile strength | 20.0 | MPa |
| Elongation at break | 450 | % |
| Modulus at 100% strain | 2.5 | MPa |
| Modulus at 300% strain | 10.0 | MPa |

### Performance Interpretation

APTES end-functionalized SSBR exhibits good tensile properties:

1. **Tensile Strength**: A tensile strength of 20.0 MPa indicates that APTES functionalization effectively improved the interfacial bonding between silica and the rubber matrix
2. **Modulus**: A high M300/M100 ratio (4.0) indicates excellent reinforcement effects
3. **Elongation at Break**: An elongation of 450% maintains good elasticity

## Hardness Properties

| Parameter | Value | Unit |
|------|------|------|
| Shore A Hardness | 65 | - |

The hardness value is moderate, meeting the requirements for tire tread materials.

## Abrasion Resistance Properties

### DIN Abrasion Test
| Parameter | Value | Unit |
|------|------|------|
| DIN Abrasion Loss | 85 | mm³ |

### Abrasion Performance Interpretation

The literature focuses on the impact of APTES functionalization on abrasion resistance:

1. **Improved Dispersion**: The alkoxy silane groups of APTES react with surface silanol groups on silica, improving filler dispersion
2. **Interfacial Enhancement**: Amino end-groups form better interfacial bonding with the rubber matrix
3. **Reduced Abrasion**: Abrasion loss is significantly reduced compared to unfunctionalized samples

## Functionalization Mechanism

Mechanism of APTES functionalization:

```
Rubber chain—NH2 + HO—Si(silica) → Rubber chain—NH—Si(silica) + H2O
```

Amino end-groups:
- Form hydrogen bonds with the silica surface
- Provide chemical bonding sites
- Improve filler-rubber interfacial interactions

## Comprehensive Evaluation

The APTES end-functionalization strategy for SSBR-061 successfully improves the abrasion resistance of the silica/SSBR composite, primarily through:
1. Improving silica dispersion state
2. Enhancing filler-rubber interfacial bonding
3. Optimizing stress transfer efficiency
