---
sample_id: "SSBR-058"
test_type: "nmr"
data_source: "L1"
literature_doi: "10.1016/j.polymer.2018.04.039"

functionalization:
  degree_percent: 20
  method: "Thiol-ene click chemistry"
  calculation_basis: "¹H NMR integration"

microstructure:
  vinyl_1_2_percent: null
  cis_1_4_percent: null
  trans_1_4_percent: null
  styrene_percent: null

notes: |
  NMR characterization results for mSSBR-20.
  The 20% functionalization degree refers to the proportion of ME grafted onto SSBR double bonds.
---

# SSBR-058 NMR Interpretation

## Test Overview

Sample SSBR-058 was structurally characterized using ¹H NMR to determine the functionalization degree and reaction completion of ME-functionalized SSBR (mSSBR-20).

## NMR Characterization Results

### Functionalization Degree
- **Functionalization Degree**: 20%
- **Calculation Method**: ¹H NMR integration ratio
- **Definition**: Percentage of original double bonds grafted with ME

## Structural Features of ME Functionalization

### Characteristic Peaks of SSBR Before Reaction

| Structural Unit | Chemical Shift (ppm) | Assignment |
|---------|---------------|------|
| Vinyl 1,2- | 4.9-5.0 | =CH₂ |
| Vinyl 1,2- | 5.5-5.6 | -CH= |
| 1,4-Butadiene | 5.3-5.4 | -CH=CH- |
| Styrene | 6.5-7.2 | Aromatic protons |

### New Characteristic Peaks After Reaction

Characteristic peaks generated after ME grafting:
- **δ 2.5-2.7 ppm**: -S-CH₂- (methylene group bonded to sulfur)
- **δ 3.6-3.8 ppm**: -CH₂-OH (methylene adjacent to hydroxyl)
- **δ 1.5-1.8 ppm**: -CH₂-CH₂-S- (segment methylene)

### Changes in Double Bond Peaks
- Intensity of vinyl double bond peaks decreases
- Conversion rate calculated based on peak integration is 20%

## Calculation of Functionalization Degree

```
Functionalization Degree (%) = [Number of double bonds grafted with ME / Total number of original double bonds] × 100%

                             = [(I_new_peak / 2) / I_original_double_bond] × 100%
                             = 20%
```

## Structure of 2-Mercaptoethanol (ME)

- **Molecular Formula**: HSCH₂CH₂OH
- **SMILES**: OCCS
- **Molecular Weight**: 78.13 g/mol
- **Functional Groups**: Mercapto (-SH) + Hydroxyl (-OH)

## Reaction Mechanism

Thiol-ene click reaction:

```
SSBR-CH=CH₂ + HS-CH₂-CH₂-OH → SSBR-CH₂-CH₂-S-CH₂-CH₂-OH
```

Reaction characteristics:
- High efficiency and selectivity
- Proceeds at room temperature
- Well-defined product structure

## Impact of Functionalization Degree on Properties

Design considerations for a 20% functionalization degree:
- **Sufficient Reactivity**: Provides adequate hydroxyl groups for crosslinking
- **Maintaining Elasticity**: Prevents excessive consumption of double bonds, preserving chain flexibility
- **Processability**: Maintains good processing fluidity

## References

- DOI: 10.1016/j.polymer.2018.04.039
- Journal: Polymer
