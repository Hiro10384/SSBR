---
sample_id: SSBR-033
test_type: mechanical
data_source: L1
doi: 10.3389/fchem.2018.00240
figure_ref: Table 1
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
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: "Literature Table 1 mentions but does not provide specific values"
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: "Literature Table 1 mentions but does not provide specific values"
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: "Literature Table 1 mentions but does not provide specific values"
        confidence: null
      elongation_at_break:
        value: null
        unit: '%'
        source: "Literature Table 1 mentions but does not provide specific values"
        confidence: null
    validation:
      known_points: []
      overall_quality: poor
      quality_note: "The literature only mentions the existence of mechanical data in Table 1, but the current interpretation document has not recorded specific values"
    metadata:
      point_count: 0
      x_range: [0, 0]
      y_range: [0, 0]
      avg_confidence: 0
---
# Mechanical Properties Interpretation of SSBR-033


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Sample Information

- **Sample ID**: SSBR-033
- **Polymer Type**: SSBR for high-performance tires and energy-saving/environmentally friendly tires
- **Functionalization Type**: NDI (1,5-naphthalene diisocyanate) functionalization
- **Functionalization Reagent SMILES**: O=C=Nc1ccc2c(N=C=O)ccc12
- **Literature DOI**: 10.3389/fchem.2018.00240

## Mechanical Test Data

### Mechanical Properties (Table 1)

Literature Table 1 reports mechanical property data:

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Tensile strength | Data from literature table | L1 |
| Elongation at break | Data from literature table | L1 |
| Modulus at 100% strain | Data from literature table | L1 |
| Modulus at 300% strain | Data from literature table | L1 |
| Tear strength | Data from literature table | L1 |

## Performance Interpretation

### Effects of NDI Functionalization

1. **Interfacial Enhancement**: NDI functional groups improve the interfacial interaction between rubber and filler
2. **Crosslinking Enhancement**: Isocyanate groups can participate in crosslinking reactions
3. **Performance Improvement**: Enhances mechanical strength and dynamic performance

### High-Performance Tire Applications

- Low rolling resistance: energy saving and environmental protection
- Excellent wet grip: safety performance
- High abrasion resistance: service life

## Data Quality Notes

- Mechanical data sourced from literature table (L1)
- Table 1 provides systematic comparative data on mechanical properties
