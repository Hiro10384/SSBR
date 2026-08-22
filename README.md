# SSBR English RAG Project

> **Current status (2026-08-22):** This section is the authoritative README entry for the active English runtime. It supersedes the legacy direct-English and translated-corpus instructions retained later in this file.

This directory is the project-local English runtime of the bilingual SSBR research system. It uses its own source tree, virtual environment, `.env`, registry (`ssbr_utf8_en`), canonical knowledge-base copy, and active index. It does not import the Chinese project's source code or active index at runtime. The two projects are synchronized by document IDs, public behavior, answer contracts, and acceptance audits—not by sharing one Python process or one physical index path.

## Current Runtime Status

### Active canonical release

The runtime resolves its active data through [`knowledge_base/active_batch.json`](knowledge_base/active_batch.json):

- batch: `20260723_unified_three_library_v1`;
- index generation: `gen-20260726111150-90f3bc92`;
- embedding signature: DashScope `text-embedding-v4`;
- formal documents: 179;
- indexed chunks/vectors: 12,664;
- field-index records: 89,029;
- admin/quarantine chunks exposed to search: 0.

| Canonical library | Documents | Chunks/vectors | Collection |
|---|---:|---:|---|
| Journal | 76 | 1,562 | `ssbr_journal_canonical_v1` |
| Thesis | 77 | 10,614 | `ssbr_thesis_canonical_v1` |
| Patent | 26 | 488 | `ssbr_patent_canonical_v1` |
| **Total** | **179** | **12,664** | Three-library hybrid retrieval |

`english_literature_kb`, `dataset/interpretations`, `Thesis/chroma_db`, and the old `ssbr_direct_english_summaries` / `ssbr_theses` collections are legacy assets. They are not the default V54 QA source.

### Bilingual runtime architecture

- Public bilingual gateway: `http://localhost:7870`.
- English workspace: `http://localhost:7870/en`.
- English database: `http://localhost:7870/database?lang=en`.
- Project-local standalone English runtime: `http://127.0.0.1:7862`.
- Chinese and English child applications run from separate project roots and separate active indexes.
- Both runtimes currently expose the same 179 formal document IDs and the same five task paths: Search Only, Search and Answer, Synthesis Analysis, Comparison Analysis, and Formula Design.

The accepted V54 frontend uses `qwen3.8-max` for user-facing generation, streaming output, a 4,096 thinking budget, full `BAAI/bge-reranker-base` reranking, 12/24 internal answer/synthesis candidate pools, and an evidence budget of 20 items / 24,000 characters. `deepseek-v4-pro-0813` is an evaluation-only RAGAS judge and is not called in the user answer path.

### Latest accepted verification snapshot

- 2026-08-22 non-secret bilingual synchronization audit: 80/80 PASS;
- Chinese full suite: 748 passed, 0 failed;
- English full suite: 390 passed, 0 failures/errors;
- `/zh`, `/en`, both database views, and all five public task paths were live-verified;
- strict V54 RAGAS, 10 questions per language: Chinese Faithfulness / Answer Relevancy / Context Precision / Context Recall / Answer Correctness = `0.962 / 0.990 / 1.000 / 0.975 / 0.893`; English = `1.000 / 0.978 / 1.000 / 0.975 / 0.867`. Every core per-question cell was strictly above 0.7, with no answer fallback, empty answer, model fallback, retry, or response over 60 seconds.

These values describe the accepted V54 snapshot. They must be rerun after future source, configuration, model, or knowledge-base changes.

### Start the current application

Recommended bilingual entry, from the Chinese/canonical project directory:

```powershell
cd E:\桌面\SSBR
.\run_app.ps1
```

Start only this project-local English child:

```powershell
cd "E:\桌面\SSBR（英文版）"
.\run_app.ps1
```

