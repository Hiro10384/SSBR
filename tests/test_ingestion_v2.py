from __future__ import annotations

from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from scripts import literature_ingestion
from scripts.ingestion_db import Base, configure_engine, create_db_engine, database_url


@pytest.fixture()
def ingestion_db(monkeypatch, tmp_path):
    monkeypatch.setenv("SSBR_ALLOW_SQLITE_TEST_DB", "1")
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'ingestion.db'}")
    monkeypatch.setenv("SSBR_STORAGE_ROOT", str(tmp_path / "storage"))
    engine = create_db_engine()
    Base.metadata.create_all(engine)
    configure_engine(engine)
    yield tmp_path
    engine.dispose()


def _pdf(path: Path, body: bytes = b"%PDF-1.4\nfake\n") -> Path:
    path.write_bytes(body)
    return path


def _fake_draft(monkeypatch, tmp_path, *, validation_status: str = "pass", doc_id: str = "SSBR-V2"):
    monkeypatch.setattr(literature_ingestion, "DRAFT_ROOT", tmp_path / "drafts")

    def create(pdf_path, target_kb, options):
        if options.get("progress_callback"):
            options["progress_callback"]("summarizing", "fake summarizing")
        draft_id = "draft-v2-ready"
        draft_dir = literature_ingestion.DRAFT_ROOT / draft_id
        source_dir = tmp_path / "source" / doc_id
        draft_dir.mkdir(parents=True, exist_ok=True)
        source_dir.mkdir(parents=True, exist_ok=True)
        markdown = f"---\nsample_id: {doc_id}\nthesis_id: {doc_id}\ndocument_id: {doc_id}\n---\n\n# {doc_id}\n"
        (source_dir / "summary.md").write_text(markdown, encoding="utf-8")
        (draft_dir / "draft.json").write_text(
            """{
  "draft_id": "draft-v2-ready",
  "target_kb": "journal",
  "doc_id": "%s",
  "source_dir": "%s",
  "source_hash": "%s",
  "validation_output": "PASS"
}
"""
            % (doc_id, str(source_dir).replace("\\", "\\\\"), "a" * 64),
            encoding="utf-8",
        )
        return literature_ingestion.IngestionDraft(
            draft_id=draft_id,
            target_kb=target_kb,
            doc_id=doc_id,
            draft_dir=str(draft_dir),
            source_dir=str(source_dir),
            summary_markdown=markdown,
            validation_status=validation_status,
            warnings=["fake-warning"],
            source_hash="a" * 64,
        )

    monkeypatch.setattr(literature_ingestion, "create_ingestion_draft", create)


def test_database_url_rejects_sqlite_outside_tests(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///not-production.db")
    monkeypatch.delenv("SSBR_ALLOW_SQLITE_TEST_DB", raising=False)

    with pytest.raises(RuntimeError, match="SQLite is only allowed"):
        database_url()


def test_status_contract_matches_plan():
    from scripts import ingestion_jobs

    assert ingestion_jobs.STATUSES == {
        "queued",
        "running",
        "draft_ready",
        "validation_failed",
        "commit_failed",
        "committed",
        "committed_index_failed",
        "failed",
    }
    assert ingestion_jobs.STAGES == {
        "uploaded",
        "extracting",
        "summarizing",
        "validating",
        "draft",
        "committing",
        "indexing",
    }


def test_submit_and_worker_persist_draft_ready(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    pdf = _pdf(tmp_path / "paper.pdf")

    job = ingestion_jobs.submit_ingestion_job(pdf, "journal", options={"allow_duplicate": False}, created_by="tester", enqueue=False)
    assert job.status == "queued"
    assert job.source_hash
    assert Path(job.uploaded_pdf).is_file()

    finished = ingestion_jobs.run_ingestion_job(job.job_id)
    events = ingestion_jobs.list_ingestion_events(job.job_id)

    assert finished.status == "draft_ready"
    assert finished.stage == "draft"
    assert finished.draft_id == "draft-v2-ready"
    assert finished.doc_id == "SSBR-V2"
    assert "fake-warning" in finished.warnings
    assert any(event["event_type"] == "draft_generated" for event in events)


@pytest.mark.parametrize("target_kb", ["journal", "thesis", "patent"])
def test_worker_supports_all_target_kbs(monkeypatch, ingestion_db, tmp_path, target_kb):
    from scripts import ingestion_jobs

    doc_id = f"DOC-{target_kb.upper()}"
    _fake_draft(monkeypatch, tmp_path, doc_id=doc_id)
    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / f"{target_kb}.pdf"), target_kb, enqueue=False)

    finished = ingestion_jobs.run_ingestion_job(job.job_id)

    assert finished.status == "draft_ready"
    assert finished.target_kb == target_kb
    assert finished.doc_id == doc_id


