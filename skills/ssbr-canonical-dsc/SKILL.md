---
name: ssbr-canonical-dsc
description: Create evidence-grounded, paper-level DSC interpretations for accepted SSBR journal articles, theses, and patents. Use when extracting DSC method, glass-transition, melting, crystallization, cure, or thermal-transition evidence from a canonical package into dsc.md.
---

# Canonical SSBR DSC Interpretation

Analyze one accepted canonical package, never a legacy sample folder.

## Workflow

1. Read `record.json`, then the complete package-local `full_text.md`.
2. Read [domain-rules.md](references/domain-rules.md) completely.
3. Identify DSC/thermal-analysis method evidence, explicit transitions, sample
   labels, conditions, comparisons, author interpretation, and limitations.
4. Classify `available`, `not_reported`, or `insufficient_evidence`.
5. Return structured facts and page-addressable evidence to
   `$ssbr-canonical-characterizations`.

## Evidence Rules

- Use only the target canonical package.
- Every value requires a source excerpt and `PDF_PAGE:n`.
- Keep DSC Tg distinct from DMA tan-delta peak Tg and other methods.
- Never estimate onset, midpoint, endpoint, delta Cp, enthalpy, or scan rate
  from a figure.
- Preserve heating/cooling cycle, atmosphere, scan rate, temperature range, and
  sample conditioning when reported.
- Unknown values remain `null`.

## Output

Produce the `dsc` object in the canonical characterization contract. Preserve
stable numbers, units, sample labels, DOI, and comparison direction exactly.

