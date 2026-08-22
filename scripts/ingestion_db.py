"""Persistent database layer for SSBR literature ingestion V2."""

from __future__ import annotations

import json
import os
from contextlib import contextmanager
from datetime import datetime
from typing import Iterator

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    JSON,
    String,
    Text,
    UniqueConstraint,
    create_engine,
    func,
)
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, sessionmaker


DEFAULT_DATABASE_URL = "postgresql+psycopg://ssbr:ssbr@localhost:5432/ssbr"


def database_url() -> str:
    """Return the configured ingestion database URL.

    V2 is intentionally PostgreSQL-backed in normal operation. Tests may set
    ``SSBR_ALLOW_SQLITE_TEST_DB=1`` and provide a SQLite URL explicitly.
    """

    url = os.environ.get("DATABASE_URL") or DEFAULT_DATABASE_URL
    if url.startswith("sqlite") and os.environ.get("SSBR_ALLOW_SQLITE_TEST_DB") != "1":
        raise RuntimeError("SQLite is only allowed for tests; configure PostgreSQL DATABASE_URL.")
    return url


class Base(DeclarativeBase):
    pass


class IngestionFile(Base):
    __tablename__ = "ingestion_files"

    file_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False, unique=True, index=True)
    original_name: Mapped[str] = mapped_column(String(512), nullable=False)
    storage_path: Mapped[str] = mapped_column(Text, nullable=False)
    size_bytes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    mime_type: Mapped[str] = mapped_column(String(128), nullable=False)
    uploaded_by: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

    jobs: Mapped[list["IngestionJob"]] = relationship(back_populates="file")


class IngestionJob(Base):
    __tablename__ = "ingestion_jobs"

    job_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    file_id: Mapped[str] = mapped_column(String(64), ForeignKey("ingestion_files.file_id"), nullable=False)
    target_kb: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    stage: Mapped[str] = mapped_column(String(64), nullable=False)
    doc_id: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    draft_id: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    duplicate_path: Mapped[str] = mapped_column(Text, nullable=False, default="")
    error_code: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    error_message: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_by: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    options_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    file: Mapped[IngestionFile] = relationship(back_populates="jobs")
    draft: Mapped["IngestionDraft | None"] = relationship(back_populates="job", uselist=False, cascade="all, delete-orphan")
    commits: Mapped[list["IngestionCommit"]] = relationship(back_populates="job", cascade="all, delete-orphan")
    events: Mapped[list["IngestionEvent"]] = relationship(back_populates="job", cascade="all, delete-orphan")


class IngestionDraft(Base):
    __tablename__ = "ingestion_drafts"

    draft_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_id: Mapped[str] = mapped_column(String(64), ForeignKey("ingestion_jobs.job_id"), nullable=False, unique=True)
    source_dir: Mapped[str] = mapped_column(Text, nullable=False)
    markdown: Mapped[str] = mapped_column(Text, nullable=False)
    validation_status: Mapped[str] = mapped_column(String(64), nullable=False)
    validation_report: Mapped[str] = mapped_column(Text, nullable=False)
    warnings_json: Mapped[list] = mapped_column(JSON, nullable=False, default=list)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    job: Mapped[IngestionJob] = relationship(back_populates="draft")


class IngestionCommit(Base):
    __tablename__ = "ingestion_commits"

    commit_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_id: Mapped[str] = mapped_column(String(64), ForeignKey("ingestion_jobs.job_id"), nullable=False, index=True)
    target_path: Mapped[str] = mapped_column(Text, nullable=False)
    index_status: Mapped[str] = mapped_column(String(64), nullable=False)
    index_updated_chunks: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    committed_by: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    committed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

    job: Mapped[IngestionJob] = relationship(back_populates="commits")


class IngestionEvent(Base):
    __tablename__ = "ingestion_events"

    event_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_id: Mapped[str] = mapped_column(String(64), ForeignKey("ingestion_jobs.job_id"), nullable=False, index=True)
    event_type: Mapped[str] = mapped_column(String(128), nullable=False)
    status: Mapped[str] = mapped_column(String(64), nullable=False)
    stage: Mapped[str] = mapped_column(String(64), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False, default="")
    payload_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), index=True)

    job: Mapped[IngestionJob] = relationship(back_populates="events")


class MigrationBatch(Base):
    """One immutable staging/cutover unit for the canonical literature registry."""

    __tablename__ = "migration_batches"

    batch_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    snapshot_path: Mapped[str] = mapped_column(Text, nullable=False)
    statistics_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    validated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    activated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    documents: Mapped[list["DocumentRecord"]] = relationship(back_populates="migration_batch")

    __table_args__ = (
        CheckConstraint(
            "status in ('staging','validated','active','rolled_back','failed')",
            name="ck_migration_batches_status",
        ),
    )


