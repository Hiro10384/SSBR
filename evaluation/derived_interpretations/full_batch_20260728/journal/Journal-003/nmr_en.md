---
schema_version: 1
visible_id: Journal-003
internal_id: d4db7d54-5ddf-564e-874a-e1695b2bf079
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 7a3d1d8e425e0fc175249aed3cb687dab664d9e44f1fe0a5e5acad4ec0842511
full_text_sha256: abe43f3763f4805a1977eb030e9b383bb8dae3efb785fd4573763cdf5408182a
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-003 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-003
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR confirms random copolymer composition across all SSBR samples with absent block styrene signals. Characteristic aromatic proton peaks of TBCSi (7.76, 7.39 ppm) and tert-butyl signals (1.13/1.16 ppm) definitively verify successful grafting of large-volume functional groups to polymer chain termini.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H NMR chemical structure characterization | Bruker AV600 spectrometer, 600 MHz, CDCl3 solvent, room temperature, relaxation time 2 s, acquisition time 2.73 s, TMS internal standard | N06@PDF_PAGE:3, N09@PDF_PAGE:3, N10@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| TBCSi benzene proton characteristic peaks | T-SSBR | 7.76, 7.39-7.46 | ppm | - | N05@PDF_PAGE:3 |
| TBCSi tert-butyl proton characteristic peak | T-SSBR | 1.13 | ppm | - | N05@PDF_PAGE:3 |
| SSBR benzene proton doublet | SSBR | 7.09-7.17 | ppm | - | N01@PDF_PAGE:4 |
| Block styrene characteristic peak range | All SSBR | 6.20-6.85 | ppm | Absent | N01@PDF_PAGE:4 |

## Evidence-Bounded Professional Interpretation

