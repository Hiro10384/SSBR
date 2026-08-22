---
schema_version: 1
visible_id: Journal-033
internal_id: 01c5c0c8-e7a1-5287-a0d8-ac0bcd1c2838
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3f63e2f587867cb89af813a9cd05ac72393688c2f71929d093df3174633e26f9
full_text_sha256: 43292242675656370e930127b4d8aa871777634da2b99689e687a4430eeb8b17
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-033 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-033
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

HMDS-functionalized nano-silica significantly enhances the static and dynamic mechanical properties of SSBR/BR composites by improving dispersion and matrix compatibility. While bound rubber content increases with HMDS dosage, excessive modification intensifies the Payne effect and reduces modulus. The HB220 formulation exhibits optimal tan δ values at 0 °C and 60 °C, indicating the best balance between wet skid resistance and rolling resistance.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Dynamic mechanical property testing | Strain range 0.01%–100%, angular frequency 10 rad/s, axial force 15 N, temperature range −70–100 ◦C, heating rate 3 ◦C/min | M05@PDF_PAGE:2 |
| Static mechanical property testing | Universal testing machine GOTECH TCS-2000, crosshead speed 500 mm/min, per ASTM D412 and ASTM D624 standards | M06@PDF_PAGE:2 |
| Dynamic rheological behavior evaluation | Hybrid rheometer TA DHR-2, shear oscillation mode, temperature 60 ◦C | M06@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Bound rubber content | SSBR/BR-HB200 | 58.2 | % | Baseline sample | M02@PDF_PAGE:6, M11@PDF_PAGE:6 |
| Bound rubber content | SSBR/BR-HB240 | 77.8 | % | Highest HMDS grafting dosage group | M02@PDF_PAGE:6 |
| tan δ at 0 ◦C | SSBR/BR-HB220 | - | - | Increased by 12.0% compared to SSBR/BR-HB200, highest among all tested samples | M01@PDF_PAGE:7, M03@PDF_PAGE:7 |
| tan δ at 60 ◦C | SSBR/BR-HB220 | - | - | Lowest among all tested composites | M01@PDF_PAGE:7, M03@PDF_PAGE:7 |
| Tensile strength, tear strength, and elongation at break | - | - | - | Initially increase then decrease with modifier dosage, peaking at 20% or 30% | M09@PDF_PAGE:7 |
| Modulus at 100% and 200% strain | - | - | - | Gradually decreases with increasing HMDS dosage | M09@PDF_PAGE:7 |
| Payne effect | - | - | - | Weakens up to 20% and 30% dosage, but intensifies to some extent at 40% | M10@PDF_PAGE:7, M12@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- HMDS-capped nano-silica improves dispersion and compatibility within the rubber matrix, thereby significantly enhancing the static and dynamic mechanical properties of the composites. (M08@PDF_PAGE:7)
- The thickening tight bound rubber (TBR) layer exhibits glassy-like characteristics, increasing the energy required to open silica agglomerates and transforming the dominant Payne effect mechanism from nano-particle agglomeration/de-agglomeration to molecular chain entanglement/de-entanglement between silica particles covered with rubber chains. (M10@PDF_PAGE:7, M12@PDF_PAGE:7)
- High tan δ at 0 ◦C combined with low tan δ at 60 ◦C indicates that the SSBR/BR-HB220 composite achieves the optimal balance between wet skid resistance and rolling resistance, which is meaningful for developing high-performance tire composites. (M01@PDF_PAGE:7, M03@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Direct tire road tests were not conducted; tan δ is used solely as a proxy for wet skid resistance and rolling resistance.
- Excessive HMDS dosage (e.g., 40%) leads to a slowdown in bound rubber accumulation, intensified Payne effect, and reduced modulus, indicating complex coupling limitations arising from changes in crosslinking density and filler network structure.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | [4] reported that the hysteresis of the rubber for tread can be evaluated by considering tan δ at 60 ◦C and 0 ◦C: a high tan δ at 0 ◦C and a low tan δ at 60 ◦C refer to good wet skid resistance and low rolling resistance, respectively. As seen in Fig. 8a, the SSBR/BR-HB220 nanocomposite exhibits the maximum tan δ at 0 ◦C (an increase by 12.0% as compared with that of SSBR/BR-HB200 composite) and the lowest tan δ at 60 ◦C. | 3ba686cb86c40b43b859fe11c6d558a0c51b9a66cdcccca96d5726bc6fa8beb6 |
| PDF_PAGE:6 | The loose bound rubber (LBR) layer weakly adsorbed on nano-filler surface has weak interaction with the filler as well as increased mobility of rubber molecular chain [26,27]. The bound rubber content of SSBR/BR-HB200 composite is 58.2%. The bound rubber content in­ creases with increasing dosage of the grafted HMDS modifier, and that of SSBR/BR-HB240 composite is as much as 77.8%. | 68f4adf214fe6844975648eb5593ea7f408b0df8d06de7069be10710a8c2e719 |
| PDF_PAGE:7 | 8a, the SSBR/BR-HB220 nanocomposite exhibits the maximum tan δ at 0 ◦C (an increase by 12.0% as compared with that of SSBR/BR-HB200 composite) and the lowest tan δ at 60 ◦C. This means that SSBR/BR-HB220 composite ex­ hibits the best wet skid resistance and the lowest low rolling resistance among all the tested composites. In other words, the HMDS-modified nano-silica prepared by liquid phase in situ surface chemical modifica­ tion method can simultaneously improve the wet skid resistance and reduce the rolling resistance of the rubber-matrix composites, which could be meaningful to the development of high performance tire composites. | ce5a8a9af90fa77cfed53bfb135cdf4d881279f2af336e4c6d48538c8fadb1f1 |
| PDF_PAGE:2 | Similar to TESPT, silane coupling agents such as hexamethyl disilazane (HMDS) and γ-methacryl oxypropyl tri­ methoxy silane (KH-560) can also be grafted onto the surface of nano-silica to greatly increase the dispersibility, thereby improving the mechanical properties of the rubber-matrix composites [15–22]. Particularly, the in-situ liquid phase polymerization route could be of special significance for the surface functionalization of nano-silica [23, 24], since it allows the modifier to be chemically grafted onto the silica surface to achieve particle size control and uniform surface-modification [25]. | 63178d404c3e668c23d1b4407100a54bb986be9e63868609d135fa7c4c19eb60 |
| PDF_PAGE:2 | The measurements were con­ ducted in the strain range of 0.01%–100% under an angular frequency of 10 rad/s and an axial force of 15 N. The dynamic mechanical properties of SSBR/BR-silica composites were evaluated with the same hybrid rheometer in the tension mode; and the measurements were conducted in the temperature range of −70–100 ◦C at a heating rate of 3 ◦C/min | 0b1d90e5b5de7cb6c76f1414de8039845a6718b0bf510683542f95943f1ef75f |
| PDF_PAGE:2 | The mechanical properties of the rubber vulcanizates were measured with a universal testing machine (GOTECH TCS-2000; Gotech Testing Machines Incorporation, Taiwan, China) at a speed of 500 mm/min according to ASTM D412 (USA) and ASTM D624 (USA), respectively. The dynamic rheological behavior of SSBR/BR-silica composites was evaluated with a hybrid rheometer (TA DHR-2, USA) in the shear oscillation mode at a temperature 60 ◦C. | 2ae86b16957d7ba2e37e3ff254eece6037e7626160594c0332665ac674d798f5 |
| PDF_PAGE:6 | decreases with the increase of the HMDS dosage [28–30], which could also explain why the bound rubber content of SSBR/BR-HB230 and SSBR/BR-HB240 composites increases more slowly than that of SSBR/BR-HB210 SSBR/BR-HB220 composites. | e736c87b6e159337d3a90af48725aea55109b101c48a7c76086fcb20311b2ac0 |
| PDF_PAGE:7 | As a result, the silica aggregates in the rubber matrix form stress concentration points and result in inferior static and dynamic mechanical properties. The SSBR/BR-matrix composites filled with HMDS-capped nano-silica exhibit significantly improved mechanical properties than SSBR/BR- HB200, which is because the HMDS-capped nano-silica has improved dispersion in and enhanced compatibility with the rubber matrix. Moreover, the tensile strength, tear strength and elongation at break of the rubber-matrix composites initially increase and decrease later with increasing modifier dosage; | 78dcbef4c0b70a6e9813acc19af8f3599255421c3ff9523173322d77c3d0e68e |
| PDF_PAGE:7 | Moreover, the tensile strength, tear strength and elongation at break of the rubber-matrix composites initially increase and decrease later with increasing modifier dosage; and in particular, they reach the maximum as the modifier dosage reaches 20% or 30%. However, with the increase of HMDS dosage, the modulus of the composites at strain rates of 100% and 200% gradually decreases, which could be attributed to the com­ bined effect of the change in both crosslinking density and filler network structure of silica with the increase of HMDS dosage. | 429dedd3f5870729d0afe294a819625484f6ed656c2dab6425b1b2976c0bab8d |
| PDF_PAGE:7 | With the increase of modification amount of silica, although the dispersion increases significantly, but the bound rubber layer become thicker, and the energy required to open silica agglomerate increases. The thick TBR layer shows similar glassy char­ acteristic, in association with the HMDS-capped nano-silica with increased particle size, which causes the actual particle size of silica to increase as well as the volume of the reinforcing phase, and the increase of the interaction probability between silica particles. Moreover, with the increase of silica dispersibility and bound rubber content, the Payne effect dominated by the agglomeration and de-agglomeration of nano-silica aggregates is transformed to the one dominated by the mo­ lecular chain entanglement and de-entanglement of silica particles covered with rubber molecular chains, which is also a positive contri­ bution to the Payne effect [28,34]. | f410cddd9d8608ac0e309ea6177349257c66a94ca2a608323dffb38b5e69945e |
| PDF_PAGE:6 | The tight bound rubber (TBR) layer firmly adsorbed on nano-filler sur­ face has strong interaction with the filler and remains almost unaltered under external force field, showing similar glassy characteristic. The loose bound rubber (LBR) layer weakly adsorbed on nano-filler surface has weak interaction with the filler as well as increased mobility of rubber molecular chain [26,27]. The bound rubber content of SSBR/BR-HB200 composite is 58.2%. | 98be8dae2da8ebaea79d7f3d6044ada58760d42b3c322a2fc4fab2a699d25609 |
| PDF_PAGE:7 | Besides, the Payne effect of the composites and vulcanizates tends to be weakened with increasing modifier dosage up to 20% and 30% but intensified to some extent when the modifier dosage reaches 40%. It is worth considering why SSBR/BR-HB240 composite before and after vulcanization exhibit relatively strong Payne effect. With the increase of modification amount of silica, although the dispersion increases significantly, but the bound rubber layer become thicker, and the energy required to open silica agglomerate increases. | 7bc30d1d57dbc2584f9df6ba52ea393a92056234af634ab20a44193270c615d4 |
