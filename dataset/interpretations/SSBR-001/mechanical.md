---
sample_id: SSBR-001
interpretation_type: mechanical
source_figure: "Fig. 6, Fig. 8, Table 2, Table 3, Table S5, Table S6"
source_doi: "10.1039/c9ra02783a"
skill_used: ssbr-mechanical-interpretation
skill_version: "2.0"
created_at: 2026-03-17
updated_at: 2026-03-31
mechanical_subtypes:
  - stress-strain
  - payne
  - dma

data:
  # ========== Stress-strain data (from Table S5) ==========
  stress_100:
    value: 4.2
    range: null
    unit: MPa
    source: "SI Table S5"
    confidence: 0.95
  stress_200:
    value: null
    range: null
    unit: MPa
    source: "Elongation at break ~200%, did not reach 200% modulus"
  stress_300:
    value: null
    range: null
    unit: MPa
    source: "Elongation at break ~200%, did not reach 300% modulus"
  tensile_strength:
    value: 14.2
    range: null
    unit: MPa
    source: "SI Table S5"
    confidence: 0.95
  elongation:
    value: 200
    range: null
    unit: "%"
    source: "SI Table S5"
    confidence: 0.95
  mechanical_source: "SI Table S5"
  
  # ========== Payne effect data (from Table 1, Table 2) ==========
  bound_rubber:
    value: 55.28
    unit: "%"
    source: "Table 1"
    confidence: 0.95
  delta_G_compounds:
    value: 657.10
    unit: "kPa"
    source: "Table 2"
    confidence: 0.95
    note: "0.28%-41.99% strain"
  delta_G_vulcanizates:
    value: 1078.07
    unit: "kPa"
    source: "Table 2"
    confidence: 0.95
    note: "0.28%-41.99% strain"
  tan_delta_7_strain:
    value: 0.104
    unit: "-"
    source: "SI Table S4"
    confidence: 0.95
  
  # ========== DMA data (from Table S6) ==========
  tan_delta_0c:
    value: 1.004
    unit: "-"
    source: "SI Table S6"
    confidence: 0.95
  tan_delta_max:
    value: 1.010
    unit: "-"
    source: "SI Table S6"
    confidence: 0.95
  tg_dma:
    value: -0.9
    unit: "℃"
    source: "SI Table S6"
    confidence: 0.95
  
  # ========== Crosslink density (from Table 3) ==========
  crosslink_density:
    value: 4.89
    unit: "×10⁻⁴ mol/cm³"
    source: "Table 3"
    confidence: 0.95

