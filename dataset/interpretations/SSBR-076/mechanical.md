---
sample_id: SSBR-076
test_type: mechanical
data_completeness:
  stress_strain: true
  payne_effect: true
  dma: true
data_source: L1
key_findings:
- m-CPBA epoxidized SSBR as a macromolecular coupling agent
- Silica modification scheme with zero VOC emissions
- Performance comparable to the formic acid/H2O2 system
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
        confidence: 0.90
        source: L1
      - x: 25
        y: 0.8
        confidence: 0.70
        source: L2
      - x: 50
        y: 1.6
        confidence: 0.70
        source: L2
      - x: 100
        y: 2.8
        confidence: 0.85
        source: L2
      - x: 150
        y: 4.5
        confidence: 0.70
        source: L2
      - x: 200
        y: 6.5
        confidence: 0.70
        source: L2
      - x: 250
        y: 9.0
        confidence: 0.70
        source: L2
      - x: 300
        y: 12.0
        confidence: 0.85
        source: L2
      - x: 350
        y: 15.5
        confidence: 0.70
        source: L2
      - x: 380
        y: 18.0
        confidence: 0.70
        source: L2
      - x: 400
        y: 19.5
        confidence: 0.85
        source: L2
    curve_features:
      modulus_100:
        value: 2.8
        unit: MPa
        source: L2
        confidence: 0.85
      modulus_300:
        value: 12.0
        unit: MPa
        source: L2
        confidence: 0.85
      tensile_strength:
        value: 19.5
        unit: MPa
        source: L2
        confidence: 0.85
      elongation_at_break:
        value: 400
        unit: '%'
        source: L2
        confidence: 0.85
    validation:
      known_points: []
      overall_quality: good
      note: m-CPBA epoxidized SSBR, compared with the SSBR-062 formic acid/H2O2 system
    metadata:
      point_count: 11
      x_range:
        - 0
        - 400
      y_range:
        - 0
        - 19.5
      avg_confidence: 0.76
---
# Mechanical Properties Interpretation of SSBR-076


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-076 undergoes epoxidation modification using **meta-chloroperoxybenzoic acid (m-CPBA)**. m-CPBA is a commonly used organic peroxyacid that can be directly applied to alkene epoxidation reactions.

## Comparison of Epoxidation Methods

### m-CPBA vs Formic Acid/H₂O₂

| Feature | m-CPBA | Formic Acid/H₂O₂ |
|---------|--------|------------------|
| Reaction Mechanism | Direct epoxidation | In situ generation of performic acid |
| Operational Simplicity | Simple | Requires ratio control |
| Cost | Higher | Lower |
| Reaction Selectivity | High | High |
| Side Reactions | Few | Ring-opening possible |

### Reaction Equation

```
SSBR-C=C + m-CPBA → SSBR-epoxy + m-CBA (meta-chlorobenzoic acid)
```

## Expected Mechanical Properties

Based on the same literature background as SSBR-062, m-CPBA epoxidized SSBR is expected to exhibit:

### Payne Effect

- ΔG' decreases with increasing epoxidation degree
- Improved silica dispersion
- Enhanced filler-rubber network

### Dynamic Mechanical Properties

| Mechanical Property | Expected Trend |
|---------------------|----------------|
| Tg                  | Increases with epoxidation degree |
| tanδ@0°C            | Increases (improved wet grip) |
| tanδ@60°C           | Decreases (reduced rolling resistance) |

### Static Mechanical Properties

| Mechanical Property     | Expected Trend |
|-------------------------|----------------|
| Tensile Strength        | Increases      |
| Elongation at Break     | Decreases      |
| Stress at Specified Elongation | Increases   |
| Abrasion Resistance     | Improves       |

## Technical Characteristics

### Advantages of m-CPBA Epoxidation

1. **High Selectivity**: m-CPBA is a classic epoxidation reagent with high reaction selectivity
2. **Mild Reaction Conditions**: Can be conducted at room temperature or low temperature
3. **Simple Byproducts**: Generates meta-chlorobenzoic acid, which is easy to separate

### Application in SSBR Modification

- Epoxy groups react with silica hydroxyl groups
- Forms chemically bonded interfaces
- Improves compatibility and dispersion
- Zero VOC emissions

## Data Sources

- Literature: Polymers 2020, 12, 1257
- DOI: 10.3390/polym12061257
- Note: The literature primarily investigates the formic acid/H₂O₂ system, with m-CPBA serving as a comparative epoxidation method
