---
sample_id: SSBR-001
interpretation_type: nmr
source_figure: "Fig. 1"
source_doi: "10.1039/c9ra02783a"
skill_used: ssbr-nmr-interpretation
created_at: 2026-03-17
updated_at: null

data:
  functionalization_degree:
    value: 3.6
    unit: "wt%"
    source: "Table 1"
    calculation_method: "Calculated based on NMR integration ratios"
  characteristic_peaks:
    - chemical_shift: 3.70
      assignment: "-CH₂OH (terminal hydroxyl group of MPL)"
      integral: null
    - chemical_shift: 3.85
      assignment: "-CH₂OH (methylene adjacent to OH)"
      integral: null
  vinyl_content:
    value: null
    unit: "%"
    source: "Not separately reported in the literature"
---

# ¹H NMR Spectroscopy Interpretation: SSBR-001

> **Sample Properties**: MPL-functionalized SSBR (grafted with 3-mercaptopropanol), functionalization degree 3.6 wt%

## 1. Basic Information

- **Sample ID**: SSBR-001
- **Sample Name**: F-SSBR-g-MPL (functionalized solution-polymerized styrene-butadiene rubber)
- **Functionalization Reagent**: MPL (3-mercaptopropanol, 3-Mercapto-1-propanol)
- **Functionalization Degree**: 3.6 wt%
- **Literature DOI**: 10.1039/c9ra02783a

## 2. Confirmation of Functionalization

### Peak Assignment

| Chemical Shift (ppm) | Assignment | Description |
|----------------------|------------|-------------|
| 3.70-3.85            | -CH₂OH     | Characteristic peak for methylene adjacent to the terminal hydroxyl group of MPL |
| 5.0-5.4              | =CH₂ (1,2-vinyl) | Vinyl hydrogen on the SSBR backbone |
| 5.4-5.6              | -CH=CH- (1,4-structure) | Internal double-bond hydrogen on the SSBR backbone |
| 6.5-7.2              | Aromatic ring H | Aromatic hydrogen of styrene units |

### Functionalization Degree

- **Calculated Value**: 3.6 wt%
- **Data Source**: Table 1
- **Calculation Method**: Derived from the integration ratio of functional group characteristic peaks to backbone peaks in the NMR spectrum, combined with molecular weight

### Key Findings

As clearly observed from the ¹H NMR spectrum in Fig. 1:

1. **Successful Confirmation of Functionalization**: The appearance of the MPL characteristic peak (-CH₂OH) at 3.70-3.85 ppm confirms the successful grafting of 3-mercaptopropanol onto the SSBR backbone.

2. **Grafting Site**: The mercapto group (-SH) undergoes an addition reaction via thiol-ene click chemistry with the vinyl double bonds on the SSBR backbone.

3. **Spectral Comparison**: Compared to blank SSBR, the functionalized sample exhibits new peaks in the 3.70-3.85 ppm region, while the positions of other backbone characteristic peaks remain largely unchanged.

---

## 3. SSBR Backbone Structure

### Microstructural Characteristics

The base SSBR used in the literature possesses the following microstructural features:

| Structural Unit | Description |
|-----------------|-------------|
| 1,4-structure   | Internal double bond on the backbone, providing flexibility |
| 1,2-vinyl       | Side-chain double bond, serving as the grafting site for thiol-ene reactions |
| Styrene unit    | Aromatic ring, influencing Tg and rigidity |

### Reaction Selectivity

The thiol-ene reaction preferentially occurs at the 1,2-vinyl sites because:
1. Vinyl double bonds are located on the side chains, resulting in lower steric hindrance.
2. Internal double bonds in the 1,4-structure exhibit lower reactivity due to greater steric hindrance.

---

## 4. Comparison with Other Functionalized Samples

Fig. 1 simultaneously presents the NMR spectra of three functionalized SSBRs:

| Sample | Characteristic Peak Position (ppm) | Characteristic Group |
|--------|------------------------------------|----------------------|
| SSBR-g-MPL | 3.70-3.85 | -CH₂OH (hydroxyl) |
| SSBR-g-MUA | 2.30-2.40 | -CH₂COOH (carboxyl) |
| SSBR-g-MPTES | 3.80-3.92 | -Si-(OCH₂CH₃)₃ (siloxane) |

These distinct characteristic peak positions clearly differentiate the grafting of the three functional groups, validating the generality of thiol-ene click chemistry.

---

## 5. Solvent and Impurity Peaks

- **Solvent Peak**: CDCl₃ (δ 7.26 ppm)
- **Impurity Peaks**: No significant impurity peaks were reported in the literature.

---

## 6. Conclusion

The ¹H NMR spectrum definitively confirms the successful grafting of MPL (3-mercaptopropanol) onto the SSBR backbone:
1. **Appearance of Characteristic Peaks**: The -CH₂OH peak at 3.70-3.85 ppm
2. **Functionalization Degree**: 3.6 wt%, meeting the expected design value
3. **Reaction Integrity**: The backbone structure remains intact, with no peaks corresponding to side-reaction products

---

## Literature Source

- **DOI**: 10.1039/c9ra02783a
- **Figure Reference**: Fig. 1
- **Data Table**: Table 1
