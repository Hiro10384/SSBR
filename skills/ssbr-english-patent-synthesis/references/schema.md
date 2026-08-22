# Patent fact schema

The shared pipeline produces one bilingual JSON fact object.

Required identity fields:

- `publication_number`
- `jurisdiction`
- `kind_code`
- `source_language`: `zh` or `en`
- `title_original`, `title_zh`, `title_en`

Bibliographic fields:

- `application_number`
- `filing_date`, `publication_date`
- `priority_claims`
- `applicants`
- `inventors`
- `classifications`

Evidence-grounded narrative fields:

- `technical_problem_zh`, `technical_problem_en`
- `technical_solution_zh`, `technical_solution_en`
- `industrial_applicability_zh`, `industrial_applicability_en`
- `limitations_zh`, `limitations_en`
- `keywords_zh`, `keywords_en`

Structured evidence arrays:

- `independent_claims`: `claim_number`, localized subject and limitations, `evidence_pages`
- `examples`: `name`, localized description, `evidence_pages`
- `key_results`: `metric`, `value`, localized finding, `evidence_pages`

Every localized evidence statement ends with `[PDF p.N]`. Every value in
`evidence_pages` must be within the source PDF page range.
