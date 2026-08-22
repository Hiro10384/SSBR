# SSBR Answer Correctness and Multi-Document Precision Plan

**Goal:** Raise Answer Correctness and multi-document Context Precision with the same model and strict RAGAS configuration used for V4, while preserving every other public feature, bilingual parity, provenance, and non-regression metric.

**Scope:** Change only the internal `answer` and `synthesize` evidence contract, generation prompt/fallback, and post-generation completeness checks. Do not change the corpus, index schema, visible `top_k`, model capability, RAGAS references/weights, UI, `search_only`, `compare`, or `design_formula` behavior.

## Architecture

1. Derive deterministic answer obligations from explicit documents, explicit question facets, required fields, and multi-document relation wording.
2. Convert selected source passages into compact, source-preserving fact atoms carrying document, facet, metric/sample/condition/value bindings, evidence ID, page, and member chunks.
3. Build one minimal sufficient question-directed packet per explicit document. Preserve every required obligation and document/source slot before removing duplicates, boilerplate, and off-question rows.
4. Use the same packet text for generation, deterministic fallback, validation, and RAGAS. Never create evaluation-only cleaned contexts.
5. Require normal and fallback synthesis answers to cover per-document evidence and the supported cross-document relation. Append only extractive, cited facts when a required obligation is missing.

## Tasks and Verification

1. Add failing Chinese tests for obligation derivation, one-packet-per-document compaction, table value binding, relation coverage, and deterministic structured fallback.
2. Mirror the tests in the English project and add a bilingual structural-parity assertion.
3. Implement the shared evidence/answer contract in both projects without runtime cross-imports or new model calls.
4. Run focused tests for selector, faithfulness/grounding, generation candidate routing, QA, synthesis, citations, search, compare, and formula paths.
5. Run Chinese and English full regression; no new failures are allowed beyond the recorded English baseline.
6. Run Chinese strict RAGAS with the exact V4 generation/judge model configuration, generate the existing CSV/Markdown/figure set, and compare every metric and case with V4.
7. If any gate fails, diagnose saved per-packet and per-obligation evidence and iterate only in the authorized modules.

## Gates

- Answer Correctness >= 0.70; no case below 0.55.
- Multi-document Context Precision >= 0.60; target >= 0.70.
- Faithfulness >= 0.90, Context Precision >= 0.70, Context Recall >= 0.75, multi-document Context Recall >= 0.70.
- Citation Accuracy, Expected Sample Recall, and Source Coverage remain 1.00.
- No structural loss versus V4: all explicit documents, sources, required facets, required fields, evidence IDs, and numeric condition bindings remain represented.
- Visible result count/order and public response shape remain compatible; no new LLM, embedding, rerank, index, or database mutation occurs.

