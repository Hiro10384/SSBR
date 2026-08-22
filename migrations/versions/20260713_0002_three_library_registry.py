"""create canonical three-library registry

Revision ID: 20260713_0002
Revises: 20260709_0001
Create Date: 2026-07-13
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260713_0002"
down_revision = "20260709_0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "migration_batches",
        sa.Column("batch_id", sa.String(length=64), primary_key=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("snapshot_path", sa.Text(), nullable=False),
        sa.Column("statistics_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("validated_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("activated_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "status in ('staging','validated','active','rolled_back','failed')",
            name="ck_migration_batches_status",
        ),
    )
    op.create_index("ix_migration_batches_status", "migration_batches", ["status"])
    op.create_index("ix_migration_batches_is_active", "migration_batches", ["is_active"])

    op.create_table(
        "document_records",
        sa.Column("internal_id", sa.String(length=36), primary_key=True),
        sa.Column("visible_id", sa.String(length=64), nullable=True),
        sa.Column("library", sa.String(length=32), nullable=False),
        sa.Column("document_type", sa.String(length=32), nullable=False),
        sa.Column("language", sa.String(length=16), nullable=False),
        sa.Column("title", sa.Text(), nullable=False),
        sa.Column("title_en", sa.Text(), nullable=False, server_default=""),
        sa.Column("author", sa.Text(), nullable=False, server_default=""),
        sa.Column("year", sa.Integer(), nullable=True),
        sa.Column("institution", sa.Text(), nullable=False, server_default=""),
        sa.Column("journal_name", sa.Text(), nullable=False, server_default=""),
        sa.Column("doi", sa.Text(), nullable=True),
        sa.Column("source_sha256", sa.String(length=64), nullable=True),
        sa.Column("source_path", sa.Text(), nullable=False),
        sa.Column("package_path", sa.Text(), nullable=False),
        sa.Column("quality_status", sa.String(length=32), nullable=False),
        sa.Column("quality_score", sa.Float(), nullable=False, server_default="0"),
        sa.Column("metadata_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("migration_batch_id", sa.String(length=64), sa.ForeignKey("migration_batches.batch_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("library in ('journal','cn_thesis','en_thesis')", name="ck_document_records_library"),
        sa.CheckConstraint(
            "(library = 'journal' and document_type = 'journal_article') or "
            "(library = 'cn_thesis' and document_type = 'cn_thesis') or "
            "(library = 'en_thesis' and document_type = 'en_thesis')",
            name="ck_document_records_type_match",
        ),
        sa.CheckConstraint(
            "visible_id is null or "
            "(library = 'journal' and visible_id like 'Journal-%') or "
            "(library = 'cn_thesis' and visible_id like 'CN_Thesis-%') or "
            "(library = 'en_thesis' and visible_id like 'EN_Thesis-%')",
            name="ck_document_records_visible_id",
        ),
        sa.CheckConstraint(
            "quality_status in ('pending_review','accepted','rejected','quarantined')",
            name="ck_document_records_quality_status",
        ),
        sa.CheckConstraint(
            "(quality_status = 'accepted' and visible_id is not null) or "
            "(quality_status <> 'accepted' and visible_id is null)",
            name="ck_document_records_status_visible_id",
        ),
        sa.CheckConstraint("source_sha256 is null or length(source_sha256) = 64", name="ck_document_records_source_sha256"),
        sa.UniqueConstraint("visible_id", name="uq_document_records_visible_id"),
        sa.UniqueConstraint("migration_batch_id", "package_path", name="uq_document_records_batch_package"),
    )
    op.create_index("ix_document_records_migration_batch_id", "document_records", ["migration_batch_id"])
    op.create_index("ix_document_records_library_visible", "document_records", ["library", "visible_id"])
    op.create_index(
        "ix_document_records_accepted_library_visible",
        "document_records",
        ["library", "visible_id"],
        postgresql_where=sa.text("quality_status = 'accepted'"),
    )

    op.create_table(
        "document_aliases",
        sa.Column("old_id", sa.String(length=255), primary_key=True),
        sa.Column("old_source_type", sa.String(length=64), primary_key=True),
        sa.Column("internal_id", sa.String(length=36), sa.ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_document_aliases_internal_id", "document_aliases", ["internal_id"])

    op.create_table(
        "document_assets",
        sa.Column("asset_id", sa.String(length=64), primary_key=True),
        sa.Column("internal_id", sa.String(length=36), sa.ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False),
        sa.Column("asset_type", sa.String(length=32), nullable=False),
        sa.Column("relative_path", sa.Text(), nullable=False),
        sa.Column("source_sha256", sa.String(length=64), nullable=False),
        sa.Column("page_number", sa.Integer(), nullable=True),
        sa.Column("caption", sa.Text(), nullable=False, server_default=""),
        sa.Column("quality_status", sa.String(length=32), nullable=False),
        sa.Column("metadata_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.CheckConstraint("asset_type in ('pdf','image','table','formula','text')", name="ck_document_assets_type"),
        sa.UniqueConstraint("internal_id", "relative_path", name="uq_document_assets_document_path"),
    )
    op.create_index("ix_document_assets_internal_id", "document_assets", ["internal_id"])

    op.create_table(
        "document_evidence",
        sa.Column("evidence_id", sa.String(length=128), primary_key=True),
        sa.Column("internal_id", sa.String(length=36), sa.ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False),
        sa.Column("chunk_id", sa.String(length=255), nullable=False, unique=True),
        sa.Column("page_number", sa.Integer(), nullable=True),
        sa.Column("section", sa.Text(), nullable=False, server_default=""),
        sa.Column("chunk_sequence", sa.Integer(), nullable=False),
        sa.Column("source_locator", sa.Text(), nullable=False),
        sa.Column("content_sha256", sa.String(length=64), nullable=False),
        sa.Column("metadata_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.CheckConstraint("chunk_sequence >= 0", name="ck_document_evidence_sequence"),
    )
    op.create_index("ix_document_evidence_internal_id", "document_evidence", ["internal_id"])
    op.create_index("ix_document_evidence_document_sequence", "document_evidence", ["internal_id", "chunk_sequence"])


def downgrade() -> None:
    op.drop_table("document_evidence")
    op.drop_table("document_assets")
    op.drop_table("document_aliases")
    op.drop_table("document_records")
    op.drop_table("migration_batches")

