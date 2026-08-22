"""Structured field index for SSBR RAG v2 retrieval."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import threading
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from .query_expansion import lexical_tokens
from .rag_v2_models import SSBRFieldRecord
from .vector_store import CACHE_DIR


FIELD_INDEX_SCHEMA_VERSION = "ssbr-field-index-v2"
EXTRACTOR_VERSION = "ssbr-field-index-v2.0"

PAGE_RE = re.compile(r"(PDF\s*p\.\d+|p\.\d+|\bpage\s+\d+)", re.IGNORECASE)
VALUE_RE = re.compile(
    r"(?<![A-Za-z0-9])(-?\d+(?:\.\d+)?)\s*(MPa|%|phr|wt%|mol%|K|degC|\u00b0C|\u2103)?",
    re.IGNORECASE,
)

FIELD_ALIASES: Dict[str, List[str]] = {
    "tensile_strength": ["tensile strength", "strength", "MPa", "\u62c9\u4f38\u5f3a\u5ea6"],
    "elongation": ["elongation", "elongation at break", "\u65ad\u88c2\u4f38\u957f", "\u4f38\u957f\u7387"],
    "tg": ["Tg", "glass transition", "\u73bb\u7483\u5316\u8f6c\u53d8"],
    "tan_delta_0c": ["tan delta 0", "tan\u03b4@0", "tan\u03b4 0", "0\u2103", "0\u00b0C"],
    "tan_delta_60c": ["tan delta 60", "tan\u03b4@60", "tan\u03b4 60", "60\u2103", "60\u00b0C"],
    "payne_effect": ["Payne", "Payne effect", "\u0394G", "delta G"],
    "hardness": ["hardness", "shore", "\u786c\u5ea6"],
    "modulus": ["modulus", "300% modulus", "\u5b9a\u4f38"],
    "styrene_content": ["styrene", "\u82ef\u4e59\u70ef"],
    "vinyl_content": ["vinyl", "\u4e59\u70ef\u57fa"],
    "mn": ["Mn", "number average molecular weight"],
    "mw": ["Mw", "weight average molecular weight"],
    "pdi": ["PDI", "dispersity", "Mw/Mn"],
    "functionalization_degree": ["functionalization degree", "grafting", "\u63a5\u679d", "\u5b98\u80fd\u5316\u7a0b\u5ea6"],
    "functional_group": ["functional group", "\u5b98\u80fd\u56e2", "hydroxyl", "epoxy", "silane"],
    "coupling_agent": ["coupling agent", "silane coupling", "Si69", "TESPT", "\u5076\u8054\u5242"],
    "filler": ["silica", "carbon black", "\u767d\u70ad\u9ed1", "\u70ad\u9ed1", "\u586b\u6599"],
    "temperature": ["temperature", "\u2103", "\u00b0C", "\u6e29\u5ea6"],
    "time": ["time", "min", "h", "\u65f6\u95f4"],
    "solvent": ["solvent", "THF", "hexane", "\u6eb6\u5242"],
    "initiator": ["initiator", "butyllithium", "lithium", "\u5f15\u53d1\u5242"],
}


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _sentence_windows(text: str) -> List[str]:
    pieces = re.split(r"(?<=[。.!?；;])\s+|\n+", text)
    return [_normalize(piece) for piece in pieces if len(_normalize(piece)) >= 8]


def _contains_alias(text: str, aliases: Iterable[str]) -> bool:
    return any(_alias_position(text, alias) >= 0 for alias in aliases)


def _alias_position(text: str, alias: str) -> int:
    if re.fullmatch(r"[A-Za-z0-9]+", alias):
        match = re.search(rf"(?<![A-Za-z0-9]){re.escape(alias)}(?![A-Za-z0-9])", text, re.IGNORECASE)
        return match.start() if match else -1
    return text.lower().find(alias.lower())


def _first_alias(text: str, aliases: Iterable[str]) -> Optional[str]:
    return next((alias for alias in aliases if _alias_position(text, alias) >= 0), None)


def _page(text: str) -> Optional[str]:
    match = PAGE_RE.search(text)
    return match.group(1) if match else None


def _nearest_value(text: str, alias: str) -> Tuple[str, Optional[float | str], Optional[str]]:
    alias_pos = _alias_position(text, alias)
    best: Optional[re.Match[str]] = None
    best_distance = 10**9
    for match in VALUE_RE.finditer(text):
        context = text[max(0, match.start() - 16): match.end() + 16].lower()
        if "doi" in context or "/" in context and len(match.group(1)) >= 2:
            continue
        distance = abs(match.start() - alias_pos) if alias_pos >= 0 else match.start()
        if distance < best_distance:
            best = match
            best_distance = distance
    if not best:
        return "", None, None
    raw = best.group(0).strip()
    try:
        normalized: Optional[float | str] = float(best.group(1))
    except ValueError:
        normalized = best.group(1)
    return raw, normalized, best.group(2)


def extract_field_records(chunks: Iterable[Dict[str, Any]], source_type: str) -> List[SSBRFieldRecord]:
    records: List[SSBRFieldRecord] = []
    for chunk in chunks:
        metadata = dict(chunk.get("metadata", {}) or {})
        content = chunk.get("content", "") or ""
        chunk_id = str(chunk.get("id") or metadata.get("chunk_id") or "")
        sample_id = str(chunk.get("sample_id") or metadata.get("sample_id") or metadata.get("entity_id") or "")
        qualified_id = str(metadata.get("qualified_id") or f"{source_type}::{sample_id}")
        source_file = str(metadata.get("source_file") or chunk.get("path") or "")
        document_title = str(metadata.get("document_title") or metadata.get("title") or sample_id)
        section_heading = str(metadata.get("section_heading") or metadata.get("section_path") or "")
        for sentence in _sentence_windows(content):
            page = _page(sentence) or _page(content)
            for metric_name, aliases in FIELD_ALIASES.items():
                alias = _first_alias(sentence, aliases)
                if not alias:
                    continue
                raw_value, normalized_value, unit = _nearest_value(sentence, alias)
                is_numeric = normalized_value is not None
                numeric_ok = True
                if source_type == "thesis" and is_numeric and not page:
                    numeric_ok = False
                if not raw_value and metric_name not in {"functional_group", "coupling_agent", "filler", "solvent", "initiator"}:
                    continue
                records.append(
                    SSBRFieldRecord(
                        chunk_id=chunk_id,
                        qualified_id=qualified_id,
                        source_type=source_type,
                        source_file=source_file,
                        sample_id=sample_id,
                        document_title=document_title,
                        section_heading=section_heading,
                        metric_name=metric_name,
                        raw_value=raw_value or alias,
                        normalized_value=normalized_value,
                        unit=unit,
                        condition=_normalize(sentence[:120]),
                        material_entity=alias,
                        page=page,
                        evidence_text=sentence,
                        confidence=0.85 if raw_value else 0.65,
                        numeric_evidence_eligible=numeric_ok,
                        extractor_version=EXTRACTOR_VERSION,
                        metadata=metadata,
                    )
                )
    return records


class FieldIndex:
    """SQLite-backed structured field index for RAG v2."""

    def __init__(self, db_path: Path | None = None, *, read_only: bool = False):
        self.db_path = db_path or (CACHE_DIR / "field_index_v2.sqlite")
        self.read_only = read_only
        if read_only:
            if not self.db_path.is_file():
                raise FileNotFoundError(
                    f"Canonical field index does not exist: {self.db_path}"
                )
        else:
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._local = threading.local()
        self._schema_lock = threading.Lock()
        self._schema_ready = False

    @property
    def conn(self) -> sqlite3.Connection:
        conn = getattr(self._local, "conn", None)
        if conn is None:
            if self.read_only:
                conn = sqlite3.connect(
                    f"{self.db_path.resolve().as_uri()}?mode=ro", uri=True, timeout=30
                )
            else:
                conn = sqlite3.connect(str(self.db_path), timeout=30)
            conn.row_factory = sqlite3.Row
            self._local.conn = conn
            if not self.read_only:
                with self._schema_lock:
                    if not self._schema_ready:
                        self._ensure_schema(conn)
                        self._schema_ready = True
        return conn

    def close_current_thread(self) -> None:
        """Release this thread's SQLite handle.

        Canonical generations are immutable, so other threads may safely keep
        reading an older generation while a new one becomes active.
        """

        conn = getattr(self._local, "conn", None)
        if conn is not None:
            conn.close()
            del self._local.conn

    def _ensure_schema(self, conn: sqlite3.Connection) -> None:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS field_records (
                id TEXT PRIMARY KEY,
                source_type TEXT NOT NULL,
                chunk_id TEXT NOT NULL,
                qualified_id TEXT NOT NULL,
                source_file TEXT NOT NULL,
                sample_id TEXT NOT NULL,
                document_title TEXT,
                section_heading TEXT,
                metric_name TEXT NOT NULL,
                raw_value TEXT,
                normalized_value TEXT,
                unit TEXT,
                condition TEXT,
                material_entity TEXT,
                page TEXT,
                evidence_text TEXT NOT NULL,
                confidence REAL NOT NULL,
                numeric_evidence_eligible INTEGER NOT NULL,
                extractor_version TEXT NOT NULL,
                metadata_json TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE VIRTUAL TABLE IF NOT EXISTS field_records_fts USING fts5(
                record_id UNINDEXED,
                source_type UNINDEXED,
                chunk_id UNINDEXED,
                metric_name,
                material_entity,
                condition,
                evidence_text,
                tokenize='unicode61'
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS source_meta (
                source_type TEXT PRIMARY KEY,
                chunk_count INTEGER NOT NULL,
                record_count INTEGER NOT NULL,
                signature TEXT NOT NULL,
                schema_version TEXT NOT NULL
            )
            """
        )
        conn.commit()

    def source_count(self, source_type: str) -> int:
        row = self.conn.execute(
            "SELECT COUNT(*) AS count FROM field_records WHERE source_type = ?",
            (source_type,),
        ).fetchone()
        return int(row["count"] if row else 0)

    def needs_rebuild(self, source_type: str, chunks: List[Dict[str, Any]]) -> bool:
        if self.read_only:
            return False
        row = self.conn.execute(
            "SELECT chunk_count, signature, schema_version FROM source_meta WHERE source_type = ?",
            (source_type,),
        ).fetchone()
        signature = self._signature(chunks)
        if not row:
            return True
        return (
            int(row["chunk_count"]) != len(chunks)
            or row["signature"] != signature
            or row["schema_version"] != FIELD_INDEX_SCHEMA_VERSION
        )

    def rebuild_source(self, source_type: str, chunks: List[Dict[str, Any]]) -> int:
        if self.read_only:
            raise RuntimeError("Canonical field indexes are immutable at runtime")
        records = extract_field_records(chunks, source_type)
        unique_records: Dict[str, SSBRFieldRecord] = {}
        for record in records:
            record_id = hashlib.sha256(
                f"{record.chunk_id}|{record.metric_name}|{record.raw_value}|{record.evidence_text}".encode("utf-8")
            ).hexdigest()
            unique_records[record_id] = record
        self.conn.execute("DELETE FROM field_records WHERE source_type = ?", (source_type,))
        self.conn.execute("DELETE FROM field_records_fts WHERE source_type = ?", (source_type,))
        for record_id, record in unique_records.items():
            self.conn.execute(
                """
                INSERT OR REPLACE INTO field_records (
                    id, source_type, chunk_id, qualified_id, source_file, sample_id,
                    document_title, section_heading, metric_name, raw_value,
                    normalized_value, unit, condition, material_entity, page,
                    evidence_text, confidence, numeric_evidence_eligible,
                    extractor_version, metadata_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    record.source_type,
                    record.chunk_id,
                    record.qualified_id,
                    record.source_file,
                    record.sample_id,
                    record.document_title,
                    record.section_heading,
                    record.metric_name,
                    record.raw_value,
                    "" if record.normalized_value is None else str(record.normalized_value),
                    record.unit,
                    record.condition,
                    record.material_entity,
                    record.page,
                    record.evidence_text,
                    record.confidence,
                    1 if record.numeric_evidence_eligible else 0,
                    record.extractor_version,
                    json.dumps(record.metadata, ensure_ascii=False),
                ),
            )
            self.conn.execute(
                """
                INSERT INTO field_records_fts (
                    record_id, source_type, chunk_id, metric_name, material_entity, condition, evidence_text
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    record.source_type,
                    record.chunk_id,
                    record.metric_name,
                    record.material_entity or "",
                    record.condition or "",
                    record.evidence_text,
                ),
            )
        self.conn.execute(
            """
            INSERT OR REPLACE INTO source_meta(source_type, chunk_count, record_count, signature, schema_version)
            VALUES (?, ?, ?, ?, ?)
            """,
            (source_type, len(chunks), len(unique_records), self._signature(chunks), FIELD_INDEX_SCHEMA_VERSION),
        )
        self.conn.commit()
        return len(unique_records)

    def upsert_source_chunks(
        self, source_type: str, chunks: List[Dict[str, Any]]
    ) -> int:
        """Append or replace field records for specific canonical chunks."""

        if self.read_only:
            raise RuntimeError("Canonical field indexes are immutable at runtime")
        if not chunks:
            return 0
        chunk_ids = sorted(
            {str(chunk.get("id") or "") for chunk in chunks if chunk.get("id")}
        )
        previous_meta = self.conn.execute(
            "SELECT chunk_count, signature FROM source_meta WHERE source_type = ?",
            (source_type,),
        ).fetchone()
        for chunk_id in chunk_ids:
            self.conn.execute(
                "DELETE FROM field_records_fts WHERE chunk_id = ?", (chunk_id,)
            )
            self.conn.execute("DELETE FROM field_records WHERE chunk_id = ?", (chunk_id,))
        records = extract_field_records(chunks, source_type)
        unique_records: Dict[str, SSBRFieldRecord] = {}
        for record in records:
            record_id = hashlib.sha256(
                f"{record.chunk_id}|{record.metric_name}|{record.raw_value}|{record.evidence_text}".encode(
                    "utf-8"
                )
            ).hexdigest()
            unique_records[record_id] = record
        for record_id, record in unique_records.items():
            self.conn.execute(
                """
                INSERT OR REPLACE INTO field_records (
                    id, source_type, chunk_id, qualified_id, source_file, sample_id,
                    document_title, section_heading, metric_name, raw_value,
                    normalized_value, unit, condition, material_entity, page,
                    evidence_text, confidence, numeric_evidence_eligible,
                    extractor_version, metadata_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    record.source_type,
                    record.chunk_id,
                    record.qualified_id,
                    record.source_file,
                    record.sample_id,
                    record.document_title,
                    record.section_heading,
                    record.metric_name,
                    record.raw_value,
                    "" if record.normalized_value is None else str(record.normalized_value),
                    record.unit,
                    record.condition,
                    record.material_entity,
                    record.page,
                    record.evidence_text,
                    record.confidence,
                    1 if record.numeric_evidence_eligible else 0,
                    record.extractor_version,
                    json.dumps(record.metadata, ensure_ascii=False),
                ),
            )
            self.conn.execute(
                """
                INSERT INTO field_records_fts (
                    record_id, source_type, chunk_id, metric_name,
                    material_entity, condition, evidence_text
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    record.source_type,
                    record.chunk_id,
                    record.metric_name,
                    record.material_entity or "",
                    record.condition or "",
                    record.evidence_text,
                ),
            )
        # Some chunks contain no extractable numeric/structured fields.  The
        # source metadata must still count those chunks, so it cannot be
        # reconstructed from ``field_records`` alone.
        previous_chunk_count = int(previous_meta["chunk_count"]) if previous_meta else 0
        chunk_count = previous_chunk_count + len(chunk_ids)
        record_count = self.conn.execute(
            "SELECT count(*) FROM field_records WHERE source_type = ?", (source_type,)
        ).fetchone()[0]
        previous_signature = str(previous_meta["signature"]) if previous_meta else ""
        signature = hashlib.sha256(
            f"{previous_signature}|{'|'.join(chunk_ids)}".encode("utf-8")
        ).hexdigest()
        self.conn.execute(
            """
            INSERT OR REPLACE INTO source_meta(
                source_type, chunk_count, record_count, signature, schema_version
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (
                source_type,
                int(chunk_count),
                int(record_count),
                f"incremental:{signature}",
                FIELD_INDEX_SCHEMA_VERSION,
            ),
        )
        self.conn.commit()
        return len(unique_records)

    def delete_source_chunks(
        self,
        source_type: str,
        chunk_ids: Iterable[str],
        *,
        restore_meta: tuple[int, int, str] | None = None,
    ) -> None:
        """Remove an incremental append, optionally restoring prior metadata."""

        if self.read_only:
            raise RuntimeError("Canonical field indexes are immutable at runtime")
        values = sorted({str(value) for value in chunk_ids if value})
        for chunk_id in values:
            self.conn.execute(
                "DELETE FROM field_records_fts WHERE source_type = ? AND chunk_id = ?",
                (source_type, chunk_id),
            )
            self.conn.execute(
                "DELETE FROM field_records WHERE source_type = ? AND chunk_id = ?",
                (source_type, chunk_id),
            )
        if restore_meta is not None:
            chunk_count, record_count, signature = restore_meta
            self.conn.execute(
                """
                INSERT OR REPLACE INTO source_meta(
                    source_type, chunk_count, record_count, signature, schema_version
                ) VALUES (?, ?, ?, ?, ?)
                """,
                (
                    source_type,
                    int(chunk_count),
                    int(record_count),
                    str(signature),
                    FIELD_INDEX_SCHEMA_VERSION,
                ),
            )
        self.conn.commit()

    def search(
        self,
        query: str,
        source_type: str,
        top_k: int,
        required_fields: Optional[List[str]] = None,
    ) -> List[Tuple[str, float, str, Dict[str, Any]]]:
        required_fields = required_fields or []
        tokens = lexical_tokens(query)
        tokens.extend(required_fields)
        fts_terms = [self._quote_token(token) for token in tokens if len(token) >= 2]
        rows: List[sqlite3.Row] = []
        if fts_terms:
            fts_query = " OR ".join(fts_terms[:24])
            rows = self.conn.execute(
                """
                SELECT fr.*, bm25(field_records_fts) AS rank
                FROM field_records_fts
                JOIN field_records fr ON fr.id = field_records_fts.record_id
                WHERE field_records_fts.source_type = ? AND field_records_fts MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (source_type, fts_query, max(top_k * 4, top_k)),
            ).fetchall()
        if not rows and required_fields:
            placeholders = ",".join("?" for _ in required_fields)
            rows = self.conn.execute(
                f"""
                SELECT *, 1.0 AS rank FROM field_records
                WHERE source_type = ? AND metric_name IN ({placeholders})
                LIMIT ?
                """,
                (source_type, *required_fields, max(top_k * 4, top_k)),
            ).fetchall()
        return self._group_rows(rows, required_fields)[:top_k]

    def _group_rows(
        self,
        rows: Iterable[sqlite3.Row],
        required_fields: List[str],
    ) -> List[Tuple[str, float, str, Dict[str, Any]]]:
        grouped: Dict[str, Dict[str, Any]] = {}
        required = set(required_fields)
        for rank, row in enumerate(rows, 1):
            chunk_id = row["chunk_id"]
            item = grouped.setdefault(
                chunk_id,
                {
                    "score": 0.0,
                    "snippets": [],
                    "fields": set(),
                    "records": [],
                    "metadata": json.loads(row["metadata_json"] or "{}"),
                    "row": row,
                },
            )
            field_bonus = 1.0 if row["metric_name"] in required else 0.0
            numeric_bonus = 0.25 if row["normalized_value"] else 0.0
            score = (1.0 / (rank + 1)) + field_bonus + numeric_bonus + float(row["confidence"])
            item["score"] += score
            item["fields"].add(row["metric_name"])
            item["snippets"].append(row["evidence_text"])
            item["records"].append(
                {
                    "metric_name": row["metric_name"],
                    "raw_value": row["raw_value"],
                    "normalized_value": row["normalized_value"],
                    "unit": row["unit"],
                    "condition": row["condition"],
                    "page": row["page"],
                    "evidence_text": row["evidence_text"],
                    "numeric_evidence_eligible": bool(row["numeric_evidence_eligible"]),
                    "confidence": row["confidence"],
                }
            )
        output: List[Tuple[str, float, str, Dict[str, Any]]] = []
        for chunk_id, item in grouped.items():
            row = item["row"]
            metadata = dict(item["metadata"])
            metadata.update(
                {
                    "source_type": row["source_type"],
                    "source_file": row["source_file"],
                    "entity_id": row["sample_id"],
                    "sample_id": row["sample_id"],
                    "qualified_id": row["qualified_id"],
                    "document_title": row["document_title"],
                    "section_heading": row["section_heading"],
                    "matched_fields": sorted(item["fields"]),
                    "field_records": item["records"],
                    "field_score": item["score"],
                    "retrieval_route": "field",
                }
            )
            output.append((chunk_id, float(item["score"]), "\n".join(item["snippets"][:4]), metadata))
        output.sort(key=lambda row: row[1], reverse=True)
        return output

    def _signature(self, chunks: Iterable[Dict[str, Any]]) -> str:
        parts = [f"{chunk.get('id')}:{chunk.get('hash')}" for chunk in chunks]
        return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()

    def _quote_token(self, token: str) -> str:
        return f'"{token.replace(chr(34), chr(34) + chr(34))}"'


_field_indexes: Dict[str, FieldIndex] = {}


def get_field_index(db_path: Path | None = None) -> FieldIndex:
    configured = db_path
    read_only = False
    if configured is None and os.environ.get("RAG_FIELD_INDEX_PATH"):
        value = Path(os.environ["RAG_FIELD_INDEX_PATH"])
        configured = value if value.is_absolute() else CACHE_DIR.parent / value
    if configured is None:
        try:
            from canonical_library import resolve_active_index_paths

            canonical_path = Path(resolve_active_index_paths()["field"])
            if canonical_path.is_file():
                configured = canonical_path
                read_only = True
        except (ImportError, ValueError):
            pass
    key = f"{configured or (CACHE_DIR / 'field_index_v2.sqlite')}:{read_only}"
    if key not in _field_indexes:
        _field_indexes[key] = FieldIndex(configured, read_only=read_only)
    return _field_indexes[key]
