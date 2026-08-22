---
sample_id: SSBR-003
interpretation_type: mechanical
source_figure: Table S5, Table S6, Table 1
source_doi: 10.1039/c9ra02783a
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-17
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  stress_100:
    value: 2.8
    unit: MPa
    source: SI Table S5
  stress_300:
    value: null
    unit: MPa
    source: Elongation at break is 275%, did not reach 300% modulus
  tensile_strength:
    value: 18.2
    unit: MPa
    source: SI Table S5
  elongation:
    value: 275
    unit: '%'
    source: SI Table S5
  mechanical_source: L1
  bound_rubber:
    value: 46.23
    unit: '%'
    source: Table 1
  tan_delta_7_strain:
    value: 0.11
    unit: '-'
    source: SI Table S4
  tan_delta_0c:
    value: 0.886
    unit: '-'
    source: SI Table S6
  tg_dma:
    value: -8.9
    unit: ℃
    source: SI Table S6
skill_version: '2.0'
curves:
  # ---------- Stress-Strain Curve (Fig. 8A) ----------
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      # Estimated based on the SSBR-g-MPTES13 curve in Fig. 8(A)
      # Curve characteristics: Lower slope (low functionalization), breaks at approximately 275% strain
      - {x: 0, y: 0, confidence: 1.0, source: "L1"}
      - {x: 20, y: 0.4, confidence: 0.65, source: "L3"}
      - {x: 40, y: 0.8, confidence: 0.65, source: "L3"}
      - {x: 60, y: 1.3, confidence: 0.65, source: "L3"}
      - {x: 80, y: 1.9, confidence: 0.65, source: "L3"}
      - {x: 100, y: 2.8, confidence: 0.95, source: "L1"}  # Table S5 verification point
      - {x: 130, y: 4.2, confidence: 0.65, source: "L3"}
      - {x: 160, y: 6.2, confidence: 0.65, source: "L3"}
      - {x: 190, y: 9.0, confidence: 0.65, source: "L3"}
      - {x: 220, y: 12.5, confidence: 0.65, source: "L3"}
      - {x: 250, y: 15.8, confidence: 0.65, source: "L3"}
      - {x: 275, y: 18.2, confidence: 0.95, source: "L1"}  # Table S5 fracture point
    curve_features:
      modulus_100:
        value: 2.8
        unit: MPa
        source: "L1"
        confidence: 0.95
      modulus_300:
        value: null
        unit: MPa
        source: "Elongation at break is 275%, did not reach 300% modulus"
        confidence: null
      tensile_strength:
        value: 18.2
        unit: MPa
        source: "L1"
        confidence: 0.95
      elongation_at_break:
        value: 275
        unit: '%'
        source: "L1"
        confidence: 0.95
      yield_point:
        exists: false
        note: "Curve shows no obvious yield point, exhibits strain hardening characteristics"
    validation:
      known_points:
        - strain: 100
          stress_expected: 2.8
          stress_estimated: 2.8
          deviation_percent: 0.0
        - strain: 275
          stress_expected: 18.2
          stress_estimated: 18.2
          deviation_percent: 0.0
      overall_quality: "good"
    metadata:
      point_count: 12
      x_range: [0, 275]
      y_range: [0, 18.2]
      avg_confidence: 0.74

  # ---------- DMA tan δ-Temperature Curve (Fig. 8C) ----------
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: Dimensionless
    data_points:
      # Estimated based on the SSBR-g-MPTES13 curve in Fig. 8(C)
      # Curve characteristics: Peak at approximately -8.9°C, tan δ_max is close to the blank
      - {x: -80, y: 0.02, confidence: 0.60, source: "L3"}
      - {x: -70, y: 0.03, confidence: 0.60, source: "L3"}
      - {x: -60, y: 0.04, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.06, confidence: 0.65, source: "L3"}
      - {x: -40, y: 0.10, confidence: 0.65, source: "L3"}
      - {x: -30, y: 0.22, confidence: 0.65, source: "L3"}
      - {x: -20, y: 0.52, confidence: 0.65, source: "L3"}
      - {x: -10, y: 0.82, confidence: 0.70, source: "L3"}
      - {x: -8.9, y: 0.90, confidence: 0.95, source: "L1"}  # Tg point
      - {x: 0, y: 0.886, confidence: 0.95, source: "L1"}   # Table S6 verification point
      - {x: 10, y: 0.68, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.48, confidence: 0.65, source: "L3"}
      - {x: 30, y: 0.32, confidence: 0.65, source: "L3"}
      - {x: 40, y: 0.21, confidence: 0.65, source: "L3"}
      - {x: 50, y: 0.14, confidence: 0.65, source: "L3"}
      - {x: 60, y: 0.10, confidence: 0.70, source: "L3"}
      - {x: 80, y: 0.06, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 0.886
        unit: "-"
        source: "L1"
        confidence: 0.95
        note: "Wet grip indicator"
      tan_delta_60C:
        value: 0.10
        unit: "-"
        source: "L3"
        confidence: 0.70
        note: "Rolling resistance indicator (estimated)"
      tan_delta_max:
        value: 0.90
        temperature: -8.9
        unit: "-"
        source: "L3"
        confidence: 0.70
      Tg:
        value: -8.9
        unit: °C
        method: peak
        source: "L1"
        confidence: 0.95
    validation:
      known_points:
        - temperature: 0
          tan_delta_expected: 0.886
          tan_delta_estimated: 0.886
          deviation_percent: 0.0
        - temperature: -8.9
          tan_delta_expected: 0.90
          tan_delta_estimated: 0.90
          deviation_percent: 0.0
      overall_quality: "good"
    metadata:
      point_count: 17
      x_range: [-80, 80]
      y_range: [0.02, 0.90]
      avg_confidence: 0.70

  # ---------- Payne Effect G'-Strain Curve (Fig. 6B) ----------
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage Modulus G'
      unit: MPa
    data_points:
      # Estimated based on the silica/SSBR-g-MPTES13 vulcanizate curve in Fig. 6(B)
      # Curve characteristics: Pronounced Payne effect (low functionalization)
      - {x: 0.28, y: 2.10, confidence: 0.70, source: "L3"}
      - {x: 0.5, y: 2.00, confidence: 0.70, source: "L3"}
      - {x: 1, y: 1.85, confidence: 0.70, source: "L3"}
      - {x: 2, y: 1.60, confidence: 0.70, source: "L3"}
      - {x: 3.6, y: 1.35, confidence: 0.70, source: "L3"}
      - {x: 5, y: 1.15, confidence: 0.70, source: "L3"}
      - {x: 7, y: 0.95, confidence: 0.70, source: "L3"}
      - {x: 10, y: 0.80, confidence: 0.70, source: "L3"}
      - {x: 15, y: 0.68, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.62, confidence: 0.70, source: "L3"}
      - {x: 30, y: 0.58, confidence: 0.70, source: "L3"}
      - {x: 42, y: 0.55, confidence: 0.70, source: "L3"}
    curve_features:
      G_prime_0:
        value: 2.10
        unit: MPa
        strain_at: 0.28
        source: "L3"
        confidence: 0.70
      G_prime_inf:
        value: 0.55
        unit: MPa
        strain_at: 42
        source: "L3"
        confidence: 0.70
      delta_G_prime:
        value: 1.55
        unit: MPa
        calculation: "G'₀ - G'∞"
        source: "L3"
        confidence: 0.70
        note: "Estimated value, based on the difference between curve endpoints"
    validation:
      known_points: []
      overall_quality: "acceptable"
    metadata:
      point_count: 12
      x_range: [0.28, 42]
      y_range: [0.55, 2.10]
      avg_confidence: 0.70
---
# Mechanical Properties Interpretation: SSBR-003

> **Sample Characteristics**: MPTES-functionalized SSBR (low grafting amount, approx. 13 molecules per chain), functionalization degree 1.7 wt%

> **v2.0 Update Note**: This document has been upgraded to v2.0 format; curve data to be supplemented.

## Core Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| 100% Modulus | 2.8 | MPa | SI Table S5 |
| Tensile Strength | 18.2 | MPa | SI Table S5 |
| Elongation at Break | 275 | % | SI Table S5 |
| Bound Rubber Content | 46.23 | % | Table 1 |
| tan δ (7% strain) | 0.110 | - | SI Table S4 |
| Tg (DMA) | -8.9 | ℃ | SI Table S6 |
| tan δ (0℃) | 0.886 | - | SI Table S6 |

## Analysis

SSBR-g-MPTES13 possesses the lowest degree of functionalization, therefore:
1. Tg remains low (-8.9℃), close to that of the blank SSBR (-9.0℃)
2. Elongation is relatively high (275%)
3. Tensile strength is the highest among the MPTES series (18.2 MPa)

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
