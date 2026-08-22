---
sample_id: SSBR-031
interpretation_type: nmr
source_figure: null
source_doi: "10.1039/c5ra24965a"
skill_used: ssbr-nmr-interpretation
created_at: 2026-03-18
updated_at: null

data:
  functionalization_degree:
    value: 9.6
    unit: "wt%"
    source: "Table 1"
  nmr_source: "referenced from previous experimental work"
---

# SSBR-031 NMR Interpretation

## Sample Overview

- **Sample ID**: SSBR-031
- **Functionalization Reagent**: 3-mercaptopropionic acid (3-MPA)
- **Degree of Functionalization**: 9.6 wt%

## 1. Degree of Functionalization

### Numerical Data

| Sample | Grafting Amount (wt%) | Number of Functional Groups (Simulated) |
|--------|-----------------------|------------------------------------------|
| M0/g0  | 0                     | 0                                        |
| M1/g1  | 2.4                   | 2                                        |
| M2/g2  | 4.2                   | 3                                        |
| **M3/g3** | **9.6**            | **8**                                    |

### SSBR Unit Composition

| Unit Type | M0 (wt%) | M3 (wt%) |
|-----------|----------|----------|
| Styrene   | 21.0     | 20.1     |
| 1,2-Polybutadiene | 47.4 | 40.2 |
| 1,4-Polybutadiene | 31.6 | 30.1 |
| Grafted 3-MPA | 0 | 9.6 |

## 2. Grafting Reaction

### Reaction Mechanism

3-MPA is grafted onto the vinyl groups of the 1,2-polybutadiene units in SSBR via mercapto-ene click chemistry:

```
SSBR-CH=CH₂ + HS-CH₂-CH₂-COOH → SSBR-CH₂-CH₂-S-CH₂-CH₂-COOH
```

### Characteristic Functional Groups

- **Carboxyl group (-COOH)**: Provides hydrogen bonding sites
- **Sulfide bond (-S-)**: Connects the SSBR backbone and 3-MPA

## 3. Notes

This study focuses on MD simulations, with NMR data cited from prior experimental work (Ref. 2: RSC Adv., 2014, 4, 64354-64363). The literature primarily aims to elucidate the structure-property relationships of functionalized SSBR through MD simulations.
