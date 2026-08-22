---
sample_id: SSBR-017
interpretation_type: dsc
source_figure: null
source_doi: 10.1021/acs.iecr.6b04146
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: null
    range: null
    unit: ℃
    source: ''
    note: Literature does not provide DSC data
  tg_pure_polymer:
    value: null
    range: null
    unit: ℃
    source: ''
  thermal_source: N/A - Literature does not include DSC testing
skill_version: '2.0'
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
        source: "Literature does not include DSC testing"
        confidence: null
        note: "See DMA data in mechanical.md; Tg is approximately -20°C (SSBR 2466)"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature (10.1021/acs.iecr.6b04146) did not conduct DSC testing"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-017 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Data Availability

**Note**: The referenced literature (DOI: 10.1021/acs.iecr.6b04146) does not provide DSC test data.

The literature used DMA to measure the glass transition behavior (see the DMA section in mechanical.md), but did not conduct independent DSC testing.

## Alternative Data Sources

According to the DMA data (Figure 7):
- The glass transition peak position of the SSBR shows no significant difference among the blank, one-step, and two-step formulations.
- This indicates that interfacial coupling did not significantly alter the bulk thermodynamic properties of the SSBR.

## Recommendations

For Tg data, please refer to:
1. DMA temperature sweep data in `mechanical.md`
2. Technical data sheet for the SSBR 2466 raw material (Tg is approximately around -20°C)
