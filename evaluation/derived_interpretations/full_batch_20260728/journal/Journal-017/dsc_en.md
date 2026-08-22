---
schema_version: 1
visible_id: Journal-017
internal_id: fc759143-e8f6-5685-8574-49b322b8f251
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: b029f86270d9d92921ec6ba6c301eb18e7c83f0b9f06412863c6a49f3f7cd6a1
full_text_sha256: 03e466d6858e716d74c7e6dd9b4c0d8349203632f88cdc7b42fbd188d10c056f
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-017 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-017
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

Differential scanning calorimetry determines the glass transition temperature of HTSSBR and examines the effect of cross-linking density on Tg and thermal behavior. Increasing the cross-linking agent ratio restricts molecular chain mobility, raising Tg and reducing energy dissipation.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Differential Scanning Calorimetry (DSC) | HTSSBR-PU samples with varying chain extender to cross-linking agent ratios | D03@PDF_PAGE:6, D08@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Effect of cross-linking density on Tg | HTSSBR-PU | - | - | Increases as the ratio of cross-linking agent increases | D02@PDF_PAGE:6, D03@PDF_PAGE:6, D05@PDF_PAGE:6 |
| Change in loss peak area | HTSSBR-PU | - | - | Increases as the ratio of chain extender to cross-linking agent decreases | D06@PDF_PAGE:6 |

## Evidence-Bounded Professional Interpretation

- Increased cross-linking density limits molecular chain mobility between cross-link points, thereby raising Tg. (D02@PDF_PAGE:6, D05@PDF_PAGE:6)
- Higher cross-linking density reduces energy loss, shifting the loss peak to higher temperatures. (D06@PDF_PAGE:6)
- Polyurethane thermal decomposition proceeds in two stages (hard and soft segment dissociation), which may complicate precise Tg isolation. (D05@PDF_PAGE:6)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- DSC primarily reflects Tg characteristics of uncrosslinked or base polymers; theoretical predictions for cross-linked Tg differ from direct measurements.
- Specific Tg numerical values are not provided, only trend descriptions.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | By analyzing 1H NMR and FT-IR spectroscopy, the content of 1,2-butadiene, 1,4-butadiene and styrene were 61.56%, 14.69 and 23.75%, respectively. The glass transition temperature is −22.47◦C as expected. The molecular weight is ∼3,000 and with a narrow distribution. | 891ecf09063010b843c18c1134bd7a6f1f693109788d90e482ceebf4a1883736 |
| PDF_PAGE:6 | where Tgx is the glass transition temperature of the cross- linked polymer, Tg is the glass transition temperature of the origin polymer, Kx is the characteristic constant, and ρ is the cross-linking density. As the cross-linking density increases, the glass transition temperature of the cross-linked polymer will rise correspondingly. Adding more crossing-linking agent into the system increases the chemical cross-linking density, and the mobility of molecular chains is restricted by the three-dimensional network restricts, which will raise the glass transition temperature. | a0687a450e66e76ff0f30b11cf7cf24fe06eac309e50c4f3b04b1e2603a19b83 |
| PDF_PAGE:6 | The thermal properties were acquired through thermogravimetric analysis and diﬀerential scanning calorimetry. Glass transition temperature (Figure 3A) of HTSSBR is−22.45◦C, and glass transition temperature increases as the ratio of chain extender to cross-linking agent reduces. As described in the theoretical formula of glass glass transition temperature: | c355039a2daeac6681173317524c8fac5e2259429600a5b25564d9943370c761 |
| PDF_PAGE:3 | To address this challenge, we put forward a new thought (Qin et al., 2018): we replace polyester polyols and polyether polyols of the soft segments of existing polyurethane materials with hydroxyl-terminated solution-polymerized styrene-butadiene rubber (HTSSBR) of designed and optimized molecule structure. HTSSBR exhibits a glass transition temperature that can be easily adjusted in a wide temperature range, and HTSSBR with relatively high levels of 1,2-butadiene and low levels of styrene possessed glass transition temperature of–25∼–15◦C measured by DSC. | 1250c53746c293f7de85605d0732d418c06e4325cb8eee356a85acb0395e5e21 |
| PDF_PAGE:6 | Adding more crossing-linking agent into the system increases the chemical cross-linking density, and the mobility of molecular chains is restricted by the three-dimensional network restricts, which will raise the glass transition temperature. The thermal decomposition progress (Figure 3B) of PU is composed of two-stages, including hard segment and soft segment dissociation (Petrovi´c et al., 2010), successively. The amount of ﬁnal residual carbon is almost equal. | 1afc376634baf0ef78a500c00d9aad480ef310126da84f7b4a64ae7d54ea1dab |
| PDF_PAGE:6 | The increase in cross-linking density limits the mobility of molecular chain between cross-link points, which will reduce the loss of energy, resulting in the decrease of peak area. The temperature of the loss peak moves to high temperature, as evidenced in DSC. | c666d6d50f0b471f65138bc4d7e70fab35879bc517b33a996f04337fb83b32fd |
| PDF_PAGE:2 | Moreover, airless tires made from polyurethane have better safety performance and their service life is four times than that of ordinary rubber tires. The application of polyurethane in retread tires can not only reduce energy consumption but also achieve the goal of recycling development (Chiou and Schoen, 2002), which has a tremendous strategic signiﬁcance of popularization. However, the undesirable wet traction, which has bearing on the glass transition temperature of the material, and poor heat resistance (Yoshida et al., 2017), which goes hand in hand with the structure of the material itself, of the preexisting polyurethane materials, bring up the inconvenience in driving security and preclude the possibility for its practical usage in the situation of high-speed and heavy-loading tires as well. | 7022346e87dc4703405d6e3df390f1a3a6275cda85ee8ee64152c48b3f466660 |
| PDF_PAGE:4 | FIGURE 3 \| (A) DSC curves and (B) TGA curves of HTSSBR-PU with different ratios of chain extender to cross-linking agent. | d6ba8c139a330748e0d0b20a1d0af35c8cd8eaaeaf594f871d13dbe4a9750606 |
