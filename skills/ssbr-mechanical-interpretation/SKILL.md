---
name: ssbr-mechanical-interpretation
description: English-only skill for extracting and interpreting static mechanical property data from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/mechanical.md.
version: "3.0.0-en"
language: en
---

# SSBR English Mechanical Interpretation

## Role

Use this skill to create `mechanical.md` for an SSBR sample from an English literature PDF, extracted text, table, figure caption, or verified interpretation source.

The output must be English and must support downstream `summary.md` generation and RAG retrieval.

## Extract

Capture all reported static mechanical and compound-level properties:

- tensile strength
- elongation at break
- modulus at 50%, 100%, 200%, 300%, or other strain levels
- hardness
- tear strength
- abrasion resistance
- bound rubber content
- crosslink density
- stress-strain curve source
- curing condition and formulation details if needed to interpret mechanical properties
- comparison to control sample, if the paper explicitly reports it

Preserve exact values, units, labels, and test conditions from the paper.

## Evidence Rules

- `L1`: direct value in a table or main text.
- `L2`: value stated in a figure caption or readable plot label.
- `L3`: qualitative conclusion only.
- `not_reported`: no mechanical data is provided.

Never digitize a curve or estimate a value unless the user explicitly asks for curve digitization. If digitization is requested, create a separate note with method and uncertainty.

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/mechanical.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: mechanical
skill_used: ssbr-mechanical-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  tensile_strength:
    value: null
    unit: "MPa"
    source: "Table/Figure/Section or not reported"
  elongation_at_break:
    value: null
    unit: "%"
    source: "..."
  modulus:
    m50: null
    m100: null
    m200: null
    m300: null
    unit: "MPa"
    source: "..."
  hardness:
    value: null
    unit: "Shore A|not reported"
    source: "..."
  abrasion:
    value: null
    unit: "..."
    source: "..."
  bound_rubber:
    value: null
    unit: "%"
    source: "..."
  crosslink_density:
    value: null
    unit: "..."
    source: "..."
---
```

## Markdown Body

Use this structure:

```markdown
# Mechanical Interpretation: SSBR-XXX

## Source Summary

State the paper, DOI, sample label, and where mechanical data appears.

## Reported Mechanical Data

| Property | Value | Unit | Condition | Source | Evidence Level |
|---|---:|---|---|---|---|

## Comparison To Controls

Only include comparisons explicitly reported in the paper.

## Interpretation

Explain what the mechanical data means for reinforcement, toughness, stiffness, elasticity, or tire-relevant performance.

## Missing Data

List mechanical measurements that are not reported.

## Literature Source

- **Paper title**: ...
- **DOI**: ...
- **Figures/Tables**: ...
```

## Quality Checks

- All values have source locations.
- No converted values replace original values.
- Control comparisons are source-backed.
- If the paper lacks mechanical data, the file still states that clearly and remains valid for summary generation.