class DocumentRecord(Base):
    """Canonical identity and classification for one deduplicated literature item."""

    __tablename__ = "document_records"

    internal_id: Mapped[str] = mapped_column(String(36), primary_key=True)
    visible_id: Mapped[str | None] = mapped_column(String(64), nullable=True, unique=True)
    library: Mapped[str] = mapped_column(String(32), nullable=False)
    document_type: Mapped[str] = mapped_column(String(32), nullable=False)
    language: Mapped[str] = mapped_column(String(16), nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    title_en: Mapped[str] = mapped_column(Text, nullable=False, default="")
    author: Mapped[str] = mapped_column(Text, nullable=False, default="")
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    institution: Mapped[str] = mapped_column(Text, nullable=False, default="")
    journal_name: Mapped[str] = mapped_column(Text, nullable=False, default="")
    doi: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    package_path: Mapped[str] = mapped_column(Text, nullable=False)
    quality_status: Mapped[str] = mapped_column(String(32), nullable=False)
    quality_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    metadata_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    migration_batch_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("migration_batches.batch_id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )

    migration_batch: Mapped[MigrationBatch] = relationship(back_populates="documents")
    aliases: Mapped[list["DocumentAlias"]] = relationship(
        back_populates="document", cascade="all, delete-orphan"
    )
    assets: Mapped[list["DocumentAsset"]] = relationship(
        back_populates="document", cascade="all, delete-orphan"
    )
    evidence_segments: Mapped[list["DocumentEvidence"]] = relationship(
        back_populates="document", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "library in ('journal','thesis','patent')",
            name="ck_document_records_library",
        ),
        CheckConstraint(
            "(library = 'journal' and document_type = 'journal_article') or "
            "(library = 'thesis' and document_type = 'thesis') or "
            "(library = 'patent' and document_type = 'patent')",
            name="ck_document_records_type_match",
        ),
        CheckConstraint(
            "visible_id is null or "
            "(library = 'journal' and visible_id like 'Journal-%') or "
            "(library = 'thesis' and visible_id like 'Thesis-%') or "
            "(library = 'patent' and visible_id like 'Patent-%')",
            name="ck_document_records_visible_id",
        ),
        CheckConstraint(
            "quality_status in ('pending_review','accepted','rejected','quarantined')",
            name="ck_document_records_quality_status",
        ),
        CheckConstraint(
            "(quality_status = 'accepted' and visible_id is not null) or "
            "(quality_status <> 'accepted' and visible_id is null)",
            name="ck_document_records_status_visible_id",
        ),
        CheckConstraint(
            "source_sha256 is null or length(source_sha256) = 64",
            name="ck_document_records_source_sha256",
        ),
        UniqueConstraint("migration_batch_id", "package_path", name="uq_document_records_batch_package"),
        Index("ix_document_records_library_visible", "library", "visible_id"),
        Index("ix_document_records_status_library_visible", "quality_status", "library", "visible_id"),
    )


class DocumentAlias(Base):
    __tablename__ = "document_aliases"

    old_id: Mapped[str] = mapped_column(String(255), primary_key=True)
    old_source_type: Mapped[str] = mapped_column(String(64), primary_key=True)
    internal_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False, index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    document: Mapped[DocumentRecord] = relationship(back_populates="aliases")


class DocumentAsset(Base):
    __tablename__ = "document_assets"

    asset_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    internal_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False, index=True
    )
    asset_type: Mapped[str] = mapped_column(String(32), nullable=False)
    relative_path: Mapped[str] = mapped_column(Text, nullable=False)
    source_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    page_number: Mapped[int | None] = mapped_column(Integer, nullable=True)
    caption: Mapped[str] = mapped_column(Text, nullable=False, default="")
    quality_status: Mapped[str] = mapped_column(String(32), nullable=False)
    metadata_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)

    document: Mapped[DocumentRecord] = relationship(back_populates="assets")

    __table_args__ = (
        CheckConstraint(
            "asset_type in ('pdf','image','table','formula','text')",
            name="ck_document_assets_type",
        ),
        UniqueConstraint("internal_id", "relative_path", name="uq_document_assets_document_path"),
    )


class DocumentEvidence(Base):
    __tablename__ = "document_evidence"

    evidence_id: Mapped[str] = mapped_column(String(128), primary_key=True)
    internal_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("document_records.internal_id", ondelete="CASCADE"), nullable=False, index=True
    )
    chunk_id: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    page_number: Mapped[int | None] = mapped_column(Integer, nullable=True)
    section: Mapped[str] = mapped_column(Text, nullable=False, default="")
    chunk_sequence: Mapped[int] = mapped_column(Integer, nullable=False)
    source_locator: Mapped[str] = mapped_column(Text, nullable=False)
    content_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    metadata_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)

    document: Mapped[DocumentRecord] = relationship(back_populates="evidence_segments")

    __table_args__ = (
        CheckConstraint("chunk_sequence >= 0", name="ck_document_evidence_sequence"),
        Index("ix_document_evidence_document_sequence", "internal_id", "chunk_sequence"),
    )


_ENGINE: Engine | None = None
_SESSION_FACTORY: sessionmaker[Session] | None = None


def create_db_engine(url: str | None = None, *, echo: bool = False) -> Engine:
    engine_url = url or database_url()
    return create_engine(
        engine_url,
        echo=echo,
        future=True,
        pool_pre_ping=True,
        json_serializer=lambda value: json.dumps(value, ensure_ascii=False),
    )


def get_engine() -> Engine:
    global _ENGINE
    if _ENGINE is None:
        _ENGINE = create_db_engine()
    return _ENGINE


def configure_engine(engine: Engine) -> None:
    """Install an engine for tests or embedded app startup."""

    global _ENGINE, _SESSION_FACTORY
    _ENGINE = engine
    _SESSION_FACTORY = sessionmaker(bind=_ENGINE, autoflush=False, expire_on_commit=False, future=True)


def get_session_factory() -> sessionmaker[Session]:
    global _SESSION_FACTORY
    if _SESSION_FACTORY is None:
        _SESSION_FACTORY = sessionmaker(bind=get_engine(), autoflush=False, expire_on_commit=False, future=True)
    return _SESSION_FACTORY


@contextmanager
def session_scope() -> Iterator[Session]:
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


