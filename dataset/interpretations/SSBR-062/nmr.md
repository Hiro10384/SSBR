---
sample_id: "SSBR-062"
test_type: "nmr"
data_completeness:
  h_nmr: true
  c_nmr: false
  ftir: true
data_source: "L1"
key_findings:
  - "Epoxide characteristic peaks appear at 2.55 and 2.80 ppm in ¹H NMR"
  - "C-O-C characteristic absorptions appear at 1260 and 801 cm⁻¹ in FT-IR"
  - "1,4-addition double bonds are preferentially epoxidized, while vinyl groups remain largely unchanged"
---

# SSBR-062 NMR/FT-IR Structural Characterization Interpretation

## Sample Overview

SSBR-062 was epoxidized using a formic acid/H₂O₂ system via in situ generation of performic acid. This document interprets the structural characterization results of the epoxidation reaction.

## ¹H NMR Analysis

### Peak Assignment

Figure 3b in the literature presents the ¹H NMR spectra of SSBR and ESSBR:

| Chemical Shift (ppm) | Assignment | SSBR | ESSBR |
|----------------------|------------|------|-------|
| 4.90 (f,l) | 1,2-vinyl =CH₂ | ✓ | ✓ (largely unchanged) |
| 5.25 (d,e) | 1,4-addition =CH | ✓ | ↓ (decreased) |
| 2.55 (j,k) | trans-epoxy -CH | - | ✓ (new peak) |
| 2.80 (h,i) | cis-epoxy -CH | - | ✓ (new peak) |
| 3.64 (m) | hydroxyl -CH (ring-opening byproduct) | - | trace |

### Epoxidation Degree Calculation Formula

```
X% = (A_epox - A_Hest) / (A_epox - A_Hest + A_1,4 + A_1,2) × 100
```

Where:
- A_epox: Integration of epoxy peaks at 2.55 and 2.80 ppm
- A_Hest: Estimated value for styrene methylene protons at 2.55 ppm
- A_1,4: Integration of 1,4-polybutadiene peak at 5.25 ppm
- A_1,2: Integration of vinyl peak at 4.9 ppm

### Reaction Selectivity

Experimental results indicate that:
- **1,4-cis/trans double bonds**: Preferentially epoxidized
- **1,2-vinyl groups**: Lower reactivity, largely unchanged

This indicates that the double bonds in the 1,4-addition units exhibit higher reactivity than the pendant vinyl groups in the 1,2-addition units.

## FT-IR Analysis

### Characteristic Absorption Peaks

Figure 3a in the literature presents the FT-IR spectrum:

| Wavenumber (cm⁻¹) | Assignment | Change |
|-------------------|------------|--------|
| 760 | 1,4-cis C=C | retained |
| 966 | 1,4-trans C=C | decreased |
| 911 | 1,2-vinyl C=C | largely unchanged |
| 1260 | C-O-C symmetric stretch | new peak (epoxy) |
| 801 | C-O-C asymmetric stretch | new peak (epoxy) |
| 3100–3600 | broad -OH peak | weak (ring-opening byproduct) |

### Confirmation of Epoxidation

The new absorption peaks appearing at 1260 and 801 cm⁻¹ in the FT-IR spectrum clearly confirm the successful introduction of epoxy groups into the SSBR molecular chain.

## Molecular Weight Characterization

### GPC Results

| Sample | Mn×10⁻⁵ (Da) | Mw×10⁻⁵ (Da) | PDI |
|--------|--------------|--------------|-----|
| SSBR2557 | 3.96 | 9.06 | 2.28 |
| ESSBR7% | 4.35 | 10.11 | 2.32 |
| ESSBR10% | 4.48 | 10.53 | 2.35 |
| ESSBR15% | 4.58 | 10.68 | 2.33 |
| ESSBR20% | 4.31 | 10.42 | 2.42 |
| ESSBR25% | 4.46 | 10.71 | 2.40 |

The molecular weight slightly increased after epoxidation, with little change in PDI, indicating that:
- Few side reactions occurred
- The reaction was well-controlled
- No significant chain scission or crosslinking occurred

## Data Sources

- Literature: Polymers 2020, 12, 1257
- DOI: 10.3390/polym12061257
