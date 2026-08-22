# SSBR Literature Auto Ingestion V2 Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a production-grade literature upload, automatic synthesis, human review, knowledge-base commit, and index-refresh workflow for all SSBR users, without lightweight or degraded substitutes.

**Architecture:** The unified bilingual frontend remains the only user entry point. Uploaded PDFs are processed by durable background workers backed by UTF-8 PostgreSQL and Redis/Celery, while Markdown knowledge-base files remain the canonical RAG content source. Every generated draft is language-validated, schema-validated, duplicate-checked, committed under a single-writer lock, then indexed through recoverable source-specific refresh jobs.

**Tech Stack:** Gradio unified app, FastAPI/Gradio callbacks, Python, PostgreSQL 16 UTF-8, Redis-compatible broker, Celery workers, Alembic migrations, Markdown knowledge base, ChromaDB v2 indexes, lexical index, field index, pytest, real PDF acceptance fixtures.

---

## 0. Non-Negotiable V2 Standard

This V2 must not use the following shortcuts:

- No in-process-only `ThreadPoolExecutor` as the production task queue.
- No `.cache/kb_jobs/*.json` as the source of truth for job state.
- No SQL_ASCII PostgreSQL or locale-broken portable PostgreSQL as a production database.
- No mock LLM, mock embedding, or mock indexing in manual acceptance.
- No journal-only implementation; `journal`, `thesis`, and `extended` must reach feature parity.
- No automatic direct commit from LLM output; human confirmation stays mandatory.
- No unchecked Markdown commit; schema, hash, language, and target-path validation must pass first.
- No Chinese-only frontend launch path for daily use; the canonical URL must be the unified bilingual URL.
- No silent fallback to a single-language app if the English or Chinese sub-app fails.
- No index refresh that can leave users unable to retry after a partial commit.

V2 is considered complete only when:

- The unified frontend at `http://localhost:7870` exposes both Chinese and English systems.
- Upload ingestion works from the database page through a durable DB-backed job.
- Job state survives browser refresh, app restart, and worker restart.
- Real PDFs have passed end-to-end validation for `journal`, `thesis`, and `extended`.
- Chinese system outputs Chinese summaries for uploaded English PDFs.
- English system outputs English summaries for uploaded Chinese or thesis-derived material.
- Committed documents are searchable through RAG after source-specific index refresh.
- Index refresh failure produces `committed_index_failed` and can be retried without recommitting files.

---

## 1. Target Architecture

```mermaid
flowchart LR
    U["User"] --> FE["Unified Gradio Frontend :7870"]
    FE --> API["Ingestion Service API"]
    API --> PG["PostgreSQL UTF-8<br/>jobs, artifacts, events"]
    API --> FS["Upload/Draft Artifact Store<br/>.cache/kb_uploads, .cache/kb_drafts"]
    API --> Q["Redis Broker"]
    Q --> W["Celery Ingestion Worker"]
    W --> PDF["PDF Extraction"]
    W --> LLM["LLM Synthesis"]
    W --> VAL["Schema + Language Validation"]
    VAL --> PG
    FE --> REVIEW["Human Review + Edit"]
    REVIEW --> COMMIT["Commit Service<br/>single writer lock"]
    COMMIT --> KB["Markdown Knowledge Base<br/>dataset/interpretations, Thesis, Extended"]
    COMMIT --> IDXQ["Index Refresh Job"]
    IDXQ --> IDX["Chroma v2 + lexical + field indexes"]
    IDX --> RAG["RAG Search"]
```

Key decisions:

- Markdown remains the canonical domain content because the current RAG pipeline and repository organization already depend on it.
- PostgreSQL stores operational state, not the literature knowledge itself.
- Redis/Celery handles durable asynchronous execution; the frontend never owns long-running synthesis.
- `source_hash` and target path are validated before draft generation and again before commit.
- Commit and index refresh are split so that file commit can succeed even if embedding/index infrastructure temporarily fails.

---

