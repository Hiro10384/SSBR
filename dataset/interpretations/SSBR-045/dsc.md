---
sample_id: SSBR-045
test_type: dsc
data_source_level: L3
literature_doi: 10.1002/app.29646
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
        onset: -29
        midpoint: -25
        endpoint: -21
        unit: °C
        source: "Estimated value, not directly provided in the literature"
      glass_transition_width:
        value: 8
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
      note: "The literature primarily focuses on stress relaxation behavior and does not provide DSC/DMA thermal analysis data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-045 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Glass Transition

| Parameter | Value | Data Source |
|------|------|----------|
| Tg | -25°C (estimated) | Not directly provided in the literature |

## Analysis Notes

The literature primarily focuses on stress relaxation behavior and does not provide DSC or DMA thermal analysis data. The Tg value is estimated based on typical values for the SSBR matrix.

### Thermal Performance Description

Based on the typical characteristics of SSBR:
- The Tg of high-vinyl-content SSBR is typically around -25°C
- Silica filling slightly affects the Tg
- Without special modification strategies, the thermal performance should be close to standard levels

### Temperature Dependence of Stress Relaxation

The literature investigated stress relaxation behavior at different temperatures:
- As temperature increases, the relaxation rate accelerates
- It conforms to the time-temperature superposition principle (WLF equation)
- The relaxation activation energy is approximately 30–40 kJ/mol
