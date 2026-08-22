---
name: ssbr-dsc-interpretation
description: English-only skill for extracting DSC and thermal transition information from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/dsc.md.
version: "3.0.0-en"
language: en
---

# SSBR English DSC Interpretation

## Role

Use this skill to generate `dsc.md` for the English SSBR knowledge base. Focus on DSC-derived thermal transitions and thermal interpretation relevant to SSBR functionalization and composites.

## Extract

Capture:

- glass transition temperature, Tg
- onset, midpoint, peak, or reported Tg definition
- heating/cooling rate
- atmosphere
- sample history if reported
- melting/crystallization if present
- comparison to unmodified SSBR or other functionalization degrees
- source figure/table/caption

Do not infer Tg from DMA unless the file explicitly says the value is DMA-derived. If Tg comes from DMA, record it in `dma.md` and mention in `dsc.md` only as cross-reference.

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/dsc.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: dsc
skill_used: ssbr-dsc-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  tg:
    value: null
    unit: "C"
    definition: "onset|midpoint|peak|not reported"
    source: "..."
  heating_rate:
    value: null
    unit: "C/min"
    source: "..."
  atmosphere:
    value: "not reported"
    source: "..."
  other_transitions:
    - transition: "not reported"
      value: null
      unit: "C"
      source: "..."
---
```

## Markdown Body

```markdown
# DSC Interpretation: SSBR-XXX

## Source Summary

## Reported Thermal Data

| Property | Value | Unit | Definition/Condition | Source | Evidence Level |
|---|---:|---|---|---|---|

## Thermal Interpretation

Explain how the reported Tg or transitions relate to SSBR microstructure, functionalization, chain mobility, wet grip, damping, or low-temperature performance.

## Comparison

Only compare samples when the paper reports comparable conditions.

## Missing Data

## Literature Source
```

## Rules

- Preserve degree symbol as `C` or `掳C` consistently with the source.
- Do not create Tg values from qualitative statements.
- If no DSC is reported, write `not reported` and explain which thermal evidence, if any, is available elsewhere.

