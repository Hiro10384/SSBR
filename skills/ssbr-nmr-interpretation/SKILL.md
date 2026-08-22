---
name: ssbr-nmr-interpretation
description: English-only skill for interpreting NMR, FTIR, GPC, titration, extraction, or other structural verification evidence from English SSBR literature PDFs and writing english_literature_kb/interpretations/SSBR-XXX/nmr.md.
version: "3.0.0-en"
language: en
---

# SSBR English NMR And Chemical-Structure Interpretation

## Role

Use this skill to write `nmr.md` for a sample in the English SSBR local knowledge base. The file records structural verification of SSBR functionalization.

Although the historical file name is `nmr.md`, this English skill may also document FTIR, GPC, titration, extraction, elemental analysis, or other chemistry evidence when NMR is absent. Clearly label the actual method.

## Extract

Capture:

- NMR method: `1H NMR`, `13C NMR`, `29Si NMR`, etc.
- functionalization degree and calculation basis
- characteristic chemical shifts
- disappearance/appearance of functional-group peaks
- vinyl/styrene content when reported
- reagent, reaction group, grafted functional group
- GPC/Mn/Mw/PDI if used to verify polymer structure
- FTIR or extraction evidence when NMR is not reported
- figure/table/section source

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/nmr.md
```

## YAML Template

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: nmr
skill_used: ssbr-nmr-interpretation
skill_version: "3.0.0-en"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"

data:
  characterization_methods:
    - "not reported"
  functionalization_degree:
    value: null
    unit: "not reported"
    basis: "not reported"
    source: "..."
  characteristic_peaks:
    - method: "not reported"
      signal: "not reported"
      assignment: "not reported"
      source: "..."
  molecular_weight:
    mn: null
    mw: null
    pdi: null
    unit: "g/mol"
    source: "..."
---
```

## Markdown Body

```markdown
# NMR And Structural Interpretation: SSBR-XXX

## Source Summary

## Functionalization Verification

Describe the evidence that confirms or fails to confirm functionalization.

## Reported Structural Data

| Method | Signal/Value | Assignment | Source | Evidence Level |
|---|---|---|---|---|

## Functionalization Degree

State the exact reported value, unit, basis, and calculation statement if provided.

## Limitations

## Literature Source
```

## Rules

- Do not convert mol% to wt% unless the paper reports both or the user requests a separate normalized field.
- Do not invent SMILES or peak assignments.
- If the paper does not include NMR, state which alternative structural evidence is reported.