def test_queue_failure_is_recorded_without_local_fallback(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    monkeypatch.delenv("SSBR_INGESTION_LOCAL_FALLBACK", raising=False)
    monkeypatch.setattr(
        ingestion_jobs,
        "_enqueue_celery_job",
        lambda _job_id: (_ for _ in ()).throw(RuntimeError("redis unavailable")),
    )
    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / "paper.pdf"), "journal", enqueue=True)
    events = ingestion_jobs.list_ingestion_events(job.job_id)

    assert job.status == "failed"
    assert job.error_code == "queue_unavailable"
    assert "redis unavailable" in job.error_message
    assert any(event["event_type"] == "queue_failed" for event in events)


def test_queue_failure_can_fall_back_to_local_worker(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    started = []
    monkeypatch.setenv("SSBR_INGESTION_LOCAL_FALLBACK", "true")
    monkeypatch.setattr(
        ingestion_jobs,
        "_enqueue_celery_job",
        lambda _job_id: (_ for _ in ()).throw(RuntimeError("redis unavailable")),
    )
    monkeypatch.setattr(ingestion_jobs, "_start_local_ingestion_thread", lambda job_id: started.append(job_id))

    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / "paper.pdf"), "journal", enqueue=True)
    events = ingestion_jobs.list_ingestion_events(job.job_id)

    assert job.status == "queued"
    assert job.error_code == ""
    assert started == [job.job_id]
    assert any(event["event_type"] == "queue_fallback" for event in events)


def test_cancelled_job_keeps_fixed_status_and_worker_skips(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / "paper.pdf"), "journal", enqueue=False)

    cancelled = ingestion_jobs.cancel_ingestion_job(job.job_id)
    after_worker = ingestion_jobs.run_ingestion_job(job.job_id)
    events = ingestion_jobs.list_ingestion_events(job.job_id)

    assert cancelled.status == "failed"
    assert cancelled.error_code == "cancelled"
    assert after_worker.status == "failed"
    assert after_worker.error_code == "cancelled"
    assert any(event["event_type"] == "worker_skipped" for event in events)


def test_journal_summarization_requires_explicit_journal_model(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.delenv("JOURNAL_LLM_MODEL", raising=False)
    monkeypatch.setenv("OPENAI_MODEL", "generic-model-should-not-be-used")

    with pytest.raises(literature_ingestion.IngestionError, match="JOURNAL_LLM_MODEL"):
        literature_ingestion._chat_json("system", "user")


def test_worker_routes_ingestion_to_dedicated_queue(monkeypatch):
    from scripts import ingestion_worker

    captured = {}

    class Result:
        id = "task-123"

    def fake_apply_async(*, args, queue):
        captured["args"] = args
        captured["queue"] = queue
        return Result()

    monkeypatch.setattr(ingestion_worker.run_job_task, "apply_async", fake_apply_async)

    assert ingestion_worker.enqueue_run_job("job-123") == "task-123"
    assert captured == {"args": ["job-123"], "queue": ingestion_worker.QUEUE_NAME}


def test_ingestion_engine_preserves_unicode_json_text():
    from scripts.ingestion_db import create_db_engine

    engine = create_db_engine("sqlite:///:memory:")
    serializer = getattr(engine.dialect, "_json_serializer", None)

    assert serializer is not None
    assert "\\u684c" not in serializer({"path": r"E:\桌面\SSBR"})
    assert "桌面" in serializer({"path": r"E:\桌面\SSBR"})


def test_portable_path_keeps_project_relative_paths():
    from scripts import ingestion_jobs

    path = ingestion_jobs.PROJECT_ROOT / "dataset" / "interpretations" / "DOC" / "summary.md"

    assert ingestion_jobs._portable_path(path) == "dataset/interpretations/DOC/summary.md"


def test_commit_records_index_failure_without_losing_commit(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(ok=True, output="PASS"),
    )
    monkeypatch.setattr(
        literature_ingestion,
        "commit_ingestion_draft",
        lambda **_kwargs: literature_ingestion.CommitResult(
            status="committed_index_failed",
            target_kb="journal",
            doc_id="SSBR-V2",
            summary_path=str(tmp_path / "journal" / "SSBR-V2" / "summary.md"),
            index_updated=0,
            message="已入库\n索引刷新失败：Embedding service is unavailable",
        ),
    )

    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / "paper.pdf"), "journal", enqueue=False)
    ingestion_jobs.run_ingestion_job(job.job_id)
    result = ingestion_jobs.commit_ingestion_job(job.job_id, edited_markdown="---\nsample_id: SSBR-V2\n---\n\n# edited\n")
    loaded = ingestion_jobs.get_ingestion_job(job.job_id)

    assert result.status == "committed_index_failed"
    assert loaded.status == "committed_index_failed"
    assert loaded.summary_path.endswith("summary.md")
    assert loaded.error_code == "index_refresh_failed"


