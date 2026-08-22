"""SQLite-backed structured field index for SSBR RAG v2."""

from __future__ import annotations

import json
import re
import shutil
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

from utils.env import PROJECT_ROOT

from .ingestion import EXTRACTOR_VERSION
from .models import PreparedChunk, SSBRFieldRecord, SourcePolicy
from .domain_ontology import classify_evidence_categories, entity_ids_in_text


DEFAULT_FIELD_INDEX_PATH = PROJECT_ROOT / ".cache" / "strict_field_index_v2.sqlite"
FIELD_INDEX_SCHEMA_VERSION = "ssbr-rag-v2-field-index-2"


MATERIAL_TERMS: Dict[str, Sequence[str]] = {
    "SSBR": ("ssbr", "s-sbr", "solution styrene butadiene rubber", "solution-polymerized styrene-butadiene"),
    "silica": ("silica", "sio2", "silicon dioxide", "white carbon black"),
    "carbon black": ("carbon black", "cb "),
    "coupling agent": ("coupling agent", "silane coupling", "tespt", "tespd", "si69", "si363"),
    "functional group": ("functional group", "amino", "amine", "epoxy", "carboxyl", "hydroxyl", "alkoxysilane"),
    "reagent": ("reagent", "mptes", "mua", "mpl", "ammo", "bep", "dphl"),
    "method": ("method", "anionic polymerization", "reactive mixing", "grafting", "epoxidation"),
}

METRIC_PATTERNS: Dict[str, Sequence[str]] = {
    "styrene content": (r"styrene\s+content", r"bound\s+styrene"),
    "vinyl content": (r"vinyl\s+content", r"1,2[-\s]vinyl"),
    "Mn": (r"\bmn\b", r"number[-\s]average\s+molecular\s+weight"),
    "Mw": (r"\bmw\b", r"weight[-\s]average\s+molecular\s+weight"),
    "PDI": (r"\bpdi\b", r"polydispersity"),
    "functionalization degree": (r"functionalization\s+degree", r"degree\s+of\s+functionalization"),
    "Tg": (r"\btg\b", r"glass\s+transition"),
    "tanδ@0℃": (r"tan\s*delta\s*(?:at|@)?\s*0", r"tan\s*δ\s*(?:at|@)?\s*0"),
    "tanδ@60℃": (r"tan\s*delta\s*(?:at|@)?\s*60", r"tan\s*δ\s*(?:at|@)?\s*60"),
    "Payne effect": (r"payne\s+effect", r"delta\s*g", r"\bdg\b"),
    "tensile strength": (r"tensile\s+strength", r"\bts\b"),
    "elongation at break": (r"elongation\s+at\s+break", r"\beb\b"),
    "hardness": (r"hardness", r"shore\s+a"),
    "modulus": (r"modulus", r"m100", r"m300"),
    "temperature": (r"temperature", r"\btemp\.?\b"),
    "time": (r"\btime\b", r"duration"),
    "solvent": (r"solvent", r"cyclohexane", r"hexane", r"toluene"),
    "initiator": (r"initiator", r"butyllithium", r"n-buli", r"s-buli"),
    "mixing/cure condition": (r"mixing", r"curing", r"vulcanization", r"cure\s+condition"),
}

VALUE_PATTERN = re.compile(
    r"(?P<value>[-+]?\d+(?:\.\d+)?(?:\s*[-~]\s*[-+]?\d+(?:\.\d+)?)?)\s*"
    r"(?P<unit>%|wt%|mol%|phr|mpa|kpa|pa|kg/mol|g/mol|c|degc|degrees?\s*c|min|h|hr|s|shore\s*a)?",
    flags=re.IGNORECASE,
)


def _connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def _normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").lower()).strip()


def _source_type(chunk: PreparedChunk) -> str:
    return str(chunk.metadata.get("source_type") or chunk.source_type)


def _page(chunk: PreparedChunk) -> str:
    return str(chunk.metadata.get("page") or chunk.metadata.get("page_evidence") or "")


def _numeric_eligible(chunk: PreparedChunk) -> bool:
    if _source_type(chunk) == "thesis" and not _page(chunk):
        return False
    value = chunk.metadata.get("numeric_evidence_eligible")
    if value is False:
        return False
    return True


def _snippet(text: str, start: int, end: int, radius: int = 220) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    return re.sub(r"\s+", " ", text[left:right]).strip()


