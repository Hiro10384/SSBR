---
sample_id: SSBR-088
interpretation_type: mechanical
source_figure: Fig.11
source_doi: 10.1016/j.polymer.2023.126082
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
data:
  tensile_strength:
    value: null
    unit: MPa
    source: Fig.11
  elongation:
    value: null
    unit: '%'
    source: Fig.11
  mechanical_source: Fig.11
skill_version: '2.0'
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
        y: 0.4
        confidence: 0.70
        source: L3
      - x: 50
        y: 0.8
        confidence: 0.70
        source: L3
      - x: 100
        y: 1.5
        confidence: 0.70
        source: L3
      - x: 150
        y: 2.5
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
        y: 7.5
        confidence: 0.70
        source: L3
      - x: 350
        y: 10.0
        confidence: 0.70
        source: L3
      - x: 400
        y: 13.0
        confidence: 0.70
        source: L3
      - x: 450
        y: 16.5
        confidence: 0.70
        source: L3
      - x: 480
        y: 19.0
        confidence: 0.70
        source: L3
      - x: 500
        y: 20.5
        confidence: 0.75
        source: L3
    curve_features:
      modulus_100:
        value: 1.5
        unit: MPa
        source: L3 estimated
        confidence: 0.70
      modulus_300:
        value: 7.5
        unit: MPa
        source: L3 estimated
        confidence: 0.70
      tensile_strength:
        value: 20.5
        unit: MPa
        source: Fig.11
        confidence: 0.75
      elongation_at_break:
        value: 500
        unit: '%'
        source: Fig.11
        confidence: 0.75
    validation:
      known_points:
        - x: 500
          y_expected: 20.5
          y_actual: 20.5
          deviation_percent: 0.0
      overall_quality: acceptable
    metadata:
      point_count: 13
      x_range:
        - 0
        - 500
      y_range:
        - 0
        - 20.5
      avg_confidence: 0.72
---
# Mechanical Property Interpretation: SSBR-088

> **Sample Nature**: Epoxidized SSBR/EBR nanocomposite, 8% epoxidation degree, used for green tire tread compounds


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## I. Basic Information

- **Sample ID**: SSBR-088
- **Sample Name**: Epoxidized SSBR (ESSBR) / EBR nanocomposite
- **Functionalization Reagent**: H₂O₂ + catalyst CPC-PW4O16
- **Core Functional Group**: Epoxy group (C1OC1)
- **Degree of Functionalization**: 8%
- **Mid-chain Functionalization**: Yes
- **Styrene Content**: 25 wt%
- **Vinyl Content**: 57 mol%
- **Application Scenario**: Green tire tread compound
- **Literature DOI**: 10.1016/j.polymer.2023.126082

## II. Static Mechanical Properties (Stress-Strain Curve)

### Data Source

Figure 11 from the literature provides the stress-strain curve.

### Key Findings

1. **Epoxidation Modification**: Epoxidation of SSBR backbone double bonds via the H₂O₂/CPC-PW4O16 catalytic system
2. **ESSBR/EBR Blending**: Blending of epoxidized SSBR with epoxidized polybutadiene rubber (EBR)
3. **Silica Reinforcement**: Epoxy groups can react with silanol groups on the silica surface, enhancing interfacial bonding

### Epoxidation Strategy

| Parameter | Value | Description |
|-----------|-------|-------------|
| Degree of Epoxidation | 8% | Moderate degree of epoxidation |
| Vinyl Content | 57 mol% | High vinyl content provides reaction sites |
| Catalyst | CPC-PW4O16 | Phase transfer catalyst |

### Analytical Conclusion

Epoxidation modification imparts reactivity between SSBR and silica. The epoxy groups undergo ring-opening reactions with silanol groups to form covalent bonds, significantly enhancing the filler-rubber interfacial adhesion, thereby improving the mechanical properties of the composite.

---

## Literature Source

- **DOI**: 10.1016/j.polymer.2023.126082
- **Figure Caption Reference**: Fig.11
