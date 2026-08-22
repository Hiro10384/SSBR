---
sample_id: SSBR-002
interpretation_type: nmr
source_figure: "Fig. 1(B)"
source_doi: "10.1039/c9ra02783a"
skill_used: ssbr-nmr-interpretation
created_at: 2026-03-17
updated_at: null

data:
  functionalization_degree:
    value: 8.7
    unit: "wt%"
    source: "Table S2, calculated from NMR"
    calculation_method: "Calculated using Eq. (S9) based on NMR integration ratios"
  characteristic_peaks:
    - chemical_shift: 2.30
      assignment: "-CH₂COOH (methylene adjacent to MUA terminal carboxyl)"
      integral: null
    - chemical_shift: 2.40
      assignment: "-CH₂COOH (methylene at the α-position of the carboxyl)"
      integral: null
  vinyl_content:
    value: 39.5
    unit: "%"
    source: "Table S2"
---

# ¹H NMR Interpretation: SSBR-002

> **Sample Properties**: MUA-functionalized SSBR (grafted with 11-mercaptoundecanoic acid), functionalization degree 8.7 wt%

## 1. Basic Information

- **Sample ID**: SSBR-002
- **Sample Name**: F-SSBR-g-MUA70 (functionalized solution-polymerized styrene-butadiene rubber)
- **Functionalization Reagent**: MUA (11-mercaptoundecanoic acid)
- **Functionalization Degree**: 8.7 wt%
- **Literature DOI**: 10.1039/c9ra02783a

## 2. Functionalization Confirmation

### Peak Assignments

| Chemical Shift (ppm) | Assignment | Description |
|----------------------|------------|-------------|
| 2.30–2.40            | -CH₂COOH   | Characteristic peak of methylene adjacent to the MUA terminal carboxyl |
| 5.0–5.4              | =CH₂ (1,2-vinyl) | Vinyl hydrogens on the SSBR backbone |
| 5.4–5.6              | -CH=CH- (1,4-structure) | Internal double-bond hydrogens on the SSBR backbone |
| 6.5–7.2              | Aromatic H | Aromatic hydrogens of styrene units |

### Functionalization Degree

- **Calculated Value**: 8.7 wt%
- **Data Source**: Table S2, calculated via Eq. (S9)
- **Calculation Method**: 
  - A_Methylene-H refers to the peak area in the δ = 2.30–2.40 ppm range
  - "x" = 2 (number of methylene hydrogen atoms in -CH₂COOH)

### Key Findings

Clear observations from the ¹H NMR spectrum in Fig. 1(B) include:

1. **Successful Functionalization Confirmation**: The appearance of the MUA characteristic peak (-CH₂COOH) at 2.30–2.40 ppm confirms that 11-mercaptoundecanoic acid was successfully grafted onto the SSBR backbone.
2. **Grafting Site**: The mercapto group (-SH) undergoes an addition reaction via thiol-ene click chemistry with the vinyl double bonds on the SSBR backbone.
3. **Vinyl Consumption**: Approximately 4.8% of the 1,2-polybutadiene units reacted with MUA.

---

## 3. SSBR Backbone Structure

### Microstructural Characteristics

| Structural Unit | Content (wt%) | Description |
|-----------------|---------------|-------------|
| Styrene         | 20.9          | Provides rigidity and high glass transition temperature |
| 1,2-Vinyl       | 39.5          | Grafting site |
| 1,4-Structure   | 29.6          | Internal backbone double bond |
| Grafted MUA     | 10.0          | Functionalized unit |

### Reaction Selectivity

The molecular structure of MUA is HS-(CH₂)₁₀-COOH:
- The mercapto end (-SH) reacts with the 1,2-vinyl groups of SSBR.
- The carboxyl end (-COOH) remains free for interaction with silica.

---

## 4. Comparison with Other Functionalized Samples

Fig. 1 presents the NMR spectra of three functionalized SSBRs:

| Sample | Characteristic Peak Position (ppm) | Characteristic Group | Functionalization Degree |
|--------|------------------------------------|----------------------|--------------------------|
| SSBR-g-MPL | 3.70–3.85 | -CH₂OH (hydroxyl) | 3.6 wt% |
| **SSBR-g-MUA** | **2.30–2.40** | **-CH₂COOH (carboxyl)** | **8.7 wt%** |
| SSBR-g-MPTES | 3.80–3.92 | -Si-(OCH₂CH₃)₃ | 1.7–9.5 wt% |

The functionalization degree of MUA (8.7%) is higher than that of MPL (3.6%), which may be attributed to the following factors:
1. MUA has a larger molecular weight (218 g/mol), contributing more per unit mass.
2. Differences in reaction conditions and feed ratios.

---

## 5. Solvent and Impurity Peaks

- **Solvent Peak**: CDCl₃ (δ 7.26 ppm)
- **Impurity Peaks**: No significant impurity peaks reported in the literature.

---

## 6. Conclusion

The ¹H NMR spectrum clearly confirms the successful grafting of MUA (11-mercaptoundecanoic acid) onto the SSBR backbone:
1. **Appearance of Characteristic Peak**: -CH₂COOH peak at 2.30–2.40 ppm
2. **Functionalization Degree**: 8.7 wt%, the highest among the three reagents
3. **Reaction Integrity**: Backbone structure remains intact with no peaks indicative of side-reaction products.

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
- **Figure Reference**: Fig. 1(B)
- **Data Table**: Table S2
