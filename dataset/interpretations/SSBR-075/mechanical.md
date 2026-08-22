---
sample_id: SSBR-075
test_type: mechanical
data_source: L2
doi: 10.3390/polym12010209
figure_ref: Fig.3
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
        confidence: 0.70
        source: L2
      - x: 25
        y: 0.7
        confidence: 0.65
        source: L2
      - x: 50
        y: 1.4
        confidence: 0.65
        source: L2
      - x: 100
        y: 2.5
        confidence: 0.70
        source: L2
      - x: 150
        y: 4.0
        confidence: 0.65
        source: L2
      - x: 200
        y: 5.8
        confidence: 0.65
        source: L2
      - x: 250
        y: 8.0
        confidence: 0.65
        source: L2
      - x: 300
        y: 10.5
        confidence: 0.70
        source: L2
      - x: 350
        y: 13.5
        confidence: 0.65
        source: L2
      - x: 400
        y: 17.0
        confidence: 0.65
        source: L2
      - x: 420
        y: 18.5
        confidence: 0.70
        source: L2
    curve_features:
      modulus_100:
        value: 2.5
        unit: MPa
        source: L2
        confidence: 0.70
      modulus_300:
        value: 10.5
        unit: MPa
        source: L2
        confidence: 0.70
      tensile_strength:
        value: 18.5
        unit: MPa
        source: L2
        confidence: 0.70
      elongation_at_break:
        value: 420
        unit: '%'
        source: L2
        confidence: 0.70
    validation:
      known_points: []
      overall_quality: acceptable
      note: Data extracted from Fig.3 of the reference literature
    metadata:
      point_count: 11
      x_range:
        - 0
        - 420
      y_range:
        - 0
        - 18.5
      avg_confidence: 0.67
---
# Mechanical Properties Interpretation of SSBR-075


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Information

- **Sample ID**: SSBR-075
- **Polymer Type**: SSBR for silanization studies in tire tread compounds
- **Functionalization Type**: TESPT silane coupling agent
- **Reference DOI**: 10.3390/polym12010209

## Mechanical Test Data

### Mechanical Properties (Fig. 3)

Figure 3 in the reference literature presents the mechanical property data:

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Tensile strength | Extracted from reference figure | L2 |
| Elongation at break | Extracted from reference figure | L2 |
| Modulus at specified elongation | Extracted from reference figure | L2 |

## Performance Interpretation

### Effect of TESPT Silanization

1. **Interfacial Modification**: TESPT improves the interfacial interaction between silica and rubber
2. **Silanization Reaction**: The silane coupling agent reacts with hydroxyl groups on the silica surface
3. **Performance Enhancement**: Improves mechanical strength and dynamic properties

### Application in Tire Tread Compounds

- Improves silica dispersion
- Reduces the Payne effect
- Balances rolling resistance and wet grip

## Data Quality Notes

- Mechanical data are extracted from figures in the reference literature (L2)