## 2. Phase 1: Runtime Foundation And Hard Gates

### Task 1.1: Add A Runtime Prerequisite Checker

**Files:**

- Create: `scripts/check_ingestion_runtime.py`
- Modify: `README_LOCAL_RUN.md`
- Test: `tests/test_ingestion_runtime_checks.py`

**Steps:**

1. Write failing tests for:
   - Missing Docker/Redis/PostgreSQL reports actionable errors.
   - PostgreSQL database encoding must be `UTF8`.
   - Database collation/locale warning is shown for broken Windows portable init environments.
   - Redis broker connectivity is checked before enabling upload ingestion.

2. Implement `scripts/check_ingestion_runtime.py` with these checks:

```python
def check_postgres_utf8(database_url: str) -> RuntimeCheck:
    with psycopg.connect(database_url) as conn:
        encoding = conn.execute("SHOW server_encoding").fetchone()[0]
    if encoding.upper() != "UTF8":
        return RuntimeCheck.fail("postgres_not_utf8", "PostgreSQL server_encoding must be UTF8.")
    return RuntimeCheck.ok("postgres_utf8")
```

3. Add a CLI command:

```powershell
python scripts/check_ingestion_runtime.py --database-url $env:DATABASE_URL --redis-url $env:REDIS_URL
```

4. Expected passing output:

```text
[OK] postgres_utf8
[OK] redis_connected
[OK] celery_schema_ready
[OK] unified_frontend_configured
```

5. Document the hard requirement:
   - Docker Desktop, WSL2/Linux PostgreSQL, or a remote UTF-8 PostgreSQL instance is required.
   - SQL_ASCII local PostgreSQL is explicitly unsupported for V2.

### Task 1.2: Make The Unified URL The Only Normal Launch Path

**Files:**

- Modify: `run_app.ps1`
- Modify: `run_unified_app.ps1`
- Modify: `demo/unified_app.py`
- Modify: `README_LOCAL_RUN.md`
- Test: `tests/test_unified_frontend_contract.py`

**Steps:**

1. Write a failing test that parses `README_LOCAL_RUN.md` and launch scripts, then asserts that daily launch instructions point to `http://localhost:7870`.

2. Add a smoke-test script:

```powershell
python scripts/check_unified_frontend.py --url http://localhost:7870/status
```

3. Implement the smoke test to require:

```json
{
  "zh": {"running": true},
  "en": {"running": true}
}
```

4. Update `run_app.ps1` so it never starts `demo/app.py` directly.

5. Add a warning in `demo/app.py` when launched directly:

```text
This is a single-language child app. Use run_app.ps1 for the unified SSBR URL.
```

6. Add acceptance command:

```powershell
.\run_app.ps1
python scripts/check_unified_frontend.py --url http://localhost:7870/status
```

Expected: both Chinese and English sub-apps report `running: true`.

---

## 3. Phase 2: Durable Database Model

### Task 2.1: Replace JSON Job State With PostgreSQL Tables

**Files:**

