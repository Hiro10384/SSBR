---
name: ssbr-english-patent-synthesis
description: Generate an evidence-grounded English SSBR patent record from a Chinese or English patent PDF. Use for patent upload, scanned-PDF OCR, bibliographic extraction, claim/example/result analysis, and an English database summary with verifiable PDF-page citations.
---

# SSBR English Patent Synthesis

## Objective

Convert a patent PDF into a searchable, auditable English canonical record. Every technical limitation, formulation, process parameter, and quantified result must be traceable to a PDF page. Do not treat abstract language as experimental proof or broaden the claims.

## Workflow

1. Extract every page:

   `python scripts/extract_patent.py <patent.pdf> --output <workdir> --language-hint en --copy-source`

2. Inspect the command result and `extraction.json`:

   - `quality_status` must be `accepted`.
   - `unreadable_pages` must be empty.
   - OCR pages must retain the original PDF page number.
   - The publication number must agree with the source file and first page.

3. Generate the bilingual fact bundle and English canonical summary:

   `python scripts/summarize_patent.py <patent.pdf> --output <workdir> --visible-id Patent-001 --language-hint en`

4. Read `references/schema.md` and review `facts.json`, `summary_en.md`, and `summary_zh.md`.

5. Validate the English summary:

   `python scripts/validate_summary.py <workdir>/summary_en.md --locale en --page-count <N> --visible-id Patent-001`

6. Commit only after extraction, fact, bilingual-parity, and Markdown gates all pass.

## Evidence rules

- Use exactly `[PDF p.N]`; N is the PDF-file page number, not a printed page number.
- Summarize each independent claim separately with its required limitations.
- Never promote a dependent-claim limitation into a requirement of the broadest independent claim.
- Identify examples, comparative examples, and table results by page.
- Preserve numbers, ranges, signs, percentages, units, sample names, and formulation codes.
- Do not guess uncertain OCR characters. Mark them as not reliably extracted and inspect the page image.
- Leave missing application data, dates, parties, classifications, or results empty.

## English writing rules

- Write user-facing narrative in clear technical English.
- Preserve publication/application numbers, chemical formulae, SMILES, sample names, units, and necessary abbreviations.
- Clearly distinguish “the patent states,” “the claim requires,” and “the example reports.”
- Do not offer validity, infringement, or freedom-to-operate conclusions. This skill is for technical evidence synthesis.

## Outputs

- `source.pdf`
- `extraction.json`
- `full_text.md`
- `facts.json`
- `summary.md` (same as the Chinese canonical summary)
- `summary_zh.md`
- `summary_en.md`
- `validation.json`

## Stop conditions

Stop formal ingestion and report the issue when:

- a page remains unreadable after OCR;
- the publication number or title cannot be established;
- no independent claim has reachable evidence;
- a quantified conclusion lacks a page citation;
- Chinese and English numbers, units, result direction, or scope differ;
- a summary contains placeholders, internal prompts, or unsupported inference.