def test_commit_restores_source_pdf_from_durable_upload(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(
            ok=True, output="PASS"
        ),
    )
    committed = {}

    def commit_with_source_pdf(**kwargs):
        metadata = literature_ingestion._load_draft_metadata(kwargs["draft_id"])
        source_pdf = Path(metadata["source_dir"]) / "source.pdf"
        committed["pdf_bytes"] = source_pdf.read_bytes()
        return literature_ingestion.CommitResult(
            status="committed",
            target_kb="journal",
            doc_id="SSBR-V2",
            summary_path=str(tmp_path / "journal" / "SSBR-V2" / "summary.md"),
            index_updated=1,
            message="committed",
        )

    monkeypatch.setattr(
        literature_ingestion, "commit_ingestion_draft", commit_with_source_pdf
    )
    pdf_bytes = b"%PDF-1.4\noriginal durable upload\n"
    job = ingestion_jobs.submit_ingestion_job(
        _pdf(tmp_path / "paper.pdf", body=pdf_bytes),
        "journal",
        enqueue=False,
    )
    ingestion_jobs.run_ingestion_job(job.job_id)

    result = ingestion_jobs.commit_ingestion_job(job.job_id)

    assert result.status == "committed"
    assert committed["pdf_bytes"] == pdf_bytes


def test_commit_failure_is_persisted_and_draft_remains_retryable(
    monkeypatch, ingestion_db, tmp_path
):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(
            ok=True, output="PASS"
        ),
    )
    monkeypatch.setattr(
        literature_ingestion,
        "commit_ingestion_draft",
        lambda **_kwargs: (_ for _ in ()).throw(
            PermissionError("[WinError 5] Access is denied")
        ),
    )
    job = ingestion_jobs.submit_ingestion_job(
        _pdf(tmp_path / "paper.pdf"), "journal", enqueue=False
    )
    ingestion_jobs.run_ingestion_job(job.job_id)

    with pytest.raises(PermissionError):
        ingestion_jobs.commit_ingestion_job(job.job_id)

    loaded = ingestion_jobs.get_ingestion_job(job.job_id)
    assert loaded.status == "commit_failed"
    assert loaded.stage == "committing"
    assert loaded.error_code == "index_access_denied"
    assert "WinError 5" in loaded.error_message
    assert loaded.draft_id == "draft-v2-ready"
    assert loaded.validation_output == "PASS"


def test_repeated_successful_commit_returns_same_result(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(
            ok=True, output="PASS"
        ),
    )
    calls = []

    def commit_once(**_kwargs):
        calls.append(1)
        return literature_ingestion.CommitResult(
            status="committed",
            target_kb="journal",
            doc_id="Journal-066",
            summary_path=str(tmp_path / "journal" / "Journal-066" / "summary.md"),
            index_updated=3,
            message="committed",
        )

    monkeypatch.setattr(literature_ingestion, "commit_ingestion_draft", commit_once)
    job = ingestion_jobs.submit_ingestion_job(
        _pdf(tmp_path / "paper.pdf"), "journal", enqueue=False
    )
    ingestion_jobs.run_ingestion_job(job.job_id)

    first = ingestion_jobs.commit_ingestion_job(job.job_id)
    second = ingestion_jobs.commit_ingestion_job(job.job_id)

    assert first.doc_id == second.doc_id == "Journal-066"
    assert len(calls) == 1


