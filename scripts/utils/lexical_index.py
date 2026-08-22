"""SQLite FTS lexical index used alongside dense Chroma retrieval."""

from __future__ import annotations

import json
import hashlib
import logging
import sqlite3
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

from .query_expansion import lexical_tokens
from .vector_store import CACHE_DIR

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class LexicalHit:
    sample_id: str
    chunk_id: str
    score: float
    content: str
    metadata: Dict[str, Any]


class LexicalIndex:
    """Persistent source-aware FTS5 index for RAG chunks."""

    def __init__(self, db_path: Path | None = None):
        self.db_path = db_path or (CACHE_DIR / "lexical_index.sqlite")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._local = threading.local()
        self._schema_lock = threading.Lock()
        self._schema_ready = False
        self._primed_context_rows: Dict[str, Dict[str, Any]] = {}

    def _connect(self) -> sqlite3.Connection:
        return self.conn

    def close_current_thread(self) -> None:
        conn = getattr(self._local, "conn", None)
        if conn is not None:
            conn.close()
            self._local.conn = None

    @property
    def conn(self) -> sqlite3.Connection:
        conn = getattr(self._local, "conn", None)
        if conn is None:
            conn = sqlite3.connect(str(self.db_path), timeout=30)
            conn.row_factory = sqlite3.Row
            self._local.conn = conn
            with self._schema_lock:
                if not self._schema_ready:
                    self._ensure_schema(conn)
                    self._schema_ready = True
        return conn

    def _ensure_schema(self, conn: sqlite3.Connection) -> None:
        conn.execute(
            """
            CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5(
                id UNINDEXED,
                source_type UNINDEXED,
                source_file UNINDEXED,
                entity_id UNINDEXED,
                source_label UNINDEXED,
                document_title,
                section_heading,
                keywords,
                content,
                metadata_json UNINDEXED,
                tokenize='unicode61'
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS source_meta (
                source_type TEXT PRIMARY KEY,
                chunk_count INTEGER NOT NULL,
                signature TEXT NOT NULL
            )
            """
        )
        conn.commit()

    def source_count(self, source_type: str) -> int:
        row = self.conn.execute(
            "SELECT COUNT(*) AS count FROM chunks WHERE source_type = ?",
            (source_type,),
        ).fetchone()
        return int(row["count"] if row else 0)

    def needs_rebuild(self, source_type: str, chunks: List[Dict[str, Any]]) -> bool:
        row = self.conn.execute(
            "SELECT chunk_count, signature FROM source_meta WHERE source_type = ?",
            (source_type,),
        ).fetchone()
        signature = self._signature(chunks)
        if not row:
            return True
        return int(row["chunk_count"]) != len(chunks) or row["signature"] != signature

    def rebuild_source(self, source_type: str, chunks: List[Dict[str, Any]]) -> None:
        self.conn.execute("DELETE FROM chunks WHERE source_type = ?", (source_type,))
        rows = []
        for chunk in chunks:
            metadata = dict(chunk.get("metadata", {}))
            keywords = " ".join(str(x) for x in metadata.get("keywords", []) or [])
            rows.append(
                (
                    chunk["id"],
                    source_type,
                    metadata.get("source_file") or chunk.get("path", ""),
                    metadata.get("entity_id") or metadata.get("sample_id") or chunk.get("sample_id", ""),
                    metadata.get("source_label", ""),
                    metadata.get("document_title") or metadata.get("title", ""),
                    metadata.get("section_heading", ""),
                    keywords,
                    chunk.get("content", ""),
                    json.dumps(metadata, ensure_ascii=False),
                )
            )
        self.conn.executemany(
            """
            INSERT INTO chunks (
                id, source_type, source_file, entity_id, source_label,
                document_title, section_heading, keywords, content, metadata_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        self.conn.execute(
            """
            INSERT OR REPLACE INTO source_meta(source_type, chunk_count, signature)
            VALUES (?, ?, ?)
            """,
            (source_type, len(chunks), self._signature(chunks)),
        )
        self.conn.commit()
        logger.info("Lexical index rebuilt for %s: %s chunks", source_type, len(chunks))

    def build_or_update(self, chunks: List[Dict[str, Any]], force: bool = False) -> bool:
        grouped: Dict[str, List[Dict[str, Any]]] = {}
        for chunk in chunks:
            metadata = dict(chunk.get("metadata", {}) or {})
            source_type = str(metadata.get("source_type") or "journal")
            grouped.setdefault(source_type, []).append(chunk)
        changed = False
        for source_type, rows in grouped.items():
            if force or self.needs_rebuild(source_type, rows):
                self.rebuild_source(source_type, rows)
                changed = True
        self.prime_context_rows(chunks)
        return changed

    def prime_context_rows(self, chunks: List[Dict[str, Any]]) -> None:
        self._primed_context_rows = {
            str(chunk.get("id") or chunk.get("metadata", {}).get("chunk_id") or ""):
            self._context_row(chunk, index)
            for index, chunk in enumerate(chunks)
            if str(chunk.get("id") or chunk.get("metadata", {}).get("chunk_id") or "")
        }

    @staticmethod
    def _context_row(chunk: Dict[str, Any], sequence: int) -> Dict[str, Any]:
        metadata = dict(chunk.get("metadata", {}) or {})
        chunk_id = str(chunk.get("id") or metadata.get("chunk_id") or "")
        source_type = str(metadata.get("source_type") or "journal")
        visible_id = str(
            metadata.get("visible_id") or metadata.get("entity_id")
            or metadata.get("sample_id") or chunk.get("sample_id") or ""
        )
        return {
            "chunk_id": chunk_id,
            "internal_id": str(metadata.get("qualified_id") or f"{source_type}::{visible_id}"),
            "visible_id": visible_id,
            "library": source_type,
            "content": str(chunk.get("content") or ""),
            "chunk_sequence": int(metadata.get("chunk_sequence", sequence)),
            "page_number": str(metadata.get("page_number") or metadata.get("page") or ""),
            "source_locator": str(metadata.get("source_locator") or metadata.get("source_file") or ""),
            "table_id": str(metadata.get("table_id") or ""),
        }

    def context_window(
        self, anchor_chunk_id: str, radius: int = 1, *,
        include_same_page: bool = False, same_page_limit: int = 4,
    ) -> List[Dict[str, Any]]:
        rows_by_id = self._primed_context_rows
        if anchor_chunk_id not in rows_by_id:
            raw_rows = self._connect().execute(
                "SELECT rowid, id, source_type, entity_id, content, metadata_json FROM chunks ORDER BY rowid"
            ).fetchall()
            chunks = []
            for raw in raw_rows:
                metadata = json.loads(raw["metadata_json"] or "{}")
                metadata.setdefault("source_type", raw["source_type"])
                metadata.setdefault("entity_id", raw["entity_id"])
                metadata.setdefault("chunk_sequence", int(raw["rowid"]) - 1)
                chunks.append({"id": raw["id"], "content": raw["content"], "metadata": metadata})
            rows_by_id = {
                str(chunk["id"]): self._context_row(chunk, index)
                for index, chunk in enumerate(chunks)
            }
        anchor = rows_by_id.get(anchor_chunk_id)
        if not anchor:
            return []
        document_rows = sorted(
            [row for row in rows_by_id.values() if row["internal_id"] == anchor["internal_id"]],
            key=lambda row: (int(row["chunk_sequence"]), row["chunk_id"]),
        )
        anchor_index = next(index for index, row in enumerate(document_rows) if row["chunk_id"] == anchor_chunk_id)
        selected = document_rows[max(0, anchor_index - radius):anchor_index + radius + 1]
        if include_same_page and anchor.get("page_number"):
            same_page = [row for row in document_rows if row.get("page_number") == anchor["page_number"]]
            selected_ids = {row["chunk_id"] for row in selected}
            for row in same_page:
                if len(selected_ids) >= max(1, same_page_limit):
                    break
                if row["chunk_id"] not in selected_ids:
                    selected.append(row)
                    selected_ids.add(row["chunk_id"])
        return sorted(selected, key=lambda row: (int(row["chunk_sequence"]), row["chunk_id"]))

    def search(
        self, query: str, source_type: str | None = None,
        top_k: int | None = None, *, limit: int | None = None,
    ) -> List[Tuple[str, float, str, Dict[str, Any]]] | List[LexicalHit]:
        result_limit = int(limit or top_k or 10)
        tokens = lexical_tokens(query)
        if not tokens or result_limit < 1:
            return []
        fts_query = " OR ".join(self._quote_token(token) for token in tokens)
        try:
            if source_type:
                rows = self.conn.execute("""
                SELECT id, source_type, source_file, entity_id, source_label,
                       document_title, section_heading, content, metadata_json,
                       bm25(chunks) AS rank
                FROM chunks
                WHERE source_type = ? AND chunks MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (source_type, fts_query, result_limit)).fetchall()
            else:
                rows = self.conn.execute("""
                SELECT id, source_type, source_file, entity_id, source_label,
                       document_title, section_heading, content, metadata_json,
                       bm25(chunks) AS rank
                FROM chunks WHERE chunks MATCH ? ORDER BY rank LIMIT ?
                """, (fts_query, result_limit)).fetchall()
        except sqlite3.OperationalError:
            like_query = f"%{query}%"
            source_clause = "source_type = ? AND " if source_type else ""
            parameters = (source_type, like_query, result_limit) if source_type else (like_query, result_limit)
            rows = self.conn.execute(f"""
                SELECT id, source_type, source_file, entity_id, source_label,
                       document_title, section_heading, content, metadata_json,
                       0.0 AS rank
                FROM chunks
                WHERE {source_clause}content LIKE ?
                LIMIT ?
                """, parameters).fetchall()
        output = []
        for index, row in enumerate(rows, 1):
            metadata = json.loads(row["metadata_json"] or "{}")
            metadata["lexical_rank"] = index
            metadata["lexical_score"] = 1.0 / index
            metadata.setdefault("source_file", row["source_file"])
            metadata.setdefault("entity_id", row["entity_id"])
            metadata.setdefault("source_type", row["source_type"])
            metadata.setdefault("source_label", row["source_label"])
            metadata.setdefault("document_title", row["document_title"])
            metadata.setdefault("section_heading", row["section_heading"])
            output.append((row["id"], 1.0 / index, row["content"], metadata))
        if source_type:
            result: List[Tuple[str, float, str, Dict[str, Any]]] | List[LexicalHit] = output
        else:
            result = [
            LexicalHit(
                sample_id=str(metadata.get("entity_id") or ""),
                chunk_id=str(doc_id), score=float(score), content=str(content), metadata=metadata,
            )
            for doc_id, score, content, metadata in output
            ]
        self.close_current_thread()
        return result

    def _signature(self, chunks: Iterable[Dict[str, Any]]) -> str:
        parts = [
            f"{chunk.get('id')}:{chunk.get('hash') or chunk.get('metadata', {}).get('hash', '')}"
            for chunk in chunks
        ]
        return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()

    def _quote_token(self, token: str) -> str:
        escaped = token.replace('"', '""')
        return f'"{escaped}"'