def _find_value_near(text: str, start: int, end: int) -> tuple[str, Optional[float | str], Optional[str]]:
    window = text[end : min(len(text), end + 160)]
    prefix = text[max(0, start - 80) : start]
    for candidate in (window, prefix):
        match = VALUE_PATTERN.search(candidate)
        if not match:
            continue
        raw_value = re.sub(r"\s+", " ", match.group("value").strip())
        unit = (match.group("unit") or "").strip() or None
        if "~" in raw_value or "-" in raw_value[1:]:
            normalized: float | str = raw_value
        else:
            try:
                normalized = float(raw_value)
            except ValueError:
                normalized = raw_value
        return raw_value, normalized, unit
    return "", None, None


def _condition(text: str) -> Optional[str]:
    match = re.search(r"(?:at|under|after|during)\s+([^.;,\n]{3,80})", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", match.group(1)).strip() if match else None


def _material_system(text: str) -> str:
    lowered = _normalize_text(text)
    materials = []
    for label, terms in MATERIAL_TERMS.items():
        if label in {"functional group", "reagent", "method"}:
            continue
        if any(term.lower() in lowered for term in terms):
            materials.append(label)
    return "/".join(materials)


def _enriched_metadata(
    chunk: PreparedChunk,
    evidence: str,
    metric_name: str,
    condition: Optional[str],
) -> Dict[str, Any]:
    metadata = dict(chunk.metadata)
    combined = f"{metric_name}\n{evidence}"
    indexed_entity_ids = list(entity_ids_in_text(combined))
    indexed_categories = list(classify_evidence_categories(combined, metric_name))
    # Keep the legacy fields for callers while recording that these labels came
    # from indexed source content rather than from a retrieval subquery.
    metadata["entity_ids"] = indexed_entity_ids
    metadata["indexed_entity_ids"] = indexed_entity_ids
    metadata["evidence_categories"] = indexed_categories
    metadata["indexed_evidence_categories"] = indexed_categories
    metadata["material_system"] = str(metadata.get("material_system") or _material_system(combined))
    metadata["formulation_id"] = str(
        metadata.get("formulation_id") or metadata.get("sample_label_in_paper") or chunk.qualified_id
    )
    metadata["condition_signature"] = _normalize_text(condition or "")
    metadata["control_group"] = str(metadata.get("control_group") or metadata.get("reference_group") or "")
    return metadata


class SSBRFieldIndex:
    """Structured side index used by v2 retrieval and sufficiency checks."""

    def __init__(self, path: Path | str = DEFAULT_FIELD_INDEX_PATH):
        self.path = Path(path)

    def initialize(self) -> None:
        with _connect(self.path) as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS field_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chunk_id TEXT NOT NULL,
                    qualified_id TEXT NOT NULL,
                    source_type TEXT NOT NULL,
                    metric_name TEXT NOT NULL,
                    raw_value TEXT NOT NULL,
                    normalized_value TEXT,
                    normalized_number REAL,
                    unit TEXT,
                    condition TEXT,
                    material_entity TEXT,
                    page TEXT,
                    evidence_text TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    extractor_version TEXT NOT NULL,
                    numeric_evidence_eligible INTEGER NOT NULL,
                    source_file TEXT,
                    document_title TEXT,
                    metadata_json TEXT
                );
                CREATE INDEX IF NOT EXISTS idx_field_metric ON field_records(metric_name);
                CREATE INDEX IF NOT EXISTS idx_field_chunk ON field_records(chunk_id);
                CREATE INDEX IF NOT EXISTS idx_field_source ON field_records(source_type);
                CREATE VIRTUAL TABLE IF NOT EXISTS field_records_fts USING fts5(
                    metric_name,
                    raw_value,
                    material_entity,
                    evidence_text,
                    content='field_records',
                    content_rowid='id'
                );
                CREATE TRIGGER IF NOT EXISTS field_records_ai AFTER INSERT ON field_records BEGIN
                    INSERT INTO field_records_fts(rowid, metric_name, raw_value, material_entity, evidence_text)
                    VALUES (new.id, new.metric_name, new.raw_value, new.material_entity, new.evidence_text);
                END;
                CREATE TABLE IF NOT EXISTS index_meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                """
            )

    def build(
        self,
        chunks: Iterable[PreparedChunk],
        *,
        manifest_signature: str,
        force: bool = True,
    ) -> int:
        if force:
            chunks = list(chunks)
            staging = self.path.with_name(self.path.name + ".staging")
            backup = self.path.with_name(self.path.name + ".backup")
            staging.unlink(missing_ok=True)
            count = SSBRFieldIndex(staging).build(
                chunks, manifest_signature=manifest_signature, force=False
            )
            if count <= 0:
                staging.unlink(missing_ok=True)
                raise RuntimeError("Refusing to replace the field index with an empty staging index")
            if self.path.exists():
                shutil.copy2(self.path, backup)
            staging.replace(self.path)
            return count
        self.initialize()
        records: List[SSBRFieldRecord] = []
        for chunk in chunks:
            records.extend(extract_field_records(chunk))
        with _connect(self.path) as conn:
            if force:
                conn.execute("DELETE FROM field_records_fts")
                conn.execute("DELETE FROM field_records")
            for record in records:
                normalized_number = record.normalized_value if isinstance(record.normalized_value, (int, float)) else None
                conn.execute(
                    """
                    INSERT INTO field_records (
                        chunk_id, qualified_id, source_type, metric_name, raw_value,
                        normalized_value, normalized_number, unit, condition, material_entity,
                        page, evidence_text, confidence, extractor_version, numeric_evidence_eligible,
                        source_file, document_title, metadata_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        record.chunk_id,
                        record.qualified_id,
                        record.source_type,
                        record.metric_name,
                        record.raw_value,
                        str(record.normalized_value) if record.normalized_value is not None else None,
                        normalized_number,
                        record.unit,
                        record.condition,
                        record.material_entity,
                        record.page,
                        record.evidence_text,
                        record.confidence,
                        record.extractor_version,
                        1 if record.numeric_evidence_eligible else 0,
                        record.source_file,
                        record.document_title,
                        json.dumps(record.metadata, ensure_ascii=False, sort_keys=True),
                    ),
                )
            conn.execute(
                "INSERT OR REPLACE INTO index_meta(key, value) VALUES (?, ?)",
                ("schema_version", FIELD_INDEX_SCHEMA_VERSION),
            )
            conn.execute(
                "INSERT OR REPLACE INTO index_meta(key, value) VALUES (?, ?)",
                ("extractor_version", EXTRACTOR_VERSION),
            )
            conn.execute(
                "INSERT OR REPLACE INTO index_meta(key, value) VALUES (?, ?)",
                ("manifest_signature", manifest_signature),
            )
            conn.execute(
                "INSERT OR REPLACE INTO index_meta(key, value) VALUES (?, ?)",
                ("build_time", str(int(time.time()))),
            )
        return len(records)

    def has_index(self) -> bool:
        if not self.path.exists():
            return False
        try:
            with _connect(self.path) as conn:
                row = conn.execute("SELECT COUNT(*) AS count FROM field_records").fetchone()
                return bool(row and row["count"] > 0)
        except sqlite3.Error:
            return False

    def manifest_signature(self) -> str:
        if not self.path.exists():
            return ""
        try:
            with _connect(self.path) as conn:
                row = conn.execute("SELECT value FROM index_meta WHERE key='manifest_signature'").fetchone()
                return str(row["value"]) if row else ""
        except sqlite3.Error:
            return ""

    def is_stale(self, expected_manifest_signature: str) -> bool:
        if not self.has_index() or self.manifest_signature() != expected_manifest_signature:
            return True
        versions = self.index_versions()
        return (
            versions.get("schema_version") != FIELD_INDEX_SCHEMA_VERSION
            or versions.get("extractor_version") != EXTRACTOR_VERSION
        )

    def search(
        self,
        query: str,
        *,
        required_fields: Optional[Sequence[str]] = None,
        source_policy: Optional[SourcePolicy] = None,
        limit: int = 20,
    ) -> List[SSBRFieldRecord]:
        if not self.has_index():
            return []
        terms = _search_terms(query, required_fields or [])
        if not terms:
            terms = [query]
        records: Dict[tuple[str, str], SSBRFieldRecord] = {}
        with _connect(self.path) as conn:
            for term in terms:
                if not term.strip():
                    continue
                rows = self._search_one(conn, term, limit=max(limit * 2, 20))
                for row in rows:
                    record = _row_to_record(row)
                    if source_policy and not source_policy.allows(record.source_type):
                        continue
                    key = (record.chunk_id, record.metric_name)
                    previous = records.get(key)
                    if previous is None or record.confidence > previous.confidence:
                        records[key] = record
        return sorted(records.values(), key=lambda item: item.confidence, reverse=True)[:limit]

    def _search_one(self, conn: sqlite3.Connection, term: str, limit: int) -> List[sqlite3.Row]:
        like = f"%{term.lower()}%"
        rows = conn.execute(
            """
            SELECT * FROM field_records
            WHERE lower(metric_name) LIKE ?
               OR lower(raw_value) LIKE ?
               OR lower(material_entity) LIKE ?
               OR lower(evidence_text) LIKE ?
            ORDER BY confidence DESC, numeric_evidence_eligible DESC
            LIMIT ?
            """,
            (like, like, like, like, limit),
        ).fetchall()
        return list(rows)

    def index_versions(self) -> Dict[str, Any]:
        if not self.path.exists():
            return {"field_index_path": str(self.path), "ready": False}
        versions: Dict[str, Any] = {"field_index_path": str(self.path), "ready": self.has_index()}
        with _connect(self.path) as conn:
            for row in conn.execute("SELECT key, value FROM index_meta"):
                versions[row["key"]] = row["value"]
        return versions


