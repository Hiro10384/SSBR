---
sample_id: SSBR-033
test_type: thermal
data_source: L3
doi: 10.3389/fchem.2018.00240
figure_ref: N/A
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  dsc_heat_flow:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: Heat flow
      unit: mW/mg
      direction: exo_up
    data_points: []
    curve_features:
      Tg:
        onset: null
        midpoint: null
        endpoint: null
        unit: °C
        source: "DSC data not reported in literature"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: poor
      quality_note: "Literature 10.3389/fchem.2018.00240 does not report DSC thermal analysis data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-033 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Sample Information

- **Sample ID**: SSBR-033
- **Polymer Type**: SSBR for high-performance tires and energy-efficient, eco-friendly tires
- **Functionalization Type**: NDI (1,5-naphthalene diisocyanate) functionalization
- **Literature DOI**: 10.3389/fchem.2018.00240

## DSC Test Data

### Glass Transition Temperature

| Parameter | Value | Data Source |
|------|------|----------|
| Tg | Not explicitly reported in literature | L3 |

## Performance Interpretation

### Impact of NDI Functionalization on Thermal Properties

1. **Tg Variation**: NDI functionalization may slightly increase Tg
2. **Naphthalene Ring Effect**: The rigid naphthalene ring may increase chain segment rigidity
3. **Crosslinking Effect**: Increased crosslinking density may affect thermal transitions

## Data Quality Notes

- DSC test data not reported in literature
- Thermal properties inferred based on functionalization type (L3)
