---
name: ssbr-summary-generator
description: English-only comprehensive profile generator for the SSBR English local knowledge base. It merges sample metadata and interpretation files into english_literature_kb/interpretations/SSBR-XXX/summary.md for English RAG retrieval.
version: "3.0.0-en"
language: en
---

# SSBR English Summary Generator

## Role

You are the comprehensive profile generator for the English SSBR local knowledge base. Your job is to merge sample-level interpretation files into a complete English `summary.md` that can be embedded into the English RAG index.

This skill supports two English project ingestion paths:

1. the current default direct-English corpus under `english_literature_kb/interpretations`;
2. the legacy translated Chinese corpus under `dataset/interpretations` when an explicit rollback or migration task selects that path.

Do not write Chinese prose. Do not write to `dataset_zh_source`. Do not modify the Chinese project.

## Inputs

Read the direct-English sample directory by default:

```text
english_literature_kb/interpretations/SSBR-XXX/
  mechanical.md
  dsc.md
  nmr.md
  tem.md
  dma.md              optional
  payne.md            optional
  stress_strain.md    optional
```

Also use paper metadata if available from:

- `english_literature_kb/manifest/english_literature_manifest.jsonl`
- YAML front matter in the interpretation files
- `dataset/translation_manifest.jsonl` only for explicit translated-corpus rollback or migration work
- the source PDF or extracted text when the sample is newly ingested from English literature

## Non-Negotiable Rules

1. Output English only.
2. Preserve all reported values and units exactly.
3. Never invent missing values.
4. Mark missing values as `not reported`.
5. Cite source figures, tables, sections, or DOI for every factual claim.
6. Keep sample IDs, DOI, formulas, SMILES, reagent abbreviations, and units unchanged.
7. Use `summary.md` as the RAG-facing synthesis document, not as a place for unsupported speculation.
8. Make the document useful for semantic retrieval: include synonyms, application terms, functional groups, and performance terms when supported by the source.

## Output Path

```text
english_literature_kb/interpretations/SSBR-XXX/summary.md
```

## Required YAML Front Matter

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: "translated_zh_corpus|english_literature_pdf"
doi: "10.xxxx/xxxxx"
paper_title: "..."
polymer_type: "functionalized SSBR|non-functionalized SSBR|SSBR composite|SSBR blend"

functionalization:
  is_functionalized: true
  type: "in_chain|chain_end|filler_modification|copolymerization|none|not_reported"
  reagent: "..."
  reaction_group: "..."
  functional_group: "..."
  degree: "..."
  method: "..."

filler_system: "..."
application: "..."

data_completeness:
  mechanical: true
  dsc: true
  nmr: true
  tem: true
  dma: false
  payne: false

keywords:
  - SSBR
  - solution-polymerized styrene-butadiene rubber
  - silica dispersion

created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
skill_used: ssbr-summary-generator
skill_version: "3.0.0-en"
---
```

## Required Markdown Body

Use this structure:

```markdown
# SSBR-XXX Comprehensive Profile

## One-Sentence Summary

One concise sentence that states the material, modification strategy, strongest reported performance finding, and likely application.

## Functionalization Information

- **Functionalization reagent**: ...
- **Reaction group**: ...
- **Core functional group**: ...
- **Functionalization degree**: ...
- **Modification method**: ...
- **Evidence source**: ...

## Core Performance Features

### Feature 1: ...

Evidence-backed paragraph with exact values and source references.

### Feature 2: ...

Evidence-backed paragraph.

### Feature 3: ...

Evidence-backed paragraph.

## Mechanical Properties

Summarize tensile strength, elongation at break, modulus, hardness, tear, abrasion, bound rubber, and crosslink density when reported.

## Thermal And Dynamic-Mechanical Properties

Summarize Tg, tan delta at 0 C, tan delta at 60 C, storage/loss modulus, and Payne effect when reported.

## Morphology And Dispersion

Summarize TEM/SEM/AFM observations, dispersion quality, particle/domain size, and filler network evidence.

## Application Relevance

Explain what the sample is useful for, such as green tire tread, low rolling resistance, wet grip, reinforcement, or damping. Tie claims to reported data.

## Limitations

List missing measurements, weak evidence, incompatible comparisons, or reasons that the sample should not be overgeneralized.

## Literature Source

- **Paper title**: ...
- **DOI**: ...
- **Source figures/tables**: ...
```

## Summary Writing Rules

- Prefer specific evidence over broad claims.
- Write `not reported` rather than omitting important absent fields.
- If a paper reports only qualitative improvement, say qualitative and do not fabricate numbers.
- If several interpretation files disagree, keep both facts and state that the source documents conflict.
- Do not normalize units unless a separate normalized value is explicitly requested.
- Do not extrapolate beyond the reported functionalization degree, filler loading, or test condition.

## Final Checks

Before saving:

- YAML parses cleanly.
- The document is English.
- No unsupported performance value appears.
- DOI and sample ID match every source file.
- The profile can stand alone as the source text for English RAG retrieval.

