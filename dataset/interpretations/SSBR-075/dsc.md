---
sample_id: SSBR-075
test_type: thermal
data_source: L3
doi: 10.3390/polym12010209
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
    data_points:
      - x: -80
        y: -0.32
        confidence: 0.50
        source: L3
      - x: -65
        y: -0.30
        confidence: 0.50
        source: L3
      - x: -50
        y: -0.27
        confidence: 0.50
        source: L3
      - x: -40
        y: -0.22
        confidence: 0.55
        source: L3
        note: Tg onset
      - x: -32
        y: -0.08
        confidence: 0.55
        source: L3
        note: Tg midpoint
      - x: -24
        y: 0.06
        confidence: 0.55
        source: L3
        note: Tg endpoint
      - x: -10
        y: 0.08
        confidence: 0.50
        source: L3
      - x: 10
        y: 0.06
        confidence: 0.50
        source: L3
      - x: 40
        y: 0.04
        confidence: 0.50
        source: L3
      - x: 80
        y: 0.02
        confidence: 0.50
        source: L3
    curve_features:
      Tg:
        onset: -40
        midpoint: -32
        endpoint: -24
        unit: °C
        source: L3
      glass_transition_width:
        value: 16
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: poor
      note: DSC data not reported in the literature; estimated based on a standard SSBR system
    metadata:
      point_count: 10
      x_range:
        - -80
        - 80
      y_range:
        - -0.32
        - 0.08
      avg_confidence: 0.52
---
# SSBR-075 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Information

- **Sample ID**: SSBR-075
- **Polymer Type**: SSBR for silanization studies in tire tread compounds
- **Functionalization Type**: TESPT silane coupling agent
- **Literature DOI**: 10.3390/polym12010209

## DSC Test Data

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Tg | Not explicitly reported in the literature | L3 |

## Performance Interpretation

### Effect of Silanization on Thermal Properties

- TESPT primarily affects filler dispersion and interfacial interaction
- Has minimal direct effect on Tg
- May affect the intensity of the tan δ peak

## Data Quality Notes

- DSC test data not reported in the literature
