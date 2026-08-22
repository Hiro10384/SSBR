---
sample_id: SSBR-015
interpretation_type: nmr
source_figure: "Fig.1, Fig.2"
source_doi: "10.1021/acs.iecr.6b02259"
skill_used: ssbr-nmr-interpretation
created_at: 2026-03-18
updated_at: null

data:
  nmr_available: true
  nmr_type: "1H NMR"
  solvent: "CDCl3"
  frequency: "400 MHz"
  composition:
    butadiene:
      value: 74.8
      unit: "wt%"
    styrene:
      value: 20.1
      unit: "wt%"
    dpes:
      value: 5.1
      unit: "wt%"
  mn:
    value: 196000
    unit: "g/mol"
  pdi: 1.23
---

# Nuclear Magnetic Resonance (NMR) Interpretation: SSBR-015

> **Sample Nature**: DPES-functionalized SSBR (SBDR-5), 5.1 wt% DPES content

## 1. Basic Information

- **Sample ID**: SSBR-015
- **Literature Reference Number**: SBDR-5
- **Functionalization Agent**: DPES (p-(2,2'-diphenylethyl)styrene)
- **NMR Type**: ¹H NMR
- **Instrument**: Bruker ARX400 (400 MHz)
- **Solvent**: CDCl₃
- **Internal Standard**: Tetramethylsilane (TMS)
- **Literature DOI**: 10.1021/acs.iecr.6b02259

## 2. ¹H NMR Spectrum Analysis (Fig. 1)

Figure 1 in the literature displays the ¹H NMR spectra of SBDR-0, SBDR-2, and SBDR-5.

### Peak Assignment

| Chemical Shift (ppm) | Assignment | Description |
|---------------------|------------|-------------|
| 6.7–7.3 | Aromatic protons | Phenyl ring protons of DPES and St |
| 5.0–5.6 | Vinylic protons | Double bond protons of 1,2-Bd and 1,4-Bd |
| 4.6–5.0 | Vinylic protons | Methylene protons on the double bond of 1,2-Bd |
| ~4.0 | CH | Methine proton of DPES |
| ~3.3 | CH₂ | Methylene protons of DPES |

### DPES Characteristic Peaks

The literature states:
> "The peaks at approximately 4.0 ppm and 3.3 ppm are assigned to methylidyne and methylene protons in DPES, demonstrating that DPES groups were successfully introduced to the backbones of rubber chains."

- **~4.0 ppm**: CH (methine) protons of DPES
- **~3.3 ppm**: CH₂ (methylene) protons of DPES

The appearance of these two peaks confirms that the DPES monomer has been successfully incorporated into the polymer backbone.

## 3. Composition Calculation

### Calculation Method

The literature uses the following equations to calculate the composition of SBDR:

```
Equation (1): N(Bd1,2) + N(Bd1,4) = A(5-5.6) / A(4.9-5)
Equation (2): N(Bd1,4) + N(Bd1,2) = 1
Equation (3): N(Bd1,2) / N(DPES) = A(4.9-5) / A(4-4.3)
Equation (4): (N(DPES) + N(St)) × 14 / 5 = A(6.5-7.26) / A(4-4.3)
Equation (5): M(Bd)×N(Bd1,4) + M(Bd)×N(Bd1,2) + M(St)×N(St) + M(DPES)×N(DPES) = Mn
```

### Composition of SBDR-5 (Table 1)

| Component | Content (wt%) |
|-----------|---------------|
| Butadiene (Bd) | 74.8 |
| Styrene (St) | 20.1 |
| **DPES** | **5.1** |

### Molecular Weight

| Parameter | Value |
|-----------|-------|
| Number-average molecular weight (Mn) | 19.6×10⁴ g/mol |
| Molecular weight distribution (PDI) | 1.23 |

## 4. Evidence of Random Distribution

### NMR Evidence

The literature states:
> "the peaks of the block St sequences at 6.6 ppm disappeared in the ¹H NMR spectra, indicating the random distribution of St and DPES in SBDR."

The disappearance of the characteristic peak for blocky St sequences (6.6 ppm) demonstrates that St and DPES are distributed randomly along the SBDR chain.

### Composition-Conversion Curve Evidence (Fig. 2)

> "the composition of SBDR-5 shown in Figure 2 remained unchanged throughout the entire reaction process"

The composition of SBDR-5 remaining constant throughout the entire polymerization process further corroborates the random distribution.

### DSC Evidence (Fig. 3)

> "the DSC curves of SBDR displayed in Figure 3 show only one glass transition temperature, providing further evidence of the random distribution of monomers along the SBDR chain."

A single Tg also confirms the random distribution of monomers.

## 5. DPES Functional Group Structure

### DPES Monomer Structure

```
Name: p-(2,2'-diphenylethyl)styrene
Formula: C22H20
SMILES: C=Cc1ccc(CCC(c2ccccc2)c3ccccc3)cc1
```

### Key Structural Features

DPES contains a **triphenylethane (ETB)** pendant group:
- **Thermally cleavable C–C bond**: Undergoes homolytic cleavage upon heating to generate benzyl and diphenylmethyl radicals
- **Radical trapping mechanism**: The generated polymer radicals are trapped by polycyclic aromatic hydrocarbons on the carbon black surface, forming covalent bonds

## 6. Comprehensive Evaluation

NMR analysis results for SSBR-015 (SBDR-5):
- ✅ DPES successfully incorporated into the polymer backbone (characteristic peaks at 4.0 and 3.3 ppm)
- ✅ Random distribution of the three monomers (absence of block sequence peaks)
- ✅ Composition matches the feed ratio (5.1 wt% DPES)
- ✅ Narrow molecular weight distribution (PDI = 1.23)

---

## Literature Source

- **DOI**: 10.1021/acs.iecr.6b02259
- **Spectrum References**: Fig. 1 (¹H NMR), Fig. 2 (composition-conversion); Table 1