Read-only verification of this project's active canonical indexes:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_rag_v2_indexes.py
```

Normal startup does not require rebuilding the active index. Do not use `scripts/build_vector_cache.py` or `scripts/build_thesis_vector_cache.py` to replace the V54 canonical index. New documents should enter through the reviewed canonical ingestion flow, which publishes a new immutable index generation and atomically updates the active pointer.

### Source-of-truth order

When an older README, specification, or migration note disagrees with the current runtime, use this order:

1. `knowledge_base/active_batch.json` and its active `index_manifest.json`;
2. current source code and launch scripts; `.env.example` is a configuration template, not an authority for active-index identity;
3. the 2026-08-22 V54 runtime synchronization design and audit in the Chinese/canonical project;
4. older direct-English, translated-corpus, dual-KB, and migration documents as historical context only.

## Legacy Project Layout (Historical)

- Chinese source snapshot: `dataset_zh_source/interpretations`
- Backup translated English corpus: `dataset/interpretations`
- Translation manifest: `dataset/translation_manifest.jsonl`
- Direct English literature corpus: `english_literature_kb/interpretations`
- Direct English literature manifest: `english_literature_kb/manifest/english_literature_manifest.jsonl`
- Direct English literature verification: `english_literature_kb/reports/verification.json`
- English thesis corpus: `Thesis/THESIS-*/summary.md`
- English thesis vector DB: `Thesis/chroma_db`
- Translation glossary: `dataset/translation_glossary.yml`
- Default English vector DB: `english_literature_kb/chroma_db_en`
- Default English Chroma collection: `ssbr_direct_english_summaries`
- Thesis Chroma collection: `ssbr_theses`
- Default quality cache: `.cache/quality_scores_direct_english.json`

## Legacy Standalone Cache Workflow (Historical)

```powershell
cd <project-root>
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 scripts\build_quality_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\report_quality_remediation.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\build_thesis_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
.\.venv\Scripts\python.exe -X utf8 demo\app.py
```

Default Web UI URL: `http://127.0.0.1:7862`

## Legacy Direct English Literature PDF Workflow (Historical)

The English project includes an independent English-only skill path for building
the local knowledge base directly from English SSBR literature PDFs.

Use:

```text
skills/ssbr-english-literature-to-kb/SKILL.md
```

This skill coordinates the English SSBR domain skills:

- `ssbr-mechanical-interpretation`
- `ssbr-dsc-interpretation`
- `ssbr-nmr-interpretation`
- `ssbr-tem-interpretation`
- `ssbr-dma-interpretation`
- `ssbr-payne-interpretation`
- `ssbr-stress-strain-interpretation`
- `ssbr-summary-generator`

Direct-ingestion output stays inside the English project:

```text
english_literature_kb/interpretations/SSBR-XXX/
  mechanical.md
  dsc.md
  nmr.md
  tem.md
  summary.md
english_literature_kb/manifest/english_literature_manifest.jsonl
```

After adding or regenerating direct English literature samples, rebuild the
quality cache and English vector cache:

```powershell
cd <project-root>
.\.venv\Scripts\python.exe -X utf8 scripts\build_quality_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\report_quality_remediation.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
```

The English RAG index embeds English `summary.md` files from
`english_literature_kb/interpretations`, stores vectors in
`english_literature_kb/chroma_db_en`, and uses collection
`ssbr_direct_english_summaries`.

## Legacy English Thesis PDF Workflow (Historical)

English degree theses are ingested with:

```text
skills/ssbr-english-thesis-synthesis/SKILL.md
```

This creates a separate thesis-level knowledge base:

```text
Thesis/THESIS-*/
  source.json
  extracted_text.md
  evidence.md
  summary.md
Thesis/manifest.json
Thesis/catalog.json
Thesis/INDEX.md
```

Build its independent vector cache with:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\build_thesis_vector_cache.py --force
```

When `RAG_ENABLE_THESIS_KB=true`, the QA/search pipeline searches the default
English literature collection and the Thesis collection together, then merges
and reranks the results.

## QA Examples

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\rag_search.py --stats
.\.venv\Scripts\python.exe -X utf8 scripts\rag_search.py --query "improve silica dispersion" --top-k 5
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved?" --search-only --top-k 3
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "Which functionalization improves wet grip?" --top-k 3
```

## Legacy Runtime Defaults (Historical)

The English runtime defaults are set in `.env.example` and `.env`:

