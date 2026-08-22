---
sample_id: SSBR-031
interpretation_type: tem
source_figure: "g(r) distribution"
source_doi: "10.1039/c5ra24965a"
skill_used: ssbr-tem-interpretation
created_at: 2026-03-18
updated_at: null

data:
  dispersion_quality: "Good"
  analysis_method: "MD simulation (radial distribution function)"
  source: "Fig. 6, Table 7"
---

# SSBR-031 TEM/Dispersion Interpretation

## Sample Basic Information

- **Sample ID**: SSBR-031
- **Functionalization Agent**: 3-mercaptopropionic acid (3-MPA)
- **Degree of Functionalization**: 9.6 wt%
- **Analysis Method**: MD simulation - radial distribution function g(r)

## 1. Silica Dispersion Evaluation

### MD Simulation Dispersion Metrics

Silica dispersion is evaluated by calculating the Si-Si radial distribution function g(r). A larger peak position r value indicates a greater interparticle distance between silica particles, signifying better dispersion.

| Simulated Sample | Grafting Amount (wt%) | g(r) Peak Position r (Å) | Dispersion Evaluation |
|---------|-------------|------------------|-----------|
| g0 | 0 | 13.7 | Poor |
| g1 | 2.4 | 14.1 | Fair |
| g2 | 4.3 | 14.8 | Good |
| **g3** | **9.5** | **15.5** | **Good** |
| g4 | 14.2 | 15.7 | Excellent |
| g5 | 20.8 | 15.0 | Good |
| g6 | 26.9 | 14.3 | Fair |

### Trend of Dispersion Variation

```
Grafting Amount:  0% → 9.5% → 14.2% → 26.9%
r (Å): 13.7 → 15.5 → 15.7  → 14.3
       Poor   Good  Excellent Fair
```

## 2. Thermodynamic Parameters (Experimental Validation)

### Filler-Rubber Adhesion and Flocculation Parameters

| Sample | Wrf (mJ/m²) | ΔW (mJ/m²) | ka (10⁻³ S⁻¹) |
|------|------------|-----------|--------------|
| M0 | 51.2 | 13.0 | 3.98 |
| M1 | 53.3 | 11.8 | 3.56 |
| M2 | 55.8 | 8.1 | 3.12 |
| **M3** | **62.1** | **4.6** | **2.82** |

- **Wrf**: Filler-rubber adhesion energy (higher is better)
- **ΔW**: Filler flocculation driving force (lower is better)
- **ka**: Filler flocculation rate constant (lower is better)

### Key Findings

1. **Adhesion Energy Wrf Increased**: Increased from 51.2 to 62.1 mJ/m², a 21.3% improvement
2. **Flocculation Driving Force ΔW Decreased**: Reduced from 13.0 to 4.6 mJ/m², a 64.6% decrease
3. **Flocculation Rate ka Decreased**: Reduced from 3.98 to 2.82 × 10⁻³ s⁻¹, a 29.1% decrease

## 3. Mechanism of Dispersion Improvement

### Hydrogen Bond Network Formation

The carboxyl groups of 3-MPA form hydrogen bonds with the silanol groups on the silica surface:

```
    SSBR-COOH ···· HO-Si-O-Si
              ↑
           Hydrogen bond
```

### Enhanced Interfacial Interaction

- Binding energy increased from -337.8 kcal/mol (g0) to 257.5 kcal/mol (g3)
- Positive binding energy indicates good compatibility

## 4. Comprehensive Evaluation

### Dispersion Quality Rating

**Good**

### Evaluation Basis

1. g(r) peak position r = 15.5 Å, close to the optimal value of 15.7 Å
2. Significant increase in filler-rubber adhesion energy
3. Noticeable reduction in filler flocculation driving force and rate
4. Consistency between MD simulation and experimental results

### Comparison with Other Samples

The dispersion of SSBR-031 (9.5 wt%) is superior to samples with lower grafting amounts and approaches the performance of the optimal grafting amount (14.2 wt%).
