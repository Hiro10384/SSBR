---
sample_id: SSBR-018
interpretation_type: mechanical
source_figure: Fig.5, Table S3, Table S4
source_doi: 10.1021/acs.iecr.8b05738
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  tensile_strength:
    value: Superior to original SSBR
    range: null
    unit: MPa
    source: Table S3
  elongation:
    value: Superior to original SSBR
    range: null
    unit: '%'
    source: Table S3
  tear_strength:
    value: Superior to original SSBR
    range: null
    unit: kN/m
    source: Table S3
  hardness:
    value: Lower than original SSBR
    unit: Shore A
    source: Table S3
  mechanical_source: Table S3
  delta_g_prime:
    value: Minimum
    unit: kPa
    source: Table S2
  tan_delta_0c:
    value: Higher
    unit: '-'
    source: Table S4
  tan_delta_60c:
    value: Lower
    unit: '-'
    source: Table S4
skill_version: '2.0'
curves:
  # ---------- 应力-应变曲线 (Fig. 5b) ----------
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: "Absolute values not provided in literature"
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: "Absolute values not provided in literature"
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: "Table S3"
        confidence: null
        note: "Superior to original SSBR"
      elongation_at_break:
        value: null
        unit: '%'
        source: "Table S3"
        confidence: null
        note: "Superior to original SSBR"
      tear_strength:
        value: null
        unit: kN/m
        source: "Table S3"
        note: "Superior to original SSBR"
      yield_point:
        exists: false
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature provides only relative comparisons (superior/inferior), no absolute values"
    metadata:
      point_count: 0
      x_range: [0, 0]
      y_range: [0, 0]
      avg_confidence: 0

  # ---------- DMA tan δ-温度曲线 (Fig. 7) ----------
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: Dimensionless
    data_points: []
    curve_features:
      tan_delta_0C:
        value: null
        unit: "-"
        source: "Table S4"
        confidence: null
        note: "Higher (compared to original SSBR), beneficial for wet grip"
      tan_delta_60C:
        value: null
        unit: "-"
        source: "Table S4"
        confidence: null
        note: "Lower (compared to original SSBR), beneficial for rolling resistance"
      tan_delta_max:
        value: null
        unit: "-"
        source: "Fig. 7"
        confidence: null
      Tg:
        value: -17.4
        unit: °C
        method: "DSC (Table 1)"
        source: "L1"
        confidence: 0.95
        note: "Tg of α-SSBR neat polymer"
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature provides only relative comparisons, no absolute tan δ values"
    metadata:
      point_count: 0
      x_range: [-80, 80]
      y_range: [0, 1]
      avg_confidence: 0

  # ---------- Payne 效应 G'-应变曲线 (Fig. 4) ----------
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage modulus G'
      unit: MPa
    data_points: []
    curve_features:
      G_prime_0:
        value: null
        unit: MPa
        strain_at: 0.28
        source: "Fig. 4"
        confidence: null
      G_prime_inf:
        value: null
        unit: MPa
        strain_at: 42
        source: "Fig. 4"
        confidence: null
      delta_G_prime:
        value: null
        unit: kPa
        source: "Table S2"
        confidence: null
        note: "ΔG' of α-SSBR is minimum, indicating best dispersion"
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature provides only relative comparisons and trend descriptions, no absolute values"
    metadata:
      point_count: 0
      x_range: [0.1, 100]
      y_range: [0, 3]
      avg_confidence: 0
---
# Mechanical Properties Interpretation: SSBR-018


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Sample Description

SSBR-018 corresponds to the **α-SSBR** in the literature, where DPE-(NMe₂)₂ groups (amino functional groups) were introduced at the SSBR chain ends via anionic polymerization, with a terminal encapsulation efficiency of **83%**.

### Structural Characteristics

| Parameter | α-SSBR | Original SSBR |
|------|--------|-----------|
| DPE unit content | 0.09 wt% | 0 |
| Terminal encapsulation efficiency | 83% | - |
| Styrene content | 27.8 wt% | 28.3 wt% |
| Vinyl content | 64.3 wt% | 64.0 wt% |
| Mn | 93.6 kg/mol | 97.3 kg/mol |
| PDI | 1.15 | 1.16 |
| Tg | -17.4°C | -16.5°C |

---

## 2. Static Mechanical Properties (Stress-Strain Curves)

### Key Findings

According to Fig. 5(b) and Table S3, compared to the original SSBR/silica composite, the α-SSBR/silica composite:

1. **Tensile strength**: Significantly improved
2. **Elongation at break**: Significantly improved  
3. **Tear strength**: Significantly improved
4. **Hardness**: Reduced (indicating better elasticity)

### Improvement Mechanism

Amino functional groups form **hydrogen bonding interactions** with hydroxyl groups on the silica surface (schematic in Fig. 6):
- Hydrogen bonds transmit shear forces during mechanical blending, helping to reduce aggregate size
- Strong interfacial interactions enhance composite strength
- Improved silica dispersion results in lower hardness and better elasticity

---

## 3. Dynamic Mechanical Properties (Payne Effect)

### Numerical Data

According to Fig. 4 and Table S2:

| Sample | ΔG' (Relative Value) | Silica Dispersion |
|------|-------------|--------------|
| Original SSBR/silica | High | Poor |
| **α-SSBR/silica** | **Minimum** | **Best** |
| α,ω-SSBR/silica | Highest | - |
| IC-SSBR/silica | Moderate | Moderate |

### Key Findings

**α-SSBR/silica exhibits the smallest Payne effect (ΔG')**, indicating that:
- Chain-end amino functional groups facilitate the dispersion of silica aggregates
- Amino-hydroxyl hydrogen bonds improve the filler-rubber interfacial interaction
- The filler network structure is more uniform

---

## 4. Dynamic Mechanical Properties (DMA Temperature Sweep)

### Numerical Data

According to Fig. 7 and Table S4:

| Indicator | α-SSBR/silica | Original SSBR/silica |
|------|---------------|------------------|
| tan δ peak temperature (Tg) | Similar | Baseline |
| tan δ (0°C) | Higher | Baseline |
| tan δ (60°C) | Lower | Baseline |

### Key Findings

1. **Wet grip (tan δ at 0°C)**: α-SSBR composites perform better
2. **Rolling resistance (tan δ at 60°C)**: α-SSBR composites show lower values
3. **Overall performance**: α-SSBR demonstrates the best overall performance balance among the four samples

### Green Tire Applicability

> α-SSBR/silica composite showed higher static mechanical properties, better wet-skid resistance, and lower loss factors, making it an appropriate material towards the manufacturing of high-performance green tire.

---

## Literature Source

- **DOI**: 10.1021/acs.iecr.8b05738
- **Figure References**: Fig. 4 Payne effect, Fig. 5 Stress-strain, Fig. 7 DMA, Tables S2-S4