def test_retry_index_refreshes_only_job_source(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(ok=True, output="PASS"),
    )
    monkeypatch.setattr(
        literature_ingestion,
        "commit_ingestion_draft",
        lambda **_kwargs: literature_ingestion.CommitResult(
            status="committed_index_failed",
            target_kb="journal",
            doc_id="SSBR-V2",
            summary_path=str(tmp_path / "journal" / "SSBR-V2" / "summary.md"),
            index_updated=0,
            message="index failed",
        ),
    )
    refreshed = []
    monkeypatch.setattr(literature_ingestion, "refresh_source_index", lambda source: refreshed.append(source) or 5)

    job = ingestion_jobs.submit_ingestion_job(_pdf(tmp_path / "paper.pdf"), "journal", enqueue=False)
    ingestion_jobs.run_ingestion_job(job.job_id)
    ingestion_jobs.commit_ingestion_job(job.job_id, edited_markdown="---\nsample_id: SSBR-V2\n---\n\n# edited\n")
    retry = ingestion_jobs.retry_ingestion_job_index(job.job_id)
    loaded = ingestion_jobs.get_ingestion_job(job.job_id)

    assert retry.status == "committed"
    assert retry.index_updated == 5
    assert refreshed == ["journal"]
    assert loaded.message == "已入库并刷新索引，更新 5 个 chunk。"


def test_retry_derived_index_does_not_rebuild_primary_index(
    monkeypatch,
    ingestion_db,
    tmp_path,
):
    from scripts import build_derived_index, canonical_library, ingestion_jobs

    _fake_draft(monkeypatch, tmp_path)
    monkeypatch.setattr(
        literature_ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: literature_ingestion.ValidationReport(
            ok=True,
            output="PASS",
        ),
    )
    monkeypatch.setattr(
        literature_ingestion,
        "commit_ingestion_draft",
        lambda **_kwargs: literature_ingestion.CommitResult(
            status="committed_index_failed",
            target_kb="journal",
            doc_id="Journal-900",
            summary_path=str(
                tmp_path / "journal" / "Journal-900" / "summary.md"
            ),
            index_updated=4,
            message="Canonical commit succeeded; derived index failed.",
            index_scope="derived",
        ),
    )
    primary_refreshes = []
    monkeypatch.setattr(
        literature_ingestion,
        "refresh_source_index",
        lambda source: primary_refreshes.append(source) or 99,
    )
    batch = tmp_path / "batch"
    batch.mkdir()
    monkeypatch.setattr(
        canonical_library,
        "resolve_active_batch_root",
        lambda require_exists=True: batch,
    )
    derived_refreshes = []
    monkeypatch.setattr(
        build_derived_index,
        "build_derived_index",
        lambda root: derived_refreshes.append(Path(root)) or {
            "section_count": 42
        },
    )

    job = ingestion_jobs.submit_ingestion_job(
        _pdf(tmp_path / "paper.pdf"),
        "journal",
        enqueue=False,
    )
    ingestion_jobs.run_ingestion_job(job.job_id)
    first = ingestion_jobs.commit_ingestion_job(
        job.job_id,
        edited_markdown="---\nsample_id: Journal-900\n---\n\n# edited\n",
    )
    failed = ingestion_jobs.get_ingestion_job(job.job_id)
    retry = ingestion_jobs.retry_ingestion_job_index(job.job_id)

    assert first.index_scope == "derived"
    assert failed.error_code == "derived_index_refresh_failed"
    assert retry.status == "committed"
    assert retry.index_scope == "derived"
    assert retry.index_updated == 42
    assert primary_refreshes == []
    assert derived_refreshes == [batch]


def test_api_upload_creates_persistent_job(monkeypatch, ingestion_db, tmp_path):
    from scripts import ingestion_jobs
    from scripts.ingestion_api import router

    monkeypatch.setattr(ingestion_jobs, "_enqueue_celery_job", lambda job_id: None)
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    response = client.post(
        "/api/ingestion/jobs",
        data={"target_kb": "journal", "created_by": "api-tester", "options_json": "{}"},
        files={"file": ("paper.pdf", b"%PDF-1.4\nfake\n", "application/pdf")},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "queued"
    assert data["created_by"] == "api-tester"
    assert ingestion_jobs.get_ingestion_job(data["job_id"]).job_id == data["job_id"]
