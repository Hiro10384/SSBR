from pathlib import Path
import re
from types import SimpleNamespace

import pytest

from scripts.kb_database import KnowledgeDocument, list_documents, read_document_by_key


@pytest.mark.parametrize("locale", ["zh", "en"])
def test_submit_job_persists_review_locale(monkeypatch, locale):
    from demo import database_app

    captured = {}
    sentinel = object()
    monkeypatch.setattr(database_app, "DATABASE_LOCALE", locale)

    def fake_submit(pdf_file, target_kb, options, created_by):
        captured.update(
            pdf_file=pdf_file,
            target_kb=target_kb,
            options=options,
            created_by=created_by,
        )
        return sentinel

    monkeypatch.setattr(database_app, "submit_ingestion_job", fake_submit)
    monkeypatch.setattr(database_app, "_job_view", lambda job: job)

    result = database_app.submit_job(
        "paper.pdf", "journal", "", "", "journal", False, "reviewer"
    )

    assert result is sentinel
    assert captured["options"]["review_locale"] == locale


def test_english_draft_preview_reads_english_projection(monkeypatch, tmp_path):
    from demo import database_app

    source_markdown = "# 中文源草稿\n\n中文正文。"
    english_markdown = "# English review draft\n\nEnglish evidence summary."
    (tmp_path / "summary_en.md").write_text(english_markdown, encoding="utf-8")
    job = SimpleNamespace(source_dir=str(tmp_path))

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    assert database_app._review_markdown(job, source_markdown) == english_markdown

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "zh")
    assert database_app._review_markdown(job, source_markdown) == source_markdown


def test_english_draft_preview_never_falls_back_to_chinese(monkeypatch, tmp_path):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    preview = database_app._review_markdown(
        SimpleNamespace(source_dir=str(tmp_path)), "# 中文源草稿\n\n中文正文。"
    )

    assert "legacy draft" in preview
    assert "中文源草稿" not in preview


def test_english_job_view_never_sends_chinese_source_to_browser(monkeypatch, tmp_path):
    from demo import database_app

    source_markdown = "# Chinese canonical source\n\n\u4e2d\u6587\u6e90\u8349\u7a3f"
    english_markdown = "# English review draft\n\nEnglish evidence summary."
    (tmp_path / "summary_en.md").write_text(english_markdown, encoding="utf-8")
    job = SimpleNamespace(
        job_id="job-en",
        draft_markdown=source_markdown,
        draft_id="draft-en",
        source_dir=str(tmp_path),
        status="draft_ready",
        stage="draft",
        target_kb="journal",
        uploaded_pdf="paper.pdf",
        updated_at="2026-07-22T00:00:00Z",
        duplicate_path="",
        message="",
        error_message="",
        warnings=[],
        validation_output="PASS",
    )

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    monkeypatch.setattr(database_app, "_job_choices", lambda: [])

    view = database_app._job_view(job)

    assert view[2]["value"] == ""
    assert view[2]["visible"] is False
    assert view[5] == english_markdown


def test_english_commit_reads_canonical_draft_server_side(monkeypatch):
    from demo import database_app

    captured = {}
    canonical = "# Canonical source\n\n\u4e2d\u6587\u6e90\u8349\u7a3f"
    job = SimpleNamespace(
        draft_markdown=canonical,
        target_kb="journal",
        status="committed",
        validation_output="PASS",
    )
    result = SimpleNamespace(target_kb="journal", doc_id="Journal-999")

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    monkeypatch.setattr(database_app, "get_ingestion_job", lambda _job_id: job)
    monkeypatch.setattr(database_app, "refresh_documents", lambda *_args: tuple(range(8)))
    monkeypatch.setattr(database_app, "clear_document_cache", lambda _target: None)
    monkeypatch.setattr(database_app, "_format_job_status", lambda _job: "status")
    monkeypatch.setattr(database_app, "_format_validation_report", lambda _job: "validation")

    def fake_commit(**kwargs):
        captured.update(kwargs)
        return result

    monkeypatch.setattr(database_app, "commit_ingestion_job", fake_commit)

    database_app.commit_job("job-en", "", False, "all", "")

    assert captured["edited_markdown"] == canonical


