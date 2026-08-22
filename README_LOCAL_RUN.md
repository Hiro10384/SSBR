# SSBR English Local Run Guide

This folder is the project-local English runtime of the bilingual SSBR RAG system. It does not import or overwrite the Chinese runtime's source tree or active index.

> **Current status (2026-08-22):** The runtime resolves `knowledge_base/active_batch.json`, not `english_literature_kb`, as its default QA source. The active release is `20260723_unified_three_library_v1`, index generation `gen-20260726111150-90f3bc92`.

| Active canonical library | Documents | Chunks/vectors |
|---|---:|---:|
| Journal | 76 | 1,562 |
| Thesis | 77 | 10,614 |
| Patent | 26 | 488 |
| **Total** | **179** | **12,664** |

The active collections are `ssbr_journal_canonical_v1`, `ssbr_thesis_canonical_v1`, and `ssbr_patent_canonical_v1`. The active embedding signature is DashScope `text-embedding-v4`.

## Current startup

Recommended bilingual gateway:

```powershell
cd E:\桌面\SSBR
.\run_app.ps1
```

Open `http://localhost:7870/en` for the English workspace or `http://localhost:7870/database?lang=en` for the English database.

Project-local English-only startup:

```powershell
cd "E:\桌面\SSBR（英文版）"
.\run_app.ps1
```

The standalone English URL is `http://127.0.0.1:7862`.

Read-only active-index verification:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
```

Do not run the legacy `build_vector_cache.py` or `build_thesis_vector_cache.py` commands to replace the active V54 index. The legacy workflows below are retained only to explain older corpora and rollback assets.

## 1. Create the virtual environment

```powershell
cd <project-root>
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Legacy A. Direct-English default knowledge base (historical)

The default knowledge base was generated directly from English SSBR literature
PDFs and is stored under:

```text
english_literature_kb/interpretations/SSBR-XXX/
```

The manifest and verification report are:

```text
english_literature_kb/manifest/english_literature_manifest.jsonl
english_literature_kb/reports/verification.json
```

The translated English corpus in `dataset/interpretations` is retained as a
backup and rollback source.

## Legacy B. Direct English PDF ingestion (historical)

For direct English literature ingestion, use the project skill:

```text
skills/ssbr-english-literature-to-kb/SKILL.md
```

It reads English SSBR literature PDFs directly and creates English knowledge-base
files under:

```text
english_literature_kb/interpretations/SSBR-XXX/
```

It also records sample provenance in:

```text
english_literature_kb/manifest/english_literature_manifest.jsonl
```

This direct-ingestion route is independent from `dataset_zh_source` and must not
write to the Chinese project.

## Legacy C. Build the old English caches (historical)

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_quality_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\report_quality_remediation.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\build_thesis_vector_cache.py --force
```

## Legacy D. Verify the old cache layout (historical)

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
.\.venv\Scripts\python.exe -X utf8 demo\test_formatter.py --all
.\.venv\Scripts\python.exe -X utf8 scripts\verify_english_corpus.py
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 5 --output evaluation\report_after_retrieval_tuning.md
```

## 2. Run search and QA

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved?" --search-only --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved?" --top-k 3
```

## Legacy E. English thesis-only ingestion (historical)

Use the thesis skill:

```text
skills/ssbr-english-thesis-synthesis/SKILL.md
```

Typical batch run:

```powershell
.\.venv\Scripts\python.exe -X utf8 skills\ssbr-english-thesis-synthesis\scripts\batch_extract.py --input-dir "E:\桌面\SSBR英文学位论文" --output-root "Thesis"
.\.venv\Scripts\python.exe -X utf8 skills\ssbr-english-thesis-synthesis\scripts\batch_summarize.py --root "Thesis" --workers 3 --overwrite
.\.venv\Scripts\python.exe -X utf8 skills\ssbr-english-thesis-synthesis\scripts\audit_thesis_kb.py --root "Thesis"
.\.venv\Scripts\python.exe -X utf8 scripts\build_thesis_vector_cache.py --force
```

The QA/search pipeline searches Thesis together with the default English
literature KB when `RAG_ENABLE_THESIS_KB=true`.

The answer-generation model is `qwen3.8-max`; the strict RAGAS judge is
`deepseek-v4-pro-0813`. Generation uses streaming transport and a bounded
4,096-token thinking budget for both answer and synthesis tasks. Evaluation
uses a 60-second response SLA. Formal evaluation generates every question once;
empty, fallback, wrong-model, or repeated generations invalidate the run.

## 3. Run the current Web UI

For the project-local English launcher:

```powershell
.\run_app.ps1
```

Default standalone URL: `http://127.0.0.1:7862`. For normal bilingual use, start `E:\桌面\SSBR\run_app.ps1` and use `http://localhost:7870/en`.

Useful Web UI switches:

```env
RAG_UI_ENABLE_RERANK=true
RAG_UI_PRELOAD_CACHE=true
RAG_UI_PRELOAD_RERANKER=false
```

Full `BAAI/bge-reranker-base` reranking is part of the accepted V54 frontend contract. `RAG_UI_PRELOAD_RERANKER=true` may shift the first-query model-load cost to startup, but preloading must not change answer quality.

## Legacy F. Old retrieval tuning knobs (historical)

```env
RAG_LITERATURE_WEIGHT=1.0
RAG_THESIS_WEIGHT=0.92
RAG_THESIS_QUERY_WEIGHT=1.05
RAG_LOW_QUALITY_THRESHOLD=0.50
RAG_LOW_QUALITY_SIMILARITY_FACTOR=0.92
RAG_CACHE_SEARCH_MIN_CHUNKS=160
RAG_CACHE_SEARCH_MULTIPLIER=20
```

The thesis KB is gently demoted for ordinary literature queries and boosted only
when the query explicitly asks for thesis/dissertation evidence.

## Legacy cache rollback (historical)

The old translated-corpus RAG variables are preserved in
`.env.before_direct_english_kb_switch`. Restore those values if the project must
temporarily return to the translated corpus.