class CanonicalLexicalIndex:
    """Read-only adapter for the page-addressable canonical FTS5 index."""

    read_only = True

    def __init__(self, db_path: Path):
        self.db_path = Path(db_path).resolve()
        if not self.db_path.is_file():
            raise FileNotFoundError(f"Canonical lexical index does not exist: {self.db_path}")
        self._local = threading.local()

    @property
    def conn(self) -> sqlite3.Connection:
        conn = getattr(self._local, "conn", None)
        if conn is None:
            conn = sqlite3.connect(
                f"{self.db_path.as_uri()}?mode=ro", uri=True, timeout=30
            )
            conn.row_factory = sqlite3.Row
            self._local.conn = conn
        return conn

    def source_count(self, source_type: str) -> int:
        row = self.conn.execute(
            "SELECT COUNT(*) AS count FROM chunks WHERE library = ?", (source_type,)
        ).fetchone()
        return int(row["count"] if row else 0)

    def close_current_thread(self) -> None:
        """Release this thread's read handle without affecting active queries."""

        conn = getattr(self._local, "conn", None)
        if conn is not None:
            conn.close()
            del self._local.conn

    def needs_rebuild(self, source_type: str, chunks: List[Dict[str, Any]]) -> bool:
        return False

    def rebuild_source(self, source_type: str, chunks: List[Dict[str, Any]]) -> None:
        raise RuntimeError("Canonical lexical indexes are immutable at runtime")

    def context_window(
        self,
        chunk_id: str,
        *,
        radius: int = 1,
        include_same_page: bool = False,
        same_page_limit: int = 4,
    ) -> List[Dict[str, Any]]:
        """Read a stable same-document window around one canonical chunk."""

        anchor = self.conn.execute(
            "SELECT * FROM chunks WHERE chunk_id = ?",
            (str(chunk_id),),
        ).fetchone()
        if anchor is None:
            return []
        radius = max(0, int(radius))
        sequence = int(anchor["chunk_sequence"])
        rows = list(
            self.conn.execute(
                """
                SELECT * FROM chunks
                WHERE internal_id = ? AND chunk_sequence BETWEEN ? AND ?
                ORDER BY chunk_sequence
                """,
                (anchor["internal_id"], sequence - radius, sequence + radius),
            ).fetchall()
        )
        if include_same_page:
            same_page = list(
                self.conn.execute(
                    """
                    SELECT * FROM chunks
                    WHERE internal_id = ? AND page_number = ?
                    ORDER BY chunk_sequence
                    """,
                    (anchor["internal_id"], anchor["page_number"]),
                ).fetchall()
            )
            limit = max(1, int(same_page_limit))
            if len(same_page) > limit:
                first = same_page[0]
                preferred: Dict[str, sqlite3.Row] = {
                    str(anchor["chunk_id"]): anchor,
                    str(first["chunk_id"]): first,
                }
                for row in sorted(
                    same_page,
                    key=lambda value: (
                        abs(int(value["chunk_sequence"]) - sequence),
                        int(value["chunk_sequence"]),
                    ),
                ):
                    preferred.setdefault(str(row["chunk_id"]), row)
                    if len(preferred) >= limit:
                        break
                same_page = sorted(
                    preferred.values(), key=lambda value: int(value["chunk_sequence"])
                )
            by_id = {str(row["chunk_id"]): row for row in rows}
            by_id.update({str(row["chunk_id"]): row for row in same_page})
            rows = sorted(by_id.values(), key=lambda value: int(value["chunk_sequence"]))
        return [dict(row) for row in rows]

    def search(
        self, query: str, source_type: str, top_k: int
    ) -> List[Tuple[str, float, str, Dict[str, Any]]]:
        tokens = lexical_tokens(query)
        if not tokens or top_k < 1:
            return []
        fts_query = " OR ".join(self._quote_token(token) for token in tokens)
        try:
            rows = self.conn.execute(
                """
                SELECT c.*, bm25(chunks_fts) AS rank
                FROM chunks_fts
                JOIN chunks c ON c.chunk_id = chunks_fts.chunk_id
                WHERE c.library = ? AND chunks_fts MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (source_type, fts_query, top_k),
            ).fetchall()
        except sqlite3.OperationalError:
            rows = self.conn.execute(
                """
                SELECT *, 0.0 AS rank FROM chunks
                WHERE library = ? AND content LIKE ?
                LIMIT ?
                """,
                (source_type, f"%{query}%", top_k),
            ).fetchall()
        labels = {
            "journal": "期刊文献库",
            "thesis": "学位论文库",
            "patent": "专利数据库",
        }
        output: List[Tuple[str, float, str, Dict[str, Any]]] = []
        for index, row in enumerate(rows, 1):
            score = 1.0 / index
            metadata = {
                "chunk_id": row["chunk_id"],
                "internal_id": row["internal_id"],
                "visible_id": row["visible_id"],
                "sample_id": row["visible_id"],
                "entity_id": row["visible_id"],
                "qualified_id": f"{row['library']}::{row['visible_id']}",
                "source_type": row["library"],
                "source_label": labels.get(row["library"], row["library"]),
                "source_file": row["source_locator"],
                "source_locator": row["source_locator"],
                "document_title": row["title"],
                "title": row["title"],
                "author": row["author"],
                "year": row["year"] or 0,
                "language": row["language"],
                "document_type": row["document_type"],
                "section_heading": row["section"],
                "page_number": row["page_number"],
                "content_sha256": row["content_sha256"],
                "lexical_rank": index,
                "lexical_score": score,
                "quality_status": "accepted",
            }
            output.append((row["chunk_id"], score, row["content"], metadata))
        return output

    @staticmethod
    def _quote_token(token: str) -> str:
        return f'"{token.replace(chr(34), chr(34) + chr(34))}"'


_lexical_indexes: Dict[str, LexicalIndex | CanonicalLexicalIndex] = {}


def get_lexical_index(index_version: str = "v2") -> LexicalIndex | CanonicalLexicalIndex:
    version = "v2"
    if version == "v2":
        from canonical_library import resolve_active_index_paths

        db_path = Path(resolve_active_index_paths()["lexical"])
    else:
        db_path = CACHE_DIR / "lexical_index.sqlite"
    key = str(db_path)
    if key not in _lexical_indexes:
        _lexical_indexes[key] = (
            CanonicalLexicalIndex(db_path) if version == "v2" else LexicalIndex(db_path)
        )
    return _lexical_indexes[key]
