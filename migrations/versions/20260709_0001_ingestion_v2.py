"""create ingestion v2 tables

Revision ID: 20260709_0001
Revises:
Create Date: 2026-07-09
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "20260709_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "ingestion_files",
        sa.Column("file_id", sa.String(length=64), primary_key=True),
        sa.Column("sha256", sa.String(length=64), nullable=False, unique=True),
        sa.Column("original_name", sa.String(length=512), nullable=False),
        sa.Column("storage_path", sa.Text(), nullable=False),
        sa.Column("size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("mime_type", sa.String(length=128), nullable=False),
        sa.Column("uploaded_by", sa.String(length=255), nullable=False, server_default=""),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_ingestion_files_sha256", "ingestion_files", ["sha256"])

    op.create_table(
        "ingestion_jobs",
        sa.Column("job_id", sa.String(length=64), primary_key=True),
        sa.Column("file_id", sa.String(length=64), sa.ForeignKey("ingestion_files.file_id"), nullable=False),
        sa.Column("target_kb", sa.String(length=32), nullable=False),
        sa.Column("status", sa.String(length=64), nullable=False),
        sa.Column("stage", sa.String(length=64), nullable=False),
        sa.Column("doc_id", sa.String(length=255), nullable=False, server_default=""),
        sa.Column("draft_id", sa.String(length=64), nullable=False, server_default=""),
        sa.Column("duplicate_path", sa.Text(), nullable=False, server_default=""),
        sa.Column("error_code", sa.String(length=128), nullable=False, server_default=""),
        sa.Column("error_message", sa.Text(), nullable=False, server_default=""),
        sa.Column("created_by", sa.String(length=255), nullable=False, server_default=""),
        sa.Column("options_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_ingestion_jobs_status", "ingestion_jobs", ["status"])
    op.create_index("ix_ingestion_jobs_target_kb", "ingestion_jobs", ["target_kb"])
    op.create_index("ix_ingestion_jobs_created_at", "ingestion_jobs", ["created_at"])

    op.create_table(
        "ingestion_drafts",
        sa.Column("draft_id", sa.String(length=64), primary_key=True),
        sa.Column("job_id", sa.String(length=64), sa.ForeignKey("ingestion_jobs.job_id"), nullable=False, unique=True),
        sa.Column("source_dir", sa.Text(), nullable=False),
        sa.Column("markdown", sa.Text(), nullable=False),
        sa.Column("validation_status", sa.String(length=64), nullable=False),
        sa.Column("validation_report", sa.Text(), nullable=False),
        sa.Column("warnings_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    op.create_table(
        "ingestion_commits",
        sa.Column("commit_id", sa.String(length=64), primary_key=True),
        sa.Column("job_id", sa.String(length=64), sa.ForeignKey("ingestion_jobs.job_id"), nullable=False),
        sa.Column("target_path", sa.Text(), nullable=False),
        sa.Column("index_status", sa.String(length=64), nullable=False),
        sa.Column("index_updated_chunks", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("committed_by", sa.String(length=255), nullable=False, server_default=""),
        sa.Column("committed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_ingestion_commits_job_id", "ingestion_commits", ["job_id"])

    op.create_table(
        "ingestion_events",
        sa.Column("event_id", sa.String(length=64), primary_key=True),
        sa.Column("job_id", sa.String(length=64), sa.ForeignKey("ingestion_jobs.job_id"), nullable=False),
        sa.Column("event_type", sa.String(length=128), nullable=False),
        sa.Column("status", sa.String(length=64), nullable=False),
        sa.Column("stage", sa.String(length=64), nullable=False),
        sa.Column("message", sa.Text(), nullable=False, server_default=""),
        sa.Column("payload_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_ingestion_events_job_id", "ingestion_events", ["job_id"])
    op.create_index("ix_ingestion_events_created_at", "ingestion_events", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_ingestion_events_created_at", table_name="ingestion_events")
    op.drop_index("ix_ingestion_events_job_id", table_name="ingestion_events")
    op.drop_table("ingestion_events")
    op.drop_index("ix_ingestion_commits_job_id", table_name="ingestion_commits")
    op.drop_table("ingestion_commits")
    op.drop_table("ingestion_drafts")
    op.drop_index("ix_ingestion_jobs_created_at", table_name="ingestion_jobs")
    op.drop_index("ix_ingestion_jobs_target_kb", table_name="ingestion_jobs")
    op.drop_index("ix_ingestion_jobs_status", table_name="ingestion_jobs")
    op.drop_table("ingestion_jobs")
    op.drop_index("ix_ingestion_files_sha256", table_name="ingestion_files")
    op.drop_table("ingestion_files")
