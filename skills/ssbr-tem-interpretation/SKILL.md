---
name: ssbr-tem-interpretation
description: English-only skill for interpreting TEM, SEM, AFM, optical, or morphology evidence from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/tem.md.
version: "3.0.0-en"
language: en
---

# SSBR English Morphology Interpretation

## Role

Use this skill to create `tem.md` for the English SSBR knowledge base. Despite the historical file name, the file may cover TEM, SEM, AFM, optical microscopy, or other morphology evidence.

## Extract

Capture:

- characterization method: TEM, SEM, AFM, etc.
- figure number and subfigure
- filler or phase dispersion quality
- aggregate size, domain size, interparticle spacing if reported
- qualitative dispersion comparison across samples
- morphology-performance connection stated by the paper
- scale bar if reported

Never estimate particle size visually unless the user explicitly requests image measurement.

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/tem.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: tem
skill_used: ssbr-tem-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  methods:
    - "not reported"
  dispersion_quality: "not reported"
  morphology:
    description: "not reported"
    source: "..."
  domain_size:
    value: null
    range: null
    unit: "nm"
    source: "..."
  scale_bar: "not reported"
---
```

## Markdown Body

```markdown
# Morphology Interpretation: SSBR-XXX

## Source Summary

## Reported Morphology Evidence

| Method | Observation | Quantitative Value | Source | Evidence Level |
|---|---|---|---|---|

## Dispersion Assessment

Explain whether the paper reports improved silica/filler dispersion, smaller aggregates, better phase continuity, or stronger interfacial morphology.

## Structure-Property Relationship

Connect morphology only to properties that the paper actually discusses.

## Missing Data

## Literature Source
```

## Rules

- Keep qualitative observations tied to source figures.
- Distinguish author's interpretation from your own cautious summary.
- Write `not reported` when no morphology image or description is available.

