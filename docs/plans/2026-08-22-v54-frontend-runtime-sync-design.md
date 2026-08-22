# V54 bilingual frontend runtime synchronization design

## Objective

Expose the already accepted V54 answer-generation pipeline through the latest
frontend entry points without weakening retrieval, reranking, evidence
selection, answer contracts, model capability, or any unrelated application
feature.

The public entry point remains `http://localhost:7870`, with `/zh` and `/en`
managed as separate project-local child applications.  The standalone Chinese
and English launchers remain available on ports 7861 and 7862.

## Accepted design

1. Keep the two projects as independent runtimes.  The unified parent may
   discover and launch both projects, but each child uses its own project root,
   virtual environment, source tree, `.env`, and active index.
2. Make full reranking the frontend default, matching strict RAGAS execution.
   Cache/reranker preloading remains a startup optimization only and may stay
   lazy; it must not change answer quality.
3. Reuse the existing V54 QA path instead of copying evaluator code into the
   UI.  `answer` and `synthesize` therefore retain the 12/24 internal candidate
   pools, document-by-facet coverage selection, adjacent/table evidence
   expansion, 20-item/24,000-character workflow budget, and V54 answer
   completeness/faithfulness contract.  `search_only`, `compare`, and
   `design_formula` retain their existing public behavior.
4. Keep `qwen3.8-max`, streaming, and the 4096 thinking budget in both frontend
   environments.  The DeepSeek Pro judge remains evaluation-only and is not
   added to the user-facing answer path.
5. Add regression contracts for local-runtime isolation, full-rerank defaults,
   model/runtime settings, public route compatibility, and the five frontend
   task paths.  Add a read-only audit command that emits a non-secret bilingual
   synchronization report.

## Rejected alternatives

- Changing only the visible UI defaults would leave launcher drift undetected.
- Running both languages from the Chinese source tree would make code parity
  implicit but violate project-local runtime and active-index isolation.
- Copying RAGAS judge behavior into the frontend would add model calls and
  change the product contract; scoring is not answer generation.

## Verification gates

- Both standalone launchers use their own virtual environments and source
  trees; the unified launcher does the same for each managed child.
- Both UIs default to full reranking and retain all existing tabs/routes.
- Static runtime audit passes for model, streaming, thinking budget, candidate
  limits, evidence-selection budget, answer-contract parity, and local imports.
- Chinese and English focused frontend tests pass, followed by both full test
  suites with no new failures.
- The live unified server reports healthy `/zh`, `/en`, both `/database` views,
  and successful ordinary-answer, synthesis, search-only, comparison, and
  formula callbacks in both languages.

