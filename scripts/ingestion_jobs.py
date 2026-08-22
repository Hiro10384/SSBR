"""Durable ingestion job service for SSBR literature uploads."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
import threading
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from sqlalchemy import desc, select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from scripts import literature_ingestion
from scripts.ingestion_db import (
    IngestionCommit,
    IngestionDraft,
    IngestionEvent,
    IngestionFile,
    IngestionJob,
    session_scope,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STORAGE_ROOT = PROJECT_ROOT / "storage" / "ingestion"
TARGET_KBS = {"journal", "thesis", "patent"}
MIN_INGESTION_BATCH_FILES = 1
MAX_INGESTION_BATCH_FILES = 5
STATUSES = {
    "queued",
    "running",
    "draft_ready",
    "validation_failed",
    "commit_failed",
    "committed",
    "committed_index_failed",
    "failed",
}
STAGES = {"uploaded", "extracting", "summarizing", "validating", "draft", "committing", "indexing"}


class IngestionServiceError(RuntimeError):
    """Base error raised by the V2 ingestion service."""


class IngestionQueueError(IngestionServiceError):
    """Raised when a job cannot be submitted to Redis/Celery."""


@dataclass(frozen=True)
class IngestionJobView:
    job_id: str
    target_kb: str
    status: str
    stage: str
    created_at: str
    updated_at: str
    uploaded_pdf: str
    source_hash: str
    draft_id: str
    doc_id: str
    source_dir: str
    validation_output: str
    error_message: str
    created_by: str
    draft_markdown: str = ""
    message: str = ""
    summary_path: str = ""
    index_updated: int = 0
    options: dict[str, Any] | None = None
    warnings: list[str] | None = None
    duplicate_path: str = ""
    error_code: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "target_kb": self.target_kb,
            "status": self.status,
            "stage": self.stage,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "uploaded_pdf": self.uploaded_pdf,
            "source_hash": self.source_hash,
            "draft_id": self.draft_id,
            "doc_id": self.doc_id,
            "source_dir": self.source_dir,
            "validation_output": self.validation_output,
            "error_message": self.error_message,
            "created_by": self.created_by,
            "draft_markdown": self.draft_markdown,
            "message": self.message,
            "summary_path": self.summary_path,
            "index_updated": self.index_updated,
            "options": self.options or {},
            "warnings": self.warnings or [],
            "duplicate_path": self.duplicate_path,
            "error_code": self.error_code,
        }


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _iso(value: datetime | None) -> str:
    if not value:
        return ""
    if value.tzinfo is None:
        return value.isoformat(timespec="seconds")
    return value.astimezone(timezone.utc).isoformat(timespec="seconds")


def _time_key(value: datetime | None) -> float:
    return value.timestamp() if value else 0.0


def _new_id(prefix: str) -> str:
    return f"{prefix}_{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:12]}"


def storage_root() -> Path:
    return Path(os.environ.get("SSBR_STORAGE_ROOT") or DEFAULT_STORAGE_ROOT).expanduser().resolve()


def _safe_pdf_path(pdf_path: str | Path) -> Path:
    path = Path(pdf_path).expanduser().resolve()
    if not path.is_file() or path.suffix.lower() != ".pdf":
        raise IngestionServiceError(f"PDF not found or not a .pdf file: {path}")
    max_mb = int(os.environ.get("SSBR_UPLOAD_MAX_MB", "200"))
    if path.stat().st_size > max_mb * 1024 * 1024:
        raise IngestionServiceError(f"PDF exceeds upload limit: {max_mb} MB")
    return path


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _copy_to_stable_storage(pdf_path: Path, sha256: str) -> Path:
    target = storage_root() / "uploads" / sha256[:2] / f"{sha256}.pdf"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file() and _sha256_file(target) == sha256:
        return target
    with tempfile.NamedTemporaryFile(delete=False, dir=str(target.parent), suffix=".tmp") as tmp:
        tmp_path = Path(tmp.name)
    try:
        shutil.copy2(pdf_path, tmp_path)
        if _sha256_file(tmp_path) != sha256:
            raise IngestionServiceError("Stored upload hash mismatch.")
        os.replace(tmp_path, target)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()
    return target


def _validate_target(target_kb: str) -> str:
    normalized = (target_kb or "").strip().lower()
    if normalized not in TARGET_KBS:
        raise ValueError("target_kb must be journal, thesis, or patent")
    return normalized


def _event(
    session: Session,
    job: IngestionJob,
    event_type: str,
    message: str = "",
    payload: dict[str, Any] | None = None,
) -> None:
    session.add(
        IngestionEvent(
            event_id=_new_id("evt"),
            job_id=job.job_id,
            event_type=event_type,
            status=job.status,
            stage=job.stage,
            message=message,
            payload_json=payload or {},
            created_at=_utcnow(),
        )
    )


def _set_job_state(
    session: Session,
    job: IngestionJob,
    *,
    status: str | None = None,
    stage: str | None = None,
    message: str = "",
    error_code: str = "",
    error_message: str = "",
    event_type: str = "state_changed",
    payload: dict[str, Any] | None = None,
) -> None:
    if status is not None:
        if status not in STATUSES:
            raise ValueError(f"Invalid ingestion status: {status}")
        job.status = status
    if stage is not None:
        if stage not in STAGES:
            raise ValueError(f"Invalid ingestion stage: {stage}")
        job.stage = stage
    job.error_code = error_code
    job.error_message = error_message
    job.updated_at = _utcnow()
    _event(session, job, event_type, message, payload)


def _get_job(session: Session, job_id: str, *, for_update: bool = False) -> IngestionJob:
    stmt = (
        select(IngestionJob)
        .where(IngestionJob.job_id == job_id)
        .options(
            selectinload(IngestionJob.file),
            selectinload(IngestionJob.draft),
            selectinload(IngestionJob.commits),
            selectinload(IngestionJob.events),
        )
    )
    if for_update and session.get_bind().dialect.name == "postgresql":
        stmt = stmt.with_for_update()
    job = session.execute(stmt).scalar_one_or_none()
    if job is None:
        raise FileNotFoundError(f"Ingestion job not found: {job_id}")
    return job


def _last_event_message(job: IngestionJob) -> str:
    if not job.events:
        return ""
    last = max(job.events, key=lambda event: _time_key(event.created_at))
    return last.message or ""


def _last_commit(job: IngestionJob) -> IngestionCommit | None:
    if not job.commits:
        return None
    return max(job.commits, key=lambda item: _time_key(item.committed_at))


def _display_message(job: IngestionJob, commit: IngestionCommit | None) -> str:
    if job.status == "committed" and commit:
        return f"已入库并刷新索引，更新 {commit.index_updated_chunks} 个 chunk。"
    if job.status == "committed_index_failed" and job.error_message:
        return job.error_message
    return _last_event_message(job)


def _view(job: IngestionJob) -> IngestionJobView:
    draft = job.draft
    commit = _last_commit(job)
    return IngestionJobView(
        job_id=job.job_id,
        target_kb=job.target_kb,
        status=job.status,
        stage=job.stage,
        created_at=_iso(job.created_at),
        updated_at=_iso(job.updated_at),
        uploaded_pdf=job.file.storage_path if job.file else "",
        source_hash=job.file.sha256 if job.file else "",
        draft_id=job.draft_id,
        doc_id=job.doc_id,
        source_dir=draft.source_dir if draft else "",
        validation_output=draft.validation_report if draft else "",
        error_message=job.error_message,
        created_by=job.created_by,
        draft_markdown=draft.markdown if draft else "",
        message=_display_message(job, commit),
        summary_path=commit.target_path if commit else "",
        index_updated=commit.index_updated_chunks if commit else 0,
        options=dict(job.options_json or {}),
        warnings=list(draft.warnings_json or []) if draft else [],
        duplicate_path=job.duplicate_path,
        error_code=job.error_code,
    )


def _fresh_view(session: Session, job_id: str) -> IngestionJobView:
    session.flush()
    session.expire_all()
    return _view(_get_job(session, job_id))


def _find_existing_document(target_kb: str, source_hash: str) -> str:
    try:
        duplicate = literature_ingestion._find_duplicate(target_kb, source_hash)
    except Exception:
        return ""
    return str(duplicate) if duplicate else ""


def _portable_path(path_value: str | Path) -> str:
    path = Path(path_value)
    try:
        return path.resolve().relative_to(PROJECT_ROOT).as_posix()
    except Exception:
        return str(path_value)


def _doc_id_from_markdown(target_kb: str, markdown: str, fallback: str) -> str:
    try:
        metadata = literature_ingestion._extract_front_matter(markdown)
    except Exception:
        return fallback
    keys = {
        "journal": ("sample_id",),
        "thesis": ("visible_id", "thesis_id", "document_id"),
        "patent": ("visible_id", "publication_number", "document_id"),
    }[target_kb]
    for key in keys:
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    return fallback


def _store_upload(session: Session, pdf_path: str | Path, uploaded_by: str) -> IngestionFile:
    source = _safe_pdf_path(pdf_path)
    sha256 = _sha256_file(source)
    stable_path = _copy_to_stable_storage(source, sha256)
    existing = session.execute(select(IngestionFile).where(IngestionFile.sha256 == sha256)).scalar_one_or_none()
    if existing:
        return existing
    file_row = IngestionFile(
        file_id=f"file_{sha256[:32]}",
        sha256=sha256,
        original_name=source.name,
        storage_path=str(stable_path),
        size_bytes=stable_path.stat().st_size,
        mime_type="application/pdf",
        uploaded_by=(uploaded_by or "").strip(),
    )
    session.add(file_row)
    try:
        session.flush()
    except IntegrityError:
        session.rollback()
        existing = session.execute(select(IngestionFile).where(IngestionFile.sha256 == sha256)).scalar_one()
        return existing
    return file_row


def _enqueue_celery_job(job_id: str) -> None:
    from scripts.ingestion_worker import enqueue_run_job

    enqueue_run_job(job_id)


def _local_fallback_enabled() -> bool:
    return os.environ.get("SSBR_INGESTION_LOCAL_FALLBACK", "").strip().lower() in {"1", "true", "yes", "on"}


def _redis_queue_reachable() -> bool:
    redis_url = os.environ.get("REDIS_URL", "")
    parsed = urlparse(redis_url)
    if parsed.scheme not in {"redis", "rediss"}:
        return False
    try:
        import redis

        client = redis.Redis.from_url(redis_url, socket_connect_timeout=0.5, socket_timeout=0.5)
        client.ping()
    except Exception:
        return False
    return True


def _start_local_ingestion_thread(job_id: str) -> None:
    thread = threading.Thread(
        target=run_ingestion_job,
        args=(job_id,),
        name=f"ssbr-ingestion-{job_id}",
        daemon=True,
    )
    thread.start()


def _fallback_to_local_worker(job_id: str, reason: str) -> IngestionJobView:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        _event(
            session,
            job,
            "queue_fallback",
            f"Redis/Celery 队列不可用，已切换到本机后台归纳：{reason}",
            {"queue_error": reason},
        )
        view = _fresh_view(session, job_id)
    _start_local_ingestion_thread(job_id)
    return view


def submit_ingestion_job(
    pdf_path: str | Path,
    target_kb: str,
    options: dict[str, Any] | None = None,
    created_by: str | None = None,
    *,
    enqueue: bool = True,
) -> IngestionJobView:
    target = _validate_target(target_kb)
    clean_options = dict(options or {})
    clean_options.setdefault("original_filename", Path(pdf_path).name)
    actor = (created_by or "").strip()
    with session_scope() as session:
        file_row = _store_upload(session, pdf_path, actor)
        duplicate_path = _find_existing_document(target, file_row.sha256)
        job = IngestionJob(
            job_id=_new_id("job"),
            file_id=file_row.file_id,
            target_kb=target,
            status="queued",
            stage="uploaded",
            created_by=actor,
            options_json=clean_options,
            duplicate_path=duplicate_path,
        )
        session.add(job)
        session.flush()
        _event(
            session,
            job,
            "job_submitted",
            "任务已提交到 V2 持久化队列，等待 Celery worker 归纳。",
            {"duplicate_path": duplicate_path},
        )
        view = _fresh_view(session, job.job_id)

    if enqueue:
        if _local_fallback_enabled() and not _redis_queue_reachable():
            return _fallback_to_local_worker(view.job_id, "redis unavailable")
        try:
            _enqueue_celery_job(view.job_id)
        except Exception as exc:
            if _local_fallback_enabled():
                return _fallback_to_local_worker(view.job_id, str(exc))
            with session_scope() as session:
                job = _get_job(session, view.job_id, for_update=True)
                _set_job_state(
                    session,
                    job,
                    status="failed",
                    stage="uploaded",
                    error_code="queue_unavailable",
                    error_message=str(exc),
                    event_type="queue_failed",
                    message=f"Redis/Celery 队列不可用，任务未开始：{exc}",
                )
                view = _fresh_view(session, view.job_id)
    return view


def submit_ingestion_batch(
    pdf_paths: list[str | Path] | tuple[str | Path, ...],
    target_kb: str,
    options: dict[str, Any] | None = None,
    created_by: str | None = None,
    *,
    enqueue: bool = True,
) -> list[IngestionJobView]:
    """Submit one durable ingestion job per PDF under a shared batch id.

    The existing per-document job remains the unit of extraction, validation,
    retry, and commit. Batch metadata is persisted in ``options_json`` so both
    localized interfaces can reconstruct the group without a schema migration.
    """

    paths = list(pdf_paths or [])
    if not MIN_INGESTION_BATCH_FILES <= len(paths) <= MAX_INGESTION_BATCH_FILES:
        raise IngestionServiceError(
            f"An ingestion batch must contain {MIN_INGESTION_BATCH_FILES} to "
            f"{MAX_INGESTION_BATCH_FILES} PDF files."
        )

    batch_id = _new_id("batch")
    batch_size = len(paths)
    base_options = dict(options or {})
    jobs: list[IngestionJobView] = []
    for position, pdf_path in enumerate(paths, start=1):
        job_options = {
            **base_options,
            "batch_id": batch_id,
            "batch_position": position,
            "batch_size": batch_size,
            "original_filename": Path(pdf_path).name,
        }
        jobs.append(
            submit_ingestion_job(
                pdf_path,
                target_kb,
                options=job_options,
                created_by=created_by,
                enqueue=enqueue,
            )
        )
    return jobs


def _update_progress(job_id: str, stage: str, message: str = "") -> None:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        if job.error_code == "cancelled":
            return
        _set_job_state(
            session,
            job,
            status="running",
            stage=stage,
            message=message,
            event_type="progress",
        )


def _friendly_error(exc: Exception) -> tuple[str, str, str]:
    text_value = str(exc)
    lowered = text_value.lower()
    if isinstance(exc, literature_ingestion.DuplicateDocumentError) or "duplicate" in lowered or "已存在" in text_value:
        return "failed", "duplicate_pdf", f"重复 PDF：{text_value}"
    if "needs_ocr" in lowered or "ocr" in lowered:
        return "failed", "needs_ocr", "PDF 文本质量不足，需要先 OCR 后再上传归纳。"
    if "api_key" in lowered or "model" in lowered:
        return "failed", "llm_config_missing", f"LLM 配置缺失或模型不可用：{text_value}"
    if "quota" in lowered or "429" in lowered or "额度" in text_value:
        return "failed", "llm_quota_or_rate_limit", f"模型额度或限流问题：{text_value}"
    if "timeout" in lowered or "timed out" in lowered:
        return "failed", "network_timeout", f"网络或模型响应超时：{text_value}"
    return "failed", "ingestion_failed", f"任务失败：{text_value}"


def _friendly_commit_error(exc: Exception) -> tuple[str, str]:
    """Return a stable code and actionable message for a retryable commit."""

    text_value = str(exc)
    lowered = text_value.lower()
    if exc.__class__.__name__ == "CanonicalCommitBusyError" or "being committed" in lowered:
        return "commit_busy", "Another document is being committed. This draft remains safe to retry."
    if isinstance(exc, PermissionError) or "winerror 5" in lowered or "access is denied" in lowered:
        return (
            "index_access_denied",
            "The index publisher could not access a generated artifact. The active library was not changed.",
        )
    if "already exists" in lowered or "duplicate" in lowered:
        return "duplicate_pdf", text_value
    if "embedding" in lowered:
        return "embedding_failed", text_value
    if exc.__class__.__name__ == "BilingualSummaryError" or "bilingual" in lowered or "localiz" in lowered:
        return (
            "bilingual_localization_failed",
            "The bilingual summary could not pass the language/evidence consistency gate. "
            "The active library was not changed; the draft remains safe to retry. "
            f"Details: {text_value}",
        )
    return "commit_failed", text_value or "The canonical commit did not complete."


def run_ingestion_job(job_id: str) -> IngestionJobView:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        if job.error_code == "cancelled":
            _event(session, job, "worker_skipped", "任务已取消，worker 未执行。")
            return _fresh_view(session, job_id)
        if job.status not in {"queued", "failed"}:
            _event(session, job, "worker_skipped", f"当前状态 {job.status} 不允许开始归纳。")
            return _fresh_view(session, job_id)
        _set_job_state(
            session,
            job,
            status="running",
            stage="extracting",
            message="正在读取上传 PDF。",
            event_type="worker_started",
        )
        pdf_path = job.file.storage_path
        target_kb = job.target_kb
        options = dict(job.options_json or {})

    options["progress_callback"] = lambda stage, message="": _update_progress(job_id, stage, message)
    options.setdefault("overwrite_draft", True)

    try:
        draft = literature_ingestion.create_ingestion_draft(pdf_path, target_kb, options=options)
        draft_metadata = literature_ingestion._load_draft_metadata(draft.draft_id)
        validation_report = str(draft_metadata.get("validation_output") or "")
        status = "draft_ready" if draft.validation_status == "pass" else "validation_failed"
        message = (
            "草稿已生成，请人工复核后确认入库。"
            if status == "draft_ready"
            else "草稿已生成，但 Markdown schema 校验未通过，请编辑后重新校验。"
        )
        with session_scope() as session:
            job = _get_job(session, job_id, for_update=True)
            existing_draft = job.draft
            if existing_draft:
                existing_draft.source_dir = draft.source_dir
                existing_draft.markdown = draft.summary_markdown
                existing_draft.validation_status = draft.validation_status
                existing_draft.validation_report = validation_report
                existing_draft.warnings_json = list(draft.warnings or [])
                existing_draft.version += 1
                existing_draft.updated_at = _utcnow()
            else:
                session.add(
                    IngestionDraft(
                        draft_id=draft.draft_id,
                        job_id=job.job_id,
                        source_dir=draft.source_dir,
                        markdown=draft.summary_markdown,
                        validation_status=draft.validation_status,
                        validation_report=validation_report,
                        warnings_json=list(draft.warnings or []),
                    )
                )
            job.draft_id = draft.draft_id
            job.doc_id = draft.doc_id
            job.duplicate_path = _find_existing_document(job.target_kb, draft.source_hash)
            _set_job_state(
                session,
                job,
                status=status,
                stage="draft",
                error_code="",
                error_message="" if status == "draft_ready" else validation_report,
                event_type="draft_generated",
                message=message,
                payload={"draft_id": draft.draft_id, "doc_id": draft.doc_id},
            )
            return _fresh_view(session, job_id)
    except Exception as exc:
        status, code, message = _friendly_error(exc)
        with session_scope() as session:
            job = _get_job(session, job_id, for_update=True)
            _set_job_state(
                session,
                job,
                status=status,
                stage="extracting" if code == "needs_ocr" else "draft",
                error_code=code,
                error_message=str(exc),
                event_type="job_failed",
                message=message,
            )
            return _fresh_view(session, job_id)


def get_ingestion_job(job_id: str) -> IngestionJobView:
    with session_scope() as session:
        return _view(_get_job(session, job_id))


def list_ingestion_jobs(limit: int = 50) -> list[IngestionJobView]:
    with session_scope() as session:
        jobs = (
            session.execute(
                select(IngestionJob)
                .options(
                    selectinload(IngestionJob.file),
                    selectinload(IngestionJob.draft),
                    selectinload(IngestionJob.commits),
                    selectinload(IngestionJob.events),
                )
                .order_by(desc(IngestionJob.created_at))
                .limit(limit)
            )
            .scalars()
            .all()
        )
        return [_view(job) for job in jobs]


def list_ingestion_events(job_id: str) -> list[dict[str, Any]]:
    with session_scope() as session:
        _get_job(session, job_id)
        events = (
            session.execute(
                select(IngestionEvent)
                .where(IngestionEvent.job_id == job_id)
                .order_by(IngestionEvent.created_at.asc())
            )
            .scalars()
            .all()
        )
        return [
            {
                "event_id": event.event_id,
                "event_type": event.event_type,
                "status": event.status,
                "stage": event.stage,
                "message": event.message,
                "payload": dict(event.payload_json or {}),
                "created_at": _iso(event.created_at),
            }
            for event in events
        ]


def _write_draft_markdown_to_source(draft: IngestionDraft, markdown: str) -> None:
    source_dir = Path(draft.source_dir)
    source_dir.mkdir(parents=True, exist_ok=True)
    (source_dir / "summary.md").write_text(markdown, encoding="utf-8")


def _ensure_draft_source_pdf(job: IngestionJob) -> Path:
    if not job.draft:
        raise IngestionServiceError("Job has no draft source directory.")
    if not job.file:
        raise IngestionServiceError("Job has no durable source PDF record.")

    stored_pdf = Path(job.file.storage_path)
    if not stored_pdf.is_file():
        raise IngestionServiceError(f"Stored source PDF is missing: {stored_pdf}")
    expected_hash = str(job.file.sha256 or "").strip().lower()
    if expected_hash and _sha256_file(stored_pdf).lower() != expected_hash:
        raise IngestionServiceError("Stored source PDF hash mismatch.")

    source_dir = Path(job.draft.source_dir)
    source_dir.mkdir(parents=True, exist_ok=True)
    source_pdf = source_dir / "source.pdf"
    if source_pdf.is_file():
        if expected_hash and _sha256_file(source_pdf).lower() != expected_hash:
            raise IngestionServiceError("Draft source PDF hash mismatch.")
        return source_pdf

    with tempfile.NamedTemporaryFile(
        delete=False, dir=str(source_dir), suffix=".pdf.tmp"
    ) as tmp:
        tmp_path = Path(tmp.name)
    try:
        shutil.copy2(stored_pdf, tmp_path)
        if expected_hash and _sha256_file(tmp_path).lower() != expected_hash:
            raise IngestionServiceError("Restored draft source PDF hash mismatch.")
        os.replace(tmp_path, source_pdf)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()
    return source_pdf


def _refresh_draft_file_metadata(draft: IngestionDraft, job: IngestionJob, validation_output: str) -> None:
    draft_meta_path = Path(literature_ingestion.DRAFT_ROOT) / draft.draft_id / "draft.json"
    if not draft_meta_path.is_file():
        return
    data = json.loads(draft_meta_path.read_text(encoding="utf-8"))
    data["doc_id"] = job.doc_id
    data["source_dir"] = draft.source_dir
    data["validation_output"] = validation_output
    data["validation_status"] = draft.validation_status
    draft_meta_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def save_ingestion_draft(job_id: str, markdown: str, actor: str | None = None) -> IngestionJobView:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        if not job.draft:
            raise IngestionServiceError("Job has no draft to edit.")
        job.draft.markdown = markdown or ""
        job.doc_id = _doc_id_from_markdown(job.target_kb, job.draft.markdown, job.doc_id)
        job.draft.validation_status = "edited_unvalidated"
        job.draft.version += 1
        job.draft.updated_at = _utcnow()
        _write_draft_markdown_to_source(job.draft, job.draft.markdown)
        _set_job_state(
            session,
            job,
            status="validation_failed",
            stage="draft",
            error_code="draft_edited_unvalidated",
            error_message="草稿已编辑，需要重新校验后才能入库。",
            event_type="draft_saved",
            message=f"草稿已保存，版本 {job.draft.version}，提交人：{actor or job.created_by or 'unknown'}。",
        )
        return _fresh_view(session, job_id)


def validate_ingestion_job(job_id: str, markdown: str | None = None) -> IngestionJobView:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        if not job.draft:
            raise IngestionServiceError("Job has no draft to validate.")
        if markdown is not None:
            job.draft.markdown = markdown
            job.draft.version += 1
            _write_draft_markdown_to_source(job.draft, markdown)
        job.doc_id = _doc_id_from_markdown(job.target_kb, job.draft.markdown, job.doc_id)
        validation = literature_ingestion.validate_markdown(job.target_kb, job.draft.markdown, source_dir=job.draft.source_dir)
        job.draft.validation_status = "pass" if validation.ok else "fail"
        job.draft.validation_report = validation.output
        job.draft.updated_at = _utcnow()
        status = "draft_ready" if validation.ok else "validation_failed"
        _refresh_draft_file_metadata(job.draft, job, validation.output)
        _set_job_state(
            session,
            job,
            status=status,
            stage="draft",
            error_code="" if validation.ok else "validation_failed",
            error_message="" if validation.ok else validation.output,
            event_type="draft_validated",
            message="草稿校验通过，可以确认入库。" if validation.ok else "草稿校验未通过，已阻止入库。",
        )
        return _fresh_view(session, job_id)


def _acquire_kb_write_lock(session: Session, target_kb: str) -> None:
    dialect = session.get_bind().dialect.name
    if dialect == "postgresql":
        # All three libraries share the same lexical/field/vector manifests,
        # so cross-library commits must be serialized as well.
        session.execute(
            text("SELECT pg_advisory_xact_lock(hashtext(:lock_key))"),
            {"lock_key": "ssbr_canonical_ingestion"},
        )
        return
    if os.environ.get("SSBR_ALLOW_SQLITE_TEST_DB") == "1":
        return
    raise RuntimeError("Knowledge-base commit lock requires PostgreSQL advisory locks.")


def _existing_commit_result(job: IngestionJob) -> literature_ingestion.CommitResult | None:
    commit = _last_commit(job)
    if commit is None or job.status not in {"committed", "committed_index_failed"}:
        return None
    return literature_ingestion.CommitResult(
        status=commit.index_status,
        target_kb=job.target_kb,
        doc_id=job.doc_id,
        summary_path=commit.target_path,
        index_updated=commit.index_updated_chunks,
        message=_display_message(job, commit),
        index_scope=(
            "derived"
            if job.error_code == "derived_index_refresh_failed"
            else "primary"
            if job.error_code == "index_refresh_failed"
            else ""
        ),
    )


def commit_ingestion_job(
    job_id: str,
    edited_markdown: str | None = None,
    overwrite: bool = False,
    refresh_index: bool = True,
    committed_by: str | None = None,
) -> literature_ingestion.CommitResult:
    # Phase 1 is deliberately short and durable.  Draft edits and the running
    # state must survive a later filesystem/provider exception.
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        existing_result = _existing_commit_result(job)
        if existing_result is not None:
            return existing_result
        if not job.draft:
            raise IngestionServiceError("Job has no draft to commit yet.")
        if job.status not in {"draft_ready", "validation_failed", "commit_failed", "running"}:
            raise IngestionServiceError(f"Job status {job.status} cannot be committed.")
        if job.status == "running" and job.stage != "committing":
            raise IngestionServiceError(f"Job is still active in stage {job.stage}.")
        if (
            job.status == "running"
            and edited_markdown is not None
            and edited_markdown != job.draft.markdown
        ):
            raise IngestionServiceError(
                "The commit is already running; draft changes cannot be applied concurrently."
            )
        _ensure_draft_source_pdf(job)
        if edited_markdown is not None and edited_markdown != job.draft.markdown:
            job.draft.markdown = edited_markdown
            job.draft.version += 1
            _write_draft_markdown_to_source(job.draft, edited_markdown)
        job.doc_id = _doc_id_from_markdown(job.target_kb, job.draft.markdown, job.doc_id)
        validation = literature_ingestion.validate_markdown(job.target_kb, job.draft.markdown, source_dir=job.draft.source_dir)
        job.draft.validation_status = "pass" if validation.ok else "fail"
        job.draft.validation_report = validation.output
        _refresh_draft_file_metadata(job.draft, job, validation.output)
        if not validation.ok:
            _set_job_state(
                session,
                job,
                status="validation_failed",
                stage="draft",
                error_code="validation_failed",
                error_message=validation.output,
                event_type="commit_blocked",
                message="Markdown schema 校验未通过，未写入知识库。",
            )
            return literature_ingestion.CommitResult(
                status="validation_failed",
                target_kb=job.target_kb,
                doc_id=job.doc_id,
                summary_path="",
                index_updated=0,
                message=validation.output,
            )
        _set_job_state(session, job, status="running", stage="committing", event_type="commit_started", message="正在写入共享知识库。")
        target_kb = job.target_kb
        draft_id = job.draft.draft_id
        draft_markdown = job.draft.markdown

    # Phase 2 owns only the cross-process writer lock.  It does not keep draft
    # ORM changes in a transaction that would be rolled back with the publisher.
    try:
        with session_scope() as lock_session:
            _acquire_kb_write_lock(lock_session, target_kb)
            result = literature_ingestion.commit_ingestion_draft(
                draft_id=draft_id,
                edited_markdown=draft_markdown,
                overwrite=overwrite,
                refresh_index=refresh_index,
            )
    except Exception as exc:
        code, message = _friendly_commit_error(exc)
        # This separate transaction is the key durability boundary: the user
        # sees the real failure and the validated draft remains retryable.
        with session_scope() as session:
            job = _get_job(session, job_id, for_update=True)
            if _existing_commit_result(job) is None:
                _set_job_state(
                    session,
                    job,
                    status="commit_failed",
                    stage="committing",
                    error_code=code,
                    error_message=str(exc),
                    event_type="commit_failed",
                    message=message,
                )
        raise

    # Phase 3 records the already durable canonical result.  A repeated request
    # after a lost HTTP/UI response returns the existing commit instead of
    # allocating another visible identifier.
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        existing_result = _existing_commit_result(job)
        if existing_result is not None:
            return existing_result

        final_status = result.status
        if final_status == "committed_index_failed":
            job_status = "committed_index_failed"
            error_code = (
                "derived_index_refresh_failed"
                if result.index_scope == "derived"
                else "index_refresh_failed"
            )
            error_message = result.message
        elif final_status == "committed":
            job_status = "committed"
            error_code = ""
            error_message = ""
        else:
            job_status = "validation_failed"
            error_code = "validation_failed"
            error_message = result.message

        job.doc_id = result.doc_id
        portable_summary_path = _portable_path(result.summary_path)
        commit_row = IngestionCommit(
            commit_id=_new_id("cmt"),
            job_id=job.job_id,
            target_path=portable_summary_path,
            index_status=result.status,
            index_updated_chunks=result.index_updated,
            committed_by=(committed_by or job.created_by or "").strip(),
        )
        session.add(commit_row)
        _set_job_state(
            session,
            job,
            status=job_status,
            stage="indexing",
            error_code=error_code,
            error_message=error_message,
            event_type="commit_finished",
            message=result.message,
            payload={"target_kb": target_kb, "summary_path": portable_summary_path},
        )
        return result


def retry_ingestion_job_index(job_id: str) -> literature_ingestion.CommitResult:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        commit_row = _last_commit(job)
        if not commit_row:
            raise IngestionServiceError("Job has not been committed; no index refresh can be retried.")
        _acquire_kb_write_lock(session, job.target_kb)
        retry_scope = (
            "derived"
            if job.error_code == "derived_index_refresh_failed"
            else "primary"
        )
        _set_job_state(session, job, status="running", stage="indexing", event_type="index_retry_started", message="正在重试刷新检索索引。")
        try:
            if retry_scope == "derived":
                from scripts.build_derived_index import build_derived_index
                from scripts.canonical_library import resolve_active_batch_root

                report = build_derived_index(
                    resolve_active_batch_root(require_exists=True)
                )
                updated = int(report.get("section_count") or 0)
            else:
                updated = literature_ingestion.refresh_source_index(job.target_kb)
        except Exception as exc:
            message = f"索引刷新失败：{exc}"
            if retry_scope == "derived":
                message = f"Derived secondary-index refresh failed: {exc}"
            commit_row.index_status = "committed_index_failed"
            commit_row.index_updated_chunks = 0
            _set_job_state(
                session,
                job,
                status="committed_index_failed",
                stage="indexing",
                error_code=(
                    "derived_index_refresh_failed"
                    if retry_scope == "derived"
                    else "index_refresh_failed"
                ),
                error_message=message,
                event_type="index_retry_failed",
                message=message,
            )
            return literature_ingestion.CommitResult(
                status="committed_index_failed",
                target_kb=job.target_kb,
                doc_id=job.doc_id,
                summary_path=commit_row.target_path,
                index_updated=0,
                message=message,
                index_scope=retry_scope,
            )
        message = f"索引已刷新，更新 {updated} 个 chunk。"
        if retry_scope == "derived":
            message = (
                f"Derived secondary index refreshed with {updated} sections."
            )
        commit_row.index_status = "committed"
        commit_row.index_updated_chunks = updated
        _set_job_state(
            session,
            job,
            status="committed",
            stage="indexing",
            error_code="",
            error_message="",
            event_type="index_retry_finished",
            message=message,
        )
        return literature_ingestion.CommitResult(
            status="committed",
            target_kb=job.target_kb,
            doc_id=job.doc_id,
            summary_path=commit_row.target_path,
            index_updated=updated,
            message=message,
            index_scope=retry_scope,
        )


def cancel_ingestion_job(job_id: str) -> IngestionJobView:
    with session_scope() as session:
        job = _get_job(session, job_id, for_update=True)
        if job.status != "queued":
            raise IngestionServiceError("Only queued jobs can be cancelled safely.")
        _set_job_state(
            session,
            job,
            status="failed",
            stage="uploaded",
            error_code="cancelled",
            error_message="Queued job was cancelled before worker execution.",
            event_type="job_cancelled",
            message="排队任务已取消。",
        )
        return _fresh_view(session, job_id)


def clean_old_jobs(days: int = 30) -> int:
    """Delete old job rows. Stable uploads are retained for auditability."""

    cutoff = datetime.now(timezone.utc).timestamp() - days * 24 * 3600
    deleted = 0
    with session_scope() as session:
        jobs = session.execute(select(IngestionJob).options(selectinload(IngestionJob.draft), selectinload(IngestionJob.commits), selectinload(IngestionJob.events))).scalars().all()
        for job in jobs:
            updated_ts = (job.updated_at or job.created_at or _utcnow()).timestamp()
            if updated_ts >= cutoff or job.status in {"queued", "running"}:
                continue
            session.delete(job)
            deleted += 1
    return deleted


