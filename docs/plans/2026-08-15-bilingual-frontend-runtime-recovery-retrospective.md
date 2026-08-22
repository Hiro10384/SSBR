# Bilingual Frontend Runtime Recovery Retrospective

The defect is resolved. Both Chinese and English QA/synthesis paths were exercised through the running frontend services. Each language now loads its own complete project runtime while retaining the same canonical evidence-selection and answer-contract behavior.

Key outcomes:

- Stale August 11 frontend processes were restarted with the current code.
- `deepseek-v4-flash-0731` remains the only configured model; no capability was reduced.
- The English frontend no longer imports the Chinese sibling project at runtime.
- The complete database workbench and ingestion-job runtime are present inside the English project.
- English unique-literature statistics now use `(source_type, sample_id)`, so documents without DOI are counted correctly.
- Chinese full suite: 700 passed. English full suite: 338 passed, 0 failed.
- Live English synthesis returned `Samples 5 | Literature sources 3 | Total 82.9 s` for Journal-071, Thesis-038, and Patent-001.
- Both database pages return HTTP 200 and all QA, search, synthesis, comparison, and formula endpoints are registered.

The remaining constraint is upstream latency/empty responses from the fixed remote model service. The frontend now reports elapsed time and the synthesis pipeline falls back to strictly selected evidence instead of failing the whole operation.
