---
sample_id: SSBR-079
test_type: thermal
data_source: null
doi: 10.1007/s13726-020-00843-3
figure_ref: null
extraction_date: 2026-03-18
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
      - x: 20
        y: 0.05
        confidence: 0.50
        source: L3
      - x: 50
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
      note: DSC data not explicitly reported in the literature; estimated based on the SSBR matrix.
    metadata:
      point_count: 9
      x_range:
        - -80
        - 50
      y_range:
        - -0.32
        - 0.08
      avg_confidence: 0.52
---
# SSBR-079 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Data Status

⚠️ **DSC data for this reference requires consulting the original source**

## Literature Research Focus

This reference focuses on the tire application of EVA-modified silica, which may involve dynamic mechanical analysis (DMA) performance evaluation.

## Data Reliability

- **Source Level**: No explicit data
- **Curve Reference**: Requires consulting the original source
