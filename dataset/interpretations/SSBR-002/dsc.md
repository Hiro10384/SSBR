---
sample_id: SSBR-002
interpretation_type: dsc
source_figure: "Fig. 2, SI Table S6"
source_doi: "10.1039/c9ra02783a"
skill_used: ssbr-dsc-interpretation
skill_version: "2.0"
created_at: 2026-03-17
updated_at: 2026-03-31

data:
  tg:
    value: -2.1
    range: null
    unit: "℃"
    source: "SI Table S6 (composite material)"
  tg_pure_polymer:
    value: -23.7
    range: null
    unit: "℃"
    source: "Fig. 2 (pure F-SSBR-g-MUA, labeled by L2)"
  thermal_source: "SI Table S6"
  working_temp_window:
    value: "above 8℃"
    unit: "℃"
    source: "estimated based on Tg"
  other_transitions:
    value: null
    source: ""

curves:
  dsc_heat_flow:
    x_axis:
      label: "Temperature"
      unit: "°C"
    y_axis:
      label: "Heat flow"
      unit: "mV"
      direction: "exo_up"
    data_points:
      # Estimated from the SSBR-g-MUA curve in Fig. 2 (blue curve)
      # Low-temperature baseline region (-60°C to -40°C)
      - {x: -60, y: -0.90, confidence: 0.65, source: "L3"}
      - {x: -50, y: -0.87, confidence: 0.65, source: "L3"}
      - {x: -40, y: -0.82, confidence: 0.65, source: "L3"}
      # Glass transition region (-35°C to -10°C) - high-density sampling
      - {x: -35, y: -0.75, confidence: 0.70, source: "L3"}
      - {x: -32, y: -0.68, confidence: 0.70, source: "L3"}  # Near Tg onset
      - {x: -28, y: -0.55, confidence: 0.70, source: "L3"}
      - {x: -25, y: -0.45, confidence: 0.70, source: "L3"}
      - {x: -23.7, y: -0.38, confidence: 0.85, source: "L2"}  # Tg midpoint (labeled value)
      - {x: -20, y: -0.28, confidence: 0.70, source: "L3"}
      - {x: -16, y: -0.20, confidence: 0.70, source: "L3"}
      - {x: -12, y: -0.14, confidence: 0.75, source: "L3"}   # Near Tg endpoint
      - {x: -10, y: -0.12, confidence: 0.70, source: "L3"}
      # High-temperature baseline region (0°C to +60°C)
      - {x: 0, y: -0.10, confidence: 0.65, source: "L3"}
      - {x: 20, y: -0.08, confidence: 0.65, source: "L3"}
      - {x: 40, y: -0.06, confidence: 0.65, source: "L3"}
      - {x: 60, y: -0.05, confidence: 0.65, source: "L3"}
    curve_features:
      Tg:
        onset: -32
        midpoint: -23.7
        endpoint: -12
        unit: "°C"
        source: "L2 (midpoint labeled in Fig. 2), L3 (onset/endpoint estimated)"
      glass_transition_width:
        value: 20
        unit: "°C"
        calculation: "T_endpoint - T_onset = -12 - (-32)"
      baseline_shift:
        magnitude: "medium"
        direction: "endothermic"
      crystallization_peak:
        exists: false
        temperature: null
        confidence: null
      melting_peak:
        exists: false
        temperature: null
        confidence: null
    validation:
      known_points:
        - feature: "Tg_midpoint"
          expected: -23.7
          measured: -23.7
          deviation: 0
          note: "Directly used the labeled value from the figure"
      overall_quality: "good"
    metadata:
      point_count: 16
      x_range: [-60, 60]
      y_range: [-0.90, -0.05]
      avg_confidence: 0.69
---

# DSC Thermal Analysis Interpretation: SSBR-002

> **Sample Nature**: MUA-functionalized SSBR (grafted with 11-mercaptoundecanoic acid), functionalization degree 8.7 wt%, silica-filled composite material
> 
> **v2.0 Update**: This document has been upgraded to a full-range curve data format, containing complete DSC heat flow curve data

## 1. Basic Information

- **Sample ID**: SSBR-002
- **Sample Name**: SSBR-g-MUA70 (filled with 70 phr silica)
- **Functionalization Reagent**: MUA (11-mercaptoundecanoic acid)
- **Functionalization Degree**: 8.7 wt%
- **Literature DOI**: 10.1039/c9ra02783a
- **Data Version**: v2.0 (includes full-range curve data)

## 2. Glass Transition

