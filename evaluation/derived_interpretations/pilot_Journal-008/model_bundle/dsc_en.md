---
schema_version: 1
visible_id: Journal-008
internal_id: 6a29a230-7160-5944-a514-9749cebb18dd
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: 2844b7b3706927466bb4e53fa4849d80d3d44ce6cd12e6dfa17118bdbd5a9e72
full_text_sha256: 559805bbd868b1ccf4fb60e597922b46de29b39ecb10a9dd7f02d854598004f5
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-008 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-008
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Glass transition temperatures (Tg) of pure rubber and silica co-coagulated rubber were determined by differential scanning calorimetry (DSC). Addition of silica increased Tg from -38.5°C to -36.7°C, an increment of ~2°C, indicating that strengthened interfacial bonding and an extended crosslinked network restricted segmental motion.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential scanning calorimetry (DSC) | STARe system DSC, 3-6 mg samples, nitrogen atmosphere, heated from -80 to 40°C at 10°C/min. Tg defined as the inflection point of the Cp step. | D01@PDF_PAGE:4, D04@PDF_PAGE:7 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| DSC glass-transition temperature (Tg) | A- SSBR-1 | -38.5 | °C | Explicit source-reported value | D02@PDF_PAGE:7 |
| DSC glass-transition temperature (Tg) | SiO2/A-SSBR-1 | -36.7 | °C | Explicit source-reported value | D02@PDF_PAGE:7 |
| Source-reported Tg increment after filler addition | - | ~2 | °C | Source wording retained; difference not recalculated | D05@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- The Tg increment is partly caused by strengthened interfacial bonding in SiO2/A-SSBR-1 and partly by an extended crosslinked network among reactive eSi(OCH3)3 groups, collectively increasing resistance to polymer segment slippage and motion. (D03@PDF_PAGE:8)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- Only a single heating scan was used; cooling or secondary heating cycles were not recorded to assess thermal history or physical aging effects.
- Only one filled rubber system (SiO2/A-SSBR-1) was evaluated for Tg shift, without comparing other degrees of end-group functionalization or filler contents.
- DSC-measured Tg reflects macroscopic segmental motion, which may differ in scale from constrained dynamics at local filler interfaces.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | The curves for samples (3-6 mg) were obtained by heating sample from -80 to 40 °C at a rate of 10 °C/min under nitrogen atmo- sphere. Appearing as a step in the baseline or heat capacity (Cp), the Tg could be calculated by either the half height of the Cp step, the onset of the transition obtained by extrapolating the tangent of the inﬂection point to the initial baseline, the inﬂection point of the step, or the 1/2 DCp between the baselines. In our case, Tg was estimated by the inﬂection point of the step. | 3ba69af915682e17048963dba85386c9697ed88dd2aca49b7ba4a7c1d338f9fc |
| PDF_PAGE:7 | DSC curves of SiO2/A-SSBR-1 co-coagulated rubber and A-SSBR- 1 pure rubber are shown in Fig. A single transition in the tem- perature range from -50 °C to -30 °C with Tg at -38.5 °C for A- SSBR-1 and that with Tg at -36.7 °C for SiO2/A-SSBR-1 are observed, i.e. | a8167e9049e429b01539ccd83297f4d36e8efc1373f0edd3de3f1429c853f8f1 |
| PDF_PAGE:8 | Fig. 6. DSC curves of A-SSBR-1 pure rubber and SiO2/A-SSBR-1 co-coagulated rubber. Table 5 Bound rubber contents of rubber compounds. Sample no. 1# rubber compound 2# rubber compound 3# rubber compound Bound rubber 14.69 59.52 48.95 content (%) | e9281206b027a360015e7eae68cea08be79115e49ee52b7ee737e88cbb3e3cb1 |
| PDF_PAGE:7 | Table 4 Silicon element contents of SSBR and A-SSBR. Sample no. SSBR A-SSBR-1 A-SSBR-2 Initial mass of sample (g) 0.1500 0.1500 0.1500 Mass of sample after heated (g) 0.0001 0.0006 0.0006 Mass fraction of silicon element 6.41 48.08 46.58 displayed in EDS (%) 6.41 × 10-6 2.88 × 10-4 2.79 × 10-4 Mass of silicon element in sample (g) From the above three characterization results, the accurate structural information can be obtained. The conclusion that A-SSBR is indeed terminated by eSie(OCH3)3 groups is drawn, demon- strating that alkoxysilane functionalizations on the ends of macromolecular chains are achieved. 3.2. Processability interaction among silica particles induced by the fewer silanol groups [6] after end-group functionalization, the lower viscosity values of 2# and 3# rubbers are exhibited, which manifest the better processability than 1# rubber. In neg curves, the non-Newtonian index values of 2# and 3# rubbers decrease signiﬁcantly when the shear rate increases, manifested as the non-Newtonian behavior. This may be caused by 2# and 3# rubbers’ strong ﬁller-polymer interaction, which also results in good ﬁller dispersion [44], besides may be caused by the diversiﬁed conformation of rubber macromolecules in the ﬂow process. 3.3. Filler-polymer interaction 3.3.1. Effect of macromolecular chain terminals passivated by silica particles on Tg DSC curves of SiO2/A-SSBR-1 co-coagulated rubber and A-SSBR- 1 pure rubber are shown in Fig. 6. A single transition in the tem- perature range from -50 °C to -30 °C with Tg at -38.5 °C for A- SSBR-1 and that with Tg at -36.7 °C for SiO2/A-SSBR-1 are observed, i.e. an increment of nearly 2 °C after adding silica to rubber. This may be partly caused by SiO2/A-SSBR-1’s strengthened interfacial bonding, and partly by an extended cr | d2ac3ed752cdb3590505501168090435bafa0fce458655eb80d9870df73603f9 |
| PDF_PAGE:7 | an increment of nearly 2 °C after adding silica to rubber. This may be partly caused by SiO2/A-SSBR-1’s strengthened interfacial bonding, and partly by an extended crosslinked network among reactive eSi(OCH3)3 groups [45]. It enables the increased resistance to the slippage and motion of polymer segments [46], the decrease of chain mobility [47], and the enhancement of Tg. | 2ffd9d929bb9696e2a74b76507ff2265a129628be31f8e38b27e1dce4267253d |
| PDF_PAGE:4 | Differential scanning calorimetry (DSC) The determination of glass-transition temperature (Tg) to assess the interfacial bonding was carried out on a STARe system differ- ential scanning calorimeter (Mettler-Toledo, Switzerland). The curves for samples (3-6 mg) were obtained by heating sample from -80 to 40 °C at a rate of 10 °C/min under nitrogen atmo- sphere. | c9be0f958dc04ed7e7965034acedfb0c999f10ee5a7cc9fbb2e9672c56d3feee |
| PDF_PAGE:8 | 3.3.3. Crosslink density To further study the ﬁller-polymer interaction, the data of 1H NMR relaxation parameters measured by a NMR crosslink density analyzer are listed in Table 6. 1H NMR relaxation is produced by intermolecular and intramolecular magnetized-dipole interaction [49]. When the testing temperature is above Tg, the intermolecular dipole interaction can be neglected and hence the main part is intramolecular dipole interaction, which is affected by surround- ings and can reﬂect molecular activity ability. Signal decay data and molecular weight between crosslinking points (Mc) are analyzed according to a Gaussian-exponential function [50] and a formula reported by Kuhn [51], respectively. Also from Table 6, the highest A(Mc) values and lowest A(T2) values of 2# rubber are exhibited; the second is 3# and the last is 1#. It demonstrates that the larger amount of chemical bonding derived from condensation reaction between silica and function- alized polymer corresponds to the larger crosslinking point amount and the lower mobile fraction. It is proved that the free movement of the molecular chain ends is restrained after the macromolecular chains’ end-group functionalization and condensation reaction with silica. Furthermore, the result of the lowest Mc values for 2# rubber also implies its densest chemical crosslinking and strongest interfacial bonding between silica and A-SSBR. This is in accordance with the data of bound rubber content and S. J. Park [52] ’s inves- tigation reporting that the organic functional groups on the silica surface make an increase of the adhesion at interfaces between silica and rubber matrix, resulting in improved crosslink density. | 1be7fbf8efe450d0a13dbb23029d2e281bb398dfc8daa167b4ba4de3ff98099c |
| PDF_PAGE:7 | Effect of macromolecular chain terminals passivated by silica particles on Tg | a1c52f66dc35c7d54b1e1f54c60bf621e04e9cd7791b66fe0bf0ebac52b113b4 |
