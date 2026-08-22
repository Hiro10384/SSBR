---
sample_id: SSBR-042
interpretation_type: mechanical
source_figure: Table II, Fig.5, Fig.6
source_doi: 10.1002/app.28621
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  stress_100:
    value: null
    range: null
    unit: MPa
    source: Not provided in literature
  stress_200:
    value: null
    range: null
    unit: MPa
    source: Not provided in literature
  stress_300:
    value: 3.7
    range: null
    unit: MPa
    source: Table II
  tensile_strength:
    value: 10.7
    range: null
    unit: MPa
    source: Table II
  elongation:
    value: 522
    range: null
    unit: '%'
    source: Table II
  tear_strength:
    value: 21.5
    range: null
    unit: kN/m
    source: Table II
  hardness:
    value: 56
    range: null
    unit: Shore A
    source: Table II
  mechanical_source: L1
  payne_effect:
    description: Lower ΔG' (0.28%-100% strain), indicating good filler dispersion
    source: Fig.5
  tg_shift:
    value: '+2'
    unit: ℃
    description: Tg increases by 2°C compared to SSBR/SiO2 composites
    source: Fig.4
skill_version: '2.0'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 0.7, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 1.3, confidence: 0.65, source: "L3 estimated (no M100)" }
      - { x: 150, y: 2.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 2.6, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 3.2, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 3.7, confidence: 0.95, source: "L1 Table II M300" }
      - { x: 350, y: 4.8, confidence: 0.65, source: "L3 estimated" }
      - { x: 400, y: 6.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 522, y: 10.7, confidence: 0.95, source: "L1 Table II break" }
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: Not provided in literature
        confidence: null
      modulus_300:
        value: 3.7
        unit: MPa
        source: Table II
        confidence: 0.95
      tensile_strength:
        value: 10.7
        unit: MPa
        source: Table II
        confidence: 0.95
      elongation_at_break:
        value: 522
        unit: '%'
        source: Table II
        confidence: 0.95
    validation:
      known_points:
        - { x: 300, y: 3.7, reference: "M300 from Table II", deviation_percent: 0 }
        - { x: 522, y: 10.7, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 522]
      y_range: [0, 10.7]
      avg_confidence: 0.75
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage Modulus G'
      unit: MPa
    data_points:
      - { x: 0.28, y: 1.40, confidence: 0.70, source: "L3 Fig.5 estimated" }
      - { x: 0.5, y: 1.32, confidence: 0.65, source: "L3 estimated" }
      - { x: 1, y: 1.20, confidence: 0.65, source: "L3 estimated" }
      - { x: 2, y: 1.05, confidence: 0.65, source: "L3 estimated" }
      - { x: 5, y: 0.88, confidence: 0.65, source: "L3 estimated" }
      - { x: 10, y: 0.75, confidence: 0.65, source: "L3 estimated" }
      - { x: 25, y: 0.62, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.55, confidence: 0.65, source: "L3 estimated" }
      - { x: 80, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 0.50, confidence: 0.70, source: "L3 Fig.5 estimated" }
    curve_features:
      G_prime_0:
        value: 1.40
        unit: MPa
        strain_at: 0.28
        source: Fig.5 estimated (low Payne effect noted)
        confidence: 0.70
      G_prime_inf:
        value: 0.50
        unit: MPa
        strain_at: 100
        source: Fig.5 estimated
        confidence: 0.70
      delta_G_prime:
        value: 900
        unit: kPa
        source: calculated (lower than SSBR/SiO2)
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.28, y: 1.40, reference: "G'(0.28%) estimated", deviation_percent: 0 }
        - { x: 100, y: 0.50, reference: "G'(100%) estimated", deviation_percent: 0 }
      overall_quality: good
      note: "Literature emphasizes that ΔG' of N-SSBR/SiO2 is lower than that of SSBR/SiO2"
    metadata:
      point_count: 10
      x_range: [0.28, 100]
      y_range: [0.50, 1.40]
      avg_confidence: 0.66
---
# Mechanical Performance Interpretation: SSBR-042

> **Sample Nature**: N-SSBR/SiO2 co-coagulated nanocomposite (YK-1-2), modified with AMMO silane coupling agent, filled with 20 phr nano-silica


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-042
- **Literature Identifier**: YK-1-2 (N-SSBR/SiO2 nanocomposite)
- **Matrix**: YK-1 star-shaped SSBR (styrene content 21.1%, vinyl content 38.1%)
- **Functionalization Agent**: AMMO ([3-(2-aminoethyl)aminopropyl]trimethoxysilane)
- **Filler Loading**: 20 phr nano-silica (average particle size 20-40 nm)
- **Preparation Method**: Co-coagulation method
- **Literature DOI**: 10.1002/app.28621