def extract_field_records(chunk: PreparedChunk) -> List[SSBRFieldRecord]:
    text = chunk.content or ""
    lowered = _normalize_text(text)
    records: List[SSBRFieldRecord] = []
    page = _page(chunk)
    numeric_eligible = _numeric_eligible(chunk)

    for metric_name, terms in MATERIAL_TERMS.items():
        for term in terms:
            index = lowered.find(term.lower())
            if index < 0:
                continue
            evidence = _snippet(text, index, index + len(term))
            records.append(
                SSBRFieldRecord(
                    chunk_id=chunk.chunk_id,
                    qualified_id=chunk.qualified_id,
                    source_type=_source_type(chunk),
                    metric_name=metric_name,
                    raw_value=term,
                    normalized_value=term,
                    unit=None,
                    condition=_condition(evidence),
                    material_entity=term,
                    page=page or None,
                    evidence_text=evidence,
                    confidence=0.72,
                    extractor_version=EXTRACTOR_VERSION,
                    numeric_evidence_eligible=False,
                    source_file=chunk.source_file,
                    document_title=chunk.document_title,
                    metadata=_enriched_metadata(
                        chunk, evidence, metric_name, _condition(evidence)
                    ),
                )
            )
            break

    for metric_name, patterns in METRIC_PATTERNS.items():
        for pattern in patterns:
            for match in re.finditer(pattern, lowered, flags=re.IGNORECASE):
                raw_value, normalized_value, unit = _find_value_near(text, match.start(), match.end())
                evidence = _snippet(text, match.start(), match.end())
                confidence = 0.9 if raw_value else 0.64
                records.append(
                    SSBRFieldRecord(
                        chunk_id=chunk.chunk_id,
                        qualified_id=chunk.qualified_id,
                        source_type=_source_type(chunk),
                        metric_name=metric_name,
                        raw_value=raw_value or metric_name,
                        normalized_value=normalized_value,
                        unit=unit,
                        condition=_condition(evidence),
                        material_entity=None,
                        page=page or None,
                        evidence_text=evidence,
                        confidence=confidence,
                        extractor_version=EXTRACTOR_VERSION,
                        numeric_evidence_eligible=bool(raw_value and numeric_eligible),
                        source_file=chunk.source_file,
                        document_title=chunk.document_title,
                        metadata={
                            **_enriched_metadata(
                                chunk, evidence, metric_name, _condition(evidence)
                            ),
                            "normalized_unit": unit or "",
                        },
                    )
                )
        # Do not deduplicate here across patterns: separate snippets may matter.

    unique: Dict[tuple[str, str, str], SSBRFieldRecord] = {}
    for record in records:
        key = (record.chunk_id, record.metric_name, record.evidence_text[:160])
        if key not in unique or record.confidence > unique[key].confidence:
            unique[key] = record
    return list(unique.values())


