"""Celery worker entrypoint for SSBR ingestion V2."""

from __future__ import annotations

import os

from celery import Celery


REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
CELERY_RESULT_BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")
QUEUE_NAME = os.environ.get("SSBR_INGESTION_QUEUE", "ssbr-ingestion-zh")

celery_app = Celery("ssbr_ingestion", broker=REDIS_URL, backend=CELERY_RESULT_BACKEND)
celery_app.conf.update(
    task_default_queue=QUEUE_NAME,
    task_routes={"ssbr.ingestion.run_job": {"queue": QUEUE_NAME}},
    task_acks_late=True,
    task_track_started=True,
    worker_prefetch_multiplier=1,
    task_time_limit=int(os.environ.get("SSBR_INGESTION_TASK_TIME_LIMIT", "7200")),
    task_soft_time_limit=int(os.environ.get("SSBR_INGESTION_TASK_SOFT_TIME_LIMIT", "6900")),
)


@celery_app.task(name="ssbr.ingestion.run_job", bind=True)
def run_job_task(self, job_id: str) -> dict:
    from scripts.ingestion_jobs import run_ingestion_job

    return run_ingestion_job(job_id).to_dict()


def enqueue_run_job(job_id: str) -> str:
    result = run_job_task.apply_async(args=[job_id], queue=QUEUE_NAME)
    return str(result.id)