def test_english_job_status_note_is_rendered_in_english(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    job = SimpleNamespace(
        job_id="job-en",
        status="draft_ready",
        stage="draft",
        target_kb="journal",
        uploaded_pdf="paper.pdf",
        updated_at="2026-07-22T00:00:00Z",
        duplicate_path="",
        message="worker updated",
        error_message="",
        warnings=[],
    )

    rendered = database_app._format_job_status(job)

    assert "The background job has been updated" in rendered


def test_english_duplicate_job_status_is_fully_english(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    job = SimpleNamespace(
        job_id="job-en-duplicate",
        status="draft_ready",
        stage="draft",
        target_kb="journal",
        uploaded_pdf="paper.pdf",
        updated_at="2026-08-06T00:00:00Z",
        duplicate_path="existing-paper",
        message="",
        error_message="",
        warnings=[],
        options={"original_filename": "paper.pdf"},
    )

    rendered = database_app._format_job_status(job)

    assert "An identical document already exists" in rendered
    assert not re.search(r"[\u3400-\u9fff]", rendered)


def test_english_summarization_failure_has_actionable_non_commit_message(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    job = SimpleNamespace(
        job_id="job-en-failed",
        status="failed",
        stage="draft",
        target_kb="journal",
        uploaded_pdf="paper.pdf",
        updated_at="2026-08-06T00:00:00Z",
        duplicate_path="",
        message="",
        error_code="ingestion_failed",
        error_message="model validation failed",
        warnings=[],
        options={"original_filename": "paper.pdf"},
    )

    rendered = database_app._format_job_status(job)

    assert "summarization did not produce a valid draft" in rendered
    assert "resubmit this document" in rendered
    assert "commit did not complete" not in rendered


def test_english_validation_report_is_fully_english(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")
    job = SimpleNamespace(status="validation_failed", validation_output="FAIL")

    rendered = database_app._format_validation_report(job)

    assert "Validation failed" in rendered
    assert not re.search(r"[\u3400-\u9fff]", rendered)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("共 0 篇文档", "0 documents"),
        ("共 1 篇文档", "1 document"),
        ("共 2 篇文档", "2 documents"),
    ],
)
def test_english_document_count_uses_singular_and_plural(monkeypatch, source, expected):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")

    assert database_app._localize_database_text(source) == expected


def _journal_summary(sample_id: str = "SSBR-UP-TEST") -> str:
    return f"""---
sample_id: {sample_id}
visible_id: {sample_id}
knowledge_base: journal
document_type: journal_article
language: en
title: "Uploaded SSBR sample"
author: "tester"
year: 2026
text_quality: good
keywords:
  - SSBR
  - silica
updated_at: 2026-07-05
---

# {sample_id} Comprehensive Profile

The uploaded literature is summarized as a searchable SSBR knowledge-base record.
"""


def test_database_lists_and_reads_documents(monkeypatch, tmp_path):
    journal_root = tmp_path / "journal"
    thesis_root = tmp_path / "thesis"
    patent_root = tmp_path / "patent"
    for root in (journal_root, thesis_root, patent_root):
        root.mkdir()
    monkeypatch.setenv("RAG_JOURNAL_DIR", str(journal_root))
    monkeypatch.setenv("RAG_THESIS_DIR", str(thesis_root))
    monkeypatch.setenv("RAG_PATENT_DIR", str(patent_root))

    sample_dir = journal_root / "SSBR-UP-TEST"
    sample_dir.mkdir()
    (sample_dir / "summary_en.md").write_text(_journal_summary(), encoding="utf-8")

    docs = list_documents(source_type="journal", query="silica")

    assert len(docs) == 1
    assert docs[0].doc_id == "SSBR-UP-TEST"
    assert docs[0].source_label == "Journal Literature Database"
    assert "searchable SSBR" in read_document_by_key("journal::SSBR-UP-TEST")


def test_document_index_cache_reuses_and_invalidates_source_entries(monkeypatch, tmp_path):
    import scripts.kb_database as kb_database

    journal_root = tmp_path / "journal"
    thesis_root = tmp_path / "thesis"
    patent_root = tmp_path / "patent"
    for root in (journal_root, thesis_root, patent_root):
        root.mkdir()
    monkeypatch.setenv("RAG_JOURNAL_DIR", str(journal_root))
    monkeypatch.setenv("RAG_THESIS_DIR", str(thesis_root))
    monkeypatch.setenv("RAG_PATENT_DIR", str(patent_root))
    sample_dir = journal_root / "SSBR-UP-TEST"
    sample_dir.mkdir()
    summary_path = sample_dir / "summary_en.md"
    summary_path.write_text(_journal_summary(), encoding="utf-8")
    kb_database.clear_document_cache()

    build_calls = 0
    original_builder = kb_database._build_source_index

    def counting_builder(*args, **kwargs):
        nonlocal build_calls
        build_calls += 1
        return original_builder(*args, **kwargs)

    monkeypatch.setattr(kb_database, "_build_source_index", counting_builder)

    assert len(kb_database.list_documents(source_type="journal")) == 1
    assert len(kb_database.list_documents(source_type="journal")) == 1
    assert build_calls == 1

    summary_path.write_text(_journal_summary() + "\nNew cache invalidation term.\n", encoding="utf-8")
    assert len(kb_database.list_documents(source_type="journal", query="cache invalidation")) == 1
    assert build_calls == 2

    kb_database.clear_document_cache("journal")
    assert len(kb_database.list_documents(source_type="journal")) == 1
    assert build_calls == 3


def test_database_refresh_pages_rows_and_defers_document_preview(monkeypatch):
    from demo import database_app

    documents = [
        KnowledgeDocument(
            source_type="journal",
            source_label="Journal Literature Database",
            doc_id=f"SSBR-{index:03d}",
            title=f"Paginated paper {index}",
            author="Test Author",
            year="2026",
            summary_path=f"/tmp/SSBR-{index:03d}/summary.md",
            text_quality="good",
            updated_at="2026-07-13",
            keywords=["SSBR"],
        )
        for index in range(60)
    ]
    monkeypatch.setattr(database_app, "list_documents", lambda **_kwargs: documents)
    monkeypatch.setattr(
        database_app,
        "read_document_by_key",
        lambda _key: pytest.fail("初始分页不得读取整篇文献"),
    )

    first_page = database_app.refresh_documents("all", "", 1)
    last_page = database_app.refresh_documents("all", "", 99)

    (
        rows,
        selector_update,
        preview,
        pdf_update,
        count,
        page,
        page_status,
        previous_update,
        next_update,
    ) = first_page
    assert len(rows) == database_app.DOCUMENT_PAGE_SIZE == 25
    assert selector_update["value"] is None
    assert "Select a document" in preview
    assert pdf_update["visible"] is False
    assert count == "60 documents"
    assert page == 1
    assert page_status == "Page **1** of **3**"
    assert previous_update["interactive"] is False
    assert next_update["interactive"] is True

    (
        last_rows,
        _,
        _,
        _,
        _,
        last_page_number,
        last_page_status,
        previous_update,
        next_update,
    ) = last_page
    assert len(last_rows) == 10
    assert last_page_number == 3
    assert last_page_status == "Page **3** of **3**"
    assert previous_update["interactive"] is True
    assert next_update["interactive"] is False
    assert database_app._current_document_keys[0] == "journal::SSBR-050"


def test_database_table_row_preview_reads_full_summary(monkeypatch):
    from demo import database_app

    row = [
        "Journal-001",
        "Uploaded SSBR sample",
        "Journal Literature Database / Journal article",
        "English",
        "2026",
        "View details",
    ]
    database_app._current_document_keys = ["journal::SSBR-UP-TEST"]
    monkeypatch.setattr(database_app, "read_document_by_key", lambda _key: _journal_summary())

    class Event:
        index = (0, 2)

    preview = database_app.preview_table_row([row], Event())

    assert len(row) == len(database_app.TABLE_HEADERS)
    assert "Uploaded SSBR sample" in preview
    assert "Comprehensive Profile" in preview
    assert "SSBR-UP-TEST" not in preview
    assert database_app.TABLE_HEADERS[0] in {"可见 ID", "Visible ID"}


def test_database_document_detail_exposes_canonical_source_pdf(monkeypatch, tmp_path):
    from demo import database_app

    package = tmp_path / "Patent-001"
    package.mkdir()
    summary = package / "summary_en.md"
    summary.write_text(_journal_summary(), encoding="utf-8")
    source_pdf = package / "source.pdf"
    source_pdf.write_bytes(b"%PDF-1.4\n")
    document = KnowledgeDocument(
        source_type="patent",
        source_label="Patent Database",
        doc_id="Patent-001",
        title="Test patent",
        author="Inventor",
        year="2026",
        summary_path=str(summary),
        text_quality="good",
        updated_at="2026-07-26",
        keywords=["SSBR"],
        document_type="patent",
        language="en",
    )
    monkeypatch.setattr("scripts.kb_database.list_documents", lambda **_kwargs: [document])
    monkeypatch.setattr(database_app, "read_document_by_key", lambda _key: _journal_summary())

    preview, pdf_update = database_app.preview_document_with_pdf(
        "patent::Patent-001"
    )

    assert "Comprehensive Profile" in preview
    assert pdf_update["visible"] is True
    assert Path(pdf_update["value"]).resolve() == source_pdf.resolve()


def test_database_submit_job_requires_pdf():
    from demo.database_app import submit_job

    result = submit_job("", "journal", "", "", "journal", False, "tester")

    assert len(result) == 10
    assert "请先选择 PDF 文件" in result[6]


def test_document_table_renderer_escapes_content_and_preserves_columns():
    from demo import database_app

    row = ["<visible>", "A & B", "Journal", "en", "2026", 'Open "details"']
    rendered = database_app._render_document_table(
        [row], document_keys=['journal::A"<B']
    )

    assert '<table class="document-table">' in rendered
    assert "&lt;visible&gt;" in rendered
    assert "A &amp; B" in rendered
    assert 'title="Open &quot;details&quot;"' in rendered
    assert 'data-document-key="journal::A&quot;&lt;B"' in rendered
    assert 'tabindex="0"' in rendered
    assert 'aria-selected="false"' in rendered
    assert rendered.count("<td ") == len(database_app.TABLE_HEADERS)


def test_english_document_rows_and_fallback_labels_do_not_use_chinese(monkeypatch):
    monkeypatch.setenv("SSBR_LOCALE", "en")
    document = KnowledgeDocument(
        source_type="journal",
        source_label="Journal Literature Database",
        doc_id="Journal-001",
        title="",
        author="Example Author",
        year="2026",
        summary_path="/tmp/Journal-001/summary_en.md",
        text_quality="good",
        updated_at="2026-07-15",
        keywords=["SSBR"],
        document_type="journal_article",
        language="en",
    )

    row = document.to_row()

    assert row[1] == "Title unavailable"
    assert row[2] == "Journal Literature Database / Journal article"
    assert row[3] == "English"
    assert row[5] == "View details"
    assert "题名暂缺" not in document.display_label


def test_unified_thesis_row_shows_record_language_instead_of_library_language(monkeypatch):
    monkeypatch.setenv("SSBR_LOCALE", "en")
    document = KnowledgeDocument(
        source_type="thesis",
        source_label="Thesis Database",
        doc_id="Thesis-001",
        title="Effect of Silane Coupling Agents on Rheological Behavior",
        author="Example Author",
        year="2006",
        summary_path="/tmp/Thesis-001/summary_en.md",
        text_quality="good",
        updated_at="2026-07-17",
        keywords=["SSBR"],
        document_type="thesis",
        language="en",
    )

    row = document.to_row()

    assert row[2] == "Thesis Database / Thesis"
    assert row[3] == "English"


def test_english_preview_blocks_unlocalized_chinese_content(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", "en")

    preview = database_app._format_document_preview(
        "# 中文摘要\n\n这是一段尚未翻译的中文内容。",
        "[Journal Literature Database] English title",
    )

    assert "English summary is unavailable" in preview
    assert not re.search(r"[\u3400-\u9fff]", preview)


def test_document_table_callback_only_replaces_table_payload():
    from demo import database_app

    wrapped = database_app._document_table_callback(
        lambda: (
            [["ID", "Title", "Journal", "en", "2026", "Open"]],
            {
                "choices": [("Document label", "journal::DOC-001")],
                "value": None,
                "__type__": "update",
            },
            "unchanged",
        )
    )

    result = wrapped()

    assert '<table class="document-table">' in result[0]
    assert 'data-document-key="journal::DOC-001"' in result[0]
    assert result[2] == "unchanged"


def test_document_table_custom_event_opens_selected_document(monkeypatch):
    from demo import database_app

    monkeypatch.setattr(
        database_app,
        "read_document_by_key",
        lambda key: f"# Loaded\n\nSelected {key}",
    )

    class Event:
        key = "journal::DOC-CLICK"

    preview = database_app.preview_document_event(Event())

    assert "Loaded" in preview
    assert "journal::DOC-CLICK" in preview


def test_database_page_scopes_timer_to_ingestion_job_status():
    from demo import database_app

    source = Path(database_app.__file__).read_text(encoding="utf-8")

    assert "job_poll_timer = gr.Timer" in source
    assert "job_poll_timer.tick(" in source
    assert "inputs=[current_job_id, batch_job_ids]" in source
    assert "outputs=[*job_view_outputs, batch_status, commit_batch_btn, job_poll_timer]" in source
    assert "job_history.input(" in source


def test_programmatic_source_editor_updates_do_not_overwrite_localized_preview():
    from demo import database_app

    source = Path(database_app.__file__).read_text(encoding="utf-8")

    assert 'if DATABASE_LOCALE != "en":\n            draft_editor.input' in source
    assert "draft_editor.input(lambda text: text" in source
    assert "draft_editor.change(lambda text: text" not in source


@pytest.mark.parametrize(
    ("status", "expected"),
    [
        ("queued", True),
        ("running", True),
        ("draft_ready", False),
        ("validation_failed", False),
        ("commit_failed", False),
        ("committed", False),
        ("committed_index_failed", False),
        ("failed", False),
    ],
)
def test_ingestion_auto_refresh_only_continues_for_active_jobs(status, expected):
    from demo import database_app

    job = type("Job", (), {"status": status})()

    assert database_app._job_needs_auto_refresh(job) is expected


def test_ingestion_poll_refreshes_view_and_stops_at_terminal_status(monkeypatch):
    from demo import database_app

    job = type("Job", (), {"status": "draft_ready"})()
    monkeypatch.setattr(database_app, "get_ingestion_job", lambda _job_id: job)
    monkeypatch.setattr(database_app, "_job_view", lambda _job: tuple(range(10)))

    result = database_app.poll_current_job("job-1")

    assert result[:10] == tuple(range(10))
    assert result[10].active is False
    assert result[10].value == database_app.JOB_STATUS_POLL_INTERVAL_SECONDS


def test_ingestion_poll_retries_transient_read_errors_without_clearing_view(monkeypatch):
    from demo import database_app

    def fail_read(_job_id):
        raise RuntimeError("temporary")

    monkeypatch.setattr(database_app, "get_ingestion_job", fail_read)

    result = database_app.poll_current_job("job-1")

    assert len(result) == 11
    assert all(update.get("__type__") == "update" for update in result[:10])
    assert result[10].active is True


def test_database_refresh_button_has_scoped_large_centered_style():
    from demo import database_app

    source = Path(database_app.__file__).read_text(encoding="utf-8")

    assert 'elem_classes="database-refresh-button"' in source
    assert ".database-toolbar .database-refresh-button" in database_app.DATABASE_CSS
    assert "min-height: 72px" in database_app.DATABASE_CSS
    assert "font-size: 1.05rem" in database_app.DATABASE_CSS


def test_idle_ingestion_poll_skips_all_outputs():
    from demo import database_app

    result = database_app.refresh_current_job("")

    assert len(result) == 10
    assert all(update.get("__type__") == "update" for update in result)


@pytest.mark.parametrize("locale", ["zh", "en"])
def test_commit_failure_keeps_retry_enabled_and_localizes_reason(monkeypatch, locale):
    from demo import database_app

    monkeypatch.setattr(database_app, "DATABASE_LOCALE", locale)
    job = type(
        "Job",
        (),
        {
            "job_id": "job-1",
            "status": "commit_failed",
            "stage": "committing",
            "target_kb": "journal",
            "uploaded_pdf": "paper.pdf",
            "updated_at": "2026-07-18T00:00:00Z",
            "duplicate_path": "",
            "message": "",
            "error_code": "index_access_denied",
            "error_message": "[WinError 5] Access is denied",
            "warnings": [],
            "draft_id": "draft-1",
        },
    )()

    rendered = database_app._format_job_status(job)

    assert database_app._commit_enabled(job) is True
    assert "index_access_denied" in rendered
    if locale == "en":
        assert "formal library remains unchanged" in rendered
    else:
        assert "正式库保持原版本" in rendered


@pytest.mark.parametrize(
    ("review_locale", "expects_projection"),
    [("zh", False), ("en", True)],
)
def test_invalid_draft_builds_projection_only_for_english_review(
    monkeypatch, tmp_path, review_locale, expects_projection
):
    from scripts import bilingual_summary
    from scripts import literature_ingestion as ingestion

    draft_dir = tmp_path / "draft"
    source_dir = draft_dir / "work" / "SSBR-TEST"
    source_dir.mkdir(parents=True)
    (source_dir / "summary.md").write_text(
        "---\nsample_id: SSBR-TEST\ntitle: Test\nlanguage: zh-CN\n---\n# 测试\n\n中文草稿正文。\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(
        ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: ingestion.ValidationReport(ok=False, output="FAIL"),
    )
    calls = []

    def fake_projection(markdown, *, source_dir, model):
        calls.append((markdown, source_dir, model))
        return SimpleNamespace(model="test-model", manifest=lambda: {"outputs": {}})

    monkeypatch.setattr(bilingual_summary, "ensure_bilingual_draft", fake_projection)

    draft = ingestion._finalize_draft(
        "draft-1",
        draft_dir,
        "journal",
        source_dir,
        "a" * 64,
        model="test-model",
        review_locale=review_locale,
    )

    assert bool(calls) is expects_projection
    assert draft.validation_status == "fail"
    metadata = ingestion._read_json(draft_dir / "draft.json")
    assert metadata["review_locale"] == review_locale


def test_commit_draft_writes_target_and_refreshes_index(monkeypatch, tmp_path):
    from scripts import literature_ingestion as ingestion
    from scripts import canonical_library

    # This unit exercises the pre-cutover compatibility branch in isolation;
    # canonical publication is covered by test_canonical_ingestion.py.
    monkeypatch.setattr(
        canonical_library, "ACTIVE_BATCH_POINTER", tmp_path / "no-active-batch.json"
    )

    journal_root = tmp_path / "journal"
    thesis_root = tmp_path / "thesis"
    patent_root = tmp_path / "patent"
    for root in (journal_root, thesis_root, patent_root):
        root.mkdir()
    monkeypatch.setenv("RAG_JOURNAL_DIR", str(journal_root))
    monkeypatch.setenv("RAG_THESIS_DIR", str(thesis_root))
    monkeypatch.setenv("RAG_PATENT_DIR", str(patent_root))
    monkeypatch.setattr(ingestion, "DRAFT_ROOT", tmp_path / "drafts")
    monkeypatch.setattr(
        ingestion,
        "validate_markdown",
        lambda *_args, **_kwargs: ingestion.ValidationReport(ok=True, output="PASS"),
    )
    monkeypatch.setattr(ingestion, "refresh_source_index", lambda source_type: 7)

    source_dir = tmp_path / "draft-source" / "SSBR-UP-TEST"
    source_dir.mkdir(parents=True)
    (source_dir / "summary.md").write_text(_journal_summary(), encoding="utf-8")
    (source_dir / "source.json").write_text(
        '{"sha256":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}\n',
        encoding="utf-8",
    )
    draft_dir = ingestion.DRAFT_ROOT / "draft-1"
    draft_dir.mkdir(parents=True)
    (draft_dir / "draft.json").write_text(
        """{
  "draft_id": "draft-1",
  "target_kb": "journal",
  "doc_id": "SSBR-UP-TEST",
  "source_dir": "%s",
  "source_hash": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
}
"""
        % str(source_dir).replace("\\", "\\\\"),
        encoding="utf-8",
    )

    result = ingestion.commit_ingestion_draft("draft-1", refresh_index=True)

    assert result.status == "committed"
    assert result.index_updated == 7
    assert (journal_root / "SSBR-UP-TEST" / "summary.md").exists()


def test_document_library_hides_package_until_active_generation_contains_it(
    monkeypatch, tmp_path
):
    import sqlite3
    import canonical_library as compatibility_library
    from scripts import kb_database

    batch = tmp_path / "batch"
    journal = batch / "journal"
    for doc_id in ("Journal-001", "Journal-002"):
        package = journal / doc_id
        package.mkdir(parents=True)
        (package / "summary_en.md").write_text(
            f"---\nvisible_id: {doc_id}\ntitle: {doc_id}\n---\n# {doc_id}\n",
            encoding="utf-8",
        )
    lexical = tmp_path / "active.sqlite3"
    connection = sqlite3.connect(lexical)
    connection.execute("CREATE TABLE chunks (library TEXT, visible_id TEXT)")
    connection.execute(
        "INSERT INTO chunks(library, visible_id) VALUES ('journal', 'Journal-001')"
    )
    connection.commit()
    connection.close()
    source = type(
        "Source",
        (),
        {"root_dir": journal, "source_label": "Journal Literature Database"},
    )()
    monkeypatch.setattr(kb_database, "get_knowledge_sources", lambda: {"journal": source})
    monkeypatch.setattr(
        compatibility_library,
        "resolve_active_batch_root",
        lambda require_exists=False: batch,
    )
    monkeypatch.setattr(
        compatibility_library,
        "resolve_active_index_paths",
        lambda: {"lexical": lexical},
    )
    kb_database.clear_document_cache()

    documents = kb_database.list_documents("journal")

    assert [document.doc_id for document in documents] == ["Journal-001"]


def test_journal_doi_normalization_accepts_resolver_urls():
    from scripts.literature_ingestion import _normalize_doi_value

    assert (
        _normalize_doi_value(
            "https://doi.org/10.1016/j.polymertesting.2020.106431"
        )
        == "10.1016/j.polymertesting.2020.106431"
    )


def test_journal_chinese_label_normalization_covers_cure_metrics():
    from scripts.literature_ingestion import _normalize_journal_chinese_labels

    facts = {
        "performance_rows": [
            {"category": "Cure", "metric": "T90"},
            {"category": "Dispersion", "metric": "Payne effect (ΔG')"},
            {"metric": "MH-ML (APTES)"},
            {"metric": "Tc90 (APTES)"},
            {"metric": "RI (M280/M100)"},
            {"metric": "ΔG' (S-ESSBR12/ENR18)"},
        ]
    }

    normalized = _normalize_journal_chinese_labels(facts)

    assert normalized["performance_rows"][0]["category"] == "硫化性能"
    assert normalized["performance_rows"][0]["metric"] == "正硫化时间 T90"
    assert normalized["performance_rows"][1]["category"] == "分散性能"
    assert normalized["performance_rows"][1]["metric"] == "Payne效应幅值 ΔG'"
    assert normalized["performance_rows"][2]["metric"].startswith("最大/最小扭矩差")
    assert normalized["performance_rows"][3]["metric"].startswith("正硫化时间")
    assert normalized["performance_rows"][4]["metric"].startswith("补强指数")
    assert normalized["performance_rows"][5]["metric"].startswith("Payne效应幅值")
