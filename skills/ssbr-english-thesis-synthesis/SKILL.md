---
name: ssbr-english-thesis-synthesis
description: Extract traceable SSBR-relevant knowledge from English master's or doctoral thesis PDFs and build a separate Thesis knowledge base. Use for English dissertations, long PDF theses, chapter-level experimental systems, multi-formulation tire-rubber studies, SSBR/silica/filler/dynamic-mechanical evidence, page-cited synthesis, duplicate detection, validation, and vector-cache preparation without writing into the journal-literature sample KB.
---

# SSBR English Thesis Synthesis

## Purpose

Turn English thesis PDFs into a standalone, searchable, traceable thesis knowledge base. Do not write thesis records into the journal/sample corpus under `dataset/interpretations/` or `english_literature_kb/interpretations/`. Write every thesis archive under:

```text
Thesis/{thesis_id}/
├── source.json
├── extracted_text.md
├── evidence.md
└── summary.md
```

`source.json` and `extracted_text.md` are created by scripts. `summary.md` must follow this skill and `references/schema.md`.

## Boundaries

- Treat a thesis as the top-level entity and its experimental chapters/systems as second-level entities.
- Do not compress all formulations from a thesis into one SSBR sample.
- DOI is optional and usually absent; prioritize author, institution, degree, department/discipline, advisor/supervisor, and year.
- Do not use the journal sample `ssbr-summary-generator` or Excel A-W workflow.
- Do not overwrite or reuse `dataset/interpretations/{sample_id}` or `english_literature_kb/interpretations/{sample_id}`.
- Place `Thesis` at the project root, beside `english_literature_kb` and `dataset`.
- Use a separate Chroma collection for thesis vectors: `ssbr_theses`.

## Workflow

### 1. Extract And Deduplicate

For one PDF:

```powershell
.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/extract_thesis.py `
  --pdf "<thesis.pdf>" `
  --output-root "Thesis"
```

For a directory:

```powershell
.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/batch_extract.py `
  --input-dir "<PDF directory>" --output-root "Thesis"
```

Read the JSON output. If `duplicate_of` is non-empty, reuse the existing archive unless the user explicitly requests a duplicate record. If `quality_status` is `needs_ocr`, stop summarization for that thesis and report that OCR is required.

### 2. Prepare Evidence

Select page-tagged excerpts before calling the LLM:

```powershell
.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/prepare_evidence.py `
  "Thesis/{thesis_id}"
```

Inspect `evidence.md` enough to confirm it includes the title/front matter, abstract, table of contents or chapter headings, at least one relevant experimental/result page, and conclusions. Key values must be verified from body text, tables, figure captions, or clearly readable plot annotations, not only from the abstract.

### 3. Locate Thesis Structure

Prefer searching these headings and terms:

- Metadata: `title page`, `author`, `degree`, `doctoral`, `master`, `supervisor`, `advisor`, `university`, `department`, `faculty`, `year`.
- Structure: `Abstract`, `Table of contents`, `Introduction`, `Experimental`, `Materials and methods`, `Results and discussion`, `Conclusions`, `Recommendations`.
- SSBR relevance: `SSBR`, `solution styrene-butadiene rubber`, `S-SBR`, `styrene-butadiene rubber`, `tire tread`, `silica`, `carbon black`, `functionalized`, `silane`, `coupling agent`.
- Characterization and performance: `NMR`, `FTIR`, `GPC`, `DSC`, `DMA`, `TEM`, `SEM`, `Payne`, `tan delta`, `rolling resistance`, `wet grip`, `tensile strength`, `elongation at break`, `modulus`.

Read the abstract, contents, conclusion, then return to relevant experimental chapters to verify conditions and values.

### 4. Split Research Systems

Create `research_systems` by chapter and research variable:

- Use stable IDs such as `SYS-01`.
- Keep controls, variables, formulation ranges, and representative samples inside the matching system.
- Record functionalization type, reagent, degree, and mechanism only when explicitly supported.
- Split independent synthesis routes, filler systems, rubber blends, or application chapters into separate systems.

### 5. Evidence Rules

Evidence levels:

1. `L1`: explicit value from a table or body text.
2. `L2`: value or conclusion stated in body text, figure caption, or thesis discussion.
3. `L3`: readable plot annotation or cautious visual/interval estimate.
4. `L4`: qualitative author discussion.

Every key conclusion and value must cite PDF page order, for example `(PDF p.42, Table 3.2, L1, reported)`. Use `PDF_PAGE` from `extracted_text.md`; do not mix printed page numbers with PDF sequence numbers.

Use:

- `reported` for direct thesis claims.
- `derived` for calculations from reported values; include the formula or calculation basis.
- `inferred` only for the summarizer's cautious reasoning, never as an author claim.

Never invent missing values, units, reagents, sample labels, or precision.

### 6. Generate Summary

```powershell
.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/summarize_thesis.py `
  "Thesis/{thesis_id}"
```

The summary must cover:

- thesis metadata and research scope;
- thesis-level problem, novelty, and overall conclusions;
- materials, variables, key results, and mechanisms for each research system;
- structure-process-property knowledge useful for SSBR recommendation;
- limitations, applicability boundaries, and missing data;
- searchable keywords and synonyms.

### 7. Validate And Audit

```powershell
.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/validate_summary.py `
  "Thesis/{thesis_id}/summary.md"

.\.venv\Scripts\python.exe -X utf8 skills/ssbr-english-thesis-synthesis/scripts/audit_thesis_kb.py `
  --root "Thesis"
```

Only report a thesis as complete after validation passes. Validation confirms structure and citations; spot-check at least three cited PDF pages when quality matters.

## Completion Criteria

- No files in the journal/sample knowledge bases are overwritten.
- `source.json` includes SHA-256, page count, text quality, original PDF path, and duplicate status.
- `summary.md` has parseable YAML with `knowledge_base: thesis` and `language: en`.
- Each thesis has at least one evidence-backed research system, or it explicitly states that SSBR relevance is insufficient.
- Key data and conclusions include PDF page citations and evidence levels.
- Audit creates `Thesis/INDEX.md` and `Thesis/catalog.json`.
- Thesis vectors are built in a separate Chroma path and collection, then the QA system can retrieve at least one `THESIS-*` source for a thesis-specific question.