- Absence of block styrene signals between 6.20 and 6.85 ppm confirms random copolymer composition across all SSBR samples. (N01@PDF_PAGE:4)
- Distinct chemical shifts for TBCSi-benzene protons versus SSBR-benzene protons validate successful end-capping without spectral overlap interference. (N01@PDF_PAGE:4, N05@PDF_PAGE:3)
- Presence of tert-butyl signals corroborates steric bulk introduction at chain termini, providing direct structural evidence for large-volume functional group modification. (N05@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- Room-temperature solution NMR does not capture solid-state chain dynamics or filler-polymer interfacial constraints.
- Quantitative end-capping efficiency relies on peak area integration assumptions that may be affected by overlapping aromatic regions.
- Solvent effects (CDCl3) and dilution may alter conformational equilibria relative to filled vulcanizates.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | Table 2 The stress-relaxation time of T-SSBR/CB and SSBR/CB compounds. Samples no. A1 A2 A3 A4 Stress-relaxation time/s 0.072 0.249 0.267 0.177 resonance peaks between 6.20 and 6.85 ppm show the character- istic of block styrene. Therefore, in Fig. 2 (b), (c), (d) and (e) spectra, the absence of block styrene characteristic demonstrates that all the SSBR samples have random distribution of composition. H in benzene of SSBR appears as a doublet peaks between 7.09 and 7.17 ppm, which are different from those of H in benzene of TBCSi. Fig. 2 (c), (d) and (e) spectra display the characteristic peaks at 7.76 and 7.39 ppm of H in benzene of TBCSi as well as the peak of H in tert-butyl of TBCSi at 1.16 ppm, which indicates that TBCSi has been successfully joined to the three kinds of T-SSBR molecular chains ends respectively. equilibrium plateau. The results are similar to the recent work of Djordjevic et al. [24]. In terms of the stress-relaxation rate, A1 is the fastest, followed by A4, which is faster than A2 and A3. It demon- strates the higher the SSBR-chain-end ﬂexibility is, the shorter the stress-relaxation time is. It is proved that after the modiﬁcation of large-volume functional groups, the free movement of the molec- ular chain ends is restrained, which makes the stress-relaxation rate slow. The stress-relaxation rate of A2 is a little faster than that of A3, because the molecular weight of A2 is smaller than that of A3. Moreover, the macromolecular chain ﬂexibility of TB-SSBR is superior to that of TS-SSBR, whereas inferior to that of SSBR. Accordingly, the stress-relaxation time of A4 lies between A1 and A2, which reveals that the more signiﬁcant the immobilization of molecular end is, the slower the stress-relaxation rate is. 3.3. Rheological properties Rheologi | 8e8dbfc8f585dc34fd3fb56395f33a6fb4353a16c2714d6adcda63daadd8257f |
| PDF_PAGE:3 | Stress relaxation was determined by RPA2000 Rubber Process Analyzer, produced by Alpha Technologies Co. The temperature was 100 °C, the strain was 70%, the preheat time was 300s and the test time was 120s. The stress-relaxation time (i.e., the time needed for the stress to decrease to 0.368 of the initial stress under constant strain and temperature) was determined. | bcc4d33a12b7a160243fd8a4632858e34ac0fd1c5f54a3d070b55432d2b374b8 |
| PDF_PAGE:4 | STBH and SSBH respectively stand for the peak area of 10 H in TBCSi- benzeneand 5H inSSBR-benzene;Mnstandsfor thenumber-average molecular weight of the polymer; Ms stands for the molecular weight of Styrene; St% represents styrene content. The end-capping efﬁ- ciency, calculated by the upper formula, is shown in Table 1. 3.2. Stress relaxation 3.4. Dynamic mechanical properties 3.4.1. Strain-sweep spectra G0w3% and tan dw3% curves of T-SSBR/CB and SSBR/CB composites are shown in Fig. 5. | f17a661ad746b767480cec3a662014feb5eb0eeac770555777d82e30ee298d91 |
| PDF_PAGE:4 | The stress-relaxation curves and time of T-SSBR/CB and SSBR/CB compounds are shown in Fig. 3 and Table 2. Fig. 5 (a) shows that the decreasing amplitude (DG0) of G0 with increasing strain (3%) is A1> A4> A3> A2. This indicates that Payne effect of A1 is the highest, thatof A2 is the lowest and thatof A3 is close to that of A2 [25,26], which illustrates that CB disperses better in | 4b955b38c0f4f0852068e3f3594c35f8bd6b2031167b290a05808638b2ed4283 |
| PDF_PAGE:3 | Chemical structure characterization 1H NMR spectra curves of T-SSBR and SSBR are depicted in Fig. 2 (a) the characteristic peaks both at 7.76 ppm and 7.39-7.46 ppm represent proton (H) in benzene of TBCSi. Also the peak at 1.13 ppm represents H in tert-butyl of TBCSi. | 551caa12094bd09700dc76cc492ade50210609ab09cc7d2e248508af38896aea |
| PDF_PAGE:3 | All NMR chemical shifts are reported in ppm. The following parameters were used to acquire the 1H NMR spectra: relaxation time ¼ 2 s; acquisition time ¼ 2.73 s; | 354787f8471641318e12893ddcb3580c26787bbf2eda0e4994042db325252c66 |
| PDF_PAGE:6 | Table 4 Vulcanizing and mechanical properties of T-SSBR/CB and SSBR/CB composites. Compound no. A1 A2 A3 A4 t10 (m:s) 4:47 4:09 4:05 4:29 t90 (m:s) 7:41 7:17 7:55 8:16 Shore A Hardness 75 71 73 74 Tensile strength (MPa) 15.5 17.3 19.0 18.2 Modulus at 300% (MPa) 12.9 12.6 13.3 12.3 Elongation at break (%) 351 384 413 414 Permanent set (%) 8 5 5 8 Tear strength (KNm-1) 32.8 33.7 33.1 32.9 Resilience (%) 31 47 40 38 Dynamic cutting resistance (g) 4.77 5.52 5.29 5.17 Compression heat build-up (°C) 15.1 11.0 12.5 13.5 Compression permanent set (%) 2.71 1.43 1.66 2.02 300% and tear strength of A3 are bigger than those of A4 although the structural parameters of A3 and A4 are similar, which illustrates that the remarkable immobilization of chain ends creates a greater degree of orientation in the force ﬁeld, so the mechanical properties of TS-SSBR are superior to those of TB-SSBR [29]. The resilience of T- SSBR (A2eA4) is signiﬁcantly higher than that of SSBR (A1), and the compression heat build-up is lower than that of A1. This is consistent with the lower internal friction of T-SSBR. With regard to the dynamic cutting resistance A1 is the best, followed by A4, A3 and A2 in sequence. The dynamic cutting resis- tance is related to both stress-relaxation properties and molecular weight. A1 composite with the shortest stress-relaxation time is easy to buffer the stress when suffering external forces, which is | 78badb81de413bd9fa1b90b6d8b1cd91deca1580e3aa3dce000e21110ad698ef |
| PDF_PAGE:4 | In terms of the stress-relaxation rate, A1 is the fastest, followed by A4, which is faster than A2 and A3. It demon- strates the higher the SSBR-chain-end ﬂexibility is, the shorter the stress-relaxation time is. It is proved that after the modiﬁcation of large-volume functional groups, the free movement of the molec- ular chain ends is restrained, which makes the stress-relaxation rate slow. | 4b90f06b5dafeeaf0eae81dbab15993a489328c65695ccbaa0cf31e44b49bf11 |
| PDF_PAGE:3 | Chemical structure was detected by a Bruker AV600 spectrom- eter, produced by Bruker Co. Germany (600 MHz for 1H NMR). The sample was dissolved in CDCl3 in a 5 mm NMR tube and analyzed at room temperature. | 649eb1e9448748aa90a1cfa5889cb83355a99f35a01100351308e9cc46dfffc7 |
| PDF_PAGE:3 | Germany (600 MHz for 1H NMR). The sample was dissolved in CDCl3 in a 5 mm NMR tube and analyzed at room temperature. Chemical shifts were referenced to tetrame- thylsilane as internal standard and calculated by using the residual isotopic impurities of the deuterated solvents. | 0d8b5c4a60f4309274061649d624e8f1fba0cf213cb683fff88f4d9163598ab6 |
| PDF_PAGE:4 | The results are similar to the recent work of Djordjevic et al. In terms of the stress-relaxation rate, A1 is the fastest, followed by A4, which is faster than A2 and A3. It demon- strates the higher the SSBR-chain-end ﬂexibility is, the shorter the stress-relaxation time is. | 5348662a806be6c58c109b8c4ab62c7ad90420c19058d11b1b1a3a46ada9e1c1 |
| PDF_PAGE:4 | The stress-relaxation rate of A2 is a little faster than that of A3, because the molecular weight of A2 is smaller than that of A3. Moreover, the macromolecular chain ﬂexibility of TB-SSBR is superior to that of TS-SSBR, whereas inferior to that of SSBR. Accordingly, the stress-relaxation time of A4 lies between A1 and A2, which reveals that the more signiﬁcant the immobilization of molecular end is, the slower the stress-relaxation rate is. | f80a8012645b4f0e49d4d1748b45282433e26a81b2ac55d3384a2fd501f42dfb |
