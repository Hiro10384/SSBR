"""FastAPI routes for SSBR ingestion V2."""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from scripts import ingestion_jobs


router = APIRouter(prefix="/api/ingestion", tags=["ingestion"])


class DraftUpdateRequest(BaseModel):
    markdown: str
    actor: str | None = None


class ValidateDraftRequest(BaseModel):
    markdown: str | None = None


class CommitRequest(BaseModel):
    markdown: str | None = None
    overwrite: bool = False
    refresh_index: bool = True
    committed_by: str | None = None


def _service_error(exc: Exception) -> HTTPException:
    if isinstance(exc, FileNotFoundError):
        return HTTPException(status_code=404, detail=str(exc))
    if isinstance(exc, ValueError):
        return HTTPException(status_code=400, detail=str(exc))
    if isinstance(exc, ingestion_jobs.IngestionQueueError):
        return HTTPException(status_code=503, detail=str(exc))
    if isinstance(exc, ingestion_jobs.IngestionServiceError):
        return HTTPException(status_code=409, detail=str(exc))
    return HTTPException(status_code=500, detail=str(exc))


@router.post("/jobs")
async def create_job(
    file: UploadFile = File(...),
    target_kb: str = Form(...),
    created_by: str = Form(""),
    options_json: str = Form("{}"),
) -> dict[str, Any]:
    try:
        options = json.loads(options_json or "{}")
        if not isinstance(options, dict):
            raise ValueError("options_json must be a JSON object")
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid options_json: {exc}") from exc

    suffix = Path(file.filename or "upload.pdf").suffix or ".pdf"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp_path = Path(tmp.name)
        shutil.copyfileobj(file.file, tmp)
    try:
        view = ingestion_jobs.submit_ingestion_job(tmp_path, target_kb, options=options, created_by=created_by)
        return view.to_dict()
    except Exception as exc:
        raise _service_error(exc) from exc
    finally:
        tmp_path.unlink(missing_ok=True)


@router.get("/jobs")
def list_jobs(limit: int = 50) -> list[dict[str, Any]]:
    try:
        return [job.to_dict() for job in ingestion_jobs.list_ingestion_jobs(limit=limit)]
    except Exception as exc:
        raise _service_error(exc) from exc


@router.get("/jobs/{job_id}")
def get_job(job_id: str) -> dict[str, Any]:
    try:
        return ingestion_jobs.get_ingestion_job(job_id).to_dict()
    except Exception as exc:
        raise _service_error(exc) from exc


@router.get("/jobs/{job_id}/events")
def get_events(job_id: str) -> list[dict[str, Any]]:
    try:
        return ingestion_jobs.list_ingestion_events(job_id)
    except Exception as exc:
        raise _service_error(exc) from exc


@router.get("/jobs/{job_id}/draft")
def get_draft(job_id: str) -> dict[str, Any]:
    try:
        job = ingestion_jobs.get_ingestion_job(job_id)
        return {
            "job_id": job.job_id,
            "draft_id": job.draft_id,
            "markdown": job.draft_markdown,
            "validation_output": job.validation_output,
            "status": job.status,
        }
    except Exception as exc:
        raise _service_error(exc) from exc


@router.put("/jobs/{job_id}/draft")
def update_draft(job_id: str, request: DraftUpdateRequest) -> dict[str, Any]:
    try:
        return ingestion_jobs.save_ingestion_draft(job_id, request.markdown, actor=request.actor).to_dict()
    except Exception as exc:
        raise _service_error(exc) from exc


@router.post("/jobs/{job_id}/validate")
def validate_draft(job_id: str, request: ValidateDraftRequest) -> dict[str, Any]:
    try:
        return ingestion_jobs.validate_ingestion_job(job_id, markdown=request.markdown).to_dict()
    except Exception as exc:
        raise _service_error(exc) from exc


@router.post("/jobs/{job_id}/commit")
def commit_job(job_id: str, request: CommitRequest) -> dict[str, Any]:
    try:
        result = ingestion_jobs.commit_ingestion_job(
            job_id,
            edited_markdown=request.markdown,
            overwrite=request.overwrite,
            refresh_index=request.refresh_index,
            committed_by=request.committed_by,
        )
        job = ingestion_jobs.get_ingestion_job(job_id)
        data = job.to_dict()
        data["commit_result"] = {
            "status": result.status,
            "target_kb": result.target_kb,
            "doc_id": result.doc_id,
            "summary_path": result.summary_path,
            "index_updated": result.index_updated,
            "message": result.message,
        }
        return data
    except Exception as exc:
        raise _service_error(exc) from exc


@router.post("/jobs/{job_id}/retry-index")
def retry_index(job_id: str) -> dict[str, Any]:
    try:
        result = ingestion_jobs.retry_ingestion_job_index(job_id)
        job = ingestion_jobs.get_ingestion_job(job_id)
        data = job.to_dict()
        data["commit_result"] = {
            "status": result.status,
            "target_kb": result.target_kb,
            "doc_id": result.doc_id,
            "summary_path": result.summary_path,
            "index_updated": result.index_updated,
            "message": result.message,
        }
        return data
    except Exception as exc:
        raise _service_error(exc) from exc


@router.post("/jobs/{job_id}/cancel")
def cancel_job(job_id: str) -> dict[str, Any]:
    try:
        return ingestion_jobs.cancel_ingestion_job(job_id).to_dict()
    except Exception as exc:
        raise _service_error(exc) from exc
