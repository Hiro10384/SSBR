---
sample_id: SSBR-001
interpretation_type: tem
source_figure: "Fig. 5(C)"
source_doi: "10.1039/c9ra02783a"
skill_used: ssbr-tem-interpretation
created_at: 2026-03-17
updated_at: null

data:
  domain_size:
    value: null
    range: null
    unit: nm
    source: "Specific dimensions not explicitly provided"
  dispersion_quality: "Good"
  morphology: "Silica is dispersed quite uniformly, with fewer aggregates and voids"
  scale_bar: "200 nm"
---

# TEM Morphology Interpretation: SSBR-001

## 1. Microphase Separation Morphology

### Observation Parameters

| Parameter | Value |
|-----------|-------|
| Magnification | Not specified |
| Scale bar | 200 nm |
| Staining method | Not stated (presumed heavy metal staining or bright-field TEM without staining) |

### Morphological Description

Fig. 5(C) shows the TEM image of the silica/SSBR-g-MPL70 composite. The dark regions represent silica filler particles, while the light regions represent the rubber matrix.

Observed features:
- Silica particles are distributed relatively uniformly in the rubber matrix
- Aggregation is significantly reduced compared to the blank sample
- The rubber-filler interface is relatively clear, with fewer voids
- Filler particles exhibit a good dispersion state

---

## 2. Filler Dispersion State

### Evaluation of Dispersion Quality

- **Overall evaluation**: Good
- **Aggregation status**: Fewer aggregates, significantly improved compared to the unfunctionalized sample

### Phase Domain Size

| Feature | Size (nm) | Remarks |
|---------|-----------|---------|
| Average phase domain size | - | Quantitative data not provided in the literature |
| Size distribution | - | Requires quantitative image analysis |
| Scale bar reference | 200 | Can be used to estimate relative sizes |

### Key Findings

Original literature description:
> "The dispersions of silica in the silica/F-SSBR composites were quite uniform with fewer aggregates and voids compared with silica/SSBR."

Key findings:
1. **MPL functionalization improves dispersion**: After mercaptopropanol (MPL) is grafted onto the SSBR backbone, the terminal hydroxyl groups (-OH) can form hydrogen bonds with silanol groups on the silica surface, enhancing interfacial interactions
2. **Reduction in interfacial voids**: Improved interfacial adhesion leads to a significant reduction in voids at the filler-rubber interface
3. **Suppression of aggregation**: Better interfacial interactions help suppress the tendency of silica to aggregate

---

## 3. Comparison with Control Groups

The literature provides the dispersion ranking for different functionalized samples:
> "In terms of silica dispersions in vulcanizates, it was found that silica/SSBR-g-MPTES70 > silica/SSBR-g-MUA70 > silica/SSBR-g-MPL70, which was attributed to the gradually improving interfacial interactions."

| Feature | SSBR-g-MPL70 (This sample) | Blank SSBR | Degree of improvement |
|---------|---------------------------|------------|-----------------------|
| Dispersion quality | Good (relatively uniform) | Poor (large amounts of aggregation) | Significantly improved |
| Number of aggregates | Few | Large amount | Markedly reduced |
| Interfacial voids | Few | Large amount | Markedly reduced |

### Comparison with Other Functionalized Samples

| Sample | Grafted group | Interfacial interaction mechanism | Dispersion ranking |
|--------|---------------|-----------------------------------|--------------------|
| SSBR-g-MPTES70 | Triethoxysilane | Covalent bond + hydrogen bond | 1st (optimal) |
| SSBR-g-MUA70 | Undecylenic acid (carboxyl) | Double hydrogen bond (carboxyl) | 2nd |
| **SSBR-g-MPL70** | **Mercaptopropanol (hydroxyl)** | **Single hydrogen bond (hydroxyl)** | **3rd** |
| Blank SSBR | None | None | Worst |

**Analysis of reasons for dispersion differences**:
- MPTES contains triethoxysilane groups, which can form Si-O-Si covalent bonds with the silica surface, resulting in the strongest interfacial bonding
- The carboxyl groups of MUA can form double hydrogen bonds, providing secondary interfacial interactions
- The hydroxyl groups of MPL can only form single hydrogen bonds, making the interfacial interaction relatively weaker, but still significantly better than the unfunctionalized sample

---

## 4. Structure-Property Relationships

### Relationship between Dispersion and Mechanical Properties

The good dispersion observed by TEM corresponds well with the mechanical test results:

1. **Increased tensile strength**: Uniformly dispersed fillers can transfer stress more effectively, improving the tensile strength of the composite (22.9 MPa vs 16.7 MPa)

2. **Improved elongation at break**: Reduced aggregation and voids decrease stress concentration points, allowing for greater deformation (543% vs 503%)

3. **Enhanced tear strength**: Improved interfacial adhesion and uniform dispersion increase tear resistance (51.9 kN/m vs 35.6 kN/m)

### Relationship between Dispersion and Dynamic Properties

1. **Reduced Payne effect**: Better dispersion reduces the filler-filler network, lowering the Payne effect (ΔG' = 0.94 MPa vs 1.77 MPa)

2. **Reduced hysteresis loss**: Uniform dispersion reduces energy dissipation caused by filler aggregation

### Schematic of Interfacial Interaction Mechanism

```
Silica surface        Grafted chain          SSBR backbone
   |                    |                      |
 Si-OH ····· HO-CH₂-CH₂-CH₂-S-CH₂-CH= (polymer chain)
   ↑              ↑                   ↑
 Silanol      Hydroxyl H-bond      Mercapto-ene addition site
```

---

## Literature Sources

- **DOI**: 10.1039/c9ra02783a
- **Figure caption citation**: Fig. 5. TEM photographs of (A) silica/SSBR, (B) silica/SSBR-g-MUA70, (C) silica/SSBR-g-MPL70 and (D) silica/SSBR-g-MPTES70 vulcanizates.
- **Data source level**: L2 (Figure annotations + textual description)
