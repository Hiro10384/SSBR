---
name: ssbr-canonical-mechanical
description: Create evidence-grounded, paper-level mechanical interpretations for accepted SSBR journal articles, theses, and patents. Use when extracting tensile, modulus, elongation, hardness, DMA, tan delta, Payne-effect, or filler-network evidence from a canonical package into mechanical.md.
---

# Canonical SSBR Mechanical Interpretation

Analyze one accepted canonical package, never a legacy `SSBR-xxx` sample.

## Workflow

1. Read `record.json` and the package-local `full_text.md`.
2. Read [domain-rules.md](references/domain-rules.md) completely.
3. Locate direct page-addressable evidence for static mechanical tests, DMA, and
   Payne/filler-network measurements.
4. Separate test conditions, reported values, comparisons, author explanations,
   and limitations. Preserve sample labels exactly.
5. Classify the result as `available`, `not_reported`, or
   `insufficient_evidence`.
6. Return structured facts and evidence rows to
   `$ssbr-canonical-characterizations`; do not write package files directly
   unless explicitly asked for only this domain.

## Evidence Rules

- Use only the target package. Never reuse old interpretation files as facts.
- Every quantitative claim requires a `PDF_PAGE:n` locator and source excerpt.
- Prefer tables and explicit prose over graph-only evidence.
- Do not digitize or estimate curves in this version.
- Do not convert missing data to zero or infer a rating from an uncited value.
- Distinguish tensile/tear/hardness, DMA temperature sweep, strain sweep, and
  Payne effect; do not merge their conditions.
- Recommendations must be bounded by the tested formulation and conditions.

## Output

Produce the `mechanical` object defined by the canonical characterization
contract. Keep unknown values as `null` and preserve DOI, units, temperatures,
strain, frequency, formulation labels, and comparison directions verbatim.

