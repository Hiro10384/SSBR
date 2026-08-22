"""Read-only access to the immutable SSBR derived-characterization index."""

from __future__ import annotations

import json
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


DERIVED_INDEX_DIRNAME = "derived"
DERIVED_ACTIVE_POINTER = "active.json"
DERIVED_DATABASE_NAME = "derived_fts.sqlite3"

DOMAIN_QUERY_TERMS = {
    "mechanical": (
        "mechanical",
        "tensile",
        "elongation",
        "tear",
        "hardness",
        "modulus",
        "DMA",
        "Payne",
        "tan delta",
        "力学",
        "拉伸",
        "撕裂",
        "硬度",
        "模量",
    ),
    "dsc": (
        "DSC",
        "differential scanning calorimetry",
        "glass transition",
        "Tg",
        "melting",
        "crystallization",
        "差示扫描量热",
        "玻璃化转变",
        "熔融",
        "结晶",
    ),
    "nmr": (
        "NMR",
        "nuclear magnetic resonance",
        "chemical shift",
        "relaxation",
        "crosslink density",
        "核磁共振",
        "化学位移",
        "弛豫",
        "交联密度",
    ),
    "tem": (
        "TEM",
        "transmission electron microscopy",
        "micrograph",
        "morphology",
        "particle dispersion",
        "透射电子显微镜",
        "透射电镜",
        "形貌",
        "粒子分散",
    ),
}


@dataclass(frozen=True)
class DerivedSearchHit:
    visible_id: str
    library: str
    domain: str
    locale: str
    section: str
    content: str
    relative_path: str
    source_pages: tuple[int, ...]
    evidence_hashes: tuple[str, ...]
    score: float


def infer_derived_domains(query: str) -> tuple[str, ...]:
    folded = str(query or "").casefold()
    matched = [
        domain
        for domain, terms in DOMAIN_QUERY_TERMS.items()
        if any(term.casefold() in folded for term in terms)
    ]
    return tuple(matched)


def _active_pointer_path(batch_root: str | Path) -> Path:
    return (
        Path(batch_root)
        / "indexes"
        / DERIVED_INDEX_DIRNAME
        / DERIVED_ACTIVE_POINTER
    )


def resolve_active_derived_generation(
    batch_root: str | Path,
    *,
    require_exists: bool = False,
) -> tuple[str, Path] | None:
    root = Path(batch_root).resolve()
    pointer_path = _active_pointer_path(root)
    if not pointer_path.is_file():
        if require_exists:
            raise FileNotFoundError(
                f"Derived index pointer does not exist: {pointer_path}"
            )
        return None
    payload = json.loads(pointer_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"Derived index pointer is not an object: {pointer_path}")
    generation_id = str(payload.get("generation_id") or "").strip()
    path_value = str(payload.get("generation_path") or "").strip()
    generation_root = (
        Path(path_value).expanduser().resolve()
        if path_value
        else (
            root
            / "indexes"
            / DERIVED_INDEX_DIRNAME
            / "generations"
            / generation_id
        ).resolve()
    )
    database_path = generation_root / DERIVED_DATABASE_NAME
    if not generation_id or not database_path.is_file():
        if require_exists:
            raise FileNotFoundError(
                f"Derived index generation is incomplete: {generation_root}"
            )
        return None
    return generation_id, generation_root


def _fts_query(query: str) -> str:
    text = str(query or "").strip()
    tokens: list[str] = []
    tokens.extend(
        token
        for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]{2,}", text)
        if len(token) >= 3
    )
    tokens.extend(
        value
        for value in re.findall(r"[\u3400-\u9fff]{3,}", text)
        if len(value) >= 3
    )
    if len(text) >= 3 and not tokens:
        tokens.append(text)
    unique = list(dict.fromkeys(token.casefold() for token in tokens))
    return " OR ".join(
        '"' + token.replace('"', '""') + '"' for token in unique[:20]
    )


class DerivedIndex:
    """Fail-open reader that never mutates or replaces an open generation."""

    def __init__(self, batch_root: str | Path):
        self.batch_root = Path(batch_root).resolve()

    def search(
        self,
        query: str,
        *,
        document_ids: Sequence[str],
        locale: str,
        domains: Iterable[str] | None = None,
        limit: int = 12,
    ) -> list[DerivedSearchHit]:
        if not document_ids:
            return []
        try:
            active = resolve_active_derived_generation(self.batch_root)
        except (OSError, ValueError, json.JSONDecodeError):
            return []
        if active is None:
            return []
        requested_domains = tuple(
            domain
            for domain in (domains or infer_derived_domains(query))
            if domain in DOMAIN_QUERY_TERMS
        )
        if not requested_domains:
            return []
        fts_query = _fts_query(query)
        if not fts_query:
            fts_query = " OR ".join(f'"{domain}"' for domain in requested_domains)

        _generation_id, generation_root = active
        database_path = generation_root / DERIVED_DATABASE_NAME
        placeholders_ids = ",".join("?" for _ in document_ids)
        placeholders_domains = ",".join("?" for _ in requested_domains)
        language = "en" if str(locale).lower().startswith("en") else "zh"
        sql = f"""
            SELECT d.visible_id, d.library, d.domain, d.locale, d.section,
                   d.content, d.relative_path, d.source_pages,
                   d.evidence_hashes, bm25(derived_fts) AS rank
            FROM derived_fts
            JOIN derived_sections AS d ON d.rowid = derived_fts.rowid
            WHERE derived_fts MATCH ?
              AND d.visible_id IN ({placeholders_ids})
              AND d.domain IN ({placeholders_domains})
              AND d.locale = ?
            ORDER BY rank, d.visible_id, d.domain, d.section
            LIMIT ?
        """
        uri = database_path.resolve().as_uri() + "?mode=ro&immutable=1"
        try:
            with sqlite3.connect(uri, uri=True, timeout=2.0) as connection:
                rows = connection.execute(
                    sql,
                    [
                        fts_query,
                        *[str(value) for value in document_ids],
                        *requested_domains,
                        language,
                        max(1, int(limit)),
                    ],
                ).fetchall()
                if not rows:
                    domain_query = " OR ".join(
                        f'"{domain}"' for domain in requested_domains
                    )
                    rows = connection.execute(
                        sql,
                        [
                            domain_query,
                            *[str(value) for value in document_ids],
                            *requested_domains,
                            language,
                            max(1, int(limit)),
                        ],
                    ).fetchall()
        except (sqlite3.Error, OSError, ValueError):
            return []
        output: list[DerivedSearchHit] = []
        for row in rows:
            try:
                source_pages = tuple(int(value) for value in json.loads(row[7]))
                hashes = tuple(str(value) for value in json.loads(row[8]))
            except (TypeError, ValueError, json.JSONDecodeError):
                source_pages = ()
                hashes = ()
            output.append(
                DerivedSearchHit(
                    visible_id=str(row[0]),
                    library=str(row[1]),
                    domain=str(row[2]),
                    locale=str(row[3]),
                    section=str(row[4]),
                    content=str(row[5]),
                    relative_path=str(row[6]),
                    source_pages=source_pages,
                    evidence_hashes=hashes,
                    score=-float(row[9] or 0.0),
                )
            )
        return output


__all__ = [
    "DERIVED_ACTIVE_POINTER",
    "DERIVED_DATABASE_NAME",
    "DERIVED_INDEX_DIRNAME",
    "DOMAIN_QUERY_TERMS",
    "DerivedIndex",
    "DerivedSearchHit",
    "infer_derived_domains",
    "resolve_active_derived_generation",
]
