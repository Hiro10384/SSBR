---
sample_id: SSBR-015
interpretation_type: tem
source_figure: "Fig.8, Fig.9"
source_doi: "10.1021/acs.iecr.6b02259"
skill_used: ssbr-tem-interpretation
created_at: 2026-03-18
updated_at: null

data:
  filler_type: "Carbon black"
  filler_grade: "N330"
  filler_properties:
    specific_surface_area: "78±5 m²/g"
    dbp_value: "121±5 mL/100g"
    average_particle_size: "25 nm"
  dispersion_quality: "Significantly improved"
  rg_saxs:
    value: 18.16
    unit: "nm"
    source: "Table 2"
  comparison_with_control:
    control_rg: 24.15
    control_sample: "CB/SBDR-0"
    improvement: "Rg decreased by 25%"
---

# TEM Morphology Interpretation: SSBR-015

> **Sample Properties**: DPES-functionalized SSBR/carbon black composite (CB/SBDR-5), 5.1 wt% DPES content

## 1. Basic Information

- **Sample ID**: SSBR-015
- **Literature Designation**: CB/SBDR-5 vulcanizate
- **Filler**: Carbon black N330 (Cabot)
- **Filler Specifications**:
  - Specific surface area: 78±5 m²/g
  - DBP value: 121±5 mL/100g
  - Average particle size: 25 nm
- **Instrument**: Tecnai G2 20 S-Twin transmission electron microscope (TEM) (FEI)
- **Accelerating Voltage**: 200 kV
- **Literature DOI**: 10.1021/acs.iecr.6b02259

## 2. TEM Morphology Observation (Fig. 8)

### Comparison of Three Samples

Figure 8 in the literature shows TEM images of three CB/SBDR vulcanizates:

| Sample | Dispersion Characteristics | Description |
|--------|----------------------------|-------------|
| CB/SBDR-0 (Fig. 8a) | Pronounced carbon black agglomeration | Weak interfacial interaction |
| CB/SBDR-2 (Fig. 8b) | Improved dispersion | 1.9% DPES |
| **CB/SBDR-5 (Fig. 8c)** | **Optimal dispersion** | **5.1% DPES** |

### Agglomeration Phenomenon in CB/SBDR-0

Literature description:
> "When CB particles were dispersed in the SBDR-0 matrix, clear CB aggregations were observed (Figure 8 (a)), as a result of the weak interfacial interaction between CB and the rubber matrix and strong interaction among CB particles, which created agglomerates of CB particles in the rubber matrix."

- Weak interfacial interaction
- Strong interactions among carbon black particles
- Formation of agglomerates

### Improved Dispersion in CB/SBDR-5

Literature description:
> "When the DPES content was increased from 1.9 wt% to 5.1 wt%, a great improvement was observed in the dispersion states of CB particles in the SBDR matrix (Figure 8 (b) and 8 (c))."

The dispersion of carbon black in CB/SBDR-5 is significantly improved, attributed to:
- **Covalent bond interface**: DPES forms covalent bonds with carbon black
- **Enhanced interfacial interaction**: Interfacial interactions are much stronger than van der Waals forces
- **Prevention of reagglomeration**: Additional covalent bonds prevent carbon black particle agglomeration

## 3. SAXS Quantitative Analysis (Fig. 9)

### Guinier Analysis

The literature uses small-angle X-ray scattering (SAXS) to quantitatively analyze the dispersion state of carbon black, calculating the radius of gyration ($R_g$) via the Guinier equation:

```
ln(I(q)) = ln(nI_n(ΔρV)²) - (Rg² × q²)/3
```

### $R_g$ Results (Table 2)

| Sample | DPES Content (wt%) | $R_g$ (nm) |
|--------|--------------------|------------|
| CB/SBDR-0 | 0 | 24.15 |
| CB/SBDR-2 | 1.9 | 19.55 |
| **CB/SBDR-5** | **5.1** | **18.16** |

### Analytical Conclusions

> "The Rg of the CB dispersed aggregations is shown in Table 2. The Rg of CB in the rubber sample decreased from 24.15 to 18.16 nm as the DPES content increased, indicating that the size of CB aggregation in the rubber matrix decreased when DPES was introduced into the rubber matrix."

- **25% decrease in $R_g$**: Reduced from 24.15 nm to 18.16 nm
- **Reduced agglomerate size**: Carbon black agglomerate size decreases with increasing DPES content
- **Consistent with TEM results**: SAXS quantitative results support TEM observations

## 4. Mechanism of Dispersion Improvement

### Covalent Grafting Mechanism (Scheme 2)

Scheme 2 in the literature illustrates the mechanism of SBDR grafting onto the carbon black surface:

1. **Thermal dissociation**: C-C bonds in DPES undergo homolytic cleavage at high temperatures
2. **Radical generation**: Benzyl radicals and diphenylmethyl radicals are produced
3. **Radical capture**: Polycyclic aromatic hydrocarbons on the carbon black surface capture polymer radicals
4. **Covalent bond formation**: Formation of SBDR-grafted-carbon black

### Grafting Verification

The literature verifies the occurrence of grafting through multiple methods:

1. **Solvent dispersion experiment (Fig. 4)**: Grafted carbon black disperses in the cyclohexane phase rather than the DMF phase
2. **FTIR (Fig. 5)**: Characteristic peaks of SBDR appear in grafted carbon black
3. **TGA (Fig. 6)**: Grafting amount is approximately 16.9 wt%
4. **XPS (Fig. 7)**: Increase in C-C peak intensity (24.1% → 26.3%)

## 5. Comprehensive Evaluation

| Indicator | CB/SBDR-5 | Evaluation |
|-----------|-----------|------------|
| TEM observation | Optimal dispersion | ✅ Significantly improved |
| $R_g$ (SAXS) | 18.16 nm | ✅ 25% reduction compared to control |
| Agglomeration degree | Lowest | ✅ Grafting prevents agglomeration |
| Payne effect | Lowest | ✅ Consistent with improved dispersion |

DPES functionalization significantly improves the dispersion of carbon black in the SSBR matrix, achieved through a covalent grafting mechanism.

---

## Literature Source

- **DOI**: 10.1021/acs.iecr.6b02259
- **Figure References**: Fig. 8 (TEM), Fig. 9 (SAXS); Table 2
- **Mechanism**: Scheme 2
