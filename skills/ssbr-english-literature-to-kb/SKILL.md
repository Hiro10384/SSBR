---
name: ssbr-english-literature-to-kb
description: English-only end-to-end skill for reading English SSBR literature PDFs and generating the standalone English local knowledge base under english_literature_kb/interpretations, including mechanical, DSC, NMR/chemical, TEM/morphology, dynamic-mechanical/Payne interpretation files, summary.md, traceability manifests, and English vector-cache rebuild instructions.
version: "1.0.0-en"
language: en
---

# SSBR English Literature-To-Knowledge-Base Skill

## Purpose

Use this skill when the user wants the English SSBR project to ingest an English academic paper PDF directly and turn it into the English local knowledge base.

This skill is independent from the Chinese corpus translation route. It does not require Chinese source files, does not write to `dataset_zh_source`, and does not overwrite the Chinese project's database. It creates or updates English files inside the English project only:

```text
english_literature_kb/interpretations/SSBR-XXX/
  mechanical.md
  dsc.md
  nmr.md
  tem.md
  summary.md
english_literature_kb/manifest/english_literature_manifest.jsonl
english_literature_kb/chroma_db_en
```

The generated English `summary.md` remains the only document type embedded into the English RAG vector index, preserving the current SSBR RAG behavior.

## Non-Negotiable Rules

1. Work only inside the English project folder.
2. Read the English PDF or its extracted text directly. Do not derive new samples from the Chinese translated corpus for this workflow.
3. Never invent values, units, reagent names, figures, DOI, or sample IDs.
4. Preserve all reported numeric values and units exactly as the paper reports them unless the user explicitly requests a separate normalized field.
5. If a value is absent, write `not reported`; do not infer it from related plots, captions, or domain expectations.
6. Create one SSBR sample directory per distinct material/sample/formulation in the paper.
7. Preserve source traceability in every file: paper title, DOI, figure/table/section source, and whether evidence came from the main paper or SI.
8. Output English Markdown and English YAML values. Keep sample IDs, DOI, formulas, chemical names, SMILES, units, and reagent abbreviations exactly.
9. Do not rebuild the Chinese or translated-corpus vector database; rebuild only `english_literature_kb/chroma_db_en` with collection `ssbr_direct_english_summaries`.
10. Do not degrade existing translated-corpus functionality. This skill adds a direct English-PDF ingestion path alongside the existing translation path.

## End-To-End Workflow

### Step 1. Register the paper

Collect paper-level metadata:

- title
- authors
- journal
- year
- DOI
- whether SI is available
- PDF path
- target application, for example green tire tread, damping, reinforcement, wet grip, rolling resistance
- whether the paper actually studies SSBR or SSBR-containing compounds
- whether the relevant modification is in-chain functionalization, chain-end functionalization, filler modification, blend/copolymer effect, or non-functionalized control

If the paper does not contain SSBR-relevant experimental data, stop and write a short rejection note instead of creating samples.

### Step 2. Split the paper into sample-level records

Create one sample record for each distinct material that should be independently searchable. Typical split keys:

- different functionalization reagent
- different functional group
- different functionalization degree
- different filler or coupling strategy
- different SSBR microstructure when it is central to the paper
- control sample only if it is necessary for interpreting functionalized samples

Assign the next available ID using `scripts/init_new_sample.py` if it fits the current project workflow. Otherwise create a new directory manually using the next unused `SSBR-XXX` number and record the decision in `english_literature_kb/manifest/english_literature_manifest.jsonl`.

### Step 3. Extract paper data without normalization

For each sample, extract:

- SSBR base polymer: styrene content, vinyl content, Mn/Mw/PDI, commercial grade if reported
- functionalization: reagent, reaction group, exposed functional group, degree, method, chemistry route
- filler system: silica, carbon black, hybrid filler, filler loading, coupling agent
- curing/compound formulation if reported
- mechanical properties: tensile strength, elongation at break, modulus, hardness, tear, abrasion, bound rubber, crosslink density
- thermal properties: Tg and DSC conditions
- NMR/FTIR/GPC or other structural verification
- morphology: TEM/SEM/AFM images, dispersion quality, domain size, aggregates
- DMA/Payne: tan delta at 0 C and 60 C, storage/loss modulus, Payne effect, strain sweep conditions
- source locations: exact figure/table/section/caption for every extracted fact

Use the specialized English SSBR skills for each interpretation file:

- `ssbr-mechanical-interpretation`
- `ssbr-dsc-interpretation`
- `ssbr-nmr-interpretation`
- `ssbr-tem-interpretation`
- `ssbr-dma-interpretation`
- `ssbr-payne-interpretation`
- `ssbr-stress-strain-interpretation`
- `ssbr-summary-generator`

### Step 4. Write interpretation files

For every created sample, write the following English files under:

```text
english_literature_kb/interpretations/SSBR-XXX/
```

Required files:

- `mechanical.md`
- `dsc.md`
- `nmr.md`
- `tem.md`
- `summary.md`

Optional but recommended files when data exists:

- `dma.md`
- `payne.md`
- `stress_strain.md`

Each file must include YAML front matter with at least:

```yaml
---
sample_id: SSBR-XXX
language: en
source_type: english_literature_pdf
paper_title: "..."
doi: "..."
interpretation_type: "mechanical|dsc|nmr|tem|dma|payne|summary"
skill_used: "..."
skill_version: "..."
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
evidence_level: "L1|L2|L3|not_reported"
---
```

Evidence levels:

- `L1`: direct paper table/body value
- `L2`: figure/caption value stated in the paper
- `L3`: qualitative statement or visual observation
- `not_reported`: the paper does not provide the data

### Step 5. Generate the English summary

Use `ssbr-summary-generator` after the individual interpretation files are written. The summary must be in English and optimized for RAG retrieval.

The summary must include:

- one-sentence summary
- functionalization information
- core performance features
- application relevance
- evidence-backed limitations
- source traceability
- search keywords

The summary must not contain Chinese prose except fixed proper nouns already present in the source.

### Step 6. Update the manifest

Append one JSON line per sample to:

```text
english_literature_kb/manifest/english_literature_manifest.jsonl
```

Recommended fields:

```json
{
  "sample_id": "SSBR-XXX",
  "source_type": "english_literature_pdf",
  "pdf_path": "literature/...",
  "paper_title": "...",
  "doi": "...",
  "sample_label_in_paper": "...",
  "target_dir": "english_literature_kb/interpretations/SSBR-XXX",
  "files_created": ["mechanical.md", "dsc.md", "nmr.md", "tem.md", "summary.md"],
  "created_at": "YYYY-MM-DDTHH:MM:SS",
  "status": "complete|partial|rejected",
  "notes": "..."
}
```

### Step 7. Verify and rebuild English RAG

Run:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\verify_english_corpus.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
```

Expected runtime:

- vector DB path: `english_literature_kb/chroma_db_en`
- collection: `ssbr_direct_english_summaries`
- indexed source: English `english_literature_kb/interpretations/*/summary.md`

## Output Quality Checklist

Before finishing, verify:

- Every sample directory has `summary.md`.
- `summary.md` is English and has no large Chinese text residue.
- Every numeric value has a source reference.
- Missing data is marked `not reported`.
- DOI and sample ID are consistent across all files.
- The manifest has one line per newly created sample.
- The English vector cache was rebuilt without touching the Chinese cache.

## When To Stop Instead Of Ingesting

Stop and report a reason if:

- the PDF cannot be read;
- the paper is not SSBR-relevant;
- the paper has no original experimental data;
- no sample-level material can be identified;
- the requested task would require writing into the Chinese project.

Do not create placeholder knowledge-base files for rejected papers unless the user explicitly asks for a rejection log.

