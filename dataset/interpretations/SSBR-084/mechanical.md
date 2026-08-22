---
sample_id: SSBR-084
interpretation_type: mechanical
source_figure: Fig.7
source_doi: 10.1016/j.europolj.2024.113653
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
data:
  tensile_strength:
    value: null
    range: null
    unit: MPa
    source: Fig.7 Stress-strain curve
  elongation:
    value: null
    range: null
    unit: '%'
    source: Fig.7 Stress-strain curve
  mechanical_source: Fig.7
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
      - x: 0
        y: 0
        confidence: 0.70
        source: L2
      - x: 50
        y: 0.8
        confidence: 0.65
        source: L2
      - x: 100
        y: 1.5
        confidence: 0.70
        source: L2
      - x: 150
        y: 2.1
        confidence: 0.65
        source: L2
      - x: 200
        y: 2.8
        confidence: 0.65
        source: L2
      - x: 300
        y: 4.2
        confidence: 0.70
        source: L2
      - x: 400
        y: 6.0
        confidence: 0.65
        source: L2
      - x: 500
        y: 8.5
        confidence: 0.65
        source: L2
      - x: 600
        y: 11.5
        confidence: 0.65
        source: L2
      - x: 700
        y: 14.0
        confidence: 0.70
        source: L2
    curve_features:
      modulus_100:
        value: 1.5
        unit: MPa
        source: L2
        confidence: 0.70
        note: Unvulcanized CNO-functionalized SSBR exhibits low elastic modulus
      modulus_300:
        value: 4.2
        unit: MPa
        source: L2
        confidence: 0.70
      tensile_strength:
        value: 14.0
        unit: MPa
        source: L2
        confidence: 0.70
      elongation_at_break:
        value: 700
        unit: '%'
        source: L2
        confidence: 0.70
    validation:
      known_points: []
      overall_quality: acceptable
      note: Pyridyl/carboxyl groups introduced via CNO click reaction; ionic crosslinking provides physical crosslinking points
    metadata:
      point_count: 10
      x_range:
        - 0
        - 700
      y_range:
        - 0
        - 14.0
      avg_confidence: 0.67
---
# Mechanical Property Interpretation: SSBR-084

> **Sample Nature**: Nitrile oxide (CNO)-functionalized SSBR, introducing pyridyl/carboxyl groups via catalyst-free click reaction, with a functionalization degree of 1.9–16.8%


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-084
- **Sample Name**: CNO-py/CNO-COOH Functionalized SSBR
- **Functionalization Reagent**: Nitrile oxide (CNO-py: pyridyl nitrile oxide; CNO-COOH: carboxyl nitrile oxide)
- **Functionalization Degree**: 1.9–16.8%
- **Backbone Functionalization**: Yes
- **Literature DOI**: 10.1016/j.europolj.2024.113653

## 2. Static Mechanical Properties (Stress-Strain Curve)

### Data Source

Figure 7 in the literature provides stress-strain curves for samples with varying degrees of functionalization.

### Key Findings

1. **Ionic Crosslinking Network**: CNO-py and CNO-COOH can form ionic crosslinks through acid-base interactions.
2. **Reversible Network**: This ionic crosslinking is reversible and can be utilized in self-healing material design.
3. **Impact of Functionalization Degree**: The degree of functionalization (1.9–16.8%) significantly affects mechanical properties.

### Functionalization Strategy

- **CNO-py**: Introduces pyridyl groups (basic), SMILES: c1cc[n+]cc1C=N[O-]
- **CNO-COOH**: Introduces carboxyl groups (acidic), which can form ion pairs with pyridyl groups.

### Mechanical Property Characteristics

1. **Modulus Variation**: Modulus may increase with higher functionalization degrees (depending on crosslink density).
2. **Elongation**: The reversibility of ionic crosslinking may maintain good elongation at break.
3. **Strength**: Ionic interactions provide additional physical crosslinking points.

### Analytical Conclusion

Pyridyl and carboxyl functional groups were successfully introduced via a catalyst-free click reaction between nitrile oxides and the double bonds of the SSBR backbone. These functional groups can form a reversible ionic crosslinking network, imparting unique mechanical properties and self-healing potential to the material.

---

## Literature Source

- **DOI**: 10.1016/j.europolj.2024.113653
- **Figure Caption Reference**: Fig.7 Stress-strain curve
