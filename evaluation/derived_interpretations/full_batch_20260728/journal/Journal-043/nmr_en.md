---
schema_version: 1
visible_id: Journal-043
internal_id: 890970d3-896e-5866-aee2-0b8f5edef927
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 84fc447e151932bfb7328cb35d692f6fd0c3ef1f0ea4a62d2c020fad196efa67
full_text_sha256: d68bc4fbf22eb993e445c286d5ce4146ccf88e0122ae0631476d034593866cc4
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 4
---
# Journal-043 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-043
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR spectroscopy was employed to characterize the molecular structure of ESSBR and EBR. Results indicate that synthesis using the CPC-PW4O16 phase transfer catalyst avoids the 3.70 ppm hydroxyl side-reaction peak observed with formic acid catalysis. Characteristic peaks are assigned to CH (5.38 ppm) and CH2 (2.08 ppm) of the 1,4-butadiene unit, along with another CH2 signal at 1.25 ppm.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H NMR spectroscopy | Comparing spectra of products synthesized with formic acid versus CPC-PW4O16 catalyst | N01@PDF_PAGE:3, N04@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Characteristic peak shift (ppm) | EBR (1,4-butadiene unit) | 5.38 | ppm | Corresponds to CH protons | N02@PDF_PAGE:3 |
| Characteristic peak shift (ppm) | EBR (1,4-butadiene unit) | 2.08 | ppm | Corresponds to CH2 protons | N02@PDF_PAGE:3 |
| Characteristic peak shift (ppm) | EBR | 1.25 | ppm | Corresponds to CH2 | N02@PDF_PAGE:3 |
| Side-reaction peak shift (ppm) | ESSBR/HCOOH & EBR/HCOOH | 3.70 | ppm | Protons of hydroxyl groups from ring-open reaction | N01@PDF_PAGE:3 |
| Side-reaction peak shift (ppm) | ESSBR/CPC-PW4O16 & EBR/CPC-PW4O16 | - | ppm | Not detected | N01@PDF_PAGE:3 |

## Evidence-Bounded Professional Interpretation

- The CPC-PW4O16 catalytic system is less prone to inducing ring-opening side reactions of epoxy groups compared to formic acid, yielding a cleaner epoxidized structure. (N01@PDF_PAGE:3)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- Only qualitative spectra and peak assignments are provided; quantitative integration or relative content is not reported.
- NMR relaxation methods for determining molecular weight distribution or Mc are not applied.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | 2(c) and (d),1H NMR spectra of the ESSBR and EBR with 8% epoxidation degree using formic acid as catalyst (ESSBR/HCOOH and EBR/HCOOH) are compared with those using phase transfer catalyst CPC-PW4O16 (ESSBR/CPC-PW4O16 and EBR/CPC-PW4O16), respec­ tively. ESSBR and EBR synthesized by formic acid have a side reaction peak around 3.70 ppm, which corresponds to the proton of hydroxyl groups from the ring-open reaction of epoxy groups [33]. Compared to formic acid catalysis, CPC-PW4O16 catalysis is less prone to ring-open reaction and the signal at 3.70 ppm isn’t found. | 71373a4dc012d433d2c0cca2a37389b9747d9dd0e82d2c6abdf63e6596511a04 |
| PDF_PAGE:3 | The 1H NMR spectra of EBR with different epoxidation degree are shown in Fig. Signals at 5.38 ppm (b, c), 2.08 ppm (g, h) and 1.25 ppm (j) correspond to CH, CH2 of 1,4-butadiene unit [36,38], and CH2 of | 63bc70b1fb784357f347953851a928a209896459a52f7cc691c75cefa2184fe6 |
| PDF_PAGE:11 | and PVC/ENR50 binary blends and PVC/ENR50/NBR ternary blends by DMA and solid state NMR, Eur. 37 (1) (2001) 167–178. | 30cd745924e0d7dfbdfaa807c9417e2a48d918836c686da4c1c90e21d8e4857c |
| PDF_PAGE:3 | 2, 1H NMR was performed to characterize the molecular structure of ESSBR and EBR. The characteristic peaks on the spectra and corresponding H protons are marked with letters. | 4a0a889590b1ab2a443388988ca834641be3b0d2cba557662b901bac62c92b42 |