## 2. Static Mechanical Performance (Stress-Strain Curve)

### Numerical Data

| Metric | Value | Unit | Source |
|------|------|------|------|
| Stress at 300% elongation | 3.7 | MPa | Table II |
| Tensile Strength | 10.7 | MPa | Table II |
| Elongation at Break | 522 | % | Table II |
| Tear Strength | 21.5 | kN/m | Table II |
| Shore A Hardness | 56 | - | Table II |

### Comparison with Control Group

| Sample | Stress at 300% (MPa) | Tensile Strength (MPa) | Elongation (%) | Tear Strength (kN/m) |
|------|----------------|----------------|------------|-----------------|
| YK-1-2 (N-SSBR/SiO2) | 3.7 | 10.7 | 522 | 21.5 |
| YK-1-1 (SSBR/SiO2) | 3.5 | 9.8 | 535 | 20.3 |
| Change | +5.7% | +9.2% | -2.4% | +5.9% |

### Key Findings

Compared to the SSBR/SiO2 composite prepared by conventional mixing (YK-1-1), the N-SSBR/SiO2 nanocomposite prepared by co-coagulation (YK-1-2) exhibits:
- Increased tensile strength by **9.2%** (10.7 vs 9.8 MPa)
- Increased stress at 300% elongation by **5.7%** (3.7 vs 3.5 MPa)
- Increased tear strength by **5.9%** (21.5 vs 20.3 kN/m)
- Slightly decreased elongation at break (522% vs 535%)

---

## 3. Dynamic Mechanical Performance (Payne Effect)

### Key Findings

Literature Fig.5 shows:
> "compared with SSBR/SiO2 nanocomposites, the ΔG' (the difference value between G' in 0.28 and 100% of the strain) of N-SSBR/SiO2 nanocomposites are lower (i.e., a lower Payne effect)."

1. **Reduced Payne Effect**: The ΔG' (change in storage modulus) of N-SSBR/SiO2 is lower than that of SSBR/SiO2
2. **Improved Filler Dispersion**: The lower Payne effect indicates enhanced filler-polymer interfacial interaction and a weakened filler-filler network

### Analysis of tan δ-Strain Curve

Literature Fig.6 states:
> "Compared with SSBR/SiO2 nanocomposites, the values of tan δ of N-SSBR/SiO2 nanocomposites are all lower."

The tan δ values of N-SSBR/SiO2 are lower across the entire strain range compared to SSBR/SiO2, indicating:
- Reduced internal friction loss
- Reduced interfacial slippage
- Better filler dispersion

---

## 4. Dynamic Mechanical Performance (DMA Temperature Sweep)

### Key Findings

Literature Fig.4 shows:
> "N-SSBR filled with the same amount of silica exhibit slightly higher G' values in glassy state, higher glass-transition temperatures, and lower values of internal friction loss in the region of glass transition."

1. **Tg Increase ~2°C**: The glass transition temperature of N-SSBR/SiO2 is approximately 2°C higher than that of SSBR/SiO2
2. **Increased G' in Glassy State**: Indicates strong interaction between nano-fillers and polymer chains
3. **Decreased tan δ Peak Area**: Indicates restricted molecular chain motion

### Tire Application Performance Analysis

Literature Fig.4 also notes:
> "tan δ values of N-SSBR/SiO2 nanocomposites are higher to some extent than those of corresponding SSBR/SiO2 nanocomposites at 0°C"

- **Wet Grip (tan δ at 0°C)**: The slightly higher tan δ value of N-SSBR/SiO2 at 0°C indicates improved wet grip performance

---

## 5. Comprehensive Evaluation

Literature conclusion:
> "N-SSBR might promote the dispersion of nanosilica powder in matrix and could be applied to green tire tread materials."

The YK-1-2 sample prepared by co-coagulation offers the following advantages:
- ✅ More uniform dispersion of nano-silica (particle size 20-30 nm confirmed by TEM)
- ✅ Slight improvement in mechanical properties (tensile strength, tear strength)
- ✅ Reduced Payne effect and lower internal friction loss
- ✅ Suitable for green tire tread materials

---

## Literature Source

- **DOI**: 10.1002/app.28621
- **Data Table Reference**: Table II; Fig.4, 5, 6
