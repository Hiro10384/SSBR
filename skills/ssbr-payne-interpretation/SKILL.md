---
name: ssbr-payne-interpretation
description: English-only skill for extracting Payne-effect and filler-network evidence from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/payne.md.
version: "3.0.0-en"
language: en
---

# SSBR English Payne-Effect Interpretation

## Role

Use this skill when an English SSBR paper reports Payne effect, strain-sweep modulus decay, filler network strength, or related dynamic mechanical evidence.

## Extract

Capture:

- initial storage modulus at low strain
- storage modulus at high strain
- delta G' or Payne-effect value
- strain range and frequency
- filler loading and filler type
- comparison across functionalization degrees
- author's interpretation of filler-filler and rubber-filler interactions

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/payne.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: payne
skill_used: ssbr-payne-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  payne_effect:
    value: null
    unit: "..."
    definition: "Delta G'|not reported"
    source: "..."
  strain_range:
    value: "not reported"
    source: "..."
  interpretation:
    value: "not reported"
    source: "..."
---
```

## Markdown Body

```markdown
# Payne-Effect Interpretation: SSBR-XXX

## Source Summary

## Reported Payne-Effect Data

| Property | Value | Condition | Source | Evidence Level |
|---|---:|---|---|---|

## Filler-Network Interpretation

Explain whether the paper indicates reduced filler-filler networking, improved filler dispersion, or stronger rubber-filler interaction.

## Missing Data

## Literature Source
```

## Rules

- Do not calculate delta G' unless both required modulus values are explicitly reported and the user asks for derived calculations.
- If the paper states only "Payne effect decreased", record it as qualitative evidence.