```env
RAG_LANGUAGE=en
RAG_INTERPRETATIONS_DIR=english_literature_kb/interpretations
RAG_KB_MANIFEST=english_literature_kb/manifest/english_literature_manifest.jsonl
RAG_CHROMA_DB_DIR=english_literature_kb/chroma_db_en
RAG_COLLECTION_NAME=ssbr_direct_english_summaries
RAG_QUALITY_CACHE=.cache/quality_scores_direct_english.json
RAG_REJECTED_SIMILARITY_FACTOR=0.20
RAG_EXPLICIT_RESULT_BOOST=1.0
RAG_LEXICAL_SIGNAL_BOOST=0.08
RAG_LITERATURE_WEIGHT=1.0
RAG_THESIS_WEIGHT=0.92
RAG_THESIS_QUERY_WEIGHT=1.05
RAG_LOW_QUALITY_THRESHOLD=0.50
RAG_LOW_QUALITY_SIMILARITY_FACTOR=0.92
RAG_CACHE_SEARCH_MIN_CHUNKS=160
RAG_CACHE_SEARCH_MULTIPLIER=20
RAG_AUTO_UPDATE_INDEX=true
RAG_QUERY_EMBEDDING_CACHE=true
RAG_LEXICAL_RETRIEVAL=true
RAG_FUSION_METHOD=rrf
RAG_RRF_K=60
RAG_CROSS_KB_MIN_PER_SOURCE=3
RAG_LEXICAL_RANK_BONUS=0.06
RAG_LEXICAL_CANDIDATE_EXTRAS=130
RAG_SYNTHESIS_RERANK_POOL=50
RAG_SYNTHESIS_COVERAGE_SELECTION=true
RAG_ENABLE_THESIS_KB=true
RAG_THESIS_DIR=Thesis
RAG_THESIS_CHROMA_DB_DIR=Thesis/chroma_db
RAG_THESIS_COLLECTION_NAME=ssbr_theses
OPENAI_MODEL=deepseek-v4-flash-0731
LLM_STREAM=true
SYNTHESIS_MAX_TOKENS=500
RAGAS_OPENAI_MODEL=deepseek-v4-flash-0731
RAGAS_STREAM=true
RAGAS_MAX_TOKENS=4096
RAGAS_LLM_TIMEOUT=120
ENABLE_RERANK=true
RERANK_MODEL=BAAI/bge-reranker-base
RERANK_DEVICE=auto
RERANK_SCORE_CACHE=true
RERANK_CALIBRATION_PROFILE=golden_set_v1
GRADIO_SERVER_PORT=7862
RAG_UI_ENABLE_RERANK=false
RAG_UI_PRELOAD_CACHE=true
RAG_UI_PRELOAD_RERANKER=false
```

Note: the project uses Alibaba Cloud Bailian/DashScope compatible mode. The
`OPENAI_*` variable names are retained only because the client library expects
an OpenAI-compatible API schema; they do not mean the runtime provider is OpenAI.

Keep `RAG_UI_ENABLE_RERANK=false` for the default local UI on CPU. Enable it
only when the machine can tolerate the reranker model load, or when measuring
maximum reranked quality rather than interactive latency.

## Legacy Cache Verification (Historical)

Use these checks after changing corpus data, retrieval settings, or UI/runtime
configuration:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
.\.venv\Scripts\python.exe -X utf8 demo\test_formatter.py --all
.\.venv\Scripts\python.exe -X utf8 scripts\verify_english_corpus.py
.\.venv\Scripts\python.exe -X utf8 scripts\build_quality_cache.py --force
.\.venv\Scripts\python.exe -X utf8 scripts\report_quality_remediation.py
.\.venv\Scripts\python.exe -X utf8 scripts\evaluate_rag.py --top-k 5 --output evaluation\report_after_retrieval_tuning.md
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\benchmark_pipeline.py --output evaluation\pipeline_benchmark.md
.\.venv\Scripts\python.exe -X utf8 scripts\evaluation\ragas_evaluator.py --mode all --export both
```

The remediation report is written to
`evaluation/quality_remediation_report.md`. Rejected records are kept for
provenance but are demoted unless a query explicitly targets them.

## Legacy Cache Rollback (Historical)

The previous translated-corpus configuration is preserved in
`.env.before_direct_english_kb_switch`. To roll back, restore the old RAG
variables from that backup. Do not delete or overwrite `dataset/interpretations`
or `.cache/chroma_db_en`.

## Legacy Notes (Historical)

Only `summary.md` files are embedded into the RAG vector index, matching the
original project behavior. The other directly ingested interpretation files
remain available as traceable documentation and future expansion material.

The direct English PDF skill does not write to `dataset_zh_source`, does not use
the Chinese vector database, and does not modify the Chinese project.
