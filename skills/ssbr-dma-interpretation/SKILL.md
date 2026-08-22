---
name: ssbr-dma-interpretation
description: English-only skill for extracting dynamic mechanical analysis data from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/dma.md.
version: "3.0.0-en"
language: en
---

# SSBR English DMA Interpretation

## Role

Use this skill when an English SSBR paper reports DMA, dynamic mechanical spectra, tan delta, storage modulus, loss modulus, or tire-relevant dynamic indicators.

## Extract

Capture:

- tan delta at 0 C, or the temperature used as wet-grip proxy
- tan delta at 60 C, or the temperature used as rolling-resistance proxy
- Tg from tan delta peak if explicitly reported
- storage modulus and loss modulus
- temperature sweep and frequency
- strain amplitude
- comparison to controls
- source figures/tables

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/dma.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: dma
skill_used: ssbr-dma-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  tan_delta_0c:
    value: null
    source: "..."
  tan_delta_60c:
    value: null
    source: "..."
  tg_from_dma:
    value: null
    unit: "C"
    source: "..."
  storage_modulus:
    value: null
    unit: "..."
    condition: "not reported"
    source: "..."
  loss_modulus:
    value: null
    unit: "..."
    condition: "not reported"
    source: "..."
---
```

## Markdown Body

```markdown
# DMA Interpretation: SSBR-XXX

## Source Summary

## Reported DMA Data

| Property | Value | Condition | Source | Evidence Level |
|---|---:|---|---|---|

## Tire-Relevant Interpretation

Explain wet-grip and rolling-resistance implications only when the paper or standard SSBR interpretation supports them.

## Missing Data

## Literature Source
```

## Rules

- Higher tan delta near 0 C is commonly interpreted as favorable for wet grip.
- Lower tan delta near 60 C is commonly interpreted as favorable for lower rolling resistance.
- State these as proxy interpretations, not direct tire-test results, unless tire tests are reported.

