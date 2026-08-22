---
name: ssbr-stress-strain-interpretation
description: English-only skill for interpreting stress-strain curves and curve-derived mechanical behavior from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/stress_strain.md.
version: "3.0.0-en"
language: en
---

# SSBR English Stress-Strain Interpretation

## Role

Use this skill when an English SSBR paper contains stress-strain curves or curve-derived values. It complements `ssbr-mechanical-interpretation` with curve behavior and qualitative shape interpretation.

## Extract

Capture:

- source figure and subfigure
- curve labels corresponding to the sample
- tensile strength and elongation if printed or tabulated
- modulus trend
- strain hardening behavior
- toughness/area-under-curve only if reported or explicitly requested for digitization
- comparison to control curves

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/stress_strain.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: stress_strain
skill_used: ssbr-stress-strain-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

curve:
  source_figure: "not reported"
  sample_label: "not reported"
  digitized: false
  notes: "..."
---
```

## Markdown Body

```markdown
# Stress-Strain Interpretation: SSBR-XXX

## Curve Source

## Reported Or Readable Values

| Quantity | Value | Unit | Source | Evidence Level |
|---|---:|---|---|---|

## Curve-Shape Interpretation

Describe stiffness, extensibility, reinforcement, and failure behavior using the paper's own evidence.

## Comparison To Control Curves

## Missing Data

## Literature Source
```

## Rules

- Do not digitize curves silently.
- Do not infer exact numerical values from visual curves.
- If curve labels are ambiguous, state the ambiguity instead of choosing one.

