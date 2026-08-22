---
sample_id: SSBR-069
test_type: thermal
data_source: null
doi: 10.1002/pen.25110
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
        y: -0.28
        confidence: 0.50
        source: L3
      - x: -38
        y: -0.22
        confidence: 0.55
        source: L3
        note: Tg onset
      - x: -30
        y: -0.08
        confidence: 0.55
        source: L3
        note: Tg midpoint
      - x: -22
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
        onset: -38
        midpoint: -30
        endpoint: -22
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
      note: DSC data not reported in the literature; estimated based on SSBR/BR blend system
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
# SSBR-069 Thermal Properties Analysis


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Data Status

⚠️ **DSC data for this study requires consulting the original publication**

## Research Focus of the Literature

This study focuses on the reinforcement effect of DPG-functionalized silica; thermal properties may involve DMA analysis.

## Data Reliability

- **Source Level**: No explicit data available
- **Curve Reference**: Requires consulting the original publication