def _row_to_record(row: sqlite3.Row) -> SSBRFieldRecord:
    metadata = json.loads(row["metadata_json"] or "{}")
    normalized_value: Optional[float | str]
    if row["normalized_number"] is not None:
        normalized_value = float(row["normalized_number"])
    else:
        normalized_value = row["normalized_value"]
    return SSBRFieldRecord(
        chunk_id=row["chunk_id"],
        qualified_id=row["qualified_id"],
        source_type=row["source_type"],
        metric_name=row["metric_name"],
        raw_value=row["raw_value"],
        normalized_value=normalized_value,
        unit=row["unit"],
        condition=row["condition"],
        material_entity=row["material_entity"],
        page=row["page"],
        evidence_text=row["evidence_text"],
        confidence=float(row["confidence"]),
        extractor_version=row["extractor_version"],
        numeric_evidence_eligible=bool(row["numeric_evidence_eligible"]),
        source_file=row["source_file"] or "",
        document_title=row["document_title"] or "",
        metadata=metadata,
    )


def _search_terms(query: str, required_fields: Sequence[str]) -> List[str]:
    terms = list(required_fields)
    query_l = _normalize_text(query)
    for metric in list(METRIC_PATTERNS) + list(MATERIAL_TERMS):
        if metric.lower() in query_l and metric not in terms:
            terms.append(metric)
    for token in re.findall(r"[a-z0-9][a-z0-9+\-/]{2,}", query_l):
        if token not in {"what", "which", "how", "compare", "with", "and", "the", "for"} and token not in terms:
            terms.append(token)
    return terms[:24]
