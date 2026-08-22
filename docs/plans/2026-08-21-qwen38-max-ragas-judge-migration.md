# Qwen3.8-Max RAGAS Judge Migration

## Scope

- Keep bilingual answer generation on `qwen3.8-max`.
- Change only the Chinese and English formal RAGAS judge to `qwen3.8-max`.
- Preserve the current ten-question datasets, reference answers, strict RAGAS metrics, 45-second answer SLA, per-question snapshot recovery, report formats, and visualization set.
- Keep the generation and judge roles separately locked and separately recorded even though both roles use the same model.
- Do not modify retrieval, reranking, indexes, databases, UI, comparison, or formula-design behavior.

## Compatibility decision

RAGAS metrics request multiple candidates for some prompts. DashScope rejects multi-candidate Qwen requests when thinking is enabled, so the judge uses Qwen normal generation mode with deterministic temperature zero. This preserves every metric and does not affect the production answer model, which retains streaming and the 4,096-token thinking budget.

## Verification

1. Update bilingual failing tests for the new formal judge lock and report metadata.
2. Update both active environments, templates, evaluator constants, and run documentation.
3. Run targeted model/evaluation tests and both full regression suites.
4. Run Chinese and English strict RAGAS with the same question requirements and per-question recovery behavior as the previous round.
5. Generate CSV, Markdown, PNG/PDF charts, and before/after comparison artifacts, then review model metadata, SLA status, missing metrics, and regressions.
