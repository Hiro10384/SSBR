# SSBR Context Precision and Recall Priority 1-3 Implementation Plan

**Goal:** Improve context precision, context recall, and answer correctness without changing the corpus, index schema, model stack, UI, comparison, or formula-design behavior.

**Architecture:** Keep user-visible ranked results unchanged while retaining a larger internal generation pool for answer and synthesis tasks. Select evidence through a deterministic document-by-facet coverage matrix, then enrich eligible anchors from the existing canonical lexical SQLite context window without rebuilding any index. Mirror the same behavior independently in the Chinese and English projects.

**Defaults:** Answer generation pool 12, synthesis generation pool 24, neighbor radius 1, ordinary window 1,800 characters, table window 2,600 characters, final evidence budget 20 items and 24,000 characters.

## Tasks

1. Add failing workflow tests proving generation candidates are decoupled from visible `top_k` and other task routes are unchanged.
2. Add failing selector tests for required document/facet slots, global field slots, optional synthesis facets, numeric noise, determinism, and budget behavior.
3. Implement the generation candidate pool and coverage-matrix selector with additive diagnostics.
4. Add failing canonical lexical context-window tests for same-document neighbors, table-page expansion, stable ordering, and fail-open behavior.
5. Implement read-only neighbor expansion and merge expanded source text into anchor evidence packets.
6. Mirror the implementation and tests in the English project without cross-project imports.
7. Run focused bilingual tests, complete Chinese regression, English scoped/full regression, and performance checks.
8. Run Chinese strict RAGAS first, generate matching reports/charts, then run English parity evaluation and write the final retrospective.

## Acceptance

- Context Precision >= 0.70, Context Recall >= 0.75, Answer Correctness >= 0.70, Faithfulness >= 0.90.
- Multi-document synthesis Context Precision >= 0.60 and Context Recall >= 0.70.
- Citation Accuracy, Expected Sample Recall, and Source Coverage remain 1.00.
- No case has Context Recall below 0.50 or Answer Correctness below 0.55.
- No new Chinese or English regression failures; visible result count/order and public response shape remain compatible.
