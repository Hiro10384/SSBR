"""Generate evidence-preserving Chinese and English summary projections.

The canonical database stores one source document and one evidence index.  This
module creates the two locale-specific presentation assets that accompany that
single record.  A projection is reusable only while its source Markdown hash is
unchanged.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from collections import Counter
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import yaml


_FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
_CJK_RE = re.compile(r"[\u3400-\u9fff]")
_DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)
_ID_RE = re.compile(
    r"\b(?:Journal|Thesis|Patent|CN_Thesis|EN_Thesis|SSBR-UP|PATENT-UP)[-_][A-Z0-9-]+\b",
    re.IGNORECASE,
)
_SHA_RE = re.compile(r"\b[a-f0-9]{64}\b", re.IGNORECASE)
_NUMBER_RE = re.compile(
    r"(?<![A-Za-z0-9_])\d+(?:\.\d+)?(?:[eE][-+]?\d+)?(?![A-Za-z0-9_])"
)
_MEASUREMENT_VALUE_RE = re.compile(
    r"(?:[-+]\s*)?\d+(?:\.\d+)?(?:\s*(?:±|–|—|-)\s*\d+(?:\.\d+)?)?"
)
_MEASUREMENT_RE = re.compile(
    r"(?:(?<![A-Za-z0-9_.])|(?=[-+]))(?:[-+]\s*)?\d+(?:\.\d+)?(?:\s*(?:±|–|—|-)\s*\d+(?:\.\d+)?)?\s*"
    r"(?:%|phr|MPa|GPa|kPa|Pa|°C|℃|K|nm|μm|um|mm|cm|mL|L|Hz|kHz|rpm|"
    r"wt\.?\s*%|vol\.?\s*%|mol\.?\s*%|J/g|mJ/m\^?2|N/mm|"
    r"纳米|微米|毫米|厘米|米|摄氏度|开尔文|兆帕|千帕|帕|千赫兹|赫兹|"
    r"毫升|升|转/分|焦耳/克|毫焦/平方米|牛顿/毫米)(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
_WINDOWS_PDF_RE = re.compile(r"(?:[A-Za-z]:\\|/)[^\n`|]*?\.pdf", re.IGNORECASE)
_PARENTHETICAL_RE = re.compile(r"[（(]([^()（）]+)[）)]")
_PROTECTED_MARKER_TEMPLATES = (
    "SSBRKEEP{index:06d}TOKEN",
    "SSBRSAFE{index:06d}EVIDENCE",
    "SSBRLOCK{index:06d}VALUE",
)
_PROTECTED_TOKEN_RE = re.compile(
    r"SSBR(?:KEEP\d{6}TOKEN|SAFE\d{6}EVIDENCE|LOCK\d{6}VALUE)"
)
_UNIT_CANONICALIZATION = {
    "摄氏度": "°c",
    "开尔文": "k",
    "兆帕": "mpa",
    "千帕": "kpa",
    "帕": "pa",
    "纳米": "nm",
    "微米": "μm",
    "毫米": "mm",
    "厘米": "cm",
    "米": "m",
    "千赫兹": "khz",
    "赫兹": "hz",
    "毫升": "ml",
    "升": "l",
    "转/分": "rpm",
    "焦耳/克": "j/g",
    "毫焦/平方米": "mj/m2",
    "牛顿/毫米": "n/mm",
}

Localizer = Callable[[str, str, str], str]


class BilingualSummaryError(RuntimeError):
    """Raised when the counterpart summary cannot pass the bilingual gate."""


@dataclass(frozen=True)
class _StableTokenOccurrence:
    start: int
    end: int
    value: str
    kind: str


@dataclass(frozen=True)
class BilingualProjection:
    summary_zh: str
    summary_en: str
    source_summary_sha256: str
    source_locale: str
    model: str
    title_zh: str
    title_en: str
    validation: dict[str, Any]
    reused: bool = False

    def manifest(self) -> dict[str, Any]:
        return {
            "schema_version": 1,
            "source_summary_sha256": self.source_summary_sha256,
            "source_locale": self.source_locale,
            "model": self.model,
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "title_zh": self.title_zh,
            "title_en": self.title_en,
            "outputs": {
                "zh": {
                    "relative_path": "summary_zh.md",
                    "sha256": _sha256_text(self.summary_zh),
                    "size_bytes": len(self.summary_zh.encode("utf-8")),
                },
                "en": {
                    "relative_path": "summary_en.md",
                    "sha256": _sha256_text(self.summary_en),
                    "size_bytes": len(self.summary_en.encode("utf-8")),
                },
            },
            "validation": self.validation,
        }


def _sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _split_markdown(markdown: str) -> tuple[dict[str, Any], str]:
    match = _FRONT_MATTER_RE.match(markdown)
    if not match:
        raise BilingualSummaryError("Summary is missing YAML front matter.")
    metadata = yaml.safe_load(match.group(1)) or {}
    if not isinstance(metadata, dict):
        raise BilingualSummaryError("Summary YAML front matter must be an object.")
    body = markdown[match.end() :].strip()
    if not body:
        raise BilingualSummaryError("Summary body is empty.")
    return metadata, body


def _source_locale(body: str) -> str:
    cjk = len(_CJK_RE.findall(body))
    latin = len(re.findall(r"[A-Za-z]", body))
    return "zh" if cjk >= 20 and cjk >= latin * 0.08 else "en"


def _is_chinese(value: str) -> bool:
    return bool(_CJK_RE.search(value or ""))


def _title(metadata: dict[str, Any], body: str) -> str:
    for key in ("title", "paper_title", "thesis_title"):
        value = str(metadata.get(key) or "").strip()
        if value:
            return value
    heading = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return heading.group(1).strip() if heading else "Untitled SSBR document"


def _author(metadata: dict[str, Any]) -> str:
    for key in ("author", "authors"):
        value = metadata.get(key)
        if isinstance(value, list):
            value = ", ".join(str(item).strip() for item in value if str(item).strip())
        text = str(value or "").strip()
        if text:
            return text
    return ""


def _canonicalize_local_paths(body: str) -> str:
    def inline_code(match: re.Match[str]) -> str:
        value = match.group(1)
        if value.lower().endswith(".pdf") and ("\\" in value or "/" in value or ":" in value):
            return "`source.pdf`"
        return match.group(0)

    body = re.sub(r"`([^`\n]+)`", inline_code, body)
    return _WINDOWS_PDF_RE.sub("source.pdf", body)


def _normalize_english_punctuation(text: str) -> str:
    """Remove CJK-only punctuation that translation models may leave behind."""

    replacements = str.maketrans(
        {
            "：": ":",
            "，": ",",
            "。": ".",
            "；": ";",
            "（": "(",
            "）": ")",
            "【": "[",
            "】": "]",
            "“": '"',
            "”": '"',
            "‘": "'",
            "’": "'",
            "、": ",",
        }
    )
    return text.translate(replacements)


def _embedded_english_alias(value: str, *, role: str) -> str:
    """Extract an explicit English alias from bilingual title/author text.

    A short technical acronym in parentheses is not a title.  Author aliases
    are naturally shorter, so they use a separate but still conservative
    threshold.
    """

    candidates: list[tuple[int, str]] = []
    for match in _PARENTHETICAL_RE.finditer(value):
        candidate = re.sub(r"\s+", " ", match.group(1)).strip().strip('"')
        if not candidate or _is_chinese(candidate):
            continue
        words = re.findall(r"[A-Za-z][A-Za-z0-9@/+'\-]*", candidate)
        latin_count = sum(len(re.findall(r"[A-Za-z]", word)) for word in words)
        if role == "author":
            qualified = len(words) >= 2 and latin_count >= 4
        else:
            qualified = len(words) >= 4 and latin_count >= 20
        if qualified:
            candidates.append((latin_count, candidate))
    if not candidates:
        return ""
    return _normalize_english_punctuation(max(candidates, key=lambda item: (item[0], len(item[1])))[1])


def _default_localizer(text: str, target_language: str, model: str) -> str:
    from scripts.localize_bilingual_md import localize_text

    return localize_text(
        text,
        target_language=target_language,
        model=model,
        chunk_chars=max(1000, int(os.environ.get("BILINGUAL_SUMMARY_CHUNK_CHARS", "12000"))),
        max_tokens=max(1000, int(os.environ.get("BILINGUAL_SUMMARY_MAX_TOKENS", "9000"))),
    )


def _localized_scalar(
    value: str,
    *,
    target_language: str,
    model: str,
    localizer: Localizer,
    role: str,
) -> str:
    value = value.strip()
    if not value:
        return ""
    if target_language == "zh" and _is_chinese(value):
        return value
    if target_language == "en" and not _is_chinese(value):
        return value
    if target_language == "en":
        embedded = _embedded_english_alias(value, role=role)
        if embedded:
            return embedded
    prefix = "# "
    output = localizer(prefix + value, target_language, model).strip()
    match = re.search(r"^#\s+(.+?)\s*$", output, flags=re.MULTILINE)
    localized = (match.group(1) if match else output).strip().strip('"')
    if target_language == "en":
        localized = _normalize_english_punctuation(localized)
    if not localized:
        raise BilingualSummaryError(f"Localized {target_language} title/author is empty.")
    if target_language == "en" and _is_chinese(localized):
        embedded = _embedded_english_alias(localized, role=role)
        if embedded:
            return embedded
        raise BilingualSummaryError("English title or author still contains Chinese text.")
    return localized


def _stable_token_occurrences(text: str) -> list[_StableTokenOccurrence]:
    occurrences: list[_StableTokenOccurrence] = []

    def overlaps(start: int, end: int) -> bool:
        return any(start < item.end and end > item.start for item in occurrences)

    for kind, pattern in (
        ("doi", _DOI_RE),
        ("id", _ID_RE),
        ("sha", _SHA_RE),
        ("measurement", _MEASUREMENT_RE),
    ):
        for match in pattern.finditer(text):
            start, end = match.span()
            if not overlaps(start, end):
                occurrences.append(
                    _StableTokenOccurrence(start=start, end=end, value=match.group(0), kind=kind)
                )
    for match in _NUMBER_RE.finditer(text):
        start, end = match.span()
        if not overlaps(start, end):
            occurrences.append(
                _StableTokenOccurrence(start=start, end=end, value=match.group(0), kind="number")
            )
    return sorted(occurrences, key=lambda item: (item.start, item.end))


def _protection_occurrences(text: str) -> list[_StableTokenOccurrence]:
    protected: list[_StableTokenOccurrence] = []
    for occurrence in _stable_token_occurrences(text):
        if occurrence.kind == "measurement" and _is_chinese(occurrence.value):
            numeric = _MEASUREMENT_VALUE_RE.match(occurrence.value)
            if not numeric:
                raise BilingualSummaryError(
                    f"Could not isolate the numeric evidence in measurement: {occurrence.value}"
                )
            protected.append(
                _StableTokenOccurrence(
                    start=occurrence.start + numeric.start(),
                    end=occurrence.start + numeric.end(),
                    value=numeric.group(0),
                    kind="number",
                )
            )
        else:
            protected.append(occurrence)
    return protected


def _protect_stable_evidence(
    text: str,
    *,
    marker_template: str = _PROTECTED_MARKER_TEMPLATES[0],
) -> tuple[str, list[tuple[str, str]]]:
    occurrences = _protection_occurrences(text)
    if not occurrences:
        return text, []

    parts: list[str] = []
    mapping: list[tuple[str, str]] = []
    cursor = 0
    for index, occurrence in enumerate(occurrences, start=1):
        placeholder = marker_template.format(index=index)
        if placeholder in text:
            raise BilingualSummaryError("Source text conflicts with protected evidence token markers.")
        parts.append(text[cursor : occurrence.start])
        parts.append(placeholder)
        mapping.append((placeholder, occurrence.value))
        cursor = occurrence.end
    parts.append(text[cursor:])
    return "".join(parts), mapping


def _restore_stable_evidence(text: str, mapping: list[tuple[str, str]]) -> str:
    restored = text
    for placeholder, original in mapping:
        count = restored.count(placeholder)
        if count != 1:
            raise BilingualSummaryError(
                "Bilingual localization changed or lost a protected evidence token "
                f"marker; marker={placeholder}, count={count}."
            )
        restored = restored.replace(placeholder, original)
    if _PROTECTED_TOKEN_RE.search(restored):
        raise BilingualSummaryError("Bilingual localization left an unknown protected evidence token marker.")
    return restored


def _localized_body(
    body: str,
    *,
    source_locale: str,
    target_language: str,
    model: str,
    localizer: Localizer,
) -> str:
    if source_locale == target_language:
        return body.strip()
    attempt_errors: list[str] = []
    for marker_template in _PROTECTED_MARKER_TEMPLATES:
        protected_body, protected_tokens = _protect_stable_evidence(
            body,
            marker_template=marker_template,
        )
        localized = localizer(protected_body, target_language, model).strip()
        if not localized:
            raise BilingualSummaryError(f"Localized {target_language} summary body is empty.")
        try:
            localized = _restore_stable_evidence(localized, protected_tokens)
        except BilingualSummaryError as exc:
            attempt_errors.append(str(exc))
            continue
        localized = _canonicalize_local_paths(localized)
        candidate = _normalize_english_punctuation(localized) if target_language == "en" else localized
        if target_language == "en" and _CJK_RE.search(candidate):
            attempt_errors.append("English summary still contains Chinese display text.")
            continue
        if target_language == "zh" and len(_CJK_RE.findall(candidate)) < 20:
            attempt_errors.append("Chinese summary does not contain enough Chinese narrative.")
            continue
        source_tokens = _stable_tokens(body)
        candidate_tokens = _stable_tokens(candidate)
        if candidate_tokens != source_tokens:
            missing = dict(source_tokens - candidate_tokens)
            added = dict(candidate_tokens - source_tokens)
            attempt_errors.append(
                "Bilingual localization changed or lost stable evidence tokens "
                f"(DOI, IDs, hashes, or measurements); missing={missing}, added={added}."
            )
            continue
        if _structure_signature(candidate) != _structure_signature(body):
            attempt_errors.append("Bilingual localization changed the Markdown heading/table structure.")
            continue
        return candidate
    raise BilingualSummaryError(
        "Bilingual localization did not pass the strict language/evidence/structure gates after "
        f"{len(_PROTECTED_MARKER_TEMPLATES)} marker strategies; last_error={attempt_errors[-1]}"
    )


def _stable_tokens(text: str) -> Counter[str]:
    values: list[str] = []
    for occurrence in _stable_token_occurrences(text):
        value = occurrence.value.strip().lower()
        if occurrence.kind == "measurement":
            # Scientific prose commonly alternates between ``2phr`` and
            # ``2 phr`` across locales.  Whitespace is not evidence and
            # must not turn an equivalent measurement into a false loss.
            value = value.replace("–", "-").replace("—", "-").replace("℃", "°c")
            for source_unit, canonical_unit in sorted(
                _UNIT_CANONICALIZATION.items(), key=lambda item: len(item[0]), reverse=True
            ):
                if value.endswith(source_unit):
                    value = value[: -len(source_unit)] + canonical_unit
                    break
            value = re.sub(r"\s+", "", value)
        values.append(value)
    return Counter(values)


def _structure_signature(text: str) -> dict[str, Any]:
    heading_levels = [
        len(match.group(1))
        for match in re.finditer(r"^(#{1,6})\s+", text, flags=re.MULTILINE)
    ]
    table_shapes = [
        line.count("|")
        for line in text.splitlines()
        if line.strip().startswith("|") and line.strip().endswith("|")
    ]
    return {
        "heading_levels": heading_levels,
        "table_shapes": table_shapes,
        "fence_count": len(re.findall(r"^```", text, flags=re.MULTILINE)),
    }


def _projection_metadata(
    source: dict[str, Any],
    *,
    locale: str,
    source_locale: str,
    title_zh: str,
    title_en: str,
    author_zh: str,
    author_en: str,
) -> dict[str, Any]:
    preserved_keys = (
        "sample_id",
        "document_id",
        "visible_id",
        "thesis_id",
        "knowledge_base",
        "source_type",
        "doi",
        "year",
        "publication_year",
        "graduation_year",
        "journal",
        "journal_name",
        "source_sha256",
        "pdf_pages",
        "created_at",
        "updated_at",
    )
    metadata = {key: source[key] for key in preserved_keys if key in source}
    metadata.update(
        {
            "language": "zh-CN" if locale == "zh" else "en",
            "source_document_language": source_locale,
            "title": title_zh if locale == "zh" else title_en,
        }
    )
    author = author_zh if locale == "zh" else author_en
    if author:
        metadata["author"] = author
    if source.get("source_pdf"):
        metadata["source_pdf"] = "source.pdf"
    return metadata


def _render(metadata: dict[str, Any], body: str) -> str:
    front = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=1000,
    ).rstrip()
    return f"---\n{front}\n---\n\n{body.strip()}\n"


def _validate_projection(source_body: str, summary_zh: str, summary_en: str) -> dict[str, Any]:
    zh_metadata, zh_body = _split_markdown(summary_zh)
    en_metadata, en_body = _split_markdown(summary_en)
    if zh_metadata.get("language") != "zh-CN":
        raise BilingualSummaryError("Chinese summary must declare language: zh-CN.")
    if en_metadata.get("language") != "en":
        raise BilingualSummaryError("English summary must declare language: en.")
    if len(_CJK_RE.findall(zh_body)) < 20:
        raise BilingualSummaryError("Chinese summary does not contain enough Chinese narrative.")
    if _CJK_RE.search(en_body):
        raise BilingualSummaryError("English summary still contains Chinese display text.")
    source_tokens = _stable_tokens(source_body)
    zh_tokens = _stable_tokens(zh_body)
    en_tokens = _stable_tokens(en_body)
    if zh_tokens != source_tokens or en_tokens != source_tokens:
        missing = dict((source_tokens - en_tokens) + (source_tokens - zh_tokens))
        added = dict((en_tokens - source_tokens) + (zh_tokens - source_tokens))
        raise BilingualSummaryError(
            "Bilingual localization changed or lost stable evidence tokens "
            f"(DOI, IDs, hashes, or measurements); missing={missing}, added={added}."
        )
    source_structure = _structure_signature(source_body)
    if _structure_signature(zh_body) != source_structure or _structure_signature(en_body) != source_structure:
        raise BilingualSummaryError("Bilingual localization changed the Markdown heading/table structure.")
    return {
        "stable_tokens_preserved": True,
        "markdown_structure_preserved": True,
        "source_stable_token_count": sum(source_tokens.values()),
        "source_structure": source_structure,
        "zh_cjk_count": len(_CJK_RE.findall(zh_body)),
        "en_cjk_count": 0,
    }


def build_bilingual_projection(
    markdown: str,
    *,
    model: str | None = None,
    localizer: Localizer | None = None,
) -> BilingualProjection:
    """Build and validate locale-specific summaries without writing files."""

    metadata, raw_body = _split_markdown(markdown)
    body = _canonicalize_local_paths(raw_body)
    source_locale = _source_locale(body)
    selected_model = str(
        model
        or os.environ.get("JOURNAL_TRANSLATION_MODEL")
        or os.environ.get("JOURNAL_LLM_MODEL")
        or os.environ.get("OPENAI_MODEL")
        or ""
    ).strip()
    if not selected_model:
        raise BilingualSummaryError("A localization model is required for bilingual database ingestion.")
    translate = localizer or _default_localizer

    source_title = _title(metadata, body)
    title_zh = _localized_scalar(
        source_title,
        target_language="zh",
        model=selected_model,
        localizer=translate,
        role="title",
    )
    title_en = _localized_scalar(
        source_title,
        target_language="en",
        model=selected_model,
        localizer=translate,
        role="title",
    )
    source_author = _author(metadata)
    author_zh = _localized_scalar(
        source_author,
        target_language="zh",
        model=selected_model,
        localizer=translate,
        role="author",
    ) if source_author else ""
    author_en = _localized_scalar(
        source_author,
        target_language="en",
        model=selected_model,
        localizer=translate,
        role="author",
    ) if source_author else ""

    body_zh = _localized_body(
        body,
        source_locale=source_locale,
        target_language="zh",
        model=selected_model,
        localizer=translate,
    )
    body_en = _localized_body(
        body,
        source_locale=source_locale,
        target_language="en",
        model=selected_model,
        localizer=translate,
    )
    summary_zh = _render(
        _projection_metadata(
            metadata,
            locale="zh",
            source_locale=source_locale,
            title_zh=title_zh,
            title_en=title_en,
            author_zh=author_zh,
            author_en=author_en,
        ),
        body_zh,
    )
    summary_en = _render(
        _projection_metadata(
            metadata,
            locale="en",
            source_locale=source_locale,
            title_zh=title_zh,
            title_en=title_en,
            author_zh=author_zh,
            author_en=author_en,
        ),
        body_en,
    )
    validation = _validate_projection(body, summary_zh, summary_en)
    return BilingualProjection(
        summary_zh=summary_zh,
        summary_en=summary_en,
        source_summary_sha256=_sha256_text(markdown),
        source_locale=source_locale,
        model=selected_model,
        title_zh=title_zh,
        title_en=title_en,
        validation=validation,
    )


def _atomic_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except Exception:
        Path(temporary).unlink(missing_ok=True)
        raise


def _load_reusable_projection(
    *,
    markdown: str,
    source_dir: Path,
    model: str,
) -> BilingualProjection | None:
    manifest_path = source_dir / "bilingual_projection.json"
    zh_path = source_dir / "summary_zh.md"
    en_path = source_dir / "summary_en.md"
    if not manifest_path.is_file() or not zh_path.is_file() or not en_path.is_file():
        return None
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        summary_zh = zh_path.read_text(encoding="utf-8")
        summary_en = en_path.read_text(encoding="utf-8")
        if manifest.get("source_summary_sha256") != _sha256_text(markdown):
            return None
        if manifest.get("model") != model:
            return None
        if manifest["outputs"]["zh"]["sha256"] != _sha256_text(summary_zh):
            return None
        if manifest["outputs"]["en"]["sha256"] != _sha256_text(summary_en):
            return None
        _, source_body = _split_markdown(markdown)
        validation = _validate_projection(
            _canonicalize_local_paths(source_body), summary_zh, summary_en
        )
        return BilingualProjection(
            summary_zh=summary_zh,
            summary_en=summary_en,
            source_summary_sha256=manifest["source_summary_sha256"],
            source_locale=str(manifest["source_locale"]),
            model=model,
            title_zh=str(manifest["title_zh"]),
            title_en=str(manifest["title_en"]),
            validation=validation,
            reused=True,
        )
    except (KeyError, OSError, ValueError, TypeError, yaml.YAMLError, BilingualSummaryError):
        return None


def ensure_bilingual_draft(
    markdown: str,
    *,
    source_dir: str | Path,
    model: str | None = None,
    localizer: Localizer | None = None,
) -> BilingualProjection:
    """Return a validated projection, reusing it only for the exact source hash."""

    selected_model = str(
        model
        or os.environ.get("JOURNAL_TRANSLATION_MODEL")
        or os.environ.get("JOURNAL_LLM_MODEL")
        or os.environ.get("OPENAI_MODEL")
        or ""
    ).strip()
    if not selected_model:
        raise BilingualSummaryError("A localization model is required for bilingual database ingestion.")
    root = Path(source_dir).resolve()
    reusable = _load_reusable_projection(
        markdown=markdown,
        source_dir=root,
        model=selected_model,
    )
    if reusable is not None:
        return reusable

    projection = build_bilingual_projection(
        markdown,
        model=selected_model,
        localizer=localizer,
    )
    _atomic_text(root / "summary_zh.md", projection.summary_zh)
    _atomic_text(root / "summary_en.md", projection.summary_en)
    _atomic_text(
        root / "bilingual_projection.json",
        json.dumps(projection.manifest(), ensure_ascii=False, indent=2) + "\n",
    )
    return projection


__all__ = [
    "BilingualProjection",
    "BilingualSummaryError",
    "build_bilingual_projection",
    "ensure_bilingual_draft",
]


