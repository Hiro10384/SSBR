from pathlib import Path
from types import SimpleNamespace

import pytest


def _job(
    job_id: str,
    *,
    status: str = "draft_ready",
    position: int = 1,
    batch_id: str = "batch-test",
    locale: str = "zh",
):
    return SimpleNamespace(
        job_id=job_id,
        status=status,
        stage="draft" if status == "draft_ready" else "summarizing",
        target_kb="thesis",
        uploaded_pdf=f"{job_id}.pdf",
        updated_at="2026-08-06T00:00:00Z",
        draft_id=f"draft-{job_id}" if status in {"draft_ready", "commit_failed"} else "",
        draft_markdown=f"# canonical {job_id}",
        source_dir="",
        validation_output="PASS" if status == "draft_ready" else "",
        duplicate_path="",
        message="",
        error_code="",
        error_message="",
        warnings=[],
        options={
            "batch_id": batch_id,
            "batch_position": position,
            "batch_size": 2,
            "review_locale": locale,
            "original_filename": f"original-{job_id}.pdf",
        },
    )


@pytest.mark.parametrize("count", [1, 2, 3, 4, 5])
def test_normalize_upload_files_accepts_one_to_five_pdfs(count):
    from demo import database_app

    uploads = [SimpleNamespace(path=f"paper-{index}.pdf") for index in range(count)]

    assert database_app._normalize_upload_files(uploads) == [
        f"paper-{index}.pdf" for index in range(count)
    ]


@pytest.mark.parametrize(
    ("uploads", "message"),
    [([], "1"), ([f"paper-{index}.pdf" for index in range(6)], "5"), (["notes.txt"], "PDF")],
)
def test_normalize_upload_files_rejects_invalid_batch(uploads, message):
    from demo import database_app

    with pytest.raises(ValueError, match=message):
        database_app._normalize_upload_files(uploads)


def test_submit_batch_persists_one_batch_and_review_locale(monkeypatch):
    from demo import database_app

    captured = {}
    jobs = [_job("job-1", position=1), _job("job-2", position=2)]

    def fake_submit(pdf_files, target_kb, options, created_by):
        captured.update(
            pdf_files=pdf_files,
            target_kb=target_kb,
            options=options,
            created_by=created_by,
        )
        return jobs

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    monkeypatch.setattr(database_app, "submit_ingestion_batch", fake_submit)
    monkeypatch.setattr(database_app, "_job_view", lambda _job_value: tuple(range(10)))
    monkeypatch.setattr(database_app, "_job_choices", lambda: [])

    result = database_app.submit_job_batch(
        ["one.pdf", "two.pdf"], "thesis", "", "", "thesis", False, "reviewer"
    )

    assert captured["pdf_files"] == ["one.pdf", "two.pdf"]
    assert captured["target_kb"] == "thesis"
    assert captured["created_by"] == "reviewer"
    assert captured["options"]["review_locale"] == "en"
    assert result[0] == ["job-1", "job-2"]
    assert result[2:12] == tuple(range(10))


def test_batch_upload_does_not_apply_one_shared_title_or_id(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(
        database_app,
        "submit_ingestion_batch",
        lambda *_args, **_kwargs: pytest.fail("invalid batch must not be submitted"),
    )

    result = database_app.submit_job_batch(
        ["one.pdf", "two.pdf"], "thesis", "shared title", "shared-id", "thesis", False, ""
    )

    assert result[0] == []
    assert "单篇" in result[13]


@pytest.mark.parametrize(
    ("statuses", "expected"),
    [
        (["draft_ready", "draft_ready"], True),
        (["committed", "draft_ready"], True),
        (["committed", "committed"], False),
        (["running", "draft_ready"], False),
        (["validation_failed", "draft_ready"], False),
        (["failed", "draft_ready"], False),
        (["commit_failed", "draft_ready"], True),
    ],
)
def test_batch_commit_only_enables_when_every_remaining_draft_is_ready(statuses, expected):
    from demo import database_app

    jobs = [_job(f"job-{index}", status=status, position=index) for index, status in enumerate(statuses, 1)]

    assert database_app._batch_commit_enabled(jobs) is expected


def test_batch_status_lists_every_document_and_overall_progress(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "zh")
    jobs = [_job("job-1", status="draft_ready", position=1), _job("job-2", status="running", position=2)]

    rendered = database_app._format_batch_status(jobs)

    assert "2 篇" in rendered
    assert "original-job-1.pdf" in rendered
    assert "original-job-2.pdf" in rendered
    assert "1 / 2" in rendered


def test_batch_commit_uses_one_click_but_keeps_per_document_canonical_drafts(monkeypatch):
    from demo import database_app

    jobs = [_job("job-1", position=1, locale="en"), _job("job-2", position=2, locale="en")]
    jobs_by_id = {job.job_id: job for job in jobs}
    calls = []

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    monkeypatch.setattr(database_app, "get_ingestion_job", jobs_by_id.__getitem__)
    monkeypatch.setattr(database_app, "refresh_documents", lambda *_args: tuple(range(9)))
    monkeypatch.setattr(database_app, "clear_document_cache", lambda _target: None)
    monkeypatch.setattr(database_app, "_job_view", lambda _job_value: tuple(range(10)))

    def fake_commit(**kwargs):
        calls.append(kwargs)
        job = jobs_by_id[kwargs["job_id"]]
        job.status = "committed"
        return SimpleNamespace(status="committed", target_kb="thesis", doc_id=kwargs["job_id"])

    monkeypatch.setattr(database_app, "commit_ingestion_job", fake_commit)

    result = database_app.commit_job_batch(
        ["job-1", "job-2"], "job-1", "browser must not be canonical", False, "all", ""
    )

    assert [call["job_id"] for call in calls] == ["job-1", "job-2"]
    assert [call["edited_markdown"] for call in calls] == [
        "# canonical job-1",
        "# canonical job-2",
    ]
    assert "2" in result[0]


def test_batch_service_assigns_durable_batch_metadata(monkeypatch):
    from scripts import ingestion_jobs

    captured = []

    def fake_submit(pdf_path, target_kb, options, created_by, enqueue=True):
        captured.append((pdf_path, target_kb, options, created_by, enqueue))
        return _job(f"job-{len(captured)}", position=len(captured), batch_id=options["batch_id"])

    monkeypatch.setattr(ingestion_jobs, "submit_ingestion_job", fake_submit)

    jobs = ingestion_jobs.submit_ingestion_batch(
        [Path("one.pdf"), Path("two.pdf")],
        "thesis",
        options={"review_locale": "zh"},
        created_by="reviewer",
    )

    assert len(jobs) == 2
    assert captured[0][2]["batch_id"] == captured[1][2]["batch_id"]
    assert [entry[2]["batch_position"] for entry in captured] == [1, 2]
    assert all(entry[2]["batch_size"] == 2 for entry in captured)
    assert [entry[2]["original_filename"] for entry in captured] == ["one.pdf", "two.pdf"]


def test_database_page_uses_multi_file_upload_and_batch_commit_controls():
    from demo import database_app

    source = Path(database_app.__file__).read_text(encoding="utf-8")

    assert 'file_count="multiple"' in source
    assert "batch_job_ids = gr.State" in source
    assert "commit_batch_btn" in source
    assert "poll_job_batch" in source


def test_english_upload_widget_localizes_gradio_file_prompts():
    from demo import database_app

    source = Path(database_app.__file__).read_text(encoding="utf-8")

    assert '["将文件拖放到此处", "Drop files here"]' in source
    assert '["点击上传", "Click to upload"]' in source
