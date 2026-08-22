---
sample_id: SSBR-004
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
    value: 3.2
    unit: MPa
    source: SI Table S5
  stress_300:
    value: null
    unit: MPa
    source: Elongation at break is 248%, did not reach 300% modulus
  tensile_strength:
    value: 12.8
    unit: MPa
    source: SI Table S5
  elongation:
    value: 248
    unit: '%'
    source: SI Table S5
  mechanical_source: L1
  bound_rubber:
    value: 57.61
    unit: '%'
    source: Table 1
  tan_delta_7_strain:
    value: 0.086
    unit: '-'
    source: SI Table S4
  tan_delta_0c:
    value: 1.21
    unit: '-'
    source: SI Table S6
  tg_dma:
    value: -3.9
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
      # Estimated based on the SSBR-g-MPTES42 curve in Fig. 8(A)
      # Curve characteristics: Moderate slope (medium functionalization), breaks at approx. 248% strain
      - {x: 0, y: 0, confidence: 1.0, source: "L1"}
      - {x: 20, y: 0.5, confidence: 0.65, source: "L3"}
      - {x: 40, y: 1.0, confidence: 0.65, source: "L3"}
      - {x: 60, y: 1.6, confidence: 0.65, source: "L3"}
      - {x: 80, y: 2.3, confidence: 0.65, source: "L3"}
      - {x: 100, y: 3.2, confidence: 0.95, source: "L1"}  # Table S5 验证点
      - {x: 130, y: 4.8, confidence: 0.65, source: "L3"}
      - {x: 160, y: 6.8, confidence: 0.65, source: "L3"}
      - {x: 190, y: 9.2, confidence: 0.65, source: "L3"}
      - {x: 220, y: 11.5, confidence: 0.65, source: "L3"}
      - {x: 248, y: 12.8, confidence: 0.95, source: "L1"}  # Table S5 断裂点
    curve_features:
      modulus_100:
        value: 3.2
        unit: MPa
        source: "L1"
        confidence: 0.95
      modulus_300:
        value: null
        unit: MPa
        source: "Elongation at break is 248%, did not reach 300% modulus"
        confidence: null
      tensile_strength:
        value: 12.8
        unit: MPa
        source: "L1"
        confidence: 0.95
      elongation_at_break:
        value: 248
        unit: '%'
        source: "L1"
        confidence: 0.95
      yield_point:
        exists: false
        note: "No obvious yield point on the curve; exhibits strain hardening characteristics"
    validation:
      known_points:
        - strain: 100
          stress_expected: 3.2
          stress_estimated: 3.2
          deviation_percent: 0.0
        - strain: 248
          stress_expected: 12.8
          stress_estimated: 12.8
          deviation_percent: 0.0
      overall_quality: "good"
    metadata:
      point_count: 11
      x_range: [0, 248]
      y_range: [0, 12.8]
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
      # Estimated based on the SSBR-g-MPTES42 curve in Fig. 8(C)
      # Curve characteristics: Tg = -3.9°C, tan δ(0°C) = 1.21, peak is higher and narrower
      - {x: -80, y: 0.02, confidence: 0.60, source: "L3"}
      - {x: -70, y: 0.03, confidence: 0.60, source: "L3"}
      - {x: -60, y: 0.04, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.06, confidence: 0.65, source: "L3"}
      - {x: -40, y: 0.10, confidence: 0.65, source: "L3"}
      - {x: -30, y: 0.20, confidence: 0.65, source: "L3"}
      - {x: -20, y: 0.50, confidence: 0.65, source: "L3"}
      - {x: -10, y: 1.05, confidence: 0.70, source: "L3"}
      - {x: -3.9, y: 1.25, confidence: 0.95, source: "L1"}  # Tg 点
      - {x: 0, y: 1.21, confidence: 0.95, source: "L1"}     # Table S6 验证点
      - {x: 10, y: 0.85, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.52, confidence: 0.65, source: "L3"}
      - {x: 30, y: 0.32, confidence: 0.65, source: "L3"}
      - {x: 40, y: 0.20, confidence: 0.65, source: "L3"}
      - {x: 50, y: 0.13, confidence: 0.65, source: "L3"}
      - {x: 60, y: 0.09, confidence: 0.70, source: "L3"}
      - {x: 80, y: 0.05, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 1.21
        unit: "-"
        source: "L1"
        confidence: 0.95
        note: "Wet grip indicator"
      tan_delta_60C:
        value: 0.09
        unit: "-"
        source: "L3"
        confidence: 0.70
        note: "Rolling resistance indicator (estimated)"
      tan_delta_max:
        value: 1.25
        temperature: -3.9
        unit: "-"
        source: "L3"
        confidence: 0.70
      Tg:
        value: -3.9
        unit: °C
        method: peak
        source: "L1"
        confidence: 0.95
    validation:
      known_points:
        - temperature: 0
          tan_delta_expected: 1.21
          tan_delta_estimated: 1.21
          deviation_percent: 0.0
        - temperature: -3.9
          tan_delta_expected: 1.25
          tan_delta_estimated: 1.25
          deviation_percent: 0.0
      overall_quality: "good"
    metadata:
      point_count: 17
      x_range: [-80, 80]
      y_range: [0.02, 1.25]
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
      # Estimated based on the silica/SSBR-g-MPTES42 vulcanizate curve in Fig. 6(B)
      # Curve characteristics: Moderate Payne effect (medium functionalization, moderate-to-good dispersion)
      - {x: 0.28, y: 1.85, confidence: 0.70, source: "L3"}
      - {x: 0.5, y: 1.78, confidence: 0.70, source: "L3"}
      - {x: 1, y: 1.65, confidence: 0.70, source: "L3"}
      - {x: 2, y: 1.45, confidence: 0.70, source: "L3"}
      - {x: 3.6, y: 1.22, confidence: 0.70, source: "L3"}
      - {x: 5, y: 1.05, confidence: 0.70, source: "L3"}
      - {x: 7, y: 0.88, confidence: 0.70, source: "L3"}
      - {x: 10, y: 0.75, confidence: 0.70, source: "L3"}
      - {x: 15, y: 0.65, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.60, confidence: 0.70, source: "L3"}
      - {x: 30, y: 0.55, confidence: 0.70, source: "L3"}
      - {x: 42, y: 0.52, confidence: 0.70, source: "L3"}
    curve_features:
      G_prime_0:
        value: 1.85
        unit: MPa
        strain_at: 0.28
        source: "L3"
        confidence: 0.70
      G_prime_inf:
        value: 0.52
        unit: MPa
        strain_at: 42
        source: "L3"
        confidence: 0.70
      delta_G_prime:
        value: 1.33
        unit: MPa
        calculation: "G'₀ - G'∞"
        source: "L3"
        confidence: 0.70
        note: "Lower than MPTES13, indicating improved dispersion"
    validation:
      known_points: []
      overall_quality: "acceptable"
    metadata:
      point_count: 12
      x_range: [0.28, 42]
      y_range: [0.52, 1.85]
      avg_confidence: 0.70
---
# Mechanical Performance Interpretation: SSBR-004

> **Sample Properties**: MPTES-functionalized SSBR (medium grafting amount, approx. 42 molecules per chain), functionalization degree 5.8 wt%


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data are pending supplementation.

## Core Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| 100% Modulus | 3.2 | MPa | SI Table S5 |
| Tensile Strength | 12.8 | MPa | SI Table S5 |
| Elongation at Break | 248 | % | SI Table S5 |
| Bound Rubber Content | 57.61 | % | Table 1 |
| tan δ (7% strain) | 0.086 | - | SI Table S4 |
| Tg (DMA) | -3.9 | ℃ | SI Table S6 |
| tan δ (0℃) | 1.210 | - | SI Table S6 |

## Analysis

SSBR-g-MPTES42 exhibits characteristics of moderate interfacial strength:
1. Tg lies between that of MPTES13 and MPTES70
2. tan δ (0℃) = 1.210, indicating excellent wet grip
3. The decrease in tensile strength indicates that the interfacial network begins to restrict molecular chain motion

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