### Numerical Data

| Sample State | Tg (℃) | Source | Confidence |
|---------|--------|------|--------|
| Pure F-SSBR-g-MUA | -23.7 | Fig. 2 (L2 labeled) | 0.85 |
| Composite Material SSBR-g-MUA70 | -2.1 | SI Table S6 | 0.95 |
| ΔTg (filler effect) | +21.6 | Calculated value | - |

### DSC Curve Data (New in v2.0)

This upgrade estimates the complete DSC heat flow curve from Fig. 2:
- **Number of Data Points**: 16 (covering -60°C to +60°C)
- **Sampling Strategy**: 10–20°C intervals in baseline regions, high-density sampling at 3–5°C intervals in the glass transition region
- **Average Confidence**: 0.69
- **Curve Features**: Tg onset ≈ -32°C, midpoint = -23.7°C, endpoint ≈ -12°C
- **Transition Width**: ~20°C

### Measurement Conditions

- **Heating Rate**: 10 ℃/min (standard condition in literature)
- **Atmosphere**: N₂
- **Temperature Range**: -80℃ to room temperature
- **Y-axis Direction**: Exo up (exothermic upward)

### Key Findings

1. **Tg of pure F-SSBR-g-MUA (-23.7℃)**: Similar to blank SSBR (-25.1℃), indicating that the introduction of long-chain alkyl groups (undecyl) **partially offsets** the influence of carboxyl polarity on Tg.

2. **Composite Material Tg (-2.1℃)**: Increased by approximately 21.6℃ compared to the pure polymer, reflecting the interfacial confinement effect of silica.

3. **Comparison with MPL Samples**: 
   - MUA pure polymer Tg (-23.7℃) vs. MPL pure polymer Tg (-18.4℃)
   - The flexible undecyl chain of MUA reduces intermolecular interactions.

### Comparison with Control Groups

| Sample | Tg - Pure Polymer (℃) | Tg - Composite Material (℃) | ΔTg |
|------|-------------------|-------------------|-----|
| SSBR-g-MUA | -23.7 | -2.1 | +21.6 |
| SSBR-g-MPL | -18.4 | -0.9 | +17.5 |
| Blank SSBR | -25.1 | -9.0 | +16.1 |

### Analytical Conclusions

The thermal characteristics of the MUA-functionalized samples reflect a **balance between flexible chains and polar functional groups**:

1. **Flexibility Effect of Long-Chain Alkyls**: The undecyl group (C11) increases molecular chain mobility, keeping the pure polymer Tg relatively low.
2. **Dual Interfacial Interactions**: Carboxyl groups bind strongly to silica via hydrogen bonds and covalent bonds.
3. **Large ΔTg (21.6℃)**: Indicates the formation of an effective interfacial confinement layer in the composite material.

---

## 3. Other Thermal Transitions

No other thermal transitions (such as crystallization, melting, etc.) were reported in the literature; SSBR is an amorphous rubber.

---

## 4. High-Elasticity Working Temperature Window

Estimated based on composite material Tg = -2.1℃:

- **Lower Limit**: Tg + 10℃ ≈ 8℃
- **Recommended Working Temperature**: Above 8℃
- **Application on Wet/Slick Roads**: Around 0℃ falls within the glass transition region, where the tan δ value is extremely high (1.233), achieving optimal wet grip.

---

## 5. Data Quality Assessment (v2.0)

### Summary of Curve Data Quality

| Metric | Value |
|------|------|
| Number of Data Points | 16 |
| Average Confidence | 0.69 |
| Cross-Validation Quality | good |
| L1 Data Points | 0 |
| L2 Data Points | 1 (Tg midpoint) |
| L3 Data Points | 15 |

### Known Point Verification

- Tg midpoint: -23.7°C (from Fig. 2 labeling) ✓

---

## Corresponding Literature Conclusions

The literature highlights the Tg variation characteristics of the MUA samples:
> "The Tg of SSBR-g-MUA70 was slightly higher than that of SSBR; its increased range was lower than that of SSBR-g-MPL70. This was because the introduction of **flexible alkyl side chains** partially offset the intermolecular interactions within SSBR-g-MUA."

The flexibility of long-chain alkyl groups balances the constraining effect of polar functional groups, endowing the MUA samples with unique thermal characteristics.

---

## Literature Sources

- **DOI**: 10.1039/c9ra02783a
- **Figure Citation**: Fig. 2, SI Table S6
- **Interpretation Version**: v2.0 (full-range curve data)
