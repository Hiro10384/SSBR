---
name: ssbr-canonical-characterizations
description: Orchestrate and validate bilingual mechanical, DSC, NMR, and TEM derived documents for accepted canonical SSBR journal, thesis, and patent packages. Use when creating, auditing, publishing, or indexing the complete twelve-file characterization bundle behind summary.md.
---

# Canonical SSBR Characterization Bundle

Create one complete, evidence-grounded bilingual bundle for one accepted
canonical package.

## Required Inputs

- package-local `record.json`;
- package-local page-addressable `full_text.md`;
- localized `summary_zh.md` and `summary_en.md` for identity/background only;
- package-local `source.pdf` hash.

Read [output-contract.md](references/output-contract.md) and
[library-rules.md](references/library-rules.md) completely before generating.

## Workflow

1. Verify that record identity and source/full-text hashes match the package.
2. Invoke, in order:
   - `$ssbr-canonical-mechanical`
   - `$ssbr-canonical-dsc`
   - `$ssbr-canonical-nmr`
   - `$ssbr-canonical-tem`
3. Give every domain only evidence from this package.
4. Validate returned claims against candidate excerpts and page locators.
5. Render Chinese `domain.md` and byte-identical `domain_zh.md`.
6. Render structurally equivalent `domain_en.md`; preserve stable tokens and
   require zero CJK.
7. Run `scripts/validate_bundle.py PACKAGE_DIR`.
8. Publish only after all twelve files pass. Update `record.json` assets and the
   separate derived index as one controlled workflow.

## Failure Behavior

- If no test is reported, create a `not_reported` placeholder.
- If a test is mentioned but reliable text evidence is insufficient, create an
  `insufficient_evidence` placeholder.
- If generation or validation fails, do not publish partial output.
- Never weaken the existing summary/full-text audit or primary index.
- Secondary index failure is fail-open for Q&A and separately retryable; it
  must not corrupt the primary index or remove a committed document.

## Batch Use

Run one rich pilot package first. Only after its evidence, bilingual parity,
and quality gate pass may the same versioned pipeline process the remaining
packages. Batch generation must be resumable by input and Skill-version hash.

