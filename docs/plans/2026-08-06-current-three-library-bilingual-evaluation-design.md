# Current Three-Library Bilingual Evaluation Design

**Date:** 2026-08-06  
**Scope:** RAGAS and system evaluation only

## 1. Current-state finding and decision

The active canonical release is `20260723_unified_three_library_v1`, with 179 accepted records and 12,664 indexed chunks: 76 journal articles, 77 theses, and 26 patents. The existing RAGAS and performance suites still describe a journal-plus-thesis system, use several migration-era IDs, omit patents, and do not expose a true English evaluation path. They therefore cannot be treated as a representative evaluation of the current application.

Three approaches were considered. Translating the old questions would retain historical continuity but would preserve stale IDs and the two-library blind spot. Generating a large synthetic set would increase coverage but make the run expensive, slow, and difficult to audit. The selected approach is a deliberately small, expert-curated set of ten paired cases. Every case has the same stable case ID, task type, category, difficulty, expected sources, expected current visible IDs, and evidence claims in Chinese and English. Only the natural-language question, reference answer, and reference context differ by locale.

The ten cases cover direct numerical lookup, mechanism explanation, process/claim extraction, comparison, evidence-boundary handling, and synthesis. Coverage includes journal-only, thesis-only, patent-only, journal–thesis, journal–patent, thesis–patent, and all-three-library questions. This provides more meaningful breadth than repeating many near-duplicate material-property questions.

## 2. Architecture and data flow

A new evaluation-only dataset module owns the paired cases and the corpus contract. At load time it validates locale, bilingual structural parity, expected source names, and the presence of every expected current visible ID under the active batch. The RAGAS runner consumes those cases without changing the production search, QA, synthesis, database, ingestion, or UI modules. It creates a locale-configured `QAEngine`, calls either ordinary QA or synthesis according to each case's task type, and preserves the existing RAGAS metrics while adding reproducibility metadata.

The system-performance runner consumes the same semantic cases. It measures the same historical stages—raw retrieval, retrieval plus rerank, ordinary answer, and synthesis—along with initialization, warm-up, working-set memory, per-stage mean/P50/P95/min/max, expected-document recall, and source coverage. Counts are taken from the active index manifest for all three libraries. Chinese and English use identical run counts and case selection rules.

Outputs remain directly comparable with earlier runs: Markdown and CSV RAGAS reports, JSON and Markdown system reports, and the established RAGAS bar, comparison, radar, dashboard, heatmap, response-time, and summary-table figures. The category comparison and system latency figures are retained and updated for the current category model. Each run records dataset version, locale, active batch, index generation, document counts, and chunk counts so later database changes cannot silently invalidate comparisons.

## 3. Failure handling and compatibility

Formal evaluation remains strict: a failed real answer generation, unavailable RAGAS metric, or missing expected current document aborts the formal run instead of presenting fallback scores as genuine RAGAS results. The existing opt-in rule fallback remains available only for diagnostics. Invalid or missing metric values continue to render as `N/A`, never as zero. Output directories are run-specific, preventing a new run from overwriting prior evidence.

Backward-compatible modes and filenames remain accepted. The new `current` mode is the canonical three-library path; the previous `dual` mode is retained as an alias so existing commands do not break. Existing `single` and `synthesis` modes are not removed. New metadata columns are appended to the CSV contract while all historical metric columns remain present.

Regression protection is split into three layers: dataset-contract tests prove exact Chinese/English parity and current-ID validity; evaluation-contract tests prove both locales produce the same report schema and figure set; and the existing project test suite confirms that no non-evaluation behavior changed. Production modules are read-only for this task.

