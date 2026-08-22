---
schema_version: 1
visible_id: Journal-054
internal_id: 36250727-1482-56f1-af42-cf24cc7f09ac
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: e4d60a1c5ae7a2bd848ee7f4eefb3b2f5df69511e7730d3b23db8d79bfdde644
full_text_sha256: 1d9fa3d79181776e4fb312bc46b666abc2363cdb6f5117a7b783d5e701d2d1d7
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-054 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-054
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Modification with silane coupling agent APTES and epoxidation significantly improved silica dispersion and interfacial interaction in SSBR/ESSBR matrices. Pre-dispersion modification (ESSBR/APTES/silica) yielded optimal mechanical and dynamic mechanical responses, while post-addition (ESSBR/silica/APTES) showed slightly inferior dispersion. Tan δ at 0 °C and 7% strain served as proxies for wet-skid resistance and rolling resistance, respectively, demonstrating enhanced wet safety alongside maintained low rolling resistance. Increased cross-linking density and disrupted filler networks optimized modulus and hardness, albeit at the expense of elongation at break.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile & Hardness Testing | Standard uniaxial tension & Shore durometer measurement | M02@PDF_PAGE:8 |
| Dynamic Mechanical Analysis (DMA) | Strain/temperature sweeps to measure storage modulus (E'), loss factor (tan δ), and dynamic shear modulus change (ΔG') | M01@PDF_PAGE:9, M03@PDF_PAGE:6, M04@PDF_PAGE:8, M07@PDF_PAGE:5, M08@PDF_PAGE:6, M09@PDF_PAGE:6, M10@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile Strength | SSBR/TESPD/silica | 17.1 ± 0.6 | MPa | - | M02@PDF_PAGE:8 |
| Tensile Strength | ESSBR/silica | 16.8 ± 0.5 | MPa | - | M02@PDF_PAGE:8 |
| Tensile Strength | ESSBR/APTES/silica | 15.4 ± 0.9 | MPa | - | M02@PDF_PAGE:8 |
| Tensile Strength | ESSBR/silica/APTES | 18.7 ± 0.6 | MPa | - | M02@PDF_PAGE:8 |
| Elongation at Break | SSBR/TESPD/silica | 388 ± 22 | % | - | M02@PDF_PAGE:8 |
| Elongation at Break | ESSBR/silica | 304 ± 10 | % | - | M02@PDF_PAGE:8 |
| Elongation at Break | ESSBR/APTES/silica | 253 ± 21 | % | - | M02@PDF_PAGE:8 |
| Elongation at Break | ESSBR/silica/APTES | 255 ± 22 | % | - | M02@PDF_PAGE:8 |
| Tan δ @ 0 °C | ESSBR/APTES/silica | 1.329 | - | Enhanced by 133% vs SSBR/TESPD/silica and 15% vs ESSBR/silica | M01@PDF_PAGE:9 |
| Tan δ @ 7% strain | ESSBR/APTES/silica | - | - | 14% reduction compared to SSBR/TESPD/silica and ESSBR/silica | M03@PDF_PAGE:6 |
| Payne Effect (ΔG') | SSBR/TESPD/silica | Highest | - | Weak filler-rubber interaction and poor dispersion | M07@PDF_PAGE:5 |
| Payne Effect (ΔG') | ESSBR/silica | Lowest | - | Better dispersion and increased filler-rubber interaction | M07@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- Ring-opening reaction between silica hydroxyls and ESSBR epoxy groups effectively damages filler aggregates and enhances interfacial interaction, limiting rubber chain slip across the entire strain range and reducing energy dissipation. (M05@PDF_PAGE:8, M09@PDF_PAGE:6, M10@PDF_PAGE:6)
- APTES incorporation further improves silica dispersion and increases cross-linking density, optimizing mechanical properties but decreasing elongation at break. (M05@PDF_PAGE:8, M09@PDF_PAGE:6)
- Tan δ at 0 °C serves as a proxy for tire wet-skid resistance, where higher values indicate better wet safety; tan δ at 7% strain acts as a proxy for rolling resistance, where lower values imply reduced rolling resistance and fuel consumption. (M01@PDF_PAGE:9, M03@PDF_PAGE:6)
- Weak interfacial interaction and poor dispersion in SSBR/TESPD/silica cause intensified filler-filler friction at increasing strains, manifesting as high tan δ, whereas strong interfacial interactions suppress energy loss at low strains. (M08@PDF_PAGE:6, M09@PDF_PAGE:6)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Tan δ values serve solely as proxies for wet-skid resistance and rolling resistance, without direct full-scale tire road testing validation.
- Cross-linking density is inferred from dynamic mechanical trends and tan δ peak heights rather than directly quantified via solvent swelling or titration.
- Only four specific formulation variants were evaluated, leaving broader compositional spaces unexplored.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | TABLE 3 Tan δ values at 0 C and Tg of the nanocomposites. Material Tan δ@0 C Tg/ C SSBR/TESPD/silica 0.570 -8.5 ESSBR/silica 1.151 1.9 ESSBR/APTES/silica 1.329 4.5 ESSBR/silica/APTES 1.230 3.8 attributed to higher cross-linking density.50,51 In general, the tan δ at 0 C is associated with the wet-skid resistance of the tires, with a higher tan δ indicating better wet-skid resistance.52,53 Compared with SSBR/TESPD/silica and ESSBR/silica, the tan δ at 0 C of ESSBR/APTES/silica enhances by 133% and 15%, respectively, which demon- strates excellent wet-skid resistance. | 3d1d6d08350ce1a170c59f12ddba18afdd7449cc8371a73cf49540e67774bf9b |
| PDF_PAGE:8 | TABLE 2 Mechanical properties of the nanocomposites. Tensile strength (MPa) Material SSBR/TESPD/silica 17.1 ± 0.6 388 ± 22 2.2 ± 0.2 12.2 ± 0.8 62.0 ± 0.3 ESSBR/silica 16.8 ± 0.5 304 ± 10 3.1 ± 0.4 16.5 ± 0.5 57.0 ± 0.7 ESSBR/APTES/silica 15.4 ± 0.9 253 ± 21 2.8 ± 0.1 / 57.9 ± 0.3 ESSBR/silica/APTES 18.7 ± 0.6 255 ± 22 3.2 ± 0.2 / 58.7 ± 0.9 Elongation at break (%) M100% (MPa) M300% (MPa) Hardness (HA) | 39b63d933adf167fac6b97bdc854c62afd834c1fbecd9194a62a1ae2f02526ca |
| PDF_PAGE:6 | ESSBR/silica/APTES has a higher tan δ than ESSBR/APTES/silica owing to inferior dispersion of silica. Tan δ of 7% strain is employed to characterize the rolling resistance of tires. Usually a lower tan δ, means that the tire has a lower rolling resistance.2,4,18 ESSBR/APTES/silica exhibits a 14% reduction in tan δ at 7% strain compared to SSBR/ TESPD/silica and ESSBR/silica, implying a lower roll- ing resistance and lower fuel consumption. | ee65279c255022e164329284bcc423fe64e4e5372939ebbf41aa3b194834a8ce |
| PDF_PAGE:8 | The dynamic mechanical properties of SSBR/TESPD/ silica, ESSBR/silica, ESSBR/APTES/silica and ESSBR/ silica/APTES nanocomposites are depicted in Figure 9, and Table 3 presents the data. Figure 9A reveals storage modulus (E') of the nanocomposites as a functional rela- tionship with temperature. Above the glass transition temperature, the filler network makes the rubber molec- ular chains less mobile, so the more serious filler aggre- gate, the higher E'.15,47,48 The SSBR/TESPD/silica has the highest E', and E' of ESSBR/silica obviously decreases. After the addition of APTES, ESSBR/APTES/silica and ESSBR/silica/APTES exhibit lower E' values compared to ESSBR/silica, demonstrating a better silica dispersion. This result is in agreement with the results of TEM and RPA. | 2ce7ca4db43d978c777c01ea002aea3641bbd04ccd76fd8fe2fb0c58077fb464 |
| PDF_PAGE:8 | Figure 8 depicts the stress–strain curves of the SSBR/ TESPD/silica, ESSBR/silica, ESSBR/APTES/silica, and ESSBR/silica/APTES nanocomposites and the related data are summarized in Table 2. The SSBR/TESPD/ silica exhibits the lowest modulus at 300% strain and the highest hardness owing to poor silica dispersion. After epoxidation modification, the ring-opening reac- tion of the hydroxyl groups on silica with epoxy groups of ESSBR effectively damages the filler aggre- gates and enhances the interfacial interaction. ESSBR/ silica has significantly higher modulus at 300% strain and lower hardness compared with SSBR/ TESPD/silica. When APTES is added, the hardness and mechanical properties of the nanocomposites are enhanced. But better silica dispersion and increased cross-linking density lead to a decrease in elongation at break. The highest cross-linking density of ESSBR/silica/APTES results in the better mechani- cal properties. | 9091c61d1ff785d892b138d1626addda352565617c738d64a28e17f81abba54b |
| PDF_PAGE:8 | For SSBR/TESPD/silica, more rubber molecular chains are embedded in the filler aggregates and fewer free chain segments result in lower tan δ peak. After epoxi- dation modification, the quantity of rubber chains embedded in the filler aggregates decreases, more rub- ber chains are involved in relaxation, so the tan δ peak of ESSBR/silica increases.5 After the introduction of APTES, the silica dispersion is further improved, and the tan δ peak of ESSBR/APTES/silica reaches the maximum. The tan δ peak of ESSBR/silica/APTES is slightly reduced compared to ESSBR/APTES/silica, which is probably FIGURE 8 Stress–strain curves of the nanocomposites. | 1614910a78603479fed68296e615c51fdb909de4177d25f3b0fafd671b044699 |
| PDF_PAGE:5 | The filler-filler network in composites is disrupted with increasing strain, resulting in a sharp decrease in G', which is known as the “Payne effect” and generally defined with the difference (ΔG') from initial G0' and G' at maximum strain.4,40–42 Figure 5A illustrates the effect of strain amplitude on G'. SSBR/TESPD/silica has the highest ΔG' and decreases quickly with the increasing strain, indicating weak filler-rubber interfacial interac- tion and poor silica dispersion. The ESSBR/silica shows the lowest ΔG' and a more stable plateau, demonstrating better silica dispersion and increased filler-rubber inter- action because of ring-opening reaction of silica with ESSBR. | 586ff5059dab833108efb1c59d898d794e7a6949eec5c9a364ac636e8dc0ec75 |
| PDF_PAGE:6 | At low strains, external forces are not sufficient to destruct the filler-filler networks, the viscosity between the macromolecular chains of the nanocomposites causes tan δ of the nanocompo- sites.18,45,46 The filler-filler network is disrupted with gradually increasing strain, the frictions of filler-filler and filler-rubber contribute to tan δ. In SSBR/TESPD/ silica, the rubber molecular chains encased in clusters of silica are difficult to move at low strain, which results in a low tan δ. The weak filler-rubber interfacial interaction and poor dispersion of silica form a high tan δ as the strain increases. | b050bdba57a5f2324e7653a944f5e7e88eb46a2efe4e557ec4e59988c8dbe394 |
| PDF_PAGE:6 | After epoxidation modifi- cation, the strong interfacial interaction of the silica- ESSBR limits the slip of the rubber molecular chains on the silica surface over the entire strain range, thus reducing energy dissipation.30 ESSBR/silica has a higher tan δ at low strain and a lower tan δ at high strain. ESSBR/APTES/silica has a lower tan δ com- pared to ESSBR/silica, which is mainly attributed to the incorporation of APTES, which further improves silica dispersion and enhances the cross-linking density of the nanocomposites. ESSBR/silica/APTES has a higher tan δ than ESSBR/APTES/silica owing to inferior dispersion of silica. | c9a961cd1aa64bbdeee607f4c1cb30b0a65255d506f72161e55b110f3e92d837 |
| PDF_PAGE:6 | In SSBR/TESPD/ silica, the rubber molecular chains encased in clusters of silica are difficult to move at low strain, which results in a low tan δ. The weak filler-rubber interfacial interaction and poor dispersion of silica form a high tan δ as the strain increases. After epoxidation modifi- cation, the strong interfacial interaction of the silica- ESSBR limits the slip of the rubber molecular chains on the silica surface over the entire strain range, thus reducing energy dissipation.30 ESSBR/silica has a higher tan δ at low strain and a lower tan δ at high strain. | b2bac82f819b4046a880e2056286d5d81ea69198e0b5493633e8260c82c7a3df |
| PDF_PAGE:11 | 2002;27(4):627-687. doi:10.1016/S0079-6700(01)00040-5 32. Influence of storage time and temperature and silane coupling agent on bound rubber formation in filled styrene- butadiene rubber compounds. | 75f4d57a49875d0e00b1eb25550368117cb72e122618922b9071a5b3ac936125 |
| PDF_PAGE:11 | Influence of storage time and temperature and silane coupling agent on bound rubber formation in filled styrene- butadiene rubber compounds. 2002;21(2):201-208. doi:10.1016/S0142-9418(01)00071-X 33. | 53bca3479a38cd14e0e5a5bff9b3022723967ae5266393ce59c979c129e745ec |
