# SSBR English RAG Web Demo

This demo is the English frontend for the standalone SSBR RAG project. It uses
the direct English literature knowledge base configured by `.env`.

Default runtime:

- Literature KB: `english_literature_kb/interpretations`
- Literature vectors: `english_literature_kb/chroma_db_en`
- Literature collection: `ssbr_direct_english_summaries`
- Optional Thesis KB: `Thesis/chroma_db` when `RAG_ENABLE_THESIS_KB=true`
- Web URL: `http://127.0.0.1:7862`

## Start

```powershell
cd <project-root>
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 scripts\doctor.py --quick
.\.venv\Scripts\python.exe -X utf8 demo\app.py
```

Or use:

```powershell
.\run_app.ps1
```

To change runtime behavior, set these in the project-root `.env`:

```env
GRADIO_SERVER_PORT=7862
RAG_AUTO_UPDATE_INDEX=false
RAG_UI_ENABLE_RERANK=true
RAG_UI_PRELOAD_CACHE=true
```

Before a presentation, run `scripts\rag_search.py --stats` to confirm the
English literature and Thesis vector indexes are present. If
`RAG_AUTO_UPDATE_INDEX=false` and an index is empty, the demo fails fast instead
of silently rebuilding during the first query.

## Useful Checks

```powershell
.\.venv\Scripts\python.exe -X utf8 demo\test_formatter.py --all
.\.venv\Scripts\python.exe -X utf8 demo\check_dates.py
.\.venv\Scripts\python.exe -X utf8 scripts\verify_english_corpus.py
```

## Features

- Search and QA over the English SSBR literature KB.
- Optional Thesis KB retrieval when enabled in `.env`.
- Multi-literature synthesis.
- Functionalization scheme comparison.
- Formula design guidance from retrieved evidence.
