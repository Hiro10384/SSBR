---
sample_id: SSBR-002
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
  reagent: 11-mercaptoundecanoic acid (MUA)
  grafting_group: mercapto
  grafting_group_smiles: S
  core_functional_group_smiles: C(=O)O
  core_functional_group_name: carboxyl
  degree: 8.7 wt%
polymer_fingerprint: --186000.0-20.9-39.5-S---8.7wt%
---

# SSBR-002 Comprehensive Profile

## One-Sentence Summary

Optimal all-around performance among functionalized SSBRs: Achieves a perfect balance of high strength (26 MPa), good ductility (340%), and excellent wet grip (tan δ at 0°C = 1.233) through dual interfacial interactions (hydrogen bonding + covalent bonding) of carboxyl groups.

---

## Core Performance Characteristics

### [Comprehensive Mechanical Properties] Evaluation: Excellent ⭐

SSBR-g-MUA70 achieves the **optimal strength-ductility balance** among all samples:

| Metric | SSBR-g-MUA70 | Blank SSBR | Improvement |
|------|--------------|-----------|----------|
| Tensile Strength | 26.0 MPa | 15.0 MPa | +73% |
| Modulus at 300% Elongation | 23.3 MPa | 9.0 MPa | +159% |
| Elongation at Break | 340% | 452% | -25% |

> 文献结论："Filler–rubber, filler–filler, and rubber–rubber networks reached **equilibrium** in the silica/SSBR-g-MUA composite."

### [Dual Interfacial Interaction Mechanism] Evaluation: Excellent ⭐

The carboxyl groups of MUA provide unique dual interfacial interactions:

1. **Hydrogen Bonding**: Carboxyl groups form strong hydrogen bonds with silica silanol groups (46 kJ/mol, 2.3 times that of hydroxyl hydrogen bonds)
2. **Covalent Bonding**: Carboxyl groups undergo esterification with silanol groups to form Si-O-C covalent bonds

```
Silica surface              Grafted chain                    
   |                      |                          
 Si-OH ····· HOOC-(CH₂)₁₀-S-...  (Hydrogen bond)
 Si-O-CO-(CH₂)₁₀-S-...           (Esterification covalent bond)
```

### [Silica Dispersion] Evaluation: Excellent

TEM observation (Fig. 5D) shows highly uniform silica dispersion with minimal agglomeration and voids:
- **Dispersion Ranking**: MPTES > **MUA** > MPL > Blank
- **Bound Rubber Content**: 67.82% (MPL: 55.28%)

---

## Application Scenarios

- ✅ Green tire tread compound

---

## Technical Key Points Summary

### Functionalization Reaction

- **Reaction Type**: Thiol-ene click chemistry
- **Reagent Structure**: HS-(CH₂)₁₀-COOH
- **Reaction Site**: 1,2-vinyl side-chain double bonds on the SSBR backbone
- **Approximately 4.8%** of 1,2-polybutadiene units react with MUA

### Interfacial Reinforcement Mechanism

Carboxyl functional groups form **dual interactions** with the silica surface:
1. Hydrogen bonding (carbonyl C=O and hydroxyl O-H each provide one hydrogen bonding site)
2. Esterification covalent bonds (occur at room temperature during open two-roll mill mixing)

### NMR Characterization Features

- **Characteristic Peak**: 2.30-2.40 ppm (-CH₂COOH)
- **Functionalization Confirmation**: New peaks appear compared to blank SSBR

---

## Key Performance Indicators

| Category | Metric | Value | Unit | Evaluation |
|------|------|------|------|------|
| Mechanical Properties | Modulus at 100% Elongation | 6.3 | MPa | - |
| Mechanical Properties | Modulus at 300% Elongation | 23.3 | MPa | - |
| Mechanical Properties | Tensile Strength | 26.0 | MPa | - |
| Mechanical Properties | Elongation at Break | 340 | % | - |
| Thermal Properties | Tg | -2.1 | °C | - |
| Interfacial Properties | Bound Rubber Content | 67.82 | % | - |

---

## Interpretation Document Completeness

| Document Type | Status | Remarks |
|----------|------|------|
| mechanical.md | ✓ | Generated |
| dsc.md | ✓ | Generated |
| nmr.md | ✓ | Generated |
| tem.md | ✓ | Generated |

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
- **Citation**: Gao W, Lu J, Song W, et al. Interfacial interaction modes construction of various functional SSBR–silica towards high filler dispersion and excellent composites performances[J]. RSC Advances, 2019, 9(31): 18888-18897.

---


## Curve Data Overview (v2.0)

Full-range curve data extraction has been completed for this sample, supporting high-precision analysis and trend extrapolation.

### Stress-Strain Curve
- **Data Points**: 14
- **Strain Range**: 0-340%
- **Stress Range**: 0-26.0 MPa
- **Average Confidence**: 0.76
- **Cross-Validation**: excellent
- **Tensile Strength**: 26.0 MPa
- **Elongation at Break**: 340%

### DMA tan δ-Temperature Curve
- **Data Points**: 17
- **Temperature Range**: -80-80°C
- **tan δ Range**: 0.02-1.239
- **Average Confidence**: 0.72
- **Cross-Validation**: excellent
- **Key Characteristic Values**:
  - Tg (tan δ peak): -2.1°C
  - tan δ (0°C): 1.233 (wet grip indicator)
  - tan δ (60°C): ~0.13 (rolling resistance indicator)
  - Peak half-width: ~48°C

### Payne G'-Strain Curve
- **Data Points**: 12
- **Strain Range**: 0.28-42% (logarithmic interval)
- **G' Range**: 0.59-1.45 MPa
- **Average Confidence**: 0.70
- **Cross-Validation**: good
- **Key Characteristic Values**:
  - G'₀: 1.45 MPa
  - G'∞: 0.59 MPa
  - ΔG': 0.856 MPa
  - Critical strain γc: ~3.5%

### DSC Heat Flow Curve
- **Data Points**: 16
- **Temperature Range**: -60-60°C
- **Average Confidence**: 0.69
- **Cross-Validation**: good
- **Glass Transition**:
  - Tg onset: -32°C
  - Tg midpoint: -23.7°C
  - Tg endpoint: -12°C
  - Transition width: ~20°C
---

*This comprehensive profile was generated by merging outputs from the `ssbr-summary-generator` script, preserving manually written interpretations for RAG semantic retrieval.*
