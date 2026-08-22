# Journal DOI and Legacy Mismatch Repair Plan

## Scope

Repair only the journal-library evidence affected by:

1. the missing DOI and stale localized summaries for `Journal-067`; and
2. legacy sample aliases whose DOI does not match the canonical paper to which the alias was attached.

Chinese and English summaries must be produced from the same verified PDF evidence. Existing IDs, unrelated packages, UI behavior, and non-journal libraries must remain unchanged.

## Audit conclusions to enforce

- Sixteen mismatched alias rows do not mean sixteen missing papers.
- `SSBR-018` and `SSBR-021` share one DOI, so the rows contain fifteen unique legacy DOI strings.
- Three DOI strings already exist in the canonical library.
- Five additional strings are invalid historical spellings or metadata mistakes whose real papers already exist as `Journal-034`, `Journal-040`, `Journal-047`, `Journal-048`, and `Journal-049`.
- Only seven unique, resolvable papers are candidates for addition. Each candidate must still pass DOI, title, PDF hash, full-text, and duplicate-title checks.

## Implementation

### 1. Repair Journal-067 in place

- Preserve `Journal-067`, `source.pdf`, and its source SHA-256.
- Re-extract authoritative metadata from the existing PDF and verify it against the publisher record.
- Set DOI to `10.3390/polym13050698`.
- Regenerate the Chinese and English summaries from the same page-addressable full text.
- Publish the repaired package transactionally and update registry metadata.
- Rebuild the active index generation so record metadata and evidence remain consistent.

### 2. Resolve the seven candidate papers

- Prefer an existing local PDF only after verifying the embedded title/DOI and first-page identity.
- Download only from an official or openly accessible source when no verified local copy exists.
- Record source URL, source SHA-256, title, DOI, authors, journal, year, and page count before ingestion.
- Reject HTML masquerading as PDF, truncated files, duplicate hashes, duplicate DOI, and normalized-title duplicates.

### 3. Generate bilingual canonical packages

- Run each verified PDF through the current journal summarization pipeline.
- Require a complete Chinese summary and a complete English summary with identical evidence coverage.
- Preserve DOI, numbers, units, page locators, formulae, and other stable tokens across languages.
- Require zero Chinese display text in the English summary and adequate Chinese narrative in the Chinese summary.
- Commit through the canonical transaction path, allocating the next `Journal-NNN` IDs.

### 4. Publish and verify

- Rebuild or increment the canonical lexical, field, evidence, and vector indexes through the existing generation mechanism.
- Run package audit for every repaired or added package.
- Re-audit all journal records for unique source hashes, unique DOI values, normalized-title duplicates, source-PDF hash agreement, and PDF/title/DOI alignment.
- Run targeted ingestion tests, the full automated test suite, and Chinese/English HTTP smoke tests.
- Confirm active journal document counts and return the exact IDs assigned to all new papers.

## Historical mismatch rule

Legacy aliases are lookup history, not scientific identity. A legacy interpretation directory may be linked to a canonical ID only when its DOI/title identify the same paper. Mismatched legacy detail files remain excluded from the canonical package and index; they must not be copied under the wrongly linked formal record.
