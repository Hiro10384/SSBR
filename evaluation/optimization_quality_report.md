# SSBR English Optimization Quality Report

- Generated: 2026-06-27
- Project: `E:\桌面\SSBR（英文版）`
- Chinese parity baseline: `E:\桌面\SSBR`

## Scope Completed

1. Layered diagnostics and English-path cleanup
   - `scripts/doctor.py` now supports quick, online, and full modes with per-check subprocess timeouts.
   - Demo validators now read the direct-English KB and handle UTF-8 BOM correctly.
   - `.gitignore` and Git initialization are in place.

2. Retrieval and data-quality improvements
   - Rejected samples are demoted unless explicitly queried.
   - Literature/thesis weighting is query-sensitive: thesis evidence is demoted for ordinary literature questions and boosted for thesis/dissertation questions.
   - Low-quality samples are softly demoted using the quality cache.
   - Vector retrieval now uses a configurable chunk window instead of pulling almost the whole KB.
   - Quality scoring and vector chunking now read UTF-8 BOM files correctly.
   - `evaluation/quality_remediation_report.md` lists sample-level remediation priorities.

3. Engineering, UI, and docs
   - Added `pyproject.toml`, `requirements-dev.txt`, and 13 unit tests.
   - Added ruff configuration and verified the touched code path is lint-clean.
   - Web UI now exposes cache/reranker startup controls through `.env`.
   - Web UI status now reports literature vectors, thesis vectors, cache mode, and rerank status.
   - Web UI startup now disables Gradio analytics/version checks by default for more stable local startup.
   - README and local run guide document the current English KB, verification commands, and tuning knobs.

4. Chinese/English parity
   - Added `scripts/compare_project_parity.py`.
   - Copied `SSBR_sample_doi_list_multi.xlsx` into the English project.
   - `scripts/build_direct_english_literature_kb.py` now defaults to the local English project workbook instead of reading the Chinese project.
   - `evaluation/project_parity_report.md` reports zero core shared-file gaps and zero unexpected differences.

## Current Metrics

| Check | Result |
| --- | --- |
| English corpus summaries | 67 |
| English corpus files checked | 335 |
| Literature vectors | 970 |
| Thesis summaries | 20 |
| Thesis vectors | 529 |
| Quality cache samples | 67 |
| Average quality score | 84.5% |
| Rejected samples | 1 (`SSBR-100`) |
| Retrieval Hit@5 | 100.0% |
| Retrieval Precision@5 | 40.0% |
| Retrieval MRR | 0.917 |
| Previous audited Precision@5 | 36.7% |
| Previous audited MRR | 0.875 |

## Verification Results

| Command | Result |
| --- | --- |
| `python -m pip check` | PASS |
| `python -m pytest` | PASS, 13 tests |
| `python -m ruff check ...` | PASS |
| `demo/test_formatter.py --all` | PASS, 67/67 |
| `demo/check_dates.py` | PASS, all `direct_english_v3` |
| `scripts/verify_english_corpus.py` | PASS |
| `scripts/build_vector_cache.py` | PASS, already up to date |
| `scripts/build_thesis_vector_cache.py` | PASS, already up to date |
| `scripts/doctor.py --full --timeout-seconds 120` | PASS, 15 checks |
| `scripts/evaluate_rag.py --top-k 5` | PASS, report generated |
| `scripts/smoke_test.py` | PASS |
| `scripts/compare_project_parity.py` | PASS |
| Web UI `http://127.0.0.1:7862` | PASS, HTTP 200 |

## Remaining Risk

- CPU reranker startup is still slow. `doctor --full` took 119.5s for the reranker check, and `smoke_test.py` reported 154.3s for the first reranked search. The Web UI defaults keep rerank disabled (`RAG_UI_ENABLE_RERANK=false`) so normal UI startup is not blocked.
- Web UI startup can still spend time on the initial embedding/cache check; the verified local launch returned HTTP 200 after startup completed.
- If reranking is needed in the UI, enable `RAG_UI_ENABLE_RERANK=true` and consider `RAG_UI_PRELOAD_RERANKER=true` only on machines where a long startup is acceptable.
- The repo is initialized but has no first commit yet. All files are still untracked.

## Key Reports

- `evaluation/report_after_retrieval_tuning.md`
- `evaluation/quality_remediation_report.md`
- `evaluation/project_parity_report.md`
