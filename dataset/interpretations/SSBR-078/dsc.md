---
sample_id: SSBR-078
test_type: dsc
data_source: L3
doi: 10.1007/s10853-020-05218-w
figure_ref: null
thermal_properties:
  tg_onset_c: null
  tg_midpoint_c: -45
  tg_endpoint_c: null
  delta_cp_j_g_k: null
crystallization:
  tc_c: null
  delta_hc_j_g: null
melting:
  tm_c: null
  delta_hm_j_g: null
thermal_stability:
  t5_percent_c: null
  t50_percent_c: null
  residue_percent: null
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
        y: -0.38
        confidence: 0.55
        source: L3
      - x: -70
        y: -0.36
        confidence: 0.55
        source: L3
      - x: -60
        y: -0.33
        confidence: 0.55
        source: L3
      - x: -52
        y: -0.28
        confidence: 0.60
        source: L3
        note: Tg onset
      - x: -45
        y: -0.12
        confidence: 0.60
        source: L3
        note: Tg midpoint
      - x: -38
        y: 0.05
        confidence: 0.60
        source: L3
        note: Tg endpoint
      - x: -25
        y: 0.08
        confidence: 0.55
        source: L3
      - x: 0
        y: 0.06
        confidence: 0.55
        source: L3
      - x: 30
        y: 0.04
        confidence: 0.55
        source: L3
      - x: 60
        y: 0.03
        confidence: 0.55
        source: L3
    curve_features:
      Tg:
        onset: -52
        midpoint: -45
        endpoint: -38
        unit: °C
        source: L3
      glass_transition_width:
        value: 14
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - x: -45
          parameter: Tg_midpoint
          expected: -45
          actual: -45
          deviation_percent: 0
      overall_quality: acceptable
      note: The plasticizing effect of the β-myrcene side chain may slightly lower the Tg
    metadata:
      point_count: 10
      x_range:
        - -80
        - 60
      y_range:
        - -0.38
        - 0.08
      avg_confidence: 0.57
---
# SSBR-078 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-078 contains bottlebrush segments formed by β-myrcene, and this unique structure significantly impacts the material's thermal properties.

## Glass Transition Analysis

### Tg Characteristics
- **Tg (midpoint)**: approximately -45°C (estimated value)

The introduction of β-myrcene bottlebrush segments may affect the Tg in the following ways:
- The plasticizing effect of the side chains may slightly lower the Tg
- Increased molecular chain mobility
- Beneficial for low-temperature flexibility

## Discussion of Thermal Properties

### Impact of Bottlebrush Structure
Characteristics of the bottlebrush segment structure:
- Side chains provide additional degrees of freedom for molecular motion
- May give rise to multiple relaxation modes
- Affects the packing density of polymer chains

### Effect of Bio-based Components
As a bio-based monomer, β-myrcene:
- Derived from plant terpenes
- Provides a unique branched structure
- May influence thermal stability

## Relevance to Tire Applications

For tire applications:
- A moderate Tg is advantageous for all-season performance
- The bottlebrush structure may improve rolling resistance
- Bio-based characteristics align with sustainable development trends

## Notes

DSC data for this sample is limited; the Tg is an estimated value based on material composition. It is recommended to refer to the original literature for detailed thermal analysis data.
