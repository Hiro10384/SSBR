---
sample_id: SSBR-001
doi: 10.1039/c9ra02783a
polymer_type: null
data_completeness:
  mechanical: true
  dsc: true
  nmr: true
  tem: true
created_at: '2026-03-21'
updated_at: '2026-03-24'
functionalization:
  type: in_chain
  reagent: 3-mercaptopropanol (MPL)
  grafting_group: mercapto
  grafting_group_smiles: S
  core_functional_group_smiles: O
  core_functional_group_name: hydroxyl
  degree: 3.6 wt%
polymer_fingerprint: --185000.0-23.0-40.1-S---3.6wt%
---

# SSBR-001 Comprehensive Profile

## One-Sentence Summary

Suitable for tire tread formulations requiring improved silica dispersion, enhanced mechanical strength, and better wet grip, utilizing hydroxyl functionalization to achieve interfacial hydrogen bonding enhancement.

---

## Core Performance Characteristics

### [Silica Dispersion Improvement] Evaluation: Good

TEM observation (Fig. 5C) shows that silica is dispersed quite uniformly in the SSBR-g-MPL70 composite, with fewer aggregates and voids. Compared with unmodified SSBR, the dispersion is significantly improved.

> 文献原文："The dispersions of silica in the silica/F-SSBR composites were quite uniform with fewer aggregates and voids compared with silica/SSBR."

Among the three functionalized samples, the dispersion ranking is: MPTES (covalent bond) > MUA (carboxyl double hydrogen bond) > **MPL (hydroxyl single hydrogen bond)**

### [Mechanical Property Enhancement] Evaluation: Good

Functionalization significantly enhanced the mechanical properties of the composites:

| Metric | SSBR-g-MPL70 | Blank SSBR | Improvement |
|--------|--------------|-------------|-------------|
| Stress at 100% elongation | 4.2 MPa | 2.7 MPa | +56% |
| Tensile strength | 14.2 MPa | 8.5 MPa | +67% |
| Elongation at break | 200% | 120% | +67% |

### [Interfacial Interaction Enhancement] Evaluation: Good

Multiple indicators reflect the enhancement of filler-rubber interfacial interactions:

1. **Bound rubber content**: 55.28%, higher than the blank sample
2. **Tg shift magnitude**: ΔTg = 23.9°C (pure polymer → composite), significantly higher than the blank group's 19.8°C
3. **Interfacial interaction mechanism**: Hydroxyl groups form hydrogen bonds with silanol groups on the silica surface

```
Silica surface      Grafted chain         SSBR backbone
   |                   |                     |
 Si-OH ····· HO-CH₂-CH₂-CH₂-S-CH₂-CH= (polymer chain)
   ↑           ↑                 ↑
 Silanol    Hydroxyl H-bond   Mercapto-ene addition site
```

### [Wet Grip Characteristics] Evaluation: Excellent

- **tan δ (0°C) = 1.004**: High tan δ value indicates good braking performance on wet roads
- **Tg (composite) = -0.9°C**: Glass transition region covers near 0°C, beneficial for wet grip

---

---

## Application Scenarios

- ✅ Green tire tread compound

---

## Technical Key Points Summary

### Functionalization Reaction

- **Reaction type**: Thiol-ene click chemistry (UV or thermal initiation)
- **Reaction site**: 1,2-vinyl side-chain double bonds on the SSBR backbone
- **Reaction characteristics**: High selectivity, mild reaction conditions, good functional group tolerance

### Interfacial Enhancement Mechanism

Hydroxyl functional groups form single hydrogen bonds with silanol groups on the silica surface:
- Moderate interfacial bonding strength (weaker than covalent bonds and double hydrogen bonds)
- Improved filler dispersion
- Reduced Payne effect

### NMR Characterization Features

- **Characteristic peak**: 3.70–3.85 ppm (-CH₂OH)
- **Functionalization confirmation**: New peaks appear compared to blank SSBR

---

---

## Key Performance Indicators

| Category | Metric | Value | Unit | Evaluation |
|----------|--------|-------|------|------------|
| Mechanical | Stress at 100% elongation | 4.2 | MPa | - |
| Mechanical | Stress at 300% elongation | - | MPa | - |
| Mechanical | Tensile strength | 14.2 | MPa | - |
| Mechanical | Elongation at break | 200 | % | - |
| Thermal | Tg | -0.9 | °C | - |
| Interfacial | Bound rubber content | 55.28 | % | - |

---

## Interpretation Document Completeness

| Document Type | Status | Remarks |
|---------------|--------|---------|
| mechanical.md | ✓ | Generated |
| dsc.md | ✓ | Generated |
| nmr.md | ✓ | Generated |
| tem.md | ✓ | Generated |

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
- **引文**: Gao W, Lu J, Song W, et al. Interfacial interaction modes construction of various functional SSBR–silica towards high filler dispersion and excellent composites performances[J]. RSC Advances, 2019, 9(31): 18888-18897.

---

## Curve Data Overview (v2.0)

Full-range curve data extraction has been completed for this sample, supporting high-precision analysis and trend extrapolation.

### Stress-Strain Curve (Fig. 8A)
- **Data points**: 13
- **Strain range**: 0–200%
- **Stress range**: 0–14.2 MPa
- **Average confidence**: 0.76
- **Cross-validation**: excellent (deviation at known points 0%)
- **Curve features**: Moderate slope, no obvious yield point, fracture at approximately 200% strain

### DMA tan δ-Temperature Curve (Fig. 8C)
- **Data points**: 17
- **Temperature range**: -80°C ~ +80°C
- **tan δ range**: 0.02 ~ 1.010
- **Average confidence**: 0.72
- **Cross-validation**: excellent
- **Key characteristic values**:
  - Tg (tan δ peak): -0.9°C
  - tan δ (0°C): 1.004 (wet grip indicator)
  - tan δ (60°C): ~0.11 (rolling resistance indicator)
  - Peak half-width: ~45°C

### Payne G'-Strain Curve (Fig. 6B)
- **Data points**: 12
- **Strain range**: 0.28–42% (logarithmic interval)
- **G' range**: 0.62–1.70 MPa
- **Average confidence**: 0.70
- **Cross-validation**: good
- **Key characteristic values**:
  - G'₀: 1.70 MPa
  - G'∞: 0.62 MPa
  - ΔG': 1.078 MPa
  - Critical strain γc: ~3.6%

### DSC Heat Flow Curve (Fig. 2)
- **Data points**: 17
- **Temperature range**: -60°C ~ +60°C
- **Average confidence**: 0.69
- **Cross-validation**: good
- **Glass transition**:
  - Tg onset: -28°C
  - Tg midpoint: -18.4°C
  - Tg endpoint: -8°C
  - Transition width: ~20°C

---

*This comprehensive profile was generated by merging outputs from the `ssbr-summary-generator` script, retaining manually written interpretations for RAG semantic retrieval.*