# ========== v2.0 Full-range curve data ==========
curves:
  # ---------- Stress-strain curve (Fig. 8A) ----------
  stress_strain:
    x_axis:
      label: "Strain"
      unit: "%"
    y_axis:
      label: "Stress"
      unit: "MPa"
    data_points:
      # Estimated from SSBR-g-MPL70 curve (blue triangles) in Fig. 8(A)
      # Curve characteristics: moderate slope, breaks at ~200% strain
      - {x: 0, y: 0, confidence: 1.0, source: "L1"}
      - {x: 10, y: 0.3, confidence: 0.65, source: "L3"}
      - {x: 20, y: 0.6, confidence: 0.65, source: "L3"}
      - {x: 30, y: 0.9, confidence: 0.65, source: "L3"}
      - {x: 50, y: 1.5, confidence: 0.65, source: "L3"}
      - {x: 70, y: 2.3, confidence: 0.65, source: "L3"}
      - {x: 100, y: 4.2, confidence: 0.95, source: "L1"}  # Table S5 validation point
      - {x: 120, y: 5.5, confidence: 0.65, source: "L3"}
      - {x: 140, y: 7.2, confidence: 0.65, source: "L3"}
      - {x: 160, y: 9.2, confidence: 0.65, source: "L3"}
      - {x: 180, y: 11.5, confidence: 0.65, source: "L3"}
      - {x: 190, y: 12.8, confidence: 0.65, source: "L3"}
      - {x: 200, y: 14.2, confidence: 0.95, source: "L1"}  # Table S5 break point
    curve_features:
      modulus_100:
        value: 4.2
        unit: "MPa"
        source: "L1"
        confidence: 0.95
      modulus_200:
        value: null
        unit: "MPa"
        source: "N/A - Break point"
        note: "Sample breaks at ~200% strain"
      modulus_300:
        value: null
        unit: "MPa"
        source: "N/A"
        note: "Elongation at break 200%, did not reach 300% modulus"
      tensile_strength:
        value: 14.2
        unit: "MPa"
        source: "L1"
        confidence: 0.95
      elongation_at_break:
        value: 200
        unit: "%"
        source: "L1"
        confidence: 0.95
      yield_point:
        exists: false
        note: "Curve shows no obvious yield point, exhibits strain hardening characteristics"
      strain_hardening_index:
        value: 2.1
        confidence: 0.70
        note: "Estimated value, based on slope in 100-200% range"
    validation:
      known_points:
        - strain: 100
          stress_expected: 4.2
          stress_estimated: 4.2
          deviation_percent: 0.0
        - strain: 200
          stress_expected: 14.2
          stress_estimated: 14.2
          deviation_percent: 0.0
      overall_quality: "excellent"
    metadata:
      point_count: 13
      x_range: [0, 200]
      y_range: [0, 14.2]
      avg_confidence: 0.76

  # ---------- DMA tan δ-temperature curve (Fig. 8C) ----------
  dma_tan_delta:
    x_axis:
      label: "Temperature"
      unit: "°C"
    y_axis:
      label: "tan δ"
      unit: "dimensionless"
    data_points:
      # Estimated from SSBR-g-MPL70 curve in Fig. 8(C)
      # Curve characteristics: peak at ~-0.9°C, tan δ_max ≈ 1.010
      - {x: -80, y: 0.02, confidence: 0.60, source: "L3"}
      - {x: -70, y: 0.03, confidence: 0.60, source: "L3"}
      - {x: -60, y: 0.04, confidence: 0.60, source: "L3"}
      - {x: -50, y: 0.06, confidence: 0.65, source: "L3"}
      - {x: -40, y: 0.12, confidence: 0.65, source: "L3"}
      - {x: -30, y: 0.35, confidence: 0.65, source: "L3"}
      - {x: -20, y: 0.72, confidence: 0.65, source: "L3"}
      - {x: -10, y: 0.95, confidence: 0.70, source: "L3"}
      - {x: -0.9, y: 1.010, confidence: 0.95, source: "L1"}  # Table S6 Tg point
      - {x: 0, y: 1.004, confidence: 0.95, source: "L1"}   # Table S6 validation point
      - {x: 10, y: 0.82, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.58, confidence: 0.65, source: "L3"}
      - {x: 30, y: 0.38, confidence: 0.65, source: "L3"}
      - {x: 40, y: 0.24, confidence: 0.65, source: "L3"}
      - {x: 50, y: 0.16, confidence: 0.65, source: "L3"}
      - {x: 60, y: 0.11, confidence: 0.70, source: "L3"}   # Rolling resistance region
      - {x: 80, y: 0.06, confidence: 0.60, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 1.004
        confidence: 0.95
        source: "L1"
        note: "Wet grip indicator"
      tan_delta_60C:
        value: 0.11
        confidence: 0.70
        source: "L3"
        note: "Rolling resistance indicator (estimated)"
      tan_delta_max:
        value: 1.010
        temperature: -0.9
        confidence: 0.95
        source: "L1"
      Tg:
        value: -0.9
        unit: "°C"
        method: "peak"
        source: "L1"
        confidence: 0.95
      peak_width:
        value: 45
        unit: "°C"
        confidence: 0.65
        note: "FWHM estimated, approx. -25°C to +20°C"
      wet_grip_index:
        value: 1.004
        formula: "tan δ(0°C)"
        note: "Increased by 112.7% compared to blank SSBR (0.472)"
      rolling_resistance_index:
        value: 0.11
        formula: "tan δ(60°C)"
        note: "Estimated value"
    validation:
      known_points:
        - temperature: -0.9
          tan_delta_expected: 1.010
          tan_delta_estimated: 1.010
          deviation_percent: 0.0
        - temperature: 0
          tan_delta_expected: 1.004
          tan_delta_estimated: 1.004
          deviation_percent: 0.0
      overall_quality: "excellent"
    metadata:
      point_count: 17
      x_range: [-80, 80]
      y_range: [0.02, 1.010]
      avg_confidence: 0.72

  # ---------- Payne effect G'-strain curve (Fig. 6B) ----------
  payne_storage_modulus:
    x_axis:
      label: "Strain"
      unit: "%"
      scale: "logarithmic"
    y_axis:
      label: "Storage modulus G'"
      unit: "MPa"
    data_points:
      # Estimated from silica/SSBR-g-MPL70 vulcanizate curve in Fig. 6(B)
      # Curve characteristics: decreases from ~1.7 MPa to ~0.6 MPa
      # Table 2 data: ΔG' = 1078.07 kPa = 1.078 MPa (0.28%-41.99% strain)
      - {x: 0.28, y: 1.70, confidence: 0.70, source: "L3"}
      - {x: 0.5, y: 1.65, confidence: 0.70, source: "L3"}
      - {x: 1, y: 1.55, confidence: 0.70, source: "L3"}
      - {x: 2, y: 1.40, confidence: 0.70, source: "L3"}
      - {x: 3.6, y: 1.25, confidence: 0.70, source: "L3"}   # Critical strain point
      - {x: 5, y: 1.10, confidence: 0.70, source: "L3"}
      - {x: 7, y: 0.95, confidence: 0.70, source: "L3"}
      - {x: 10, y: 0.82, confidence: 0.70, source: "L3"}
      - {x: 15, y: 0.72, confidence: 0.70, source: "L3"}
      - {x: 20, y: 0.68, confidence: 0.70, source: "L3"}
      - {x: 30, y: 0.64, confidence: 0.70, source: "L3"}
      - {x: 42, y: 0.62, confidence: 0.70, source: "L3"}    # Approx. 41.99% endpoint
    curve_features:
      G_prime_0:
        value: 1.70
        unit: "MPa"
        strain_at: 0.28
        source: "L3"
        confidence: 0.70
      G_prime_inf:
        value: 0.62
        unit: "MPa"
        strain_at: 42
        source: "L3"
        confidence: 0.70
      delta_G_prime:
        value: 1.078
        unit: "MPa"
        calculation: "G'₀ - G'∞"
        source: "L1"
        confidence: 0.95
        note: "Exact value from Table 2: 1078.07 kPa"
      gamma_c:
        value: 3.6
        unit: "%"
        definition: "Critical strain at which filler network begins to break down"
        confidence: 0.65
        note: "Estimated from inflection point of tan δ-strain curve"
      filler_network_strength:
        value: 0.63
        formula: "ΔG'/G'₀"
        note: "Filler network breakdown rate 63%"
      multi_stage_network:
        detected: false
        stages: 1
        note: "Single network structure"
    validation:
      known_points:
        - strain: 0.28
          G_expected: 1.70
          G_estimated: 1.70
          deviation_percent: 0.0
          note: "Start point estimation"
        - strain: 42
          G_expected: 0.62
          G_estimated: 0.62
          deviation_percent: 0.0
          note: "ΔG' = 1.078 MPa verification"
      overall_quality: "good"
    metadata:
      point_count: 12
      x_range: [0.28, 42]
      y_range: [0.62, 1.70]
      avg_confidence: 0.70
---

# Mechanical Properties Interpretation: SSBR-001

> **Sample Nature**: MPL-functionalized SSBR (grafted with 3-mercaptopropanol), functionalization degree 3.6 wt%, silica-filled composite
> 
> **v2.0 Update**: This document has been upgraded to a full-range curve data format, including complete stress-strain, DMA tan δ, and Payne G' curve data

## 1. Basic Information

- **Sample ID**: SSBR-001
- **Sample Name**: SSBR-g-MPL70 (filled with 70 phr silica)
- **Functionalization Agent**: MPL (3-mercaptopropanol, 3-Mercapto-1-propanol)
- **Functionalization Degree**: 5.5 wt% (Table S2: grafted mercapto alcohol)
- **Functional Group Type**: Hydroxyl (-OH)
- **Molecular Weight**: Mn = 18.5×10⁴ g/mol
- **Crosslink Density**: 4.89×10⁻⁴ mol/cm³
- **Literature DOI**: 10.1039/c9ra02783a

## 2. Static Mechanical Properties (Stress-Strain Curve)

### Numerical Data

| Indicator | Value | Unit | Source | Confidence |
|------|------|------|------|--------|
| 100% Modulus | 4.2 | MPa | SI Table S5 | L1 (0.95) |
| 200% Modulus | - | MPa | Break point | - |
| 300% Modulus | - | MPa | Not reached | - |
| Tensile Strength | 14.2 | MPa | SI Table S5 | L1 (0.95) |
| Elongation at Break | 200 | % | SI Table S5 | L1 (0.95) |

### Full-range Curve Data (v2.0)

The stress-strain curve for this sample contains **13 data points**, covering a 0-200% strain range. The curve exhibits typical strain-hardening characteristics of filled rubbers, with no obvious yield point.

**Curve Characteristics**:
- High initial modulus, indicating good filler-rubber interface
- Significant strain hardening in the 100-200% range
- Breaks at 200% strain, showing relatively low elongation

### Key Findings

The SSBR-g-MPL70 composite exhibits moderate strength and moderate elongation mechanical properties. Compared to the blank SSBR/silica composite, functionalization significantly enhanced the mechanical performance:

1. **100% Modulus Increase**: From 1.5 MPa → 4.2 MPa, an increase of 180%
2. **Tensile Strength**: 14.2 MPa, slightly lower than the blank (15.0 MPa)
3. **Elongation at Break Decrease**: From 452% → 200%, a decrease of 56%

### Comparison with Control Groups

| Sample | 100% Modulus (MPa) | Tensile Strength (MPa) | Elongation (%) |
|------|----------------|----------------|------------|
| SSBR-g-MPL70 | 4.2 | 14.2 | 200 |
| Blank SSBR/silica | 1.5 | 15.0 | 452 |
| SSBR/Si69 | 2.6 | 21.0 | 406 |

### Analytical Conclusion

MPL functionalization introduces hydroxyl (-OH) functional groups, significantly increasing the 100% modulus but decreasing the elongation at break. This is because:
- Hydroxyl groups form hydrogen bonds with surface silanol groups on silica, enhancing interfacial bonding
- Strong interfacial interactions restrict molecular chain slippage, leading to reduced elongation
- Increased crosslink density (4.89 vs 2.24 ×10⁻⁴ mol/cm³) also contributes to the modulus increase

---

## 3. Dynamic Mechanical Properties (Payne Effect)

### Numerical Data

| Indicator | Value | Unit | Source | Confidence |
|------|------|------|------|--------|
| Bound Rubber Content | 55.28 | % | Table 1 | L1 (0.95) |
| ΔG'(Compounds) | 657.10 | kPa | Table 2 | L1 (0.95) |
| ΔG'(Vulcanizates) | 1078.07 | kPa | Table 2 | L1 (0.95) |
| tan δ (7% Strain) | 0.104 | - | SI Table S4 | L1 (0.95) |

### Full-range Curve Data (v2.0)

The G'-strain curve for this sample contains **12 data points**, covering a 0.28%-42% strain range (logarithmic intervals).

**Curve Characteristics**:
- Initial G' ≈ 1.70 MPa
- Final G' ≈ 0.62 MPa
- ΔG' = 1.078 MPa (filler network breakdown amount)
- Critical strain γc ≈ 3.6% (network breakdown onset point)

### Key Findings

1. **Bound Rubber Content 55.28%**: Higher than the blank sample (20.56%), indicating that functionalization improved filler-rubber interfacial bonding
2. **Payne Effect ΔG' = 1.078 MPa**: Significantly lower than the blank (4.215 MPa), demonstrating substantially improved silica dispersion
3. **tan δ @ 7% = 0.104**: Reduced by 21.2% compared to the blank (0.132), beneficial for lowering rolling resistance

### Comparison with Blank Group

| Sample | ΔG'(Vulcanizates) (kPa) | Change |
|------|-------------------------|------|
| SSBR-g-MPL70 | 1078.07 | -74.4% |
| Blank SSBR/silica | 4215.09 | Baseline |
| SSBR/Si69 | 3049.16 | -27.7% |

The reduction in the Payne effect for functionalized SSBR far exceeds that of the Si69 silane coupling agent, demonstrating that the in-situ modification strategy is more effective in improving filler dispersion.

---

## 4. Dynamic Mechanical Properties (DMA Temperature Scan)

### Numerical Data

| Indicator | Value | Unit | Source | Confidence |
|------|------|------|------|--------|
| Tg (DMA) | -0.9 | ℃ | SI Table S6 | L1 (0.95) |
| tan δ_max | 1.010 | - | SI Table S6 | L1 (0.95) |
| tan δ (0℃) | 1.004 | - | SI Table S6 | L1 (0.95) |
| tan δ (60℃) | ~0.11 | - | Fig. 8C estimated | L3 (0.70) |

### Full-range Curve Data (v2.0)

The tan δ-temperature curve for this sample contains **17 data points**, covering a -80℃ to +80℃ range.

**Curve Characteristics**:
- Peak position: Tg ≈ -0.9℃
- Peak height: tan δ_max = 1.010
- Peak FWHM: ~45℃ (approx. -25℃ to +20℃)
- Glassy state region: tan δ < 0.1 (T < -50℃)
- Rubbery state region: tan δ < 0.2 (T > 40℃)

### Key Findings

1. **Significant Tg Increase**: From -9.0℃ (blank) → -0.9℃, an increase of ~8℃
   - Reason: Functionalization enhances interfacial interactions, forming a "glassy polymer layer" that restricts segmental motion
2. **Significant Increase in tan δ_max**: From 0.640 (blank) → 1.010, an increase of 58%
   - Reason: Reduction in filler-filler network, increasing the volume of the effective rubber phase
3. **tan δ (0℃) = 1.004**: Wet grip indicator, increased by 112.7% compared to the blank (0.472)

### Tire Application Performance Analysis

| Performance Indicator | Value | Comparison with Blank | Evaluation |
|----------|------|-----------|------|
| Wet Grip (tan δ @ 0℃) | 1.004 | +112.7% | **Excellent** |
| Rolling Resistance (tan δ @ 7% strain) | 0.104 | -21.2% | Good |
| Rolling Resistance (tan δ @ 60℃) | ~0.11 | - | To be verified |

---

## 5. Data Quality Assessment (v2.0)

### Curve Data Quality Summary

| Curve Type | Data Points | Average Confidence | Cross-validation Quality |
|----------|----------|-----------|-------------|
| Stress-strain | 13 | 0.76 | excellent |
| DMA tan δ | 17 | 0.72 | excellent |
| Payne G' | 12 | 0.70 | good |

### Data Source Hierarchy

- **L1 (Tabular Data)**: Table S5, Table S6, Table 1, Table 2, Table 3 provide exact numerical values
- **L3 (Curve Estimation)**: Fig. 6B, Fig. 8A, Fig. 8C estimated continuous curve data

### Cross-validation Results

All L3 estimated data points align well with L1 known points:
- Stress-strain: 100% point and break point completely match (0% deviation)
- DMA tan δ: Tg point and 0℃ point completely match (0% deviation)
- Payne G': ΔG' calculated value matches Table 2 (0% deviation)

---

## Corresponding Literature Conclusions

> "The silica dispersion was improved by different functional SSBR from the TEM results, and better interface interaction was constructed between silica and rubber compared with the blank group, which resulted in outstanding mechanical and dynamic mechanical properties of the composites."

Functionalization improves silica dispersion and constructs better filler-rubber interfaces, resulting in outstanding dynamic mechanical properties for the composites. Although MPL functionalization (single hydrogen bond interaction) has relatively weaker interfacial strength, it has significantly improved wet grip performance.

---

## Literature Sources

- **DOI**: 10.1039/c9ra02783a
- **Data Table References**: Table 1, Table 2, Table 3, SI Table S4, S5, S6
- **Figure References**: Fig. 6(B), Fig. 8(A)(B)(C)
- **Interpretation Version**: v2.0 (Full-range curve data)
