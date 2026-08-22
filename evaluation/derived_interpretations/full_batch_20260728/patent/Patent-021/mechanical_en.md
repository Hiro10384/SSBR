---
schema_version: 1
visible_id: Patent-021
internal_id: 189622a9-91a5-5398-88c8-b0c97695097e
library: patent
document_type: patent
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 9f31fd588b64f78719a6c950108e2bc8a317bfa7fb840f9c0bf172cc7583e4b1
full_text_sha256: e6fa714ba7921084f74fa27b888591b5fa537b84b68f3e860baf11fdf244644d
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 5
---
# Patent-021 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Patent-021
- **Library:** patent
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

The patent discloses silica-reinforced rubber compositions containing end-chain multi-functional group functionalized elastomers. Dynamic mechanical properties, rebound resilience, elongation at break, and modulus were evaluated via rubber process analyzer, demonstrating tunable filler network and hysteresis characteristics.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Rubber Process Analyzer dynamic mechanical testing | Strain 10%, frequency 1 Hz, temperature 60 °C; cure approx. 14 min at 160 °C | M01@PDF_PAGE:5, M02@PDF_PAGE:5, M04@PDF_PAGE:7, M05@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Storage modulus G' | Control Sample A / Experimental Sample B | 3258 / 3483 | kPa | Experimental Sample B higher than Control Sample A | M01@PDF_PAGE:5 |
| Loss factor tan delta | Control Sample A / Experimental Sample B | 0.139 / 0.122 | - | Experimental Sample B lower than Control Sample A | M01@PDF_PAGE:5 |
| Rebound resilience (100 °C) | Control Sample A / Experimental Sample B | 62.8 / 51.4 | % | Experimental Sample B lower than Control Sample A | M01@PDF_PAGE:5 |
| Rebound resilience (0 °C) | Control Sample A / Experimental Sample B | 66.9 / 54.1 | % | Experimental Sample B lower than Control Sample A | M01@PDF_PAGE:5 |
| Elongation at break | Control Sample A / Experimental Sample B | 39 / 574 | % | Experimental Sample B significantly higher than Control Sample A | M01@PDF_PAGE:5 |
| Modulus at 300% | Control Sample A / Experimental Sample B | 6.9 / 6.8 | MPa | Values essentially equivalent | M01@PDF_PAGE:5 |
| Storage modulus G' | Control Sample C / Experimental Sample D | 1998 / 1958 | kPa | Experimental Sample D slightly lower than Control Sample C | M03@PDF_PAGE:6 |
| Loss factor tan delta | Control Sample C / Experimental Sample D | 0.106 / 0.089 | - | Experimental Sample D lower than Control Sample C | M04@PDF_PAGE:7 |
| Rebound resilience (100 °C) | Control Sample C / Experimental Sample D | 71.7 / 48.8 | % | Experimental Sample D lower than Control Sample C | M04@PDF_PAGE:7 |
| Elongation at break | Control Sample C / Experimental Sample D | 11.3 / 9.3 | % | Experimental Sample D lower than Control Sample C | M04@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Introduction of end-chain multi-functional group functionalized elastomers reduced tan delta and altered rebound and modulus responses, indicating effective modulation of silica filler network and polymer matrix interfacial interactions. (M01@PDF_PAGE:5, M04@PDF_PAGE:7)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Patent examples lack statistical significance testing or repeated measurement error ranges
- Some rebound values (e.g., 582% and 379% at 23 °C) exceed typical physical bounds, suggesting potential transcription or extraction anomalies
- No correlation reported between DMA tan delta and direct tire rolling resistance tests
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:5 | Properties TABLE 1 Experimental Sample B Material Styrene / butadiene rubber Cis 1,4 - Polybutadiene rubber ? End - Chain multi - functional group functionalized low vinyl polybutadiene elastomer Rubber processing oilº Precipitated silica Silica coupler Fatty acids ? 40 40 60 0 60 20 65 5.2 20 65 5.2 as well RPA ' , cured storage modulus G ’ at 10 % strain , 1 Hertz , 60 ° C. , kPa RPA tan delta at 10 % strain , 1 Hertz , 60 ° C. ( lower is better ) Rebound at 100 ° C. , percent ( higher is better ) Rebound at 23 ° C. , percent ( higher is better ) Rebound at 0 ° C. , percent Elongation at break ( % ) Modulus 300 % ( MPa ) Parts by Weight ( phr ) 3258 3483 0.139 0.122 Control Sample A 62.8 51.4 40 582 66.9 54.1 39 574 6.9 6.8 Rubber Process Analyzer | 1189f62a6f076c3b2bf7401271f0605d027baac65179cb6a35fb7507afe1a669 |
| PDF_PAGE:5 | EXAMPLE II Evaluation of End - chain Multi - functional Group Functionalized Polybutadiene Elastomer in Rubber Composition [ 0058 ] A control rubber composition was prepared and identified as rubber Sample A as a precipitated silica rein forced rubber composition containing synthetic elastomers as a combination of styrene / butadiene rubber and cis 1,4 polybutadiene rubber . [ 0062 ] The following Table 2 illustrates cure behavior and various physical properties of rubber compositions based upon the basic formulation of Table 1 and reported herein as Control Sample A and Experimental rubber Sample B. Where cured rubber samples are reported , such as for the stress - strain , rebound and dynamical mechanical properties values , the rubber samples were cured for about 14 minutes at a temperature of about 160 ° C. | 6651c3918c483e502fb1bedd924d44fa9283b60759b1c2f59ef3f83286686ebd |
| PDF_PAGE:6 | Formulation Used for Evaluation Parts by Weight ( phr ) Material Experimental Control Sample C Sample D 0 Material Cis 1,4 - Polybutadiene rubber Non functionalized high vinyl polybutadiene ? Multi - functional group functionalized high vinyl polybutadiene elastomer ( from this Example III ) 3 Rubber processing oil * 20 80 20 0 80 1 Hertz , 60 ° C. , kPa 20 20 Parts by Weight ( phr ) TABLE 3 Experimental Control Sample C Sample D Cis 1,4 - Polybutadiene rubber Non functionalized high vinyl polybutadiene End - chain multi - functional group functionalized high vinyl polybutadiene ( from this Example III ) Properties 20 80 20 0 80 1998 1958 RPA ' , cured storage modulus G ’ at 10 % strain , | 3491fc994dbcc9aca82d82341d529fab54753f39f8a1ad758fa3f030d2905b9c |
| PDF_PAGE:7 | TABLE 4 - continued Evaluation of rubber compositions ( rubber compounds ) Parts by Weight ( phr ) Experimental Control Sample C Sample D 0.106 0.089 RPA tan delta at 10 % strain , 1 Hertz , 60 ° C. ( lower is better ) Rebound at 100 ° C. , percent ( higher is better ) Rebound at 23 ° C. , percent ( higher is better ) Rebound at 0 ° C. , percent Elongation at break ( % ) Modulus 300 % ( MPa ) 71.7 48.8 9.4 379 11.3 9.3 66.8 44.8 11.2 426 Rubber Process Analyzer prised of ; ( 1 ) about 10 to about 90 phr of a diene - based elastomer containing at least one end - chain multi - functional group of comprised of at least one of said formula ( I ) and formula ( II ) , and ( 2 ) about 90 to about 10 phr of at least one additional diene - based elastomer , and ( B ) about 40 to about 200 phr of rubber reinforcing filler comprised of a combination of precipitated silica and rubber reinforcing carbon black , together with silica | 77c90665607c3d7e8855bd0c01a2e83add1c034b5409ea6889400c8986064538 |
| PDF_PAGE:6 | [ 0071 ] The final polymer ( polybutadiene elastomer ) had a weight average molecular weight ( Mw ) of about 200,000 and a Mooney ( ML1 + 4 ) , 100 ° C. , viscosity of about 45 . [ 0072 ] An Experimental rubber composition was prepared as rubber Samples D as a precipitated silica reinforced rubber composition . Experimental rubber Sample D con tained precipitated silica reinforced synthetic elastomers as a combination of said end - chain functionalized high vinyl polybutadiene rubber ( of this Example III ) and filler rein forcement comprised of precipitated silica . [ 0075 ] The following Table 4 illustrates cure behavior and various physical properties of rubber compositions based upon the basic formulation of Table 3 and reported herein as Control Sample C and Experimental rubber Sample D. Where cured rubber samples are reported , such as for the stress - strain , rebound and dynamical mechanical properties values , the rubber samples were cured for about 14 minutes at a temperature of about 160 ° C. | 11262538007b59c7c9d0e3328cdf255f6dcd68e7ecc0009f2b16911e31d53d9a |
