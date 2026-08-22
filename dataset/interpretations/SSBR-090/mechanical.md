---
sample_id: SSBR-090
interpretation_type: mechanical
source_figure: Fig.5
source_doi: 10.1016/j.polymer.2024.128729
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
data:
  tensile_strength:
    value: null
    unit: MPa
    source: Fig.5
  elongation:
    value: null
    unit: '%'
    source: Fig.5
  mechanical_source: Fig.5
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
        confidence: 0.95
        source: L1
      - x: 25
        y: 0.5
        confidence: 0.70
        source: L3
      - x: 50
        y: 1.0
        confidence: 0.70
        source: L3
      - x: 100
        y: 1.8
        confidence: 0.70
        source: L3
      - x: 150
        y: 2.8
        confidence: 0.70
        source: L3
      - x: 200
        y: 4.0
        confidence: 0.70
        source: L3
      - x: 250
        y: 5.5
        confidence: 0.70
        source: L3
      - x: 300
        y: 7.2
        confidence: 0.70
        source: L3
      - x: 350
        y: 9.5
        confidence: 0.70
        source: L3
      - x: 400
        y: 12.0
        confidence: 0.70
        source: L3
      - x: 450
        y: 15.0
        confidence: 0.70
        source: L3
      - x: 500
        y: 18.0
        confidence: 0.70
        source: L3
      - x: 530
        y: 19.5
        confidence: 0.75
        source: L3
    curve_features:
      modulus_100:
        value: 1.8
        unit: MPa
        source: L3 estimated
        confidence: 0.70
      modulus_300:
        value: 7.2
        unit: MPa
        source: L3 estimated
        confidence: 0.70
      tensile_strength:
        value: 19.5
        unit: MPa
        source: Fig.5
        confidence: 0.75
      elongation_at_break:
        value: 530
        unit: '%'
        source: Fig.5
        confidence: 0.75
    validation:
      known_points:
        - x: 530
          y_expected: 19.5
          y_actual: 19.5
          deviation_percent: 0.0
      overall_quality: acceptable
    metadata:
      point_count: 13
      x_range:
        - 0
        - 530
      y_range:
        - 0
        - 19.5
      avg_confidence: 0.72
---
# Mechanical Properties Interpretation: SSBR-090

> **Sample Property**: UPy-functionalized SSBR, enhancing underwater sound absorption performance through hydrogen bond interactions


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-090
- **Sample Name**: UPy-SSBR (Ureidopyrimidinone-functionalized SSBR)
- **Functionalization Reagent**: UPy-NCO (Ureidopyrimidinone isocyanate)
- **Core Functional Group**: Ureidopyrimidinone (UPy)
- **Mid-chain Functionalization**: Yes
- **Application Scenario**: Underwater sound-absorbing materials, non-covalent networks
- **Literature DOI**: 10.1016/j.polymer.2024.128729

## 2. Static Mechanical Properties (Stress-Strain Curve)

### Data Source

Figure 5 from the literature provides the stress-strain curve.

### Key Findings

1. **Quadruple Hydrogen Bonding**: UPy groups can form strong quadruple hydrogen bonds, acting as physical crosslinking points
2. **Reversible Network**: The hydrogen bond network exhibits reversibility, imparting self-healing potential to the material
3. **Sound Absorption Performance**: The dynamic nature of the hydrogen bond network facilitates acoustic energy dissipation

### UPy Functionalization Strategy

| Feature | Description |
|---------|-------------|
| Functional Group | Ureidopyrimidinone (UPy) |
| Interaction | Quadruple hydrogen bonding (DDAA-AADD) |
| Binding Strength | High (>10⁷ M⁻¹) |
| Reversibility | Temperature-responsive dissociation |

### Analytical Conclusion

UPy functionalization constructs a supramolecular physical crosslinking network by introducing strong quadruple hydrogen bond interactions. The dynamic characteristics of this network enable the material to achieve a balance between mechanical properties and energy dissipation (sound absorption).

---

## Literature Source

- **DOI**: 10.1016/j.polymer.2024.128729
- **Figure Caption Reference**: Fig. 5 Stress-Strain Curve