- Create: `migrations/versions/<revision>_ingestion_v2_jobs.py`
- Create: `scripts/ingestion_models.py`
- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_ingestion_models.py`

**Tables:**

`ingestion_jobs`

- `job_id text primary key`
- `target_kb text not null check target_kb in ('journal', 'thesis', 'extended')`
- `status text not null check status in ('queued','running','draft_ready','validation_failed','committed','committed_index_failed','failed')`
- `stage text not null check stage in ('uploaded','extracting','summarizing','validating','draft','committing','indexing')`
- `created_at timestamptz not null`
- `updated_at timestamptz not null`
- `created_by text`
- `uploaded_pdf text not null`
- `source_hash text`
- `draft_id text`
- `doc_id text`
- `source_dir text`
- `summary_path text`
- `validation_output text`
- `error_code text`
- `error_message text`
- `message text`
- `duplicate_path text`
- `warnings jsonb not null default '[]'::jsonb`
- `options jsonb not null default '{}'::jsonb`
- `metadata jsonb not null default '{}'::jsonb`

`ingestion_artifacts`

- `artifact_id bigserial primary key`
- `job_id text references ingestion_jobs(job_id) on delete cascade`
- `artifact_type text not null`
- `path text not null`
- `sha256 text`
- `created_at timestamptz not null`

`ingestion_events`

- `event_id bigserial primary key`
- `job_id text references ingestion_jobs(job_id) on delete cascade`
- `event_type text not null`
- `stage text`
- `status text`
- `message text`
- `payload jsonb not null default '{}'::jsonb`
- `created_at timestamptz not null`

2. Write tests for:
   - Creating a job.
   - Updating each allowed stage.
   - Rejecting an invalid status.
   - Persisting Unicode paths and Chinese validation text.
   - Listing jobs newest first.

3. Implement repository functions:

```python
create_job(...)
get_job(job_id)
list_jobs(limit=100, target_kb=None, status=None)
update_job(job_id, *, status=None, stage=None, message=None, ...)
append_event(job_id, event_type, payload)
```

4. Run:

```powershell
python -m alembic upgrade head
pytest tests/test_ingestion_models.py -q
```

Expected: migration succeeds against UTF-8 PostgreSQL and all tests pass.

### Task 2.2: Preserve Cache Directories As Artifacts, Not State

**Files:**

- Modify: `scripts/ingestion_jobs.py`
- Modify: `.gitignore`
- Test: `tests/test_ingestion_artifacts.py`

**Steps:**

1. Keep these local artifact directories:
   - `.cache/kb_uploads`
   - `.cache/kb_drafts`
   - `.cache/kb_jobs_legacy`

2. Store all authoritative state in PostgreSQL.

3. Add a one-way migration helper:

```powershell
python scripts/migrate_legacy_ingestion_jobs.py --from .cache/kb_jobs --dry-run
```

4. Do not read `.cache/kb_jobs/*.json` during normal V2 operation.

---

## 4. Phase 3: Worker Queue And Job Lifecycle

### Task 3.1: Add Celery Worker Entry Point

**Files:**

- Create: `scripts/ingestion_worker.py`
- Modify: `scripts/ingestion_jobs.py`
- Modify: `requirements.txt`
- Test: `tests/test_ingestion_worker.py`

**Steps:**

1. Write tests with Celery eager mode for:
   - `submit_ingestion_job()` creates a DB job and enqueues worker task.
   - Worker changes status from `queued` to `running`.
   - Worker records stage events.
   - Exceptions become `failed` with `error_code` and `error_message`.

2. Implement Celery app:

```python
celery_app = Celery(
    "ssbr_ingestion",
    broker=os.environ["REDIS_URL"],
    backend=os.environ.get("CELERY_RESULT_BACKEND", os.environ["REDIS_URL"]),
)
```

3. Add worker tasks:

```python
@celery_app.task(bind=True, autoretry_for=(TransientLLMError, TransientEmbeddingError), retry_backoff=True, max_retries=3)
def run_ingestion_job(self, job_id: str) -> None:
    ...
```

4. Add commands:

```powershell
celery -A scripts.ingestion_worker.celery_app worker -Q ingestion,indexing --loglevel=INFO
```

5. For Windows local development, document `--pool=solo` only as a platform execution mode, not as a replacement for the external worker.

### Task 3.2: Define Full Job State Transitions

**Files:**

- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_ingestion_state_machine.py`

**Allowed transitions:**

- `queued/uploaded` -> `running/extracting`
- `running/extracting` -> `running/summarizing`
- `running/summarizing` -> `running/validating`
- `running/validating` -> `draft_ready/draft`
- `running/validating` -> `validation_failed/draft`
- Any running stage -> `failed/<same stage>`
- `draft_ready/draft` -> `running/committing`
- `validation_failed/draft` -> `running/committing` only after manual edit and revalidation pass
- `running/committing` -> `running/indexing`
- `running/indexing` -> `committed/indexing`
- `running/indexing` -> `committed_index_failed/indexing`

**Steps:**

1. Implement a transition guard.

2. Record every transition in `ingestion_events`.

3. Return a clear `error_code` for illegal actions:
   - `invalid_transition`
   - `draft_not_ready`
   - `validation_required`
   - `already_committed`

---

## 5. Phase 4: Three Ingestion Engines With Equal Quality

### Task 4.1: Journal Ingestion Contract

**Files:**

- Modify: `scripts/literature_ingestion.py`
- Modify: `scripts/validate_journal_summary.py`
- Test: `tests/test_journal_ingestion_contract.py`

**Required behavior:**

- Accept uploaded PDF only.
- Extract text and evidence with page references.
- Detect `needs_ocr` and stop before LLM summarization.
- Generate `dataset/interpretations/{doc_id}/summary.md` draft.
- Chinese project must produce Chinese prose even for English PDFs.
- English project must produce English prose.
- Metadata must include:

```yaml
language: zh-CN
source_type: journal
source_sha256: <64 hex chars>
```

for Chinese project, and:

```yaml
language: en
source_type: journal
source_sha256: <64 hex chars>
```

for English project.

**Language validation:**

- Exclude DOI, title, author names, units, formulas, URLs, and raw evidence excerpts.
- For Chinese summaries, require substantial CJK content in narrative sections.
- For English summaries, reject substantial Chinese prose.
- On failure, return `validation_failed` with `error_code=language_contract_failed`.

### Task 4.2: Thesis Ingestion Contract

**Files:**

- Modify: `scripts/literature_ingestion.py`
- Modify: `skills/ssbr-chinese-thesis-synthesis/scripts/extract_thesis.py`
- Modify: `skills/ssbr-chinese-thesis-synthesis/scripts/prepare_evidence.py`
- Modify: `skills/ssbr-chinese-thesis-synthesis/scripts/summarize_thesis.py`
- Modify: `skills/ssbr-chinese-thesis-synthesis/scripts/validate_summary.py`
- Test: `tests/test_thesis_ingestion_contract.py`

**Required behavior:**

- Use the real thesis pipeline:

```text
extract_thesis.py -> prepare_evidence.py -> summarize_thesis.py -> validate_summary.py
```

- Stop on `needs_ocr`.
- Keep page-level evidence.
- Generate `Thesis/{doc_id}/summary.md`.
- Chinese system output language: `zh-CN`.
- English system output language: `en`.

**English thesis requirement:**

The English SSBR project must not commit Chinese thesis summaries. Implement one of these production-quality paths:

1. Preferred: add an English thesis synthesis prompt that uses the same extracted evidence and writes English `summary.md` directly.
2. Acceptable: add a schema-preserving LLM translation/rewrite step after Chinese thesis synthesis, then validate English language and metadata before draft readiness.

The implementation must preserve:

- YAML keys.
- `source_sha256`.
- Page citations.
- Units.
- Tables.
- Evidence IDs.
- Numeric values.

Manual acceptance must use at least one PDF from:

```text
E:\桌面\SSBR中文学位论文
```

### Task 4.3: Extended Literature Ingestion Contract

**Files:**

- Modify: `scripts/ingest_extended_pdfs.py`
- Modify: `scripts/validate_extended_summary.py`
- Test: `tests/test_extended_ingestion_contract.py`

**Required behavior:**

- Reuse the evidence-first extended PDF pipeline.
- Generate `Extended/{doc_id}/summary.md`.
- Chinese project metadata must use `language: zh-CN`, not `language: en`.
- English project metadata must use `language: en`.
- Raw evidence can remain in source language, but narrative sections must match the system language.
- Validator must check narrative language separately from raw evidence excerpts.

---

## 6. Phase 5: Commit, Locking, And Index Refresh

### Task 5.1: Implement Single-Writer Commit Lock

**Files:**

- Modify: `scripts/literature_ingestion.py`
- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_ingestion_commit_lock.py`

**Required behavior:**

- Use PostgreSQL advisory lock for production:

```sql
SELECT pg_advisory_lock(hashtext('ssbr_kb_commit'));
SELECT pg_advisory_unlock(hashtext('ssbr_kb_commit'));
```

- Lock covers:
  - duplicate check
  - target directory creation
  - summary write
  - metadata write
  - job state update

- Re-check duplicate SHA-256 inside the lock.

### Task 5.2: Split Commit And Index Refresh With Recovery

**Files:**

- Modify: `scripts/literature_ingestion.py`
- Modify: `scripts/ingestion_worker.py`
- Modify: `demo/database_app.py`
- Test: `tests/test_ingestion_index_recovery.py`

**Required behavior:**

- File commit success is durable even if indexing fails.
- If indexing fails:
  - job status: `committed_index_failed`
  - stage: `indexing`
  - summary path remains visible
  - frontend shows "retry index refresh"
- Retry index refresh only reruns source-specific index work:
  - `journal` -> journal Chroma v2, lexical, field index
  - `thesis` -> thesis Chroma v2, lexical, field index
  - `extended` -> extended Chroma v2, lexical, field index

**Test:**

Mock `refresh_source_index()` only in unit tests. Manual acceptance must use real index refresh.

---

## 7. Phase 6: Frontend Database Page

### Task 6.1: Upgrade Upload Tab To A Job Console

**Files:**

- Modify: `demo/database_app.py`
- Test: `tests/test_database_ingestion_callbacks.py`

**UI requirements:**

- Upload control accepts PDF only.
- File size limit is enforced before submit.
- User can set `created_by`.
- User selects target KB: `journal`, `thesis`, `extended`.
- User sees:
  - job ID
  - status
  - stage
  - source hash
  - duplicate result
  - target KB
  - doc ID
  - validation report
  - error code
  - error message
  - artifact paths
- Draft editor is disabled until `draft_ready` or `validation_failed`.
- Commit button is disabled until validation passes.
- Index retry button only appears for `committed_index_failed`.

### Task 6.2: Add Durable Job History And Resume

**Files:**

- Modify: `demo/database_app.py`
- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_database_job_resume.py`

**Required behavior:**

- Recent jobs load from PostgreSQL, not local JSON.
- Browser refresh does not lose the current job.
- Reopening a job restores editable draft Markdown.
- Completed jobs show committed path and index status.
- Failed jobs show actionable reason:
  - `duplicate_pdf`
  - `needs_ocr`
  - `llm_config_missing`
  - `llm_http_error`
  - `embedding_unavailable`
  - `language_contract_failed`
  - `schema_validation_failed`
  - `index_refresh_failed`

### Task 6.3: Keep The Frontend Bilingual Contract

**Files:**

- Modify: `demo/unified_app.py`
- Modify: `demo/database_app.py`
- Test: `tests/test_bilingual_ingestion_frontend.py`

**Required behavior:**

- Chinese database page submits Chinese ingestion jobs.
- English database page submits English ingestion jobs.
- The job stores `target_language`.
- Frontend copy matches selected language.
- Unified URL remains the public URL:

```text
http://localhost:7870
http://localhost:7870/database
```

---

## 8. Phase 7: Security, Data Integrity, And Operations

### Task 7.1: Upload Safety

**Files:**

- Modify: `scripts/ingestion_jobs.py`
- Modify: `scripts/literature_ingestion.py`
- Test: `tests/test_ingestion_upload_safety.py`

**Required behavior:**

- Reject non-PDF files by extension and file signature.
- Enforce max upload size from `SSBR_MAX_UPLOAD_MB`.
- Store uploads under `.cache/kb_uploads/{job_id}/`.
- Never trust client-provided filenames for target paths.
- Compute SHA-256 from stored upload.
- Sanitize all artifact paths before recording.

### Task 7.2: Admin Commands

**Files:**

- Create: `scripts/admin_ingestion.py`
- Modify: `README_LOCAL_RUN.md`
- Test: `tests/test_admin_ingestion_cli.py`

**Commands:**

```powershell
python scripts/admin_ingestion.py list-jobs --limit 20
python scripts/admin_ingestion.py show-job <job_id>
python scripts/admin_ingestion.py retry-index <job_id>
python scripts/admin_ingestion.py rebuild-index --source journal
python scripts/admin_ingestion.py rebuild-index --source thesis
python scripts/admin_ingestion.py rebuild-index --source extended
python scripts/admin_ingestion.py cleanup-artifacts --older-than-days 30 --dry-run
```

**Rules:**

- Cleanup never deletes committed Markdown.
- Cleanup never deletes artifacts for running jobs.
- Rebuild index uses existing source-specific index builders.

### Task 7.3: Structured Logs And Observability

**Files:**

- Modify: `scripts/ingestion_worker.py`
- Modify: `scripts/ingestion_jobs.py`
- Test: `tests/test_ingestion_events.py`

**Required behavior:**

- Every job stage writes an event.
- Every event includes `job_id`, `stage`, `status`, `elapsed_ms`, and `message`.
- LLM provider errors are recorded without exposing secrets.
- Logs are written to `.cache/logs/ingestion_worker.log`.
- Frontend can display the latest events for a selected job.

---

## 9. Phase 8: Testing And Acceptance

### Unit Test Suite

Run:

```powershell
pytest tests/test_ingestion_models.py -q
pytest tests/test_ingestion_state_machine.py -q
pytest tests/test_journal_ingestion_contract.py -q
pytest tests/test_thesis_ingestion_contract.py -q
pytest tests/test_extended_ingestion_contract.py -q
pytest tests/test_database_ingestion_callbacks.py -q
pytest tests/test_unified_frontend_contract.py -q
```

Expected: all pass.

### Integration Test Suite

Run against real UTF-8 PostgreSQL and Redis:

```powershell
python scripts/check_ingestion_runtime.py
pytest tests/test_database_ingestion.py tests/test_ingestion_v2.py -q
```

Expected:

- Job creation persists to PostgreSQL.
- Worker transitions through expected stages.
- Draft survives app restart.
- Commit writes Markdown to the correct KB directory.
- Index refresh only touches the target source.

### Manual Acceptance

1. Start infrastructure:

```powershell
docker compose up -d postgres redis
python -m alembic upgrade head
celery -A scripts.ingestion_worker.celery_app worker -Q ingestion,indexing --loglevel=INFO
.\run_app.ps1
```

2. Verify unified frontend:

```powershell
python scripts/check_unified_frontend.py --url http://localhost:7870/status
```

3. Journal acceptance:
   - Open `http://localhost:7870/database`.
   - Upload an English journal PDF.
   - Select Chinese system and `journal`.
   - Confirm generated `summary.md` is Chinese.
   - Commit.
   - Verify file under `dataset/interpretations/{doc_id}/summary.md`.
   - Ask RAG a related query and confirm retrieval.

4. Thesis acceptance:
   - Use a real Chinese thesis PDF from `E:\桌面\SSBR中文学位论文`.
   - Select `thesis`.
   - Confirm page-level evidence exists.
   - Commit.
   - Verify file under `Thesis/{doc_id}/summary.md`.
   - Ask RAG a thesis-related query and confirm retrieval.

5. Extended acceptance:
   - Upload an extended literature PDF.
   - Select `extended`.
   - Confirm metadata source label is extended literature.
   - Commit.
   - Verify file under `Extended/{doc_id}/summary.md`.

6. Failure acceptance:
   - Re-upload the same PDF.
   - Confirm duplicate detection blocks commit by default.
   - Enable allowed duplicate draft.
   - Confirm it creates a draft but does not overwrite existing KB content.
   - Temporarily break embedding config.
   - Commit a valid draft.
   - Confirm status becomes `committed_index_failed`.
   - Restore embedding config.
   - Click retry index refresh.
   - Confirm status becomes `committed`.

---

## 10. Phase 9: Documentation And Rollout

### Task 9.1: Update Operator Documentation

**Files:**

- Modify: `README_LOCAL_RUN.md`
- Create: `docs/ingestion-v2-operations.md`

**Must document:**

- Required `.env` values:
  - `DATABASE_URL`
  - `REDIS_URL`
  - LLM provider keys
  - embedding provider keys
  - `SSBR_UNIFIED_PORT=7870`
  - `SSBR_ZH_APP_PORT=7861`
  - `SSBR_EN_APP_PORT=7862`
  - `SSBR_MAX_UPLOAD_MB`
- Why UTF-8 PostgreSQL is mandatory.
- Why SQL_ASCII is unsupported.
- How to start unified frontend.
- How to start workers.
- How to retry failed indexing.
- How to clean old artifacts.
- How to troubleshoot `needs_ocr`, LLM quota, embedding outage, duplicate PDF, and language validation failure.

### Task 9.2: Add Rollback Plan

**Files:**

- Create: `docs/ingestion-v2-rollback.md`

**Rollback rules:**

- Do not delete committed Markdown automatically.
- Stop workers first.
- Disable upload tab by env flag:

```powershell
$env:SSBR_INGESTION_ENABLED="0"
```

- Keep database job history for audit.
- Rebuild indexes from Markdown if necessary:

```powershell
python scripts/admin_ingestion.py rebuild-index --source journal
python scripts/admin_ingestion.py rebuild-index --source thesis
python scripts/admin_ingestion.py rebuild-index --source extended
```

---

## 11. Suggested Commit Sequence

1. `test: add ingestion v2 runtime and state contract tests`
2. `feat: add postgres-backed ingestion job models`
3. `feat: add celery ingestion worker`
4. `feat: enforce journal language contracts`
5. `feat: enforce thesis language contracts`
6. `feat: enforce extended literature language contracts`
7. `feat: add ingestion commit lock and index recovery`
8. `feat: upgrade database upload job console`
9. `feat: enforce unified bilingual frontend launch contract`
10. `docs: document ingestion v2 operations and rollback`

Each commit must pass the relevant focused tests before moving on.

---

## 12. Open Decisions To Confirm Before Implementation

1. PostgreSQL deployment choice:
   - Docker Desktop with WSL2.
   - Existing remote PostgreSQL 16 UTF-8 instance.
   - Native Windows PostgreSQL installed with admin privileges and verified UTF-8.

2. English thesis synthesis path:
   - Direct English synthesis prompt.
   - Schema-preserving rewrite/translation after Chinese thesis synthesis.

3. Maximum upload size:
   - Recommended initial value: `100 MB`.

4. Worker concurrency:
   - Recommended local Windows development: one worker process with `--pool=solo`.
   - Recommended production Linux: worker concurrency 2 for ingestion plus one dedicated indexing queue.

---

## 13. Final Definition Of Done

V2 is done only after these commands and manual checks pass:

```powershell
python scripts/check_ingestion_runtime.py
python scripts/check_unified_frontend.py --url http://localhost:7870/status
pytest tests/test_ingestion_models.py tests/test_ingestion_state_machine.py tests/test_ingestion_v2.py tests/test_database_ingestion.py -q
pytest tests/test_journal_ingestion_contract.py tests/test_thesis_ingestion_contract.py tests/test_extended_ingestion_contract.py -q
pytest tests/test_database_ingestion_callbacks.py tests/test_unified_frontend_contract.py -q
```

Manual acceptance must show:

- One real journal PDF committed and searchable.
- One real Chinese thesis PDF committed and searchable.
- One real extended PDF committed and searchable.
- One duplicate upload blocked by default.
- One `committed_index_failed` job recovered by retry.
- Chinese app produces Chinese summaries.
- English app produces English summaries.
- Only the unified URL is used for daily frontend access.
