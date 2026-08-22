---
schema_version: 1
visible_id: Journal-066
internal_id: db9d2949-a5f5-5046-919a-54626b57b0ca
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: insufficient_evidence
evidence_status: method_or_figure_only
source_sha256: 4c4aed5945942506c08d4a20c4ba12e9908b9f7536ee48015a6e5c43d2d505a6
full_text_sha256: f495eb97e2eedd66ff7d4ecd38507ac44f568a9d139c9f8b415b366e4332ea77
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Journal-066 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-066
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** insufficient_evidence

## Method and Condition Evidence

- `D05`: see `PDF_PAGE:2`.

## Results and Comparisons

- `D01`: a directly traceable result or comparison is reported at `PDF_PAGE:7`.
- `D02`: a directly traceable result or comparison is reported at `PDF_PAGE:8`.
- `D03`: a directly traceable result or comparison is reported at `PDF_PAGE:2`.
- `D04`: a directly traceable result or comparison is reported at `PDF_PAGE:7`.

## Evidence-Bounded Professional Interpretation

The canonical full text provides 4 direct result evidence item(s) and 1 method or background item(s) for DSC methods, glass transition, and other explicitly reported calorimetric transitions. These windows support secondary retrieval; comparisons remain limited to source-declared samples and conditions.

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | a “7” represents that this resin cannot be dissolved in this solvent, and “—” represents that this solvent had not been used. For resin 1#, only several solvents are chosen to test the lower solubility parameter which is related to the compatibility with rubbers. In order to verify the correctness of our simulation force eld, we implemented a set of simulations to test the glass transition temperature (Tg) of ve resins. By implementing a sequence of NPT conditions with well-dened temperature (T), we obtained a series of cell volumes (V) accordingly. Through the V–T curve, the Tg can easily be calculated. Taking the 1#-resin for instance, which curve is shown in Fig. 6, the temperature related to the turning point of volume represents exactly the Tg. Table 8 displays the details of simulation, including the chain molec- ular weight of both experimental Mn-exp and simulation Mn-simu, chain number Nchain, grass transition temperature obtained from both experiments, Tg-exp and simulation Tg-simu, and the relative error between Tg-simu and Tg-exp. From these values, we nd that there is little deviation between Tg-simu and Tg-exp, which successfully proves the correctness of the COMPASS force eld we used. | 852611c5b78c8d4fe2afafde883d1f6ec6edf644a4072cf63887ce3cb79a7c2d |
| PDF_PAGE:8 | Table 8 Comparison of simulated Tg with experimented Tg for ﬁve resins 1# 1452 1414 5 44.74 41.77 6.661 2# 2098 2107 5 37.13 37.16 0.808 3# 1479 1793 5 40.54 38.09 6.043 4# 1800 1997 5 41.97 43.47 3.573 5# 1236 1288 5 50.86 49.37 2.929 Resin number Mn-exp/(g mol-1) Mn-simu/(g mol-1) Nchain Tg-exp/°C Tg-simu/°C Relative error/% | 9730167bc01f14e70a52e2031e544e4076ee9bbc0d75f34a128ba00924d6a0b1 |
| PDF_PAGE:2 | As for thermal properties, glass transition temperature Tg, volume thermal expansion coeﬃcient a, and linear thermal expansion coeﬃcients b, are the three parameters that usually are simulated. The simulation results always show great consistency with experimental ones.6,11 Here, we indicate that nearly all atomistic molecular simulations mentioned above were carried out by Materials Studio on account of the fact that precise atomistic force eld parameters are diﬃcult to nd and using other soware to compute all-atom systems will require much more time and eﬀort. explored a novel approach to generate atomistic models of cross-linked phenolic resin with LAMMPS (large scale atomic molecular massively parallel simulator) soware and the resulting glass transition temperature, thermal conductivity, coeﬃcient of thermal expansion, and elastic modulus are in good agreement with experimental values.12 By using multi-scale simulations with LAMMPS soware, Gokhan Kacar et al. | f2a70102dcee021a268cb74c3bbc7f9ac39be142af9f348bdce81b31021bae43 |
| PDF_PAGE:7 | Intrinsic viscosity [h]/(cm3 g-1) Solvent 1# 2# 3# 4# 5# n-Hexane 7 7 1.01 7 7 MTBE — 3.57 3.91 7 7 Cyclohexane 7 4.10 4.89 4.10 7 Tetrachloromethane 3.37 2.62 2.88 2.91 3.37 Xylene 3.94 3.68 3.68 3.42 3.94 Ethyl acetate — 3.08 7 3.07 7 Toluene 3.56 3.33 3.46 3.39 3.56 Benzene 3.30 3.23 3.24 3.16 3.30 Chloroform 3.25 2.93 3.44 3.05 3.25 Butanone 1.24 2.68 7 2.37 7 THF — 3.26 3.36 3.36 3.51 Cyclohexanone — 4.34 4.27 4.40 4.78 Acetone 7 3.43 7 7 7 Dichloromethane 3.37 3.21 2.93 2.90 3.37 1,4-Dioxane — 3.73 3.86 3.86 7 N-Methyl-pyrrolidone — 3.87 7 3.87 7 polarity and naturally indicates the polar compatibility of the resin, which makes little sense in our study since the two real rubbers are nonpolar. Table 7 summarizes the experimental solubility parameters for two rubbers and ve resins. It is widely believed that the closer the solubility parameters between two materials are, the more compatible these two materials are. Hence, by comparing these results, we nd that the compati- bility order of resins with F-SSBR is: 1# > 4# > 5# > 2# z 3#, and the compatibility order of resins with oil sucked SSBR is: 1# > 4# > 5# > 2# z 3#. 3.2. Glass transition temperature simulation for resins | dbf76b9be7bf939040652a5db53a9aa91e453f235a18930cc744643bb594f438 |
| PDF_PAGE:2 | the other is by tting the non-bond energy (Enon-bond)–T curve. The Tg results obtained from both means t well with the experimental data.7,14,15 From the elaboration above, we found that diﬀerent from mechanical properties, thermal properties calculated from the simulation are well in line with experimental ones. | d4c1b0aad811cccead8d942d85f5e9bfeab8b56ce0f4c026f67691551e4da885 |
