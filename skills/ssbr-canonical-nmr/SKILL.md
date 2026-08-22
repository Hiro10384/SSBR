---
name: ssbr-canonical-nmr
description: Create evidence-grounded, paper-level NMR interpretations for accepted SSBR journal articles, theses, and patents. Use when extracting NMR method, chemical-shift, microstructure, composition, functionalization, relaxation, or crosslink evidence from a canonical package into nmr.md.
---

# Canonical SSBR NMR Interpretation

Analyze one accepted canonical package, never a legacy sample folder.

## Workflow

1. Read `record.json` and the complete package-local `full_text.md`.
2. Read [domain-rules.md](references/domain-rules.md) completely.
3. Separate spectroscopy, quantitative composition, relaxation/crosslink NMR,
   comparisons, author assignments, and limitations.
4. Classify `available`, `not_reported`, or `insufficient_evidence`.
5. Return structured facts and exact page evidence to
   `$ssbr-canonical-characterizations`.

## Evidence Rules

- Use only the target package.
- Every chemical shift, integral, composition, or calculated degree requires
  `PDF_PAGE:n` evidence.
- Preserve nucleus, solvent, frequency, temperature, referencing standard,
  units, and calculation basis when present.
- Never invent a peak assignment, integration, or functionalization degree.
- A method mention without interpretable results is
  `insufficient_evidence`, not `available`.
- Keep spectroscopic NMR distinct from low-field relaxation/crosslink-density
  NMR.

## Output

Produce the `nmr` object in the canonical characterization contract. Unknown
values remain `null`; preserve all stable chemical tokens and sample labels.

