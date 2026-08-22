# SSBR comparison-output optimization

Date: 2026-07-14

## Scope

Only the Chinese and English comparison-analysis module is changed. Search/QA, synthesis, formula design, retrieval indexes, and the knowledge bases remain unchanged.

## Observed failure mode

The previous six-column Markdown table placed up to 520 characters in each evidence cell. For qualitative items, the renderer used the complete `evidence_text` as a finding. This allowed reference lists, article headers, and abstract fragments to appear as conclusions. Metric classification also scanned the complete excerpt, so incidental mentions of Tg, tan delta, or Payne could create a false metric row. Finally, evidence tagged with both comparison arms could be displayed on both sides.

The result was technically cautious in its final conclusion but difficult to read and weak at showing which evidence actually supported each scheme.

## Chosen design

Use a deterministic, decision-first vertical evidence brief:

1. A decision summary states whether any metric is directly comparable, coverage by scheme, the comparability breakdown, excluded ambiguous evidence, and the highest-priority evidence gap.
2. Each metric becomes a vertical section instead of a six-column table.
3. Each scheme shows one concise finding, applicability, evidence grade, and short source title.
4. The metric conclusion and confidence are visually separated in a callout.

## Evidence-validity rules

- A performance metric must come from the explicit structured `metric_name`; incidental words in an abstract cannot create metric rows.
- Evidence must map uniquely to one requested comparison arm. Multi-arm items are excluded unless source-index metadata explicitly identifies one arm.
- A qualitative finding is selected from a metric-relevant outcome sentence. Bibliography-like text is rejected.
- If no verifiable metric-level finding can be extracted, the report says so instead of displaying raw source text.
- Direct superiority remains limited to matched material systems, units, controls, and test conditions.

## Readability rules

- No wide comparison table.
- Findings are capped at 150 characters and source titles at 96 characters.
- Evidence status and confidence use user-facing bilingual labels.
- CSS is scoped to `#comparison-output`; other modules are unaffected.
- The generic confidence panel is replaced in comparison mode with a short explanation that retrieval coverage is not direct comparability.

## Acceptance criteria

- No raw reference list or article header appears as a conclusion.
- The same ambiguous evidence is not repeated for both schemes.
- No metric is inferred from unstructured abstract keywords.
- Chinese and English outputs use the same structure and evidence rules.
- Direct matched numeric comparisons still preserve values, conditions, source, conclusion, and confidence.
- Existing comparison evidence-policy tests and the project test suites pass.
- A real Chinese and English comparison is generated and visually inspected after restart.

## Verification result

Using the same hydroxyl-functionalization versus epoxy-functionalization query shown in the reported screenshots:

- Before: 3,552 characters, four six-column table rows, up to 520 characters per evidence cell, duplicated multi-arm evidence, reference lists, and article headers presented as findings.
- After: about 800 characters in the Chinese report, decision summary first, one vertical metric section, no wide table, no raw reference list, no article header, and two ambiguous multi-arm evidence items explicitly excluded.
- The English report uses the same evidence assignment, filtering, hierarchy, and bounded conclusion rules.
- The final Chinese result correctly states that no paired directly comparable numeric evidence exists and does not rank the schemes overall.
- Main project: 245 tests passed. English comparison/presentation suite: 41 tests passed. The final focused comparison suite contains 50 passing tests.
- Chinese, English, and unified application endpoints all return HTTP 200 after restart.

The in-app browser automation connection was unavailable during the final visual pass. UI structure was therefore verified through real Gradio API output, scoped CSS inspection, bilingual rendering tests, and live endpoint checks; no alternate browser-control mechanism was used.
