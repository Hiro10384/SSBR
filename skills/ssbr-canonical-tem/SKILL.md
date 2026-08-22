---
name: ssbr-canonical-tem
description: Create evidence-grounded, paper-level TEM interpretations for accepted SSBR journal articles, theses, and patents. Use when extracting TEM method, morphology, filler dispersion, aggregation, domain-size, interface, or contrast evidence from a canonical package into tem.md.
---

# Canonical SSBR TEM Interpretation

Analyze one accepted canonical package, never a legacy sample folder.

## Workflow

1. Read `record.json` and the complete package-local `full_text.md`.
2. Read [domain-rules.md](references/domain-rules.md) completely.
3. Identify TEM method, preparation/contrast, explicit morphology, measured
   dimensions, comparisons, author interpretation, and limitations.
4. Classify `available`, `not_reported`, or `insufficient_evidence`.
5. Return structured facts and exact page evidence to
   `$ssbr-canonical-characterizations`.

## Evidence Rules

- Use only the target canonical package.
- Every dimension or quantitative dispersion claim requires `PDF_PAGE:n`
  evidence.
- Do not derive particle sizes, counts, dispersion grades, or area fractions
  from an image in this version.
- Preserve which phase appears dark/light only when the source identifies it.
- Distinguish primary particle, aggregate, agglomerate, domain, and void.
- Unknown values remain `null`.

## Output

Produce the `tem` object in the canonical characterization contract, keeping
sample labels, units, preparation details, and comparisons source-faithful.

