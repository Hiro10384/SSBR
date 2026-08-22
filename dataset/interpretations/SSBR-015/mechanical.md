---
sample_id: SSBR-015
interpretation_type: mechanical
source_figure: Fig.11, Table S4, Fig.10
source_doi: 10.1021/acs.iecr.6b02259
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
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
    value: null
    range: null
    unit: MPa
    source: Stress-strain curve provided but no specific values
  tensile_strength:
    description: Increased by 43.8% compared to SBDR-0
    source: Table S4
  elongation:
    description: Increased by 11.6% compared to SBDR-0
    source: Table S4
  mechanical_source: L2
  payne_effect:
    description: G∞'-G0' decreases with increasing DPES content
    source: Fig.10, Table S3
  bound_rubber:
    value: 26.9
    unit: '%'
    source: Main text
skill_version: '2.0'
curves:
  # ---------- 应力-应变曲线 (Fig. 11) ----------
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
        source: "Only graphical curves provided in literature"
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: "Table S4"
        confidence: null
        note: "Increased by 43.8% compared to SBDR-0"
      elongation_at_break:
        value: null
        unit: '%'
        source: "Table S4"
        confidence: null
        note: "Increased by 11.6% compared to SBDR-0"
      yield_point:
        exists: false
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature only provides percentage changes without absolute values; curve cannot be estimated"
    metadata:
      point_count: 0
      x_range: [0, 0]
      y_range: [0, 0]
      avg_confidence: 0

  # ---------- Payne 效应 G'-应变曲线 (Fig. 10) ----------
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
        source: "Fig. 10"
        confidence: null
      G_prime_inf:
        value: null
        unit: MPa
        strain_at: 42
        source: "Fig. 10"
        confidence: null
      delta_G_prime:
        value: null
        unit: kPa
        source: "Table S3"
        confidence: null
        note: "Decreases with increasing DPES content"
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature only provides trend descriptions without absolute values"
    metadata:
      point_count: 0
      x_range: [0.1, 100]
      y_range: [0, 3]
      avg_confidence: 0
---
# Mechanical Property Interpretation: SSBR-015

> **Sample Nature**: DPES-functionalized SSBR/carbon black composite (SBDR-5), 5.1 wt% DPES content


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data awaits supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-015
- **Literature Reference**: SBDR-5 / CB/SBDR-5 vulcanizate
- **Matrix**: Solution-polymerized styrene-butadiene-DPES copolymer
- **Functionalization Agent**: DPES (p-(2,2'-diphenylethyl)styrene)
- **Degree of Functionalization**: 5.1 wt% DPES
- **Filler**: Carbon Black N330
- **Literature DOI**: 10.1021/acs.iecr.6b02259

## 2. Static Mechanical Properties (Stress-Strain Curve)

### Key Findings

Literature Fig. 11 and Table S4 show:
> "5.1 wt % DPES in the CB/SBDR-5 vulcanizate resulted in significant increases both in tensile strength and elongation at break of **43.8%** and **11.6%**, respectively, compared with the SBDR-0 vulcanizate."

| Indicator | CB/SBDR-5 vs CB/SBDR-0 | Description |
|------|------------------------|------|
| Tensile strength | **+43.8%** | Significant improvement |
| Elongation at break | **+11.6%** | Simultaneous improvement |

### Mechanism of Mechanical Property Enhancement

The literature explains the reason for simultaneous enhancement in mechanical properties:
> "The enhancements in tensile strength and elongation at break can be ascribed to the strong covalent interactions between CB and the SBDR matrix and the wide dispersion of CB particles, leading to excellent stress transfer through the filler–matrix interface."

1. **Strong covalent interfacial interactions**: Free radicals generated from DPES thermal decomposition are captured by the carbon black surface, forming covalent bonds
2. **Improved filler dispersion**: Carbon black disperses more uniformly in the matrix
3. **Excellent stress transfer**: Improved interfacial bonding strength

### Impact of Crosslinking Density

Literature Table 3 shows:
> "the extent of the cross-linking density was increased with increasing DPES content"

DPES groups participate in the vulcanization process, providing additional crosslinking density, which also contributes to the enhancement of mechanical properties.

---

## 3. Dynamic Mechanical Properties (Payne Effect)

### Key Findings

Literature Fig. 10 and Table S3 show:
> "The values of (G∞'–G0'), as shown in Table S3, decreased with increasing DPES content, indicating that a wider dispersion of CB in the SBDR matrix was obtained by increasing the content of DPES in the rubber matrix."

### Mechanism of Payne Effect Reduction

The literature explains:
> "a higher DPES content leads to a higher number of covalent bonds at the interface, which causes the breakage of CB aggregates. The distance between CB particles is then increased and the interaction between CB particles is reduced, leading to a lower Payne effect."

1. **More covalent bonds**: Increased DPES content → increased number of interfacial covalent bonds
2. **Carbon black aggregate breakdown**: Interfacial interactions break up carbon black aggregates
3. **Increased particle spacing**: Weakened interaction between carbon black particles
4. **Reduced Payne effect**: Decreased contribution from the filler network

### Bound Rubber Content

The literature states:
> "the bound rubber contents in CB/SBDR-0, CB/SBDR-2 and CB/SBDR-5 compounds were 13.5 wt %, 19.1 wt % and **26.9%**, respectively."

The bound rubber content of CB/SBDR-5 reaches **26.9%**, nearly double that of SBDR-0, indicating significantly enhanced interfacial interactions.

---

## 4. Comparison with Other Samples

### Mechanical Property Comparison of Three SBDR Samples

| Sample | DPES Content | Tensile Strength Change | Elongation Change | Bound Rubber |
|------|----------|-------------|-----------|----------|
| CB/SBDR-0 | 0% | Baseline | Baseline | 13.5% |
| CB/SBDR-2 | 1.9% | Improved | Improved | 19.1% |
| **CB/SBDR-5** | **5.1%** | **+43.8%** | **+11.6%** | **26.9%** |

---

## 5. Comprehensive Evaluation

Mechanical property characteristics of SSBR-015 (CB/SBDR-5):
- ✅ Tensile strength significantly improved by 43.8%
- ✅ Elongation at break simultaneously improved by 11.6% (simultaneous improvement in strength and elongation is relatively rare)
- ✅ Reduced Payne effect, improved filler dispersion
- ✅ Bound rubber content as high as 26.9%
- ✅ Increased crosslinking density

---

## Literature Source

- **DOI**: 10.1021/acs.iecr.6b02259
- **Data Citation**: Fig. 10, 11; Table S3, S4
