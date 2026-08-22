# Output Contract

Each domain has:

- `domain.md`: Chinese canonical compatibility file;
- `domain_zh.md`: byte-identical Chinese localized file;
- `domain_en.md`: English localized file with no CJK.

Required front matter:

`schema_version`, `visible_id`, `internal_id`, `library`, `document_type`,
`interpretation_type`, `locale`, `availability`, `evidence_status`,
`source_sha256`, `full_text_sha256`, `skill_name`, `skill_version`,
`pipeline_version`, and `evidence_count`.

Availability is exactly one of `available`, `not_reported`, or
`insufficient_evidence`.

Each available body contains identity/scope, methods, results, evidence-bounded
interpretation, limitations, and a source table:

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | Normalized exact source excerpt | digest of normalized excerpt |

Evidence excerpts cannot contain raw Markdown table separators; escape `|` as
`\|`. Stable numeric/scientific tokens and evidence hashes are identical across
languages. The English narrative may translate prose, but the source excerpt
remains the original source language so its hash stays verifiable.

Placeholders keep the same high-level sections and clearly state the search
outcome. They contain no fake page, value, ranking, or experimental conclusion.

