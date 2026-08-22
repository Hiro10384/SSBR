"""Evidence-first derived interpretation generation for canonical SSBR packages.

This module implements the deterministic boundary of the five project Skills:
it only reads one canonical package, selects page-addressable evidence, assigns
conservative availability states, renders bilingual files, and validates the
complete bundle before it can be published.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable

import yaml

try:
    from .derived_contract import (
        INTERPRETATION_TYPES,
        PIPELINE_VERSION,
        derived_filenames,
        evidence_sha256,
        normalize_evidence_text,
        validate_derived_bundle,
    )
except ImportError:
    from derived_contract import (
        INTERPRETATION_TYPES,
        PIPELINE_VERSION,
        derived_filenames,
        evidence_sha256,
        normalize_evidence_text,
        validate_derived_bundle,
    )


SKILL_VERSION = "1.0.1"
MANIFEST_NAME = "_derived_manifest.json"
MODEL_RESPONSE_NAME = "_derived_model_response.json"
MODEL_REJECTION_NAME = "_derived_model_rejection.json"
MODEL_ITEM_LIMIT = 12
PAGE_RE = re.compile(
    r"<!--\s*PDF_PAGE:(?P<page>\d+)\s*-->\s*"
    r"(?:##\s*PDF\s+p\.?(?P=page)\s*)?"
    r"(?P<content>.*?)(?=<!--\s*PDF_PAGE:\d+\s*-->|\Z)",
    re.DOTALL | re.IGNORECASE,
)
SENTENCE_RE = re.compile(r"(?<=[。！？.!?;；])\s+|\n{2,}")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
NUMBER_RE = re.compile(
    r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:\s*(?:%|MPa|kPa|GPa|ppm|nm|"
    r"°C|℃|K|Hz|MHz|phr|wt%|mol%|min|h|s))?",
    re.IGNORECASE,
)
RESULT_CUE_RE = re.compile(
    r"(?i)\b(?:show(?:ed|s)?|reveal(?:ed|s)?|indicat(?:e|ed|es)|result(?:ed|s)?|"
    r"increas(?:e|ed|es)|decreas(?:e|ed|es)|improv(?:e|ed|es)|higher|lower|"
    r"reached|measured|found|observed|assigned|disappear(?:ed|s)?|"
    r"compared|whereas|respectively|value(?:s)?|was|were)\b|"
    r"表明|显示|结果|提高|增加|降低|下降|测得|达到|观察|归属|消失|相比|分别|为"
)
METHOD_ONLY_RE = re.compile(
    r"(?i)\b(?:was|were)\s+(?:measured|tested|examined|characterized)\s+by\b|"
    r"\b(?:performed|conducted|recorded|obtained)\s+(?:using|with|on|according)\b|"
    r"采用|使用.+(?:测试|表征|测定)|测试方法|实验方法"
)

DOMAIN_TERMS: dict[str, tuple[str, ...]] = {
    "mechanical": (
        r"\bmechanical propert(?:y|ies)\b",
        r"\btensile\b",
        r"\belongation at break\b",
        r"\btear strength\b",
        r"\bshore\s*[a-z]?\b",
        r"\bstress[-\s]?strain\b",
        r"\bmodulus\b",
        r"\bdynamic mechanical\b",
        r"\bDMA\b",
        r"tan\s*[δd]\b",
        r"\bPayne(?: effect)?\b",
        r"\bstress relaxation\b",
        r"\bshear relaxation\b",
        r"\brelaxation modulus\b",
        r"\bdamping function\b",
        r"(?:delta|Δ)\s*G[′']?",
        r"\bstorage modulus\b",
        r"\bbound rubber\b",
        r"力学性能|拉伸强度|断裂伸长|撕裂强度|定伸应力|硬度|动态力学|佩恩|储能模量|损耗因子|结合胶",
    ),
    "dsc": (
        r"\bDSC\b",
        r"\bdifferential scanning calorimetr(?:y|ic)\b",
        r"\bcalorimetr(?:y|ic)\b",
        r"\bglass[-\s]?transition temperature\b",
        r"\bTg\b",
        r"\bmelting temperature\b",
        r"\bcrystallization temperature\b",
        r"差示扫描|量热|玻璃化转变|熔融温度|结晶温度",
    ),
    "nmr": (
        r"\bNMR\b",
        r"\bnuclear magnetic resonance\b",
        r"\bchemical shift\b",
        r"\b\d{1,2}[HCPS] NMR\b",
        r"\brelaxation\b",
        r"核磁|化学位移|弛豫|谱峰|积分面积",
    ),
    "tem": (
        r"\bTEM\b",
        r"\btransmission electron microscop(?:e|y|ic|ical)\b",
        r"\bTEM micrograph",
        r"透射电子显微|透射电镜|TEM图|TEM 图",
    ),
}
DOMAIN_RE = {
    domain: re.compile("|".join(f"(?:{term})" for term in terms), re.IGNORECASE)
    for domain, terms in DOMAIN_TERMS.items()
}
# TEM is an uppercase instrument acronym. Keep the acronym case-sensitive so
# PDF line-break artefacts such as "tem-perature" cannot become TEM evidence.
DOMAIN_RE["tem"] = re.compile(
    r"\bTEM\b|"
    r"(?i:\btransmission electron microscop(?:e|y|ic|ical)\b)|"
    r"\bTEM micrograph|"
    r"透射电子显微|透射电镜|TEM图|TEM 图"
)

DOMAIN_LABELS = {
    "mechanical": ("力学、DMA 与 Payne 效应专业解读", "Mechanical, DMA, and Payne Interpretation"),
    "dsc": ("DSC 热分析专业解读", "DSC Thermal Interpretation"),
    "nmr": ("NMR 结构与弛豫专业解读", "NMR Structure and Relaxation Interpretation"),
    "tem": ("TEM 形貌与分散专业解读", "TEM Morphology and Dispersion Interpretation"),
}
DOMAIN_SCOPE = {
    "mechanical": (
        "静态力学、动态力学、Payne 效应及其明确报告的测试条件",
        "static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions",
    ),
    "dsc": (
        "DSC 方法、玻璃化转变及其他明确报告的量热转变",
        "DSC methods, glass transition, and other explicitly reported calorimetric transitions",
    ),
    "nmr": (
        "NMR 测试条件、谱峰归属、定量组成以及弛豫/交联信息",
        "NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence",
    ),
    "tem": (
        "TEM 方法、图像对比、形貌、尺寸与填料分散证据",
        "TEM methods, image contrast, morphology, dimensions, and filler-dispersion evidence",
    ),
}
DOMAIN_BOUNDARY = {
    "mechanical": (
        "数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。",
        "Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.",
    ),
    "dsc": (
        "DSC 的 Tg 与 DMA 峰值 Tg 分开处理；未从曲线推算 onset、midpoint、ΔCp 或焓值。",
        "DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.",
    ),
    "nmr": (
        "谱峰归属和官能化程度只保留文献明确给出的结论；未补算缺失积分或反应程度。",
        "Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.",
    ),
    "tem": (
        "未从图片自行测量颗粒尺寸、数量或面积分数；TEM 的局部观察不自动外推为整批材料均匀性。",
        "No particle size, count, or area fraction was measured from images. Local TEM observations are not automatically generalized to the whole batch.",
    ),
}

MODEL_SYSTEM_PROMPT = """You are the evidence-constrained professional synthesis layer for the current canonical SSBR database.
Apply the project Skills ssbr-canonical-mechanical, ssbr-canonical-dsc,
ssbr-canonical-nmr, ssbr-canonical-tem, and
ssbr-canonical-characterizations. Analyze one journal article, thesis, or patent
package only. Use only the supplied evidence IDs. Never import facts from prior
knowledge or legacy SSBR sample files. Never digitize a graph.

Return one compact JSON object. For each supplied domain use:
{
  "summary_zh": "concise Chinese synthesis",
  "summary_en": "equivalent English synthesis",
  "methods": [{
    "name_zh": "...", "name_en": "...",
    "condition_zh": "...", "condition_en": "...",
    "evidence_ids": ["M01"]
  }],
  "results": [{
    "metric_zh": "...", "metric_en": "...",
    "sample": "source sample label or -",
    "value": "language-neutral source numeric value/range or -",
    "unit": "language-neutral source unit or -",
    "comparison_zh": "...", "comparison_en": "...",
    "evidence_ids": ["M01"]
  }],
  "interpretations": [{
    "text_zh": "...", "text_en": "...", "evidence_ids": ["M01"]
  }],
  "limitations_zh": ["..."],
  "limitations_en": ["..."]
}

The top-level keys must be exactly the supplied domain names (`mechanical`,
`dsc`, `nmr`, `tem` as applicable). Do not wrap them in `domains`,
`interpretations`, `analysis`, or another object.

All facts, numbers, conditions, comparisons, and mechanisms require evidence
IDs. Preserve sample labels, numeric values, units, temperatures, strain,
frequency, DOI, formulas, and chemical tokens exactly. Keep DSC Tg separate
from DMA Tg; keep spectroscopic NMR separate from relaxation NMR; distinguish
TEM observed size from nominal filler size; call tan delta a proxy unless the
source reports a direct tire test; distinguish patent claims from measured
examples. Every individual item's cited evidence IDs must contain all sample
labels and numeric tokens used by that item. A sentence that merely points to
a table does not authorize reconstructing table rows or sample labels. Use "-"
when the supplied evidence does not contain the value. Every non-dash result
unit must be explicitly present in its cited evidence; do not infer, convert,
or borrow a unit from an uncited candidate. Unknown fields use "-".
For NMR, do not report GPC-derived Mn, Mw, molecular-weight distributions, or
polydispersity even when an adjacent structural table contains them; NMR
relaxation-derived Mc remains in scope. When a DSC source states the definition
actually selected for Tg, report that selected definition rather than listing
unused alternatives as the applied method.
English fields must contain no Chinese characters. Output JSON only."""


@dataclass(frozen=True)
class PageText:
    page_number: int
    content: str
    blocks: tuple[str, ...] = ()
    block_sections: tuple[str, ...] = ()
    block_columns: tuple[int, ...] = ()
    block_bboxes: tuple[tuple[float, float, float, float], ...] = ()
    page_width: float = 0.0


@dataclass(frozen=True)
class EvidenceCandidate:
    evidence_id: str
    interpretation_type: str
    page_number: int
    section: str
    text: str
    sha256: str
    score: float
    direct_result: bool


@dataclass(frozen=True)
class PackageGenerationResult:
    ok: bool
    package_dir: str
    output_dir: str
    visible_id: str
    file_count: int
    availability: dict[str, str]
    evidence_hashes: tuple[str, ...]
    input_signature: str
    skipped: bool
    model: str


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def _atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
            if not content.endswith("\n"):
                stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    _atomic_write_text(
        path, json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    )


def parse_full_text_pages(content: str) -> list[PageText]:
    pages = [
        PageText(
            page_number=int(match.group("page")),
            content=match.group("content").strip(),
        )
        for match in PAGE_RE.finditer(str(content or ""))
        if match.group("content").strip()
    ]
    if not pages:
        raise ValueError("full_text.md has no PDF_PAGE locators")
    if len({page.page_number for page in pages}) != len(pages):
        raise ValueError("full_text.md contains duplicate PDF_PAGE locators")
    return pages


SECTION_HEADING_RE = re.compile(
    r"^\s*(?P<number>\d+(?:\.\d+)*)\.\s*(?P<title>[^\r\n]{2,180})"
)


def _section_heading(raw_text: str) -> tuple[tuple[int, ...], str] | None:
    first_line = next(
        (line.strip() for line in str(raw_text or "").splitlines() if line.strip()),
        "",
    )
    match = SECTION_HEADING_RE.match(first_line)
    if not match:
        return None
    title = normalize_evidence_text(match.group("title"))
    if not re.search(r"[A-Za-z\u3400-\u9fff]", title):
        return None
    number_text = match.group("number")
    number = tuple(int(value) for value in number_text.split("."))
    return number, f"{number_text}. {title}"


def _section_breadcrumb(
    section_titles: dict[tuple[int, ...], str],
    current_number: tuple[int, ...] | None,
) -> str:
    if not current_number:
        return ""
    values = [
        section_titles[prefix]
        for depth in range(1, len(current_number) + 1)
        if (prefix := current_number[:depth]) in section_titles
    ]
    return " > ".join(values)


PDF_CONTROL_TRANSLATION = str.maketrans(
    {
        "\x03": "-",
        "\x04": "°",
        "\x05": "×",
        "\x06": "±",
    }
)
SUPERSCRIPT_DIGITS = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")


def _normalize_pdf_block_text(raw_text: str) -> tuple[str, str]:
    source_text = str(raw_text or "")
    # A second embedded-font variant uses control 0x02 as a minus sign when it
    # precedes a number and control 0x03 as the degree symbol when it precedes
    # C.  Resolve those contexts before applying the legacy global mapping,
    # where 0x03 before a number still represents minus.
    source_text = re.sub(r"\x02(?=\d)", "-", source_text)
    source_text = re.sub(r"\x03(?=[Cc]\b)", "\u00b0", source_text)
    cleaned = source_text.translate(PDF_CONTROL_TRANSLATION)
    # A Wiley embedded font used by several source PDFs maps minus, plus,
    # plus/minus, and degree glyphs to ``2``, ``þ``, ``6``, and ``8``.  Limit
    # restoration to unambiguous temperature constructions so ordinary digits
    # remain untouched.
    cleaned = re.sub(
        r"(?<!\d)2(?P<low>\d{1,3})8C\s*"
        r"(?:to|through|[-–—])\s*"
        r"\u00fe(?P<high>\d{1,3})8C\b",
        lambda match: (
            f"-{match.group('low')} \u00b0C to "
            f"+{match.group('high')} \u00b0C"
        ),
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"(?<![\d.])(?P<center>\d+(?:\.\d+)?)\s+6\s+"
        r"(?P<tolerance>\d+(?:\.\d+)?)8C\b",
        lambda match: (
            f"{match.group('center')} \u00b1 "
            f"{match.group('tolerance')} \u00b0C"
        ),
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"(?<![\d.])(?P<rate>\d+(?:\.\d+)?)8C(?=\s*/\s*min\b)",
        lambda match: f"{match.group('rate')} \u00b0C",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"(?<!\d)08C\b",
        "0 \u00b0C",
        cleaned,
        flags=re.IGNORECASE,
    )
    # Elsevier's embedded fonts commonly expose an en dash as "e" between
    # decimal digits (for example, 3e6 mg and 71e76%).  Preserve the source
    # meaning as a range before evidence hashing and numeric validation.
    cleaned = re.sub(r"(?<=\d)e(?=\d)", "-", cleaned)
    cleaned = re.sub(r"(?<=\d)e\s+(?=\d)", "-", cleaned)
    cleaned = re.sub(
        r"(?P<prefix>×\s*10)(?P<exponent>\d{1,2})(?!\d)",
        lambda match: match.group("prefix")
        + match.group("exponent").translate(SUPERSCRIPT_DIGITS),
        cleaned,
    )
    cleaned = re.sub(r"[\x00-\x02\x07-\x08\x0b\x0c\x0e-\x1f]", " ", cleaned)
    return normalize_evidence_text(cleaned), cleaned


def parse_pdf_pages(path: str | Path) -> list[PageText]:
    """Extract independent layout blocks without merging PDF columns."""

    try:
        import fitz
    except ImportError:
        return []
    try:
        document = fitz.open(str(Path(path)))
    except Exception:
        return []
    pages: list[PageText] = []
    section_titles: dict[tuple[int, ...], str] = {}
    current_section_number: tuple[int, ...] | None = None
    try:
        for page_number, page in enumerate(document, 1):
            blocks: list[
                tuple[
                    float,
                    float,
                    float,
                    float,
                    float,
                    float,
                    str,
                    str,
                ]
            ] = []
            for raw in page.get_text("blocks", sort=True):
                text, raw_text = _normalize_pdf_block_text(str(raw[4]))
                # Short blocks are common in scientific table headers and
                # units (for example "Mc", "(%)", and "(kg/mol)").  They
                # cannot become candidates by themselves, but retaining them
                # lets the coordinate-aware table collector reconstruct the
                # complete source table.
                if len(text) < 2:
                    continue
                x0 = float(raw[0])
                y0 = float(raw[1])
                x1 = float(raw[2])
                y1 = float(raw[3])
                center_x = (float(raw[0]) + float(raw[2])) / 2
                blocks.append(
                    (center_x, y0, x0, y0, x1, y1, text, raw_text)
                )
            # Ordering is only for deterministic hashes and diagnostics.
            # Candidate windows never cross a block boundary.
            width = float(page.rect.width)
            blocks.sort(
                key=lambda item: (
                    0 if item[0] < width / 2 else 1,
                    round(item[1], 2),
                    item[2],
                )
            )
            texts: list[str] = []
            sections: list[str] = []
            columns: list[int] = []
            bboxes: list[tuple[float, float, float, float]] = []
            for center_x, _y0, x0, y0, x1, y1, text, raw_text in blocks:
                heading = _section_heading(raw_text)
                if heading is not None:
                    current_section_number, heading_text = heading
                    depth = len(current_section_number)
                    section_titles = {
                        number: title
                        for number, title in section_titles.items()
                        if len(number) < depth
                        and number == current_section_number[: len(number)]
                    }
                    section_titles[current_section_number] = heading_text
                texts.append(text)
                columns.append(0 if center_x < width / 2 else 1)
                bboxes.append((x0, y0, x1, y1))
                sections.append(
                    _section_breadcrumb(
                        section_titles,
                        current_section_number,
                    )
                )
            block_texts = tuple(texts)
            pages.append(
                PageText(
                    page_number=page_number,
                    content="\n\n".join(block_texts),
                    blocks=block_texts,
                    block_sections=tuple(sections),
                    block_columns=tuple(columns),
                    block_bboxes=tuple(bboxes),
                    page_width=width,
                )
            )
    finally:
        document.close()
    return pages


def _page_windows(content: str) -> list[str]:
    normalized = re.sub(r"[ \t]+", " ", content.replace("\r", "\n"))
    normalized = re.sub(r"\n(?!\n)", " ", normalized)
    pieces = [
        normalize_evidence_text(piece)
        for piece in SENTENCE_RE.split(normalized)
        if len(normalize_evidence_text(piece)) >= 12
    ]
    if not pieces:
        return [normalize_evidence_text(normalized)] if normalized.strip() else []
    windows: list[str] = []
    for index, piece in enumerate(pieces):
        start = max(0, index - 1)
        end = min(len(pieces), index + 2)
        window = normalize_evidence_text(" ".join(pieces[start:end]))
        if len(window) > 1200:
            offset = window.casefold().find(piece.casefold())
            left = max(0, offset - 350)
            window = window[left : left + 1100].strip()
        windows.append(window)
    return windows


DSC_STRONG_RE = re.compile(
    r"(?i)\bDSC\b|differential scanning|calorim"
)
NMR_STRONG_RE = re.compile(
    r"(?i)\bNMR\b|nuclear magnetic resonance|"
    r"\b\d{1,2}[HCPS]\s*NMR\b|\bchemical shift\b|\bppm\b|"
    r"\bT[12]\b|A\(T2\)|qM2|physical XLD|chemical XLD|"
    r"核磁|化学位移|谱峰"
)
TEM_STRONG_RE = re.compile(
    r"\bTEM\b|(?i:transmission electron microscop(?:e|y|ic|ical))|"
    r"透射电子显微|透射电镜"
)
HISTORICAL_EVIDENCE_RE = re.compile(
    r"(?i)\b(?:previous|prior|earlier|recent|other)\s+"
    r"(?:stud(?:y|ies)(?:\d+(?:,\d+)*)?|work|reports?|literature)\b|"
    r"\b(?:has|have|had)\s+been\s+(?:reported|shown|demonstrated)\b|"
    r"\baccording to\s+(?:previous|prior|earlier|recent|the literature)\b|"
    r"既往研究|已有研究|文献报道|前人研究"
)
CURRENT_STUDY_RE = re.compile(
    r"(?i)\b(?:in|for)\s+this\s+(?:study|work|paper)\b|"
    r"\bwe\s+(?:show|found|measured|observed|investigated|recorded)\b|"
    r"\bour\s+(?:results?|measurements?|samples?|experiments?)\b|"
    r"本研究|本文|本工作|实验结果"
)
DMA_CUE_RE = re.compile(
    r"(?i)\bDMA\b|dynamic mechanical|tan\s*[δd]|\btand\b|temperature sweep"
)


DMA_SECTION_RE = re.compile(
    r"(?i)\bDMA\b|dynamic mechanical|temperature sweep|strain sweep|Payne"
)
NMR_SECTION_RE = re.compile(
    r"(?i)\bNMR\b|nuclear magnetic resonance|crosslink density|relaxation"
)
TEM_SECTION_RE = re.compile(
    r"\bTEM\b|(?i:transmission electron|microstructure|morpholog)"
)
NON_NMR_METHOD_SECTION_RE = re.compile(
    r"(?i)\bEDS\b|energy dispersive|"
    r"\bFTIR\b|fourier transform infrared|"
    r"\bDSC\b|differential scanning|calorim|"
    r"\bTEM\b|transmission electron|"
    r"\bDMA\b|dynamic mechanical|temperature sweep|strain sweep"
)
REFERENCE_BLOCK_RE = re.compile(r"^\s*\[\d+\]")
CANDIDATE_TOKEN_RE = re.compile(r"[A-Za-z0-9\u3400-\u9fff]+")
TABLE_NUMBER_RE = re.compile(r"(?i)\bTable\s+(\d+)")


def _domain_window_allowed(text: str, domain: str, section: str = "") -> bool:
    citation_count = len(re.findall(r"\[\d+\]", text))
    if re.search(r"(?i)\breferences\b", section):
        return False
    if REFERENCE_BLOCK_RE.search(text) and citation_count >= 2:
        return False
    if citation_count and re.search(r"\b(?:19|20)\d{2};\d", text):
        return False
    if domain == "dsc" and DMA_SECTION_RE.search(section):
        if not DSC_STRONG_RE.search(section):
            return False
    if domain == "dsc" and NMR_SECTION_RE.search(section):
        if not DSC_STRONG_RE.search(section):
            return False
    if domain == "dsc" and DMA_CUE_RE.search(text):
        strong = DSC_STRONG_RE.findall(text)
        if len(strong) <= 1 and not re.search(
            r"(?i)differential scanning|calorim", text
        ):
            return False
    if domain == "nmr" and NON_NMR_METHOD_SECTION_RE.search(section):
        if not NMR_SECTION_RE.search(section):
            return False
    if domain == "tem" and (
        DMA_SECTION_RE.search(section)
        or DSC_STRONG_RE.search(section)
        or NMR_SECTION_RE.search(section)
    ):
        if not TEM_SECTION_RE.search(section):
            return False
    return True


def _candidate_score(text: str, domain: str, direct: bool) -> float:
    matches = len(DOMAIN_RE[domain].findall(text))
    numeric = len(NUMBER_RE.findall(text))
    comparison = len(
        re.findall(r"(?i)\b(?:compared|control|reference|whereas|versus|vs\.?)\b|对照|相比", text)
    )
    table_bonus = (
        10.0
        if TABLE_NUMBER_RE.search(text)
        and numeric >= 4
        and len(text) <= 900
        else 6.0
        if numeric >= 6 and len(text) <= 650
        else 0.0
    )
    selected_method_bonus = (
        5.0
        if re.search(
            r"(?i)\bin our case\b|was estimated by|was taken to be|"
            r"was determined (?:at|by|from)",
            text,
        )
        else 0.0
    )
    return round(
        matches * 2.0
        + min(numeric, 8) * 0.4
        + comparison
        + (3 if direct else 0)
        + table_bonus
        + selected_method_bonus,
        3,
    )


def _near_duplicate_candidate(
    left: tuple[int, str, str, float, bool],
    right: tuple[int, str, str, float, bool],
) -> bool:
    if left[0] != right[0] or left[1] != right[1]:
        return False
    left_tokens = set(CANDIDATE_TOKEN_RE.findall(left[2].casefold()))
    right_tokens = set(CANDIDATE_TOKEN_RE.findall(right[2].casefold()))
    if not left_tokens or not right_tokens:
        return False
    overlap = len(left_tokens & right_tokens) / min(
        len(left_tokens),
        len(right_tokens),
    )
    return overlap >= 0.78


def _is_direct_result(text: str, domain: str) -> bool:
    if not RESULT_CUE_RE.search(text):
        return False
    numbers = NUMBER_RE.findall(text)
    if numbers and DOMAIN_RE[domain].search(text):
        # A bare method identifier such as "1H NMR" is not a result.
        meaningful_numbers = [
            value
            for value in numbers
            if not re.fullmatch(r"\d{1,2}[HCPS]?", value.strip(), re.IGNORECASE)
        ]
        if meaningful_numbers:
            return True
    return bool(
        re.search(
            r"(?i)\b(?:uniform|agglomerat|dispers|new signal|new peak|"
            r"disappear|assigned|higher|lower|increase|decrease|improv)\w*\b|"
            r"均匀|团聚|分散|新峰|消失|归属|提高|降低|增加|下降|改善",
            text,
        )
        and not (METHOD_ONLY_RE.search(text) and len(text) < 180)
    )


def _section_matches_domain(section: str, domain: str) -> bool:
    if domain == "mechanical":
        return bool(DMA_SECTION_RE.search(section) or re.search(
            r"(?i)mechanical|tensile|tear|hardness|bound rubber",
            section,
        ))
    if domain == "dsc":
        return bool(DSC_STRONG_RE.search(section))
    if domain == "nmr":
        return bool(NMR_SECTION_RE.search(section))
    if domain == "tem":
        return bool(TEM_SECTION_RE.search(section))
    return False


def _table_context_window(
    source_blocks: tuple[str, ...],
    source_sections: tuple[str, ...],
    source_columns: tuple[int, ...],
    source_bboxes: tuple[tuple[float, float, float, float], ...],
    page_width: float,
    block_index: int,
    domain: str,
) -> str:
    current = source_blocks[block_index]
    if len(NUMBER_RE.findall(current)) < 3:
        return ""
    section = source_sections[block_index]

    # Coordinate-aware collection handles a frequent journal layout: a table
    # continues at the top of the next page after the next section heading was
    # already encountered in the opposite column.  In that case the inherited
    # section breadcrumb and column labels are wrong for the table, while its
    # caption, headers, units, and values remain spatially coherent.
    if (
        len(source_bboxes) == len(source_blocks)
        and page_width > 0
    ):
        _x0, current_y0, _x1, current_y1 = source_bboxes[block_index]
        table_cues = [
            (index, match.group(1), source_bboxes[index][1])
            for index, value in enumerate(source_blocks)
            for match in [TABLE_NUMBER_RE.search(value)]
            if match is not None
            and source_bboxes[index][1] <= current_y1 + 8
            and current_y0 - source_bboxes[index][1] <= 180
        ]
        if table_cues:
            table_index, table_number, table_y0 = min(
                table_cues,
                key=lambda item: (
                    abs(current_y0 - item[2]),
                    item[0],
                ),
            )
            later_table_y = [
                source_bboxes[index][1]
                for index, value in enumerate(source_blocks)
                if index != table_index
                and TABLE_NUMBER_RE.search(value)
                and source_bboxes[index][1] > table_y0 + 8
            ]
            table_y1 = min(
                min(later_table_y, default=table_y0 + 190),
                table_y0 + 190,
            )
            spatial_values = [
                value
                for index, value in enumerate(source_blocks)
                if table_y0 - 4 <= source_bboxes[index][1] < table_y1
                and not (
                    (referenced := set(TABLE_NUMBER_RE.findall(value)))
                    and table_number not in referenced
                )
                and not re.search(
                    r"(?i)^please cite this article", value
                )
                and not re.search(
                    r"(?i)^[A-Z].+/\s*.+\(\d{4}\)\s+\d", value
                )
            ]
            spatial_combined = normalize_evidence_text(
                " ".join(spatial_values)
            )
            if (
                TABLE_NUMBER_RE.search(spatial_combined)
                and len(NUMBER_RE.findall(spatial_combined)) >= 4
                and DOMAIN_RE[domain].search(spatial_combined)
            ):
                return spatial_combined[:1800].strip()

    column = source_columns[block_index]
    if not (
        DOMAIN_RE[domain].search(current)
        or _section_matches_domain(section, domain)
    ):
        return ""
    values: list[str] = []
    start = max(0, block_index - 8)
    end = min(len(source_blocks), block_index + 4)
    table_cues = [
        (
            abs(index - block_index),
            index,
            match.group(1),
        )
        for index in range(start, end)
        if source_sections[index] == section
        and source_columns[index] == column
        for match in [TABLE_NUMBER_RE.search(source_blocks[index])]
        if match is not None
    ]
    if not table_cues:
        return ""
    _distance, _table_index, table_number = min(table_cues)
    for index in range(start, end):
        if source_sections[index] != section:
            continue
        if source_columns[index] != column:
            continue
        value = source_blocks[index]
        referenced_tables = set(TABLE_NUMBER_RE.findall(value))
        if referenced_tables and table_number not in referenced_tables:
            continue
        if index != block_index and len(value) > 400:
            continue
        if re.search(r"(?i)^please cite this article", value):
            continue
        if re.search(r"(?i)^[A-Z].+/\s*.+\(\d{4}\)\s+\d", value):
            continue
        if domain == "nmr" and (
            DSC_STRONG_RE.search(value)
            or DMA_CUE_RE.search(value)
            or TEM_SECTION_RE.search(value)
            or re.search(r"(?i)\bEDS\b|\bFTIR\b", value)
        ) and not DOMAIN_RE["nmr"].search(value):
            continue
        if domain == "dsc" and (
            NMR_SECTION_RE.search(value)
            or DMA_CUE_RE.search(value)
            or TEM_SECTION_RE.search(value)
        ) and not DSC_STRONG_RE.search(value):
            continue
        if domain == "tem" and (
            NMR_SECTION_RE.search(value)
            or DSC_STRONG_RE.search(value)
            or DMA_CUE_RE.search(value)
        ) and not DOMAIN_RE["tem"].search(value):
            continue
        values.append(value)
    combined = normalize_evidence_text(" ".join(values))
    if not TABLE_NUMBER_RE.search(combined):
        return ""
    if len(NUMBER_RE.findall(combined)) < 4:
        return ""
    return combined[:1800].strip()


def extract_domain_candidates(
    pages: Iterable[PageText],
    interpretation_type: str,
    *,
    limit: int = 12,
) -> list[EvidenceCandidate]:
    domain = str(interpretation_type or "").lower()
    if domain not in INTERPRETATION_TYPES:
        raise ValueError(f"Unknown interpretation type: {interpretation_type}")
    raw: list[tuple[int, str, str, float, bool]] = []
    seen: set[str] = set()
    for page in pages:
        source_blocks = page.blocks or (page.content,)
        source_sections = (
            page.block_sections
            if len(page.block_sections) == len(source_blocks)
            else tuple("" for _ in source_blocks)
        )
        source_columns = (
            page.block_columns
            if len(page.block_columns) == len(source_blocks)
            else tuple(0 for _ in source_blocks)
        )
        for block_index, (source_block, section) in enumerate(
            zip(source_blocks, source_sections)
        ):
            windows = _page_windows(source_block)
            table_context = _table_context_window(
                source_blocks,
                source_sections,
                source_columns,
                page.block_bboxes,
                page.page_width,
                block_index,
                domain,
            )
            if table_context and table_context not in windows:
                windows.append(table_context)
            for window in windows:
                is_table_context = bool(table_context and window == table_context)
                if not DOMAIN_RE[domain].search(window) and not (
                    is_table_context
                    and _section_matches_domain(section, domain)
                ):
                    continue
                allowed_section = (
                    ""
                    if is_table_context
                    and DOMAIN_RE[domain].search(window)
                    else section
                )
                if not _domain_window_allowed(
                    window,
                    domain,
                    allowed_section,
                ):
                    continue
                digest = evidence_sha256(window)
                if digest in seen:
                    continue
                seen.add(digest)
                direct = _is_direct_result(window, domain) or (
                    is_table_context
                    and len(NUMBER_RE.findall(window)) >= 4
                )
                raw.append(
                    (
                        page.page_number,
                        section,
                        window,
                        _candidate_score(window, domain, direct),
                        direct,
                    )
                )
    raw.sort(key=lambda item: (-item[3], item[0], item[2]))
    selected: list[tuple[int, str, str, float, bool]] = []
    for item in raw:
        if any(
            _near_duplicate_candidate(item, existing)
            for existing in selected
        ):
            continue
        selected.append(item)
        if len(selected) >= max(1, limit):
            break
    prefix = domain[0].upper()
    return [
        EvidenceCandidate(
            evidence_id=f"{prefix}{index:02d}",
            interpretation_type=domain,
            page_number=page,
            section=section,
            text=text,
            sha256=evidence_sha256(text),
            score=score,
            direct_result=direct,
        )
        for index, (page, section, text, score, direct) in enumerate(
            selected, 1
        )
    ]


def classify_availability(candidates: Iterable[EvidenceCandidate]) -> str:
    values = list(candidates)
    if not values:
        return "not_reported"
    current = [
        item
        for item in values
        if not (
            HISTORICAL_EVIDENCE_RE.search(item.text)
            and not CURRENT_STUDY_RE.search(item.text)
        )
    ]
    domain = str(values[0].interpretation_type or "").lower()
    direct = [item for item in current if item.direct_result]
    if domain == "dsc":
        strong = [
            item
            for item in current
            if DSC_STRONG_RE.search(item.text)
            or DSC_STRONG_RE.search(item.section)
        ]
        return "available" if strong and direct else "insufficient_evidence"
    if domain == "nmr":
        strong = [
            item
            for item in current
            if NMR_STRONG_RE.search(item.text)
            or NMR_STRONG_RE.search(item.section)
        ]
        return "available" if strong and direct else "insufficient_evidence"
    if domain == "tem":
        strong = [
            item
            for item in current
            if TEM_STRONG_RE.search(item.text)
            or TEM_STRONG_RE.search(item.section)
        ]
        return "available" if strong and direct else "insufficient_evidence"
    if direct:
        return "available"
    return "insufficient_evidence"


def _load_project_env() -> None:
    env_path = Path(__file__).resolve().parents[1] / ".env"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


def _parse_model_json(raw: str) -> dict[str, Any]:
    value = str(raw or "").strip()
    start = value.find("{")
    end = value.rfind("}")
    if start >= 0 and end > start:
        value = value[start : end + 1]
    candidates = [
        value,
        re.sub(r",\s*([}\]])", r"\1", value),
    ]
    last_error: Exception | None = None
    for candidate in dict.fromkeys(candidates):
        try:
            parsed = json.loads(candidate, strict=False)
            if not isinstance(parsed, dict):
                raise ValueError("model output must be a JSON object")
            return parsed
        except (json.JSONDecodeError, ValueError) as exc:
            last_error = exc
    raise ValueError(f"model output is not valid JSON: {last_error}")


def _model_prompt(
    record: dict[str, Any],
    candidates_by_domain: dict[str, list[EvidenceCandidate]],
    *,
    validation_feedback: str = "",
) -> str:
    identity = {
        "visible_id": record.get("visible_id"),
        "library": record.get("library"),
        "document_type": record.get("document_type"),
        "source_language": record.get("language"),
        "title": record.get("title"),
        "title_zh": record.get("title_zh"),
        "author": record.get("author"),
        "year": record.get("year"),
        "doi": record.get("doi"),
    }
    lines = [
        "DOCUMENT IDENTITY",
        json.dumps(identity, ensure_ascii=False, sort_keys=True),
        "",
        "EVIDENCE BY DOMAIN",
    ]
    for domain in INTERPRETATION_TYPES:
        values = candidates_by_domain.get(domain, [])
        if classify_availability(values) != "available":
            continue
        lines.append(f"\n[{domain}]")
        for item in values[:12]:
            lines.append(
                f"{item.evidence_id} | PDF_PAGE:{item.page_number} | "
                f"section={item.section or '-'} | "
                f"source_sha256={item.sha256} | {item.text}"
            )
    lines.extend(
        [
            "",
            "Generate objects only for the listed available domains. Keep each "
            f"array to at most {MODEL_ITEM_LIMIT} items and each narrative "
            "item concise. When "
            "a cited table contains explicit values, include every clearly "
            "mapped metric before qualitative proxy results. Limitations must "
            "be real limitations or an empty array, never '-'.",
        ]
    )
    if validation_feedback:
        lines.extend(
            [
                "",
                "CORRECTION REQUIRED",
                "The previous draft was rejected by deterministic validation:",
                str(validation_feedback)[:1200],
                "Regenerate the entire JSON object. Correct only by using the "
                "supplied evidence or replacing unsupported content with '-'.",
            ]
        )
    return "\n".join(lines)


def _model_request_signature(
    record: dict[str, Any],
    candidates_by_domain: dict[str, list[EvidenceCandidate]],
    model: str,
) -> str:
    digest = hashlib.sha256()
    digest.update(MODEL_SYSTEM_PROMPT.encode("utf-8"))
    digest.update(b"\0")
    digest.update(_model_prompt(record, candidates_by_domain).encode("utf-8"))
    digest.update(b"\0")
    digest.update(str(model or "").encode("utf-8"))
    return digest.hexdigest()


def _default_model_generator(
    record: dict[str, Any],
    candidates_by_domain: dict[str, list[EvidenceCandidate]],
    model: str,
    *,
    validation_feedback: str = "",
) -> tuple[dict[str, Any], str]:
    _load_project_env()
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    base_url = (
        os.environ.get("OPENAI_BASE_URL")
        or "https://api.openai.com/v1"
    ).rstrip("/")
    selected_model = str(
        model
        or os.environ.get("DERIVED_LLM_MODEL")
        or os.environ.get("JOURNAL_LLM_MODEL")
        or os.environ.get("OPENAI_MODEL")
        or ""
    ).strip()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required")
    if not selected_model:
        raise RuntimeError("A model is required for derived interpretation synthesis")
    attempts = max(1, int(os.environ.get("DERIVED_LLM_MAX_ATTEMPTS", "3")))
    timeout = max(30, int(float(os.environ.get("LLM_TIMEOUT", "180"))))
    backoff = max(
        0.0, float(os.environ.get("DERIVED_LLM_RETRY_BACKOFF_SECONDS", "2"))
    )
    prompt = _model_prompt(
        record,
        candidates_by_domain,
        validation_feedback=validation_feedback,
    )
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        payload: dict[str, Any] = {
            "model": selected_model,
            "messages": [
                {"role": "system", "content": MODEL_SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.0,
            "max_tokens": min(
                12000,
                int(os.environ.get("DERIVED_LLM_MAX_TOKENS", "8000"))
                + (attempt - 1) * 1000,
            ),
            "response_format": {"type": "json_object"},
        }
        if selected_model.lower() == "deepseek-v4-flash-0731":
            payload["enable_thinking"] = (
                os.environ.get("DERIVED_LLM_ENABLE_THINKING", "1")
                .strip()
                .lower()
                not in {"0", "false", "no", "off"}
            )
        request = urllib.request.Request(
            base_url + "/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
            message = data["choices"][0]["message"]
            content = message.get("content") or ""
            if isinstance(content, list):
                content = "".join(
                    str(item.get("text") or "")
                    if isinstance(item, dict)
                    else str(item)
                    for item in content
                )
            return _parse_model_json(str(content)), selected_model
        except Exception as exc:
            last_error = exc
            if attempt < attempts and backoff:
                time.sleep(backoff * (2 ** (attempt - 1)))
    raise RuntimeError(
        f"Derived interpretation model failed after {attempts} attempts: {last_error}"
    )


def _strings_without_evidence_ids(value: Any, *, key: str = "") -> list[str]:
    if key == "evidence_ids":
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        output: list[str] = []
        for child_key, child in value.items():
            output.extend(_strings_without_evidence_ids(child, key=str(child_key)))
        return output
    if isinstance(value, list):
        output = []
        for child in value:
            output.extend(_strings_without_evidence_ids(child, key=key))
        return output
    if isinstance(value, (int, float)):
        return [str(value)]
    return []


def _number_key(value: str) -> str:
    normalized = (
        str(value)
        .replace("−", "-")
        .replace("–", "-")
        .replace(",", "")
    )
    match = re.search(r"[-+]?\d+(?:\.\d+)?", normalized)
    if not match:
        return ""
    number = match.group(0)
    try:
        return format(float(number), ".12g")
    except ValueError:
        return number.casefold()


def _numeric_keys_from_text(text: str) -> set[str]:
    normalized_text = re.sub(
        r"(?<=[A-Za-z\u3400-\u9fff])-(?=\d+(?:,\d+)+)",
        " ",
        str(text or ""),
    )
    normalized_text = re.sub(
        r"(?<=\d)-(?=\d)",
        " to ",
        normalized_text,
    )
    keys = {
        _number_key(value)
        for value in NUMBER_RE.findall(normalized_text)
        if _number_key(value)
    }
    # PDF column extraction often flattens scientific notation such as
    # ``5 × 10^4`` to ``5 104``. A model may restore the explicit base and
    # exponent without changing the numeric fact.
    for match in re.finditer(
        r"(?<!\d)(\d+(?:\.\d+)?)\s+10(\d{1,2})(?!\d)",
        normalized_text,
    ):
        keys.add("10")
        keys.add(_number_key(match.group(2)))
    # Some embedded journal fonts expose the degree glyph in ``0°C`` as the
    # digit eight, yielding ``08C``.  A leading-zero Celsius value is not a
    # plausible rendering of 8 °C here, so preserve the explicitly encoded
    # zero without applying this repair to arbitrary temperatures.
    if re.search(r"(?<!\d)08\s*C\b", normalized_text, re.IGNORECASE):
        keys.add("0")
    if re.search(
        r"(?i)tensile|elongation|modulus|hardness|stress-strain|\bRPA\b",
        normalized_text,
    ):
        for token in re.findall(
            r"(?<![A-Za-z0-9])"
            r"[-+]?(?=[0-9SO]*\d)[0-9SO]+(?:\.[0-9SO]+)?"
            r"(?![A-Za-z0-9])",
            normalized_text,
        ):
            if "S" in token or "O" in token:
                repaired = token.replace("S", "5").replace("O", "0")
                key = _number_key(repaired)
                if key:
                    keys.add(key)
    return keys


def _canonical_unit_notation(value: str) -> str:
    """Normalize source and generated unit spellings without converting them."""

    normalized = str(value or "").casefold()
    normalized = (
        normalized
        .replace("\u2212", "-")
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u207b\u00b9", "-1")
        .replace("\u207b\u00b2", "-2")
        .replace("\u207b\u00b3", "-3")
        .replace("\u00b2", "2")
        .replace("\u00b3", "3")
        .replace("$", "\u00b7")
    )
    normalized = re.sub(
        r"([a-z\u00b5\u03bc]+)[\u00b7\u22c5*]"
        r"([a-z\u00b5\u03bc]+)-1",
        r"\1/\2",
        normalized,
    )
    normalized = re.sub(r"\bknm(?:-1|21)\b", "kn/m", normalized)
    normalized = re.sub(r"\s*([/\u00b7\u22c5*])\s*", r"\1", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def _unit_is_supported(unit: str, cited_text: str) -> bool:
    if str(unit or "").strip() in {"", "-", "N/A", "n/a"}:
        return True
    key = _canonical_unit_notation(unit)
    haystack = _canonical_unit_notation(cited_text)
    if not key:
        return False
    if key in {"°c", "℃"}:
        if "°c" in haystack or "℃" in haystack:
            return True
        return bool(
            re.search(
                r"(?<![a-z])[-+]?\d+(?:\.\d+)?\s*c(?![a-z])"
                r"|\bcelsius\b",
                haystack,
            )
        )
    left_boundary = r"(?<![a-z\u00b5\u03bc])" if key[0].isalpha() else ""
    right_boundary = r"(?![a-z\u00b5\u03bc])" if key[-1].isalpha() else ""
    return bool(
        re.search(
            left_boundary + re.escape(key) + right_boundary,
            haystack,
        )
    )


METHOD_DOMAIN_RE = {
    "mechanical": re.compile(
        r"(?i)mechanical|tensile|tear|elongation|hardness|modulus|DMA|"
        r"Payne|tan\s*[δd]|strain|力学|拉伸|撕裂|伸长|硬度|模量|动态|佩恩"
    ),
    "dsc": re.compile(
        r"(?i)\bDSC\b|calorim|glass.?transition|\bTg\b|melting|"
        r"crystalli|差示|量热|玻璃化|熔融|结晶"
    ),
    "nmr": re.compile(
        r"(?i)\bNMR\b|nuclear magnetic|relaxation|chemical shift|"
        r"核磁|弛豫|化学位移|谱"
    ),
    "tem": re.compile(
        r"(?i)\bTEM\b|transmission electron|micrograph|ultramicro|"
        r"透射|电镜|超薄切片"
    ),
}


def _validate_evidence_ids(
    items: Any,
    *,
    candidates_by_id: dict[str, EvidenceCandidate],
    field: str,
    drop_unsupported: bool = False,
) -> list[dict[str, Any]]:
    if items is None:
        return []
    if not isinstance(items, list) or len(items) > MODEL_ITEM_LIMIT:
        raise ValueError(
            f"{field} must be a list with at most {MODEL_ITEM_LIMIT} items"
        )
    output: list[dict[str, Any]] = []
    for item in items:
        if not isinstance(item, dict):
            raise ValueError(f"{field} entries must be objects")
        ids = item.get("evidence_ids")
        if not isinstance(ids, list) or not ids:
            raise ValueError(f"{field} entries require evidence_ids")
        normalized = [str(value) for value in ids]
        unknown = sorted(
            {value for value in normalized if value not in candidates_by_id}
        )
        if unknown:
            local = [
                value for value in normalized if value in candidates_by_id
            ]
            if local:
                # A model occasionally adds a redundant cross-domain ID to an
                # item already supported by local-domain evidence.  Drop only
                # the foreign IDs, then run the normal numeric/unit checks
                # against the remaining local evidence.  Unsupported facts
                # therefore still fail deterministically.
                normalized = list(dict.fromkeys(local))
                unknown = []
        if unknown:
            if drop_unsupported:
                continue
            allowed = sorted(candidates_by_id)
            raise ValueError(
                f"{field} references unknown evidence ID(s): "
                f"{', '.join(unknown)}; allowed IDs: "
                f"{', '.join(allowed) if allowed else '<none>'}"
            )
        copied = dict(item)
        copied["evidence_ids"] = normalized
        cited_text = "\n".join(
            candidates_by_id[evidence_id].text for evidence_id in normalized
        )
        allowed_numbers = _numeric_keys_from_text(cited_text)
        generated_numbers = {
            value
            for text in _strings_without_evidence_ids(copied)
            for value in _numeric_keys_from_text(text)
        }
        unsupported = sorted(
            value
            for value in generated_numbers - allowed_numbers
            if value
        )
        if unsupported:
            augmented = list(normalized)
            for numeric_token in list(unsupported):
                matching_ids = [
                    evidence_id
                    for evidence_id, candidate in candidates_by_id.items()
                    if numeric_token
                    in _numeric_keys_from_text(candidate.text)
                ]
                if matching_ids:
                    evidence_id = matching_ids[0]
                    if evidence_id not in augmented:
                        augmented.append(evidence_id)
            if augmented != normalized:
                normalized = augmented
                copied["evidence_ids"] = normalized
                cited_text = "\n".join(
                    candidates_by_id[evidence_id].text
                    for evidence_id in normalized
                )
                allowed_numbers = _numeric_keys_from_text(cited_text)
                unsupported = sorted(
                    value
                    for value in generated_numbers - allowed_numbers
                    if value
                )
        if unsupported:
            if drop_unsupported:
                continue
            raise ValueError(
                f"{field} entry contains numeric token(s) unsupported by its "
                f"cited evidence: {unsupported}"
            )
        if field.endswith(".results"):
            unit = str(copied.get("unit") or "-").strip()
            if not _unit_is_supported(unit, cited_text):
                if drop_unsupported:
                    continue
                raise ValueError(
                    f"{field} entry contains a unit unsupported by its cited "
                    f"evidence: {unit!r}"
                )
        output.append(copied)
    return output


_TABLE_VALUE = r"[-+]?\d+(?:\.\d+)?"
_MECHANICAL_TABLE_VALUE = (
    r"[-+]?(?=[0-9SO]*\d)[0-9SO]+(?:\.[0-9SO]+)?"
    r"(?![A-Za-z0-9%])"
)
_THREE_TABLE_VALUES = (
    rf"(?P<v1>{_TABLE_VALUE})\s+"
    rf"(?P<v2>{_TABLE_VALUE})\s+"
    rf"(?P<v3>{_TABLE_VALUE})"
)
_MECHANICAL_TABLE_PATTERNS = (
    (
        "Shore A hardness",
        "邵氏 A 硬度",
        "-",
        rf"(?i)Shore\s+A\s+hardness\s+{_THREE_TABLE_VALUES}",
    ),
    (
        "Modulus at 100% elongation",
        "100% 定伸应力",
        "MPa",
        rf"(?i)Modulus\s+at\s+100%\s+{_THREE_TABLE_VALUES}"
        r"\s+elongation\s*\(MPa\)",
    ),
    (
        "Modulus at 300% elongation",
        "300% 定伸应力",
        "MPa",
        rf"(?i)Modulus\s+at\s+300%\s+{_THREE_TABLE_VALUES}"
        r"\s+elongation\s*\(MPa\)",
    ),
    (
        "Tensile strength",
        "拉伸强度",
        "MPa",
        rf"(?i)Tensile\s+strength\s*\(MPa\)\s+{_THREE_TABLE_VALUES}",
    ),
    (
        "Elongation at break",
        "断裂伸长率",
        "%",
        rf"(?i)Elongation\s+at\s+break\s*\(%\)\s+{_THREE_TABLE_VALUES}",
    ),
    (
        "Permanent set",
        "永久变形",
        "%",
        rf"(?i)Permanent\s+set\s*\(%\)\s+{_THREE_TABLE_VALUES}",
    ),
    (
        "Tear strength",
        "撕裂强度",
        "kN\u00b7m\u207b\u00b9",
        rf"(?i)Tear\s+strength\s*\([^)]*\)\s+{_THREE_TABLE_VALUES}",
    ),
    (
        "Compression heat build-up",
        "压缩生热",
        "\u00b0C",
        rf"(?i)Compression\s+heat\s+{_THREE_TABLE_VALUES}"
        r"\s+build-up\s*\([^)]*\)",
    ),
)
_GENERIC_ROW_VALUES = (
    rf"(?P<values>{_MECHANICAL_TABLE_VALUE}"
    rf"(?:\s+{_MECHANICAL_TABLE_VALUE}){{0,11}})"
)
_GENERIC_MECHANICAL_ROW_PATTERNS = (
    (
        "Shore A hardness",
        "邵氏 A 硬度",
        "-",
        rf"(?i)(?:Shore\s+A\s+hardness|Hardness\s*\(Shore\s+A\))"
        rf"(?:\s*\([^)]*\))?\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Modulus at 100% elongation",
        "100% 定伸应力",
        "__source__",
        rf"(?i)(?:Modulus\s+at\s+100%(?:\s+elongation)?|"
        rf"100%\s+modulus(?:,\s*ring)?)"
        rf"\s*\((?P<unit>MPa|kgf\s*/?\s*cm[−-]?2)\)"
        rf"\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Modulus at 300% elongation",
        "300% 定伸应力",
        "__source__",
        rf"(?i)(?:Modulus\s+at\s+300%(?:\s+elongation)?|"
        rf"300%\s+modulus(?:,\s*ring)?)"
        rf"\s*\((?P<unit>MPa|kgf\s*/?\s*cm[−-]?2)\)"
        rf"\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Tensile strength",
        "拉伸强度",
        "__source__",
        rf"(?i)(?:Ultimate\s+)?Tensile\s+strength"
        rf"\s*(?:\((?P<unit>MPa|kgf\s*/?\s*cm[−-]?2)\)|"
        rf",\s*(?P<unit_comma>MPa|kgf\s*/?\s*cm[−-]?2))"
        rf"\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Elongation at break",
        "断裂伸长率",
        "%",
        rf"(?i)(?:(?:Ultimate\s+)?Elongation\s+at\s+(?:the\s+)?break|"
        rf"Ultimate\s+elongation)"
        rf"\s*(?:\(\s*%\s*\)|,\s*%)\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Permanent set",
        "永久变形",
        "%",
        rf"(?i)(?<!compression\s)Permanent\s+set\s*\(%\)"
        rf"\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Tear strength",
        "撕裂强度",
        "__source__",
        rf"(?i)Tear\s+strength\s*"
        rf"(?:/|\()\s*(?P<unit>kN\s*(?:[·]\s*m[−-]?1|"
        rf"/\s*m(?:[−-]?1)?)|"
        rf"kgf\s*/?\s*cm[−-]?1)\)?\s+{_GENERIC_ROW_VALUES}",
    ),
    (
        "Compression heat build-up",
        "压缩生热",
        "__source__",
        rf"(?i)Compression\s+heat\s+build-up\s*"
        rf"(?:/|\()\s*(?P<unit>[◦°]?C)\)?"
        rf"\s+{_GENERIC_ROW_VALUES}",
    ),
)


def _decode_mechanical_table_value(value: str) -> str:
    raw = str(value)
    if "S" not in raw and "O" not in raw:
        return raw
    repaired = raw.replace("S", "5").replace("O", "0")
    return _number_key(repaired)


def _mechanical_table_samples(text: str, count: int) -> str:
    header = re.search(
        r"(?i)(?:Compound|Sample)(?:\s+no\.?)?\s+(?P<labels>.*?)"
        r"(?=\s+(?:t\d+|M\d+|Shore|Tensile|Modulus|Elongation|Permanent|"
        r"Tear|Resilience|Compression))",
        text,
    )
    labels = (
        re.findall(r"\b[A-Za-z][A-Za-z0-9-]*\b", header.group("labels"))
        if header
        else []
    )
    if len(labels) >= count:
        return "/".join(labels[:count])
    return "-"


def _deterministic_mechanical_table_results(
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    """Recover only explicitly mapped three-sample rows from source tables."""

    output: list[dict[str, Any]] = []
    for candidate in sorted(candidates, key=lambda item: len(item.text)):
        if re.search(r"(?i)\bTable\s+8(?![\d.])", candidate.text):
            for metric_en, metric_zh, unit, pattern in _MECHANICAL_TABLE_PATTERNS:
                match = re.search(pattern, candidate.text)
                if not match:
                    continue
                output.append(
                    {
                        "metric_zh": metric_zh,
                        "metric_en": metric_en,
                        "sample": "1#/2#/3#",
                        "value": "/".join(
                            match.group(name) for name in ("v1", "v2", "v3")
                        ),
                        "unit": unit,
                        "comparison_zh": "原文表格明确数值",
                        "comparison_en": "Explicit source-table values",
                        "evidence_ids": [candidate.evidence_id],
                    }
                )
        if re.search(r"(?i)\bTable\s+5\b", candidate.text):
            match = re.search(
                rf"(?i)Bound\s+rubber(?:\s+content)?\s+{_THREE_TABLE_VALUES}",
                candidate.text,
            )
            if match:
                output.append(
                    {
                        "metric_zh": "结合胶含量",
                        "metric_en": "Bound rubber content",
                        "sample": "1#/2#/3#",
                        "value": "/".join(
                            match.group(name) for name in ("v1", "v2", "v3")
                        ),
                        "unit": "%",
                        "comparison_zh": "原文表格明确数值",
                        "comparison_en": "Explicit source-table values",
                        "evidence_ids": [candidate.evidence_id],
                    }
                )
        if TABLE_NUMBER_RE.search(candidate.text):
            shore_conditions = re.search(
                rf"(?i)Shore\s+A\s+hardness\s+"
                rf"(?P<c1>{_TABLE_VALUE}\s*[◦°]?\s*C\.?)\s+"
                rf"(?P<v1>{_MECHANICAL_TABLE_VALUE})\s+"
                rf"(?P<c2>{_TABLE_VALUE}\s*[◦°]?\s*C\.?)\s+"
                rf"(?P<v2>{_MECHANICAL_TABLE_VALUE})",
                candidate.text,
            )
            if shore_conditions:
                output.append(
                    {
                        "metric_zh": "邵氏 A 硬度",
                        "metric_en": "Shore A hardness",
                        "sample": "/".join(
                            shore_conditions.group(name).strip()
                            for name in ("c1", "c2")
                        ),
                        "value": "/".join(
                            _decode_mechanical_table_value(
                                shore_conditions.group(name)
                            )
                            for name in ("v1", "v2")
                        ),
                        "unit": "-",
                        "comparison_zh": "原文表格明确数值",
                        "comparison_en": "Explicit source-table values",
                        "evidence_ids": [candidate.evidence_id],
                    }
                )
            for metric_en, metric_zh, unit, pattern in (
                _GENERIC_MECHANICAL_ROW_PATTERNS
            ):
                match = re.search(pattern, candidate.text)
                if not match:
                    continue
                values = [
                    _decode_mechanical_table_value(value)
                    for value in re.findall(
                        _MECHANICAL_TABLE_VALUE,
                        match.group("values"),
                    )
                ]
                values = [value for value in values if value]
                if not values:
                    continue
                if (
                    metric_en == "Elongation at break"
                    and re.search(
                        r"(?i)at\s+100\s*%\s+strain\s*\(Figure",
                        candidate.text[match.end() : match.end() + 100],
                    )
                ):
                    continue
                resolved_unit = unit
                if unit == "__source__":
                    groups = match.groupdict()
                    resolved_unit = str(
                        groups.get("unit")
                        or groups.get("unit_comma")
                        or "-"
                    ).strip()
                output.append(
                    {
                        "metric_zh": metric_zh,
                        "metric_en": metric_en,
                        "sample": _mechanical_table_samples(
                            candidate.text,
                            len(values),
                        ),
                        "value": "/".join(values),
                        "unit": resolved_unit,
                        "comparison_zh": "原文表格明确数值",
                        "comparison_en": "Explicit source-table values",
                        "evidence_ids": [candidate.evidence_id],
                    }
                )
    unique: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in output:
        key = str(item["metric_en"]).casefold()
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def _merge_explicit_mechanical_results(
    model_results: list[dict[str, Any]],
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    explicit = _deterministic_mechanical_table_results(candidates)
    explicit_names = {
        str(item.get("metric_en") or "").casefold() for item in explicit
    }
    explicit_families = re.compile(
        r"(?i)Shore\s+A\s+hardness|modulus\s+at\s+(?:100|300)%|"
        r"tensile\s+strength|elongation\s+at\s+break|permanent\s+set|"
        r"tear\s+strength|compression\s+heat|bound\s+rubber"
    )
    retained = [
        item
        for item in model_results
        if str(item.get("metric_en") or "").casefold() not in explicit_names
        and not (
            explicit
            and explicit_families.search(str(item.get("metric_en") or ""))
        )
        and not (
            explicit
            and len(
                explicit_families.findall(
                    " ".join(_strings_without_evidence_ids(item))
                )
            )
            >= 2
        )
    ]
    return [*explicit, *retained][:MODEL_ITEM_LIMIT]


def _deterministic_nmr_relaxation_results(
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    """Map complete Table-6-style NMR relaxation rows without curve inference."""

    for candidate in candidates:
        text = candidate.text
        if not (
            re.search(r"(?i)\bTable\s+\d+\b", text)
            and re.search(r"(?i)relaxation parameters", text)
            and re.search(r"(?i)\bMc\b", text)
            and re.search(r"(?i)A\(Mc\)", text)
            and re.search(r"(?i)A\(T2\)", text)
        ):
            continue
        row_matches = list(
            re.finditer(
                r"(?i)(?P<label>[123]#\s+(?:rubber\s+compound|vulcanizate))"
                r"\s+(?P<data>.*?)"
                r"(?=(?:[123]#\s+(?:rubber\s+compound|vulcanizate))|"
                r"\ba\s+Physical\s+crosslink|\Z)",
                text,
            )
        )
        rows: list[dict[str, Any]] = []
        for match in row_matches:
            values = re.findall(_TABLE_VALUE, match.group("data"))
            label = normalize_evidence_text(match.group("label"))
            if "compound" in label.casefold() and len(values) >= 6:
                rows.append(
                    {
                        "label": label,
                        "physical": values[0],
                        "chemical": "-",
                        "mc": values[1],
                        "amc": values[2],
                        "t2": values[3],
                        "at2": values[4],
                        "qm2": values[5],
                    }
                )
            elif "vulcanizate" in label.casefold() and len(values) >= 7:
                rows.append(
                    {
                        "label": label,
                        "physical": values[0],
                        "chemical": values[1],
                        "mc": values[2],
                        "amc": values[3],
                        "t2": values[4],
                        "at2": values[5],
                        "qm2": values[6],
                    }
                )
        if len(rows) != 6:
            continue
        sample = "/".join(str(row["label"]) for row in rows)
        specs = (
            (
                "Physical crosslink density \u00d710\u207b\u2075",
                "物理交联密度 \u00d710\u207b\u2075",
                "physical",
                "mol/cm\u00b3",
            ),
            (
                "Chemical crosslink density \u00d710\u207b\u2075",
                "化学交联密度 \u00d710\u207b\u2075",
                "chemical",
                "mol/cm\u00b3",
            ),
            (
                "Molecular weight between crosslinking points (Mc)",
                "交联点间分子量（Mc）",
                "mc",
                "kg/mol",
            ),
            (
                "Crosslinking fraction A(Mc)",
                "交联组分比例 A(Mc)",
                "amc",
                "%",
            ),
            (
                "Relaxation time T2",
                "弛豫时间 T2",
                "t2",
                "ms",
            ),
            (
                "High-mobile fraction A(T2)",
                "高活动组分比例 A(T2)",
                "at2",
                "%",
            ),
            (
                "Residual dipolar interaction qM2 \u00d710\u2074",
                "残余偶极相互作用 qM2 \u00d710\u2074",
                "qm2",
                "s\u00b2",
            ),
        )
        return [
            {
                "metric_zh": metric_zh,
                "metric_en": metric_en,
                "sample": sample,
                "value": "/".join(str(row[key]) for row in rows),
                "unit": unit,
                "comparison_zh": "原文 NMR 弛豫参数表明确数值",
                "comparison_en": "Explicit source NMR-relaxation table values",
                "evidence_ids": [candidate.evidence_id],
            }
            for metric_en, metric_zh, key, unit in specs
        ]
    return []


def _merge_explicit_nmr_results(
    model_results: list[dict[str, Any]],
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    explicit = _deterministic_nmr_relaxation_results(candidates)
    explicit_names = {
        str(item.get("metric_en") or "").casefold() for item in explicit
    }
    retained = [
        item
        for item in model_results
        if str(item.get("metric_en") or "").casefold() not in explicit_names
        and not (
            "molecular weight between crosslinking points"
            in str(item.get("metric_en") or "").casefold()
        )
    ]
    return [*explicit, *retained][:MODEL_ITEM_LIMIT]


def _deterministic_dsc_results(
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    """Retain explicitly reported DSC Tg values and source-stated increments."""

    output: list[dict[str, Any]] = []
    for candidate in sorted(candidates, key=lambda item: len(item.text)):
        text = candidate.text
        pair = re.search(
            rf"(?i)\bTg\s+at\s+(?P<v1>{_TABLE_VALUE})\s*\u00b0C\s+for\s+"
            r"(?P<s1>.+?)\s+and\s+that\s+with\s+Tg\s+at\s+"
            rf"(?P<v2>{_TABLE_VALUE})\s*\u00b0C\s+for\s+"
            r"(?P<s2>.+?)(?:\s+are\s+observed|[.;])",
            text,
        )
        if pair:
            for value_key, sample_key in (("v1", "s1"), ("v2", "s2")):
                sample = normalize_evidence_text(pair.group(sample_key))
                output.append(
                    {
                        "metric_zh": "DSC 玻璃化转变温度（Tg）",
                        "metric_en": "DSC glass-transition temperature (Tg)",
                        "sample": sample,
                        "value": pair.group(value_key),
                        "unit": "\u00b0C",
                        "comparison_zh": "原文明确报告值",
                        "comparison_en": "Explicit source-reported value",
                        "evidence_ids": [candidate.evidence_id],
                    }
                )
        increment = re.search(
            rf"(?i)increment\s+of\s+(?P<label>nearly|about|approximately|"
            rf"around|ca\.?)?\s*(?P<value>{_TABLE_VALUE})\s*\u00b0C",
            text,
        )
        if increment:
            qualifier = str(increment.group("label") or "").casefold()
            value = increment.group("value")
            if qualifier:
                value = f"~{value}"
            output.append(
                {
                    "metric_zh": "加填料后的 Tg 增量",
                    "metric_en": "Source-reported Tg increment after filler addition",
                    "sample": "-",
                    "value": value,
                    "unit": "\u00b0C",
                    "comparison_zh": "采用原文表述，未自行计算差值",
                    "comparison_en": (
                        "Source wording retained; difference not recalculated"
                    ),
                    "evidence_ids": [candidate.evidence_id],
                }
            )
    unique: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for item in output:
        key = (
            str(item["metric_en"]).casefold(),
            str(item["sample"]).casefold(),
            str(item["value"]),
        )
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def _merge_explicit_dsc_results(
    model_results: list[dict[str, Any]],
    candidates: list[EvidenceCandidate],
) -> list[dict[str, Any]]:
    explicit = _deterministic_dsc_results(candidates)
    retained = [
        item
        for item in model_results
        if not (
            explicit
            and re.search(
                r"(?i)\bTg\b|glass.?transition",
                str(item.get("metric_en") or ""),
            )
        )
    ]
    return [*explicit, *retained][:MODEL_ITEM_LIMIT]


def _validate_model_payload(
    payload: dict[str, Any],
    record: dict[str, Any],
    candidates_by_domain: dict[str, list[EvidenceCandidate]],
    *,
    drop_unsupported_items: bool = False,
) -> dict[str, dict[str, Any]]:
    for wrapper in ("domains", "interpretations", "characterizations", "analysis"):
        nested = payload.get(wrapper)
        if isinstance(nested, dict) and any(
            domain in nested for domain in INTERPRETATION_TYPES
        ):
            payload = nested
            break
    output: dict[str, dict[str, Any]] = {}
    for domain in INTERPRETATION_TYPES:
        candidates = candidates_by_domain.get(domain, [])
        if classify_availability(candidates) != "available":
            continue
        raw = payload.get(domain)
        if not isinstance(raw, dict):
            raise ValueError(f"model payload is missing available domain: {domain}")
        candidates_by_id = {item.evidence_id: item for item in candidates}
        methods = _validate_evidence_ids(
            raw.get("methods"),
            candidates_by_id=candidates_by_id,
            field=f"{domain}.methods",
            drop_unsupported=drop_unsupported_items,
        )
        methods = [
            item
            for item in methods
            if METHOD_DOMAIN_RE[domain].search(
                " ".join(
                    str(item.get(key) or "")
                    for key in ("name_zh", "name_en")
                )
            )
        ]
        raw_results = raw.get("results")
        if raw_results is None:
            raw_results = []
        if not isinstance(raw_results, list):
            raise ValueError(f"{domain}.results must be a list")
        if domain == "mechanical":
            raw_results = _merge_explicit_mechanical_results(
                raw_results,
                candidates,
            )
        elif domain == "dsc":
            raw_results = _merge_explicit_dsc_results(
                raw_results,
                candidates,
            )
        elif domain == "nmr":
            raw_results = _merge_explicit_nmr_results(
                raw_results,
                candidates,
            )
        results = _validate_evidence_ids(
            raw_results,
            candidates_by_id=candidates_by_id,
            field=f"{domain}.results",
            drop_unsupported=drop_unsupported_items,
        )
        if domain == "nmr":
            retained_results: list[dict[str, Any]] = []
            for item in results:
                metric = " ".join(
                    str(item.get(key) or "")
                    for key in ("metric_zh", "metric_en")
                )
                item_text = " ".join(_strings_without_evidence_ids(item))
                gpc_only = re.search(
                    r"(?i)number-average|weight-average|polydispers|"
                    r"molecular.?weight distribution|"
                    r"molecular weight and composition|\bM[wn]\b|\bPDI\b",
                    item_text,
                )
                relaxation_scope = re.search(
                    r"(?i)crosslink|\bMc\b|交联",
                    metric,
                )
                if gpc_only and not relaxation_scope:
                    if drop_unsupported_items:
                        continue
                    raise ValueError(
                        "nmr.results contains a GPC-derived molecular-weight "
                        "metric; NMR may include Mc from relaxation analysis "
                        "but not Mn, Mw, or polydispersity"
                    )
                retained_results.append(item)
            results = retained_results
        if domain == "mechanical":
            result_metrics = " ".join(
                str(item.get("metric_en") or "") for item in results
            )
            required_metrics = sorted(
                {
                    str(item.get("metric_en") or "").strip()
                    for item in _deterministic_mechanical_table_results(
                        candidates
                    )
                    if str(item.get("metric_en") or "").strip()
                }
            )
            missing_metrics = [
                metric
                for metric in required_metrics
                if metric.casefold() not in result_metrics.casefold()
            ]
            if missing_metrics:
                raise ValueError(
                    "mechanical.results omitted explicit quantitative table "
                    f"metric(s): {missing_metrics}"
                )
        normalized: dict[str, Any] = {
            "summary_zh": str(raw.get("summary_zh") or "").strip(),
            "summary_en": str(raw.get("summary_en") or "").strip(),
            "methods": methods,
            "results": results,
            "interpretations": _validate_evidence_ids(
                raw.get("interpretations"),
                candidates_by_id=candidates_by_id,
                field=f"{domain}.interpretations",
                drop_unsupported=drop_unsupported_items,
            ),
            "limitations_zh": [
                str(value).strip()
                for value in list(raw.get("limitations_zh") or [])[:8]
                if str(value).strip() not in {"", "-", "—", "N/A", "n/a"}
            ],
            "limitations_en": [
                str(value).strip()
                for value in list(raw.get("limitations_en") or [])[:8]
                if str(value).strip() not in {"", "-", "—", "N/A", "n/a"}
            ],
        }
        if not normalized["summary_zh"] or not normalized["summary_en"]:
            raise ValueError(f"{domain} model summaries cannot be empty")
        english_strings = [
            value
            for key, value in normalized.items()
            if key.endswith("_en")
            for value in (value if isinstance(value, list) else [value])
        ]
        for collection in (
            normalized["methods"],
            normalized["results"],
            normalized["interpretations"],
        ):
            for item in collection:
                english_strings.extend(
                    str(value)
                    for key, value in item.items()
                    if key.endswith("_en") and value is not None
                )
        if any(CJK_RE.search(str(value)) for value in english_strings):
            raise ValueError(f"{domain} English model fields contain CJK")

        evidence_text = "\n".join(item.text for item in candidates)
        identity_text = json.dumps(record, ensure_ascii=False)
        allowed_numbers = _numeric_keys_from_text(
            evidence_text + "\n" + identity_text
        )
        generated_numbers: set[str] = set()
        for text in _strings_without_evidence_ids(normalized):
            generated_numbers.update(_numeric_keys_from_text(text))
        unsupported = sorted(
            value for value in generated_numbers - allowed_numbers if value
        )
        if unsupported:
            raise ValueError(
                f"{domain} model output contains unsupported numeric token(s): {unsupported}"
            )
        output[domain] = normalized
    return output


def _metadata(
    record: dict[str, Any],
    *,
    domain: str,
    locale: str,
    availability: str,
    evidence_count: int,
) -> dict[str, Any]:
    extraction = dict(record.get("extraction") or {})
    full_text_sha = str(extraction.get("full_text_sha256") or "")
    return {
        "schema_version": 1,
        "visible_id": str(record["visible_id"]),
        "internal_id": str(record["internal_id"]),
        "library": str(record["library"]),
        "document_type": str(record["document_type"]),
        "interpretation_type": domain,
        "locale": locale,
        "availability": availability,
        "evidence_status": {
            "available": "direct_text",
            "insufficient_evidence": "method_or_figure_only",
            "not_reported": "searched_not_found",
        }[availability],
        "source_sha256": str(record["source_sha256"]).lower(),
        "full_text_sha256": full_text_sha.lower(),
        "skill_name": f"ssbr-canonical-{domain}",
        "skill_version": SKILL_VERSION,
        "pipeline_version": PIPELINE_VERSION,
        "evidence_count": evidence_count,
    }


def _escape_table(value: str) -> str:
    return normalize_evidence_text(value).replace("|", r"\|")


def _english_safe_shared(value: Any) -> str:
    text = str(value if value is not None else "-").strip() or "-"
    return "-" if CJK_RE.search(text) else text


def _english_evidence(candidate: EvidenceCandidate) -> str:
    if CJK_RE.search(candidate.text):
        return (
            "Original-language source evidence is recorded in the canonical "
            "full text; verify it with this page locator and source hash."
        )
    return candidate.text


def _render_body(
    record: dict[str, Any],
    *,
    domain: str,
    locale: str,
    availability: str,
    candidates: list[EvidenceCandidate],
) -> str:
    zh = locale == "zh"
    title = DOMAIN_LABELS[domain][0 if zh else 1]
    scope = DOMAIN_SCOPE[domain][0 if zh else 1]
    boundary = DOMAIN_BOUNDARY[domain][0 if zh else 1]
    visible_id = str(record["visible_id"])
    lines = [f"# {visible_id} {title}", ""]
    if zh:
        lines.extend(
            [
                "## 文献身份与分析范围",
                "",
                f"- **规范文献 ID：** {visible_id}",
                f"- **文献库：** {record['library']}",
                f"- **分析范围：** {scope}",
                f"- **证据状态：** {availability}",
                "",
            ]
        )
    else:
        lines.extend(
            [
                "## Document Identity and Scope",
                "",
                f"- **Canonical document ID:** {visible_id}",
                f"- **Library:** {record['library']}",
                f"- **Scope:** {scope}",
                f"- **Evidence status:** {availability}",
                "",
            ]
        )

    if availability == "not_reported":
        lines.extend(
            (
                [
                    "## 检索结果",
                    "",
                    "已逐页检索当前规范全文，未定位到可归属于该表征类型的可靠测试或结果。"
                    "这表示“当前全文未报告”，不表示材料不存在相关性质。",
                    "",
                    "## 专业边界与限制",
                    "",
                    f"- {boundary}",
                    "- 未生成任何零值、等级或推断性实验结论。",
                ]
                if zh
                else [
                    "## Search Outcome",
                    "",
                    "The page-addressable canonical full text was searched, but no "
                    "reliable test or result attributable to this characterization "
                    "type was located. This means not reported in the current full "
                    "text, not that the material lacks the property.",
                    "",
                    "## Professional Boundaries and Limitations",
                    "",
                    f"- {boundary}",
                    "- No zero value, rating, or inferred experimental conclusion was created.",
                ]
            )
        )
        return "\n".join(lines).rstrip() + "\n"

    direct = [item for item in candidates if item.direct_result]
    method_only = [item for item in candidates if not item.direct_result]
    if zh:
        lines.extend(["## 方法与条件证据", ""])
        if method_only:
            lines.extend(
                f"- `{item.evidence_id}`：见 `PDF_PAGE:{item.page_number}`。"
                for item in method_only
            )
        else:
            lines.append("- 方法和结果位于同一证据窗口，详见下方来源追溯。")
        lines.extend(["", "## 结果与比较", ""])
        if direct:
            lines.extend(
                f"- `{item.evidence_id}`：原文报告了可直接追溯的结果或比较，"
                f"见 `PDF_PAGE:{item.page_number}`。"
                for item in direct
            )
        else:
            lines.append(
                "- 已发现测试/图表迹象，但当前文本抽取不足以形成可靠数值或结果解读。"
            )
        lines.extend(
            [
                "",
                "## 证据约束下的专业解释",
                "",
                (
                    f"当前规范全文为 {scope} 提供了 {len(direct)} 条直接结果证据和 "
                    f"{len(method_only)} 条方法或背景证据。下列原文窗口用于后续深层检索；"
                    "比较关系仅限原文明确列出的样品和条件。"
                    if direct
                    else "当前只能确认相关测试或图表被提及，不能据此补造测试值、样品排序或性能优劣。"
                ),
                "",
                "## 专业边界与限制",
                "",
                f"- {boundary}",
                "- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。",
                "",
                "## 来源追溯",
                "",
                "| Page | Evidence | SHA-256 |",
                "|---|---|---|",
            ]
        )
    else:
        lines.extend(["## Method and Condition Evidence", ""])
        if method_only:
            lines.extend(
                f"- `{item.evidence_id}`: see `PDF_PAGE:{item.page_number}`."
                for item in method_only
            )
        else:
            lines.append(
                "- Method and result information share the evidence windows listed below."
            )
        lines.extend(["", "## Results and Comparisons", ""])
        if direct:
            lines.extend(
                f"- `{item.evidence_id}`: a directly traceable result or comparison "
                f"is reported at `PDF_PAGE:{item.page_number}`."
                for item in direct
            )
        else:
            lines.append(
                "- A test or figure is mentioned, but the extracted text is insufficient "
                "for a reliable value or result interpretation."
            )
        lines.extend(
            [
                "",
                "## Evidence-Bounded Professional Interpretation",
                "",
                (
                    f"The canonical full text provides {len(direct)} direct result "
                    f"evidence item(s) and {len(method_only)} method or background "
                    f"item(s) for {scope}. These windows support secondary retrieval; "
                    "comparisons remain limited to source-declared samples and conditions."
                    if direct
                    else "Only a test or figure mention can be confirmed. No test value, "
                    "sample ranking, or performance conclusion can be reconstructed."
                ),
                "",
                "## Professional Boundaries and Limitations",
                "",
                f"- {boundary}",
                "- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.",
                "",
                "## Source Traceability",
                "",
                "| Page | Evidence | SHA-256 |",
                "|---|---|---|",
            ]
        )
    for item in candidates:
        evidence = item.text if zh else _english_evidence(item)
        lines.append(
            f"| PDF_PAGE:{item.page_number} | {_escape_table(evidence)} | {item.sha256} |"
        )
    return "\n".join(lines).rstrip() + "\n"


def _source_rows(
    candidates: list[EvidenceCandidate],
    *,
    locale: str,
) -> list[str]:
    rows: list[str] = []
    for item in candidates:
        evidence = item.text if locale == "zh" else _english_evidence(item)
        rows.append(
            f"| PDF_PAGE:{item.page_number} | {_escape_table(evidence)} | {item.sha256} |"
        )
    return rows


def _item_evidence_label(
    item: dict[str, Any],
    candidate_lookup: dict[str, EvidenceCandidate],
) -> str:
    labels = []
    for evidence_id in item.get("evidence_ids", []):
        candidate = candidate_lookup[evidence_id]
        labels.append(f"{evidence_id}@PDF_PAGE:{candidate.page_number}")
    return ", ".join(labels)


def _render_model_body(
    record: dict[str, Any],
    *,
    domain: str,
    locale: str,
    availability: str,
    candidates: list[EvidenceCandidate],
    synthesis: dict[str, Any],
) -> str:
    zh = locale == "zh"
    visible_id = str(record["visible_id"])
    title = DOMAIN_LABELS[domain][0 if zh else 1]
    scope = DOMAIN_SCOPE[domain][0 if zh else 1]
    boundary = DOMAIN_BOUNDARY[domain][0 if zh else 1]
    lookup = {item.evidence_id: item for item in candidates}
    summary = synthesis["summary_zh" if zh else "summary_en"]
    lines = [
        f"# {visible_id} {title}",
        "",
        "## 文献身份与分析范围" if zh else "## Document Identity and Scope",
        "",
        (
            f"- **规范文献 ID：** {visible_id}\n"
            f"- **文献库：** {record['library']}\n"
            f"- **分析范围：** {scope}\n"
            f"- **证据状态：** {availability}"
            if zh
            else f"- **Canonical document ID:** {visible_id}\n"
            f"- **Library:** {record['library']}\n"
            f"- **Scope:** {scope}\n"
            f"- **Evidence status:** {availability}"
        ),
        "",
        "## 专业摘要" if zh else "## Professional Summary",
        "",
        summary,
        "",
        "## 方法与条件" if zh else "## Methods and Conditions",
        "",
        (
            "| 方法 | 条件 | 证据 |\n|---|---|---|"
            if zh
            else "| Method | Conditions | Evidence |\n|---|---|---|"
        ),
    ]
    for item in synthesis["methods"]:
        lines.append(
            "| "
            + " | ".join(
                [
                    _escape_table(item.get("name_zh" if zh else "name_en", "-")),
                    _escape_table(
                        item.get("condition_zh" if zh else "condition_en", "-")
                    ),
                    _item_evidence_label(item, lookup),
                ]
            )
            + " |"
        )
    if not synthesis["methods"]:
        lines.append("| - | - | - |")

    lines.extend(
        [
            "",
            "## 结构化结果与比较" if zh else "## Structured Results and Comparisons",
            "",
            (
                "| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |\n"
                "|---|---|---|---|---|---|"
                if zh
                else "| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |\n"
                "|---|---|---|---|---|---|"
            ),
        ]
    )
    for item in synthesis["results"]:
        lines.append(
            "| "
            + " | ".join(
                [
                    _escape_table(item.get("metric_zh" if zh else "metric_en", "-")),
                    _escape_table(
                        item.get("sample", "-")
                        if zh
                        else _english_safe_shared(item.get("sample", "-"))
                    ),
                    _escape_table(
                        item.get("value", "-")
                        if zh
                        else _english_safe_shared(item.get("value", "-"))
                    ),
                    _escape_table(
                        item.get("unit", "-")
                        if zh
                        else _english_safe_shared(item.get("unit", "-"))
                    ),
                    _escape_table(
                        item.get(
                            "comparison_zh" if zh else "comparison_en",
                            "-",
                        )
                    ),
                    _item_evidence_label(item, lookup),
                ]
            )
            + " |"
        )
    if not synthesis["results"]:
        lines.append("| - | - | - | - | - | - |")

    lines.extend(
        [
            "",
            "## 证据约束下的专业解释"
            if zh
            else "## Evidence-Bounded Professional Interpretation",
            "",
        ]
    )
    for item in synthesis["interpretations"]:
        text = item.get("text_zh" if zh else "text_en", "-")
        lines.append(
            f"- {_escape_table(text)} "
            f"（{_item_evidence_label(item, lookup)}）"
            if zh
            else f"- {_escape_table(text)} "
            f"({_item_evidence_label(item, lookup)})"
        )
    if not synthesis["interpretations"]:
        lines.append(
            "- 未形成超出结构化结果的附加机理判断。"
            if zh
            else "- No additional mechanistic claim beyond the structured results was made."
        )

    limitations = synthesis["limitations_zh" if zh else "limitations_en"]
    lines.extend(
        [
            "",
            "## 专业边界与限制"
            if zh
            else "## Professional Boundaries and Limitations",
            "",
            f"- {boundary}",
        ]
    )
    lines.extend(f"- {value}" for value in limitations)
    lines.append(
        "- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。"
        if zh
        else "- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations."
    )
    lines.extend(
        [
            "",
            "## 来源追溯" if zh else "## Source Traceability",
            "",
            "| Page | Evidence | SHA-256 |",
            "|---|---|---|",
            *_source_rows(candidates, locale=locale),
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def _render_document(
    record: dict[str, Any],
    *,
    domain: str,
    locale: str,
    availability: str,
    candidates: list[EvidenceCandidate],
    synthesis: dict[str, Any] | None = None,
) -> str:
    metadata = _metadata(
        record,
        domain=domain,
        locale=locale,
        availability=availability,
        evidence_count=len(candidates),
    )
    front = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).rstrip()
    body = (
        _render_model_body(
            record,
            domain=domain,
            locale=locale,
            availability=availability,
            candidates=candidates,
            synthesis=synthesis,
        )
        if synthesis is not None and availability == "available"
        else _render_body(
            record,
            domain=domain,
            locale=locale,
            availability=availability,
            candidates=candidates,
        )
    )
    return f"---\n{front}\n---\n{body}"


def _implementation_signature() -> str:
    project_root = Path(__file__).resolve().parents[1]
    paths = [
        Path(__file__).resolve(),
        (project_root / "scripts" / "derived_contract.py").resolve(),
    ]
    for skill_dir in sorted(
        (project_root / "skills").glob("ssbr-canonical-*")
    ):
        paths.extend(
            path.resolve()
            for path in sorted(skill_dir.rglob("*"))
            if path.is_file()
            and path.suffix.lower() in {".md", ".py", ".yaml", ".yml"}
            and "__pycache__" not in path.parts
        )
    digest = hashlib.sha256()
    for path in sorted(set(paths), key=lambda value: value.as_posix()):
        digest.update(path.relative_to(project_root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def _input_signature(
    record_path: Path,
    full_text_path: Path,
    source_path: Path,
    *,
    use_model: bool,
    model: str,
) -> str:
    digest = hashlib.sha256()
    for path in (record_path, full_text_path, source_path):
        digest.update(path.name.encode("utf-8"))
        digest.update(b"\0")
        if path == record_path:
            record = _read_json(path)
            derived_names = {
                filename
                for domain in INTERPRETATION_TYPES
                for filename in derived_filenames(domain)
            }
            record.pop("derived_interpretations", None)
            record["assets"] = [
                asset
                for asset in list(record.get("assets") or [])
                if str(asset.get("relative_path") or "") not in derived_names
            ]
            digest.update(
                json.dumps(
                    record,
                    ensure_ascii=False,
                    sort_keys=True,
                    separators=(",", ":"),
                ).encode("utf-8")
            )
        else:
            digest.update(path.read_bytes())
        digest.update(b"\0")
    digest.update(PIPELINE_VERSION.encode("utf-8"))
    digest.update(SKILL_VERSION.encode("utf-8"))
    digest.update(_implementation_signature().encode("utf-8"))
    digest.update(("model" if use_model else "extractive").encode("utf-8"))
    digest.update(str(model or "").encode("utf-8"))
    return digest.hexdigest()


def _existing_result(
    package_dir: Path,
    output_dir: Path,
    *,
    record: dict[str, Any],
    pages: list[PageText],
    signature: str,
) -> PackageGenerationResult | None:
    manifest_path = output_dir / MANIFEST_NAME
    if not manifest_path.is_file():
        return None
    try:
        manifest = _read_json(manifest_path)
        if manifest.get("input_signature") != signature:
            return None
        valid_hashes = tuple(str(value) for value in manifest.get("evidence_hashes", []))
        validation = validate_derived_bundle(
            output_dir,
            visible_id=str(record["visible_id"]),
            internal_id=str(record["internal_id"]),
            valid_pages={page.page_number for page in pages},
            valid_evidence_hashes=valid_hashes,
        )
    except (OSError, ValueError, KeyError):
        return None
    return PackageGenerationResult(
        ok=validation.ok,
        package_dir=str(package_dir),
        output_dir=str(output_dir),
        visible_id=str(record["visible_id"]),
        file_count=validation.file_count,
        availability={
            str(key): str(value)
            for key, value in dict(manifest.get("availability") or {}).items()
        },
        evidence_hashes=valid_hashes,
        input_signature=signature,
        skipped=True,
        model=str(manifest.get("model") or ""),
    )


def generate_package_bundle(
    package_dir: str | Path,
    *,
    output_dir: str | Path | None = None,
    use_model: bool = False,
    model: str = "",
    model_generator: Callable[
        [
            dict[str, Any],
            dict[str, list[EvidenceCandidate]],
            str,
        ],
        tuple[dict[str, Any], str],
    ]
    | None = None,
) -> PackageGenerationResult:
    package = Path(package_dir).resolve()
    target = Path(output_dir).resolve() if output_dir is not None else package
    record_path = package / "record.json"
    full_text_path = package / "full_text.md"
    source_path = package / "source.pdf"
    record = _read_json(record_path)
    if record.get("quality_status") != "accepted":
        raise ValueError(f"Only accepted canonical packages can be generated: {package}")
    if Path(str(record.get("package_path") or package)).name not in {
        "",
        package.name,
    }:
        raise ValueError("record package identity does not match target package")
    if str(record.get("visible_id") or "") != package.name:
        raise ValueError("record visible_id does not match package directory")
    full_text = full_text_path.read_text(encoding="utf-8")
    full_text_pages = parse_full_text_pages(full_text)
    pdf_pages = parse_pdf_pages(source_path)
    pages = (
        pdf_pages
        if pdf_pages
        and {page.page_number for page in pdf_pages}
        == {page.page_number for page in full_text_pages}
        else full_text_pages
    )
    actual_source_sha = _sha256_bytes(source_path.read_bytes())
    if str(record.get("source_sha256") or "").lower() != actual_source_sha:
        raise ValueError("source.pdf SHA-256 does not match record.json")
    actual_full_text_sha = _sha256_bytes(full_text_path.read_bytes())
    expected_full_text_sha = str(
        dict(record.get("extraction") or {}).get("full_text_sha256") or ""
    ).lower()
    if expected_full_text_sha != actual_full_text_sha:
        raise ValueError("full_text.md SHA-256 does not match record.json")

    selected_model = str(model or "").strip()
    if use_model and not selected_model:
        _load_project_env()
        selected_model = str(
            os.environ.get("DERIVED_LLM_MODEL")
            or os.environ.get("JOURNAL_LLM_MODEL")
            or os.environ.get("OPENAI_MODEL")
            or ""
        ).strip()
    signature = _input_signature(
        record_path,
        full_text_path,
        source_path,
        use_model=use_model,
        model=selected_model,
    )
    existing = _existing_result(
        package,
        target,
        record=record,
        pages=pages,
        signature=signature,
    )
    if existing is not None:
        return existing

    candidates_by_domain = {
        domain: extract_domain_candidates(pages, domain)
        for domain in INTERPRETATION_TYPES
    }
    availability = {
        domain: classify_availability(candidates)
        for domain, candidates in candidates_by_domain.items()
    }
    evidence_hashes = tuple(
        sorted(
            {
                candidate.sha256
                for candidates in candidates_by_domain.values()
                for candidate in candidates
            }
        )
    )
    synthesis_by_domain: dict[str, dict[str, Any]] = {}
    used_model = ""
    model_payload_sha256 = ""
    if use_model and any(
        value == "available" for value in availability.values()
    ):
        target.mkdir(parents=True, exist_ok=True)
        response_cache = target / MODEL_RESPONSE_NAME
        rejection_path = target / MODEL_REJECTION_NAME
        model_request_signature = _model_request_signature(
            record, candidates_by_domain, selected_model
        )
        cached_response: dict[str, Any] = {}
        raw_payload: dict[str, Any] = {}
        if response_cache.is_file():
            try:
                candidate_cache = _read_json(response_cache)
                if (
                    candidate_cache.get("request_signature")
                    == model_request_signature
                    and isinstance(candidate_cache.get("payload"), dict)
                ):
                    cached_response = candidate_cache
            except (OSError, ValueError):
                cached_response = {}
        if cached_response:
            candidate_payload = dict(cached_response["payload"])
            try:
                synthesis_by_domain = _validate_model_payload(
                    candidate_payload,
                    record,
                    candidates_by_domain,
                    drop_unsupported_items=True,
                )
                raw_payload = candidate_payload
                used_model = str(
                    cached_response.get("model") or selected_model
                )
            except ValueError:
                cached_response = {}
                synthesis_by_domain = {}
        if not cached_response:
            generator = model_generator or _default_model_generator
            validation_attempts = max(
                1,
                int(
                    os.environ.get(
                        "DERIVED_MODEL_VALIDATION_ATTEMPTS",
                        "3",
                    )
                ),
            )
            validation_feedback = ""
            validation_error: ValueError | None = None
            for _attempt in range(1, validation_attempts + 1):
                if generator is _default_model_generator:
                    candidate_payload, candidate_model = generator(
                        record,
                        candidates_by_domain,
                        selected_model,
                        validation_feedback=validation_feedback,
                    )
                else:
                    candidate_payload, candidate_model = generator(
                        record,
                        candidates_by_domain,
                        selected_model,
                    )
                try:
                    candidate_synthesis = _validate_model_payload(
                        candidate_payload,
                        record,
                        candidates_by_domain,
                        drop_unsupported_items=True,
                    )
                except ValueError as exc:
                    validation_error = exc
                    validation_feedback = str(exc)
                    _atomic_write_json(
                        rejection_path,
                        {
                            "schema_version": 1,
                            "input_signature": signature,
                            "request_signature": model_request_signature,
                            "model": candidate_model or selected_model,
                            "attempt": _attempt,
                            "validation_error": validation_feedback,
                            "payload": candidate_payload,
                            "received_at": datetime.now(
                                timezone.utc
                            ).isoformat(),
                        },
                    )
                    continue
                raw_payload = candidate_payload
                used_model = candidate_model
                synthesis_by_domain = candidate_synthesis
                validation_error = None
                break
            if validation_error is not None:
                raise ValueError(
                    "model payload failed deterministic validation after "
                    f"{validation_attempts} attempt(s): {validation_error}"
                ) from validation_error
            _atomic_write_json(
                response_cache,
                {
                    "schema_version": 1,
                    "input_signature": signature,
                    "request_signature": model_request_signature,
                    "model": used_model or selected_model,
                    "payload": raw_payload,
                    "received_at": datetime.now(timezone.utc).isoformat(),
                },
            )
        if synthesis_by_domain:
            rejection_path.unlink(missing_ok=True)
        model_payload_sha256 = _sha256_bytes(
            json.dumps(
                raw_payload, ensure_ascii=False, sort_keys=True
            ).encode("utf-8")
        )
    target.mkdir(parents=True, exist_ok=True)
    for domain in INTERPRETATION_TYPES:
        base_name, zh_name, en_name = derived_filenames(domain)
        zh_text = _render_document(
            record,
            domain=domain,
            locale="zh",
            availability=availability[domain],
            candidates=candidates_by_domain[domain],
            synthesis=synthesis_by_domain.get(domain),
        )
        en_text = _render_document(
            record,
            domain=domain,
            locale="en",
            availability=availability[domain],
            candidates=candidates_by_domain[domain],
            synthesis=synthesis_by_domain.get(domain),
        )
        _atomic_write_text(target / base_name, zh_text)
        _atomic_write_text(target / zh_name, zh_text)
        _atomic_write_text(target / en_name, en_text)

    validation = validate_derived_bundle(
        target,
        visible_id=str(record["visible_id"]),
        internal_id=str(record["internal_id"]),
            valid_pages={page.page_number for page in pages},
        valid_evidence_hashes=evidence_hashes,
    )
    manifest = {
        "schema_version": 1,
        "visible_id": str(record["visible_id"]),
        "internal_id": str(record["internal_id"]),
        "library": str(record["library"]),
        "pipeline_version": PIPELINE_VERSION,
        "skill_version": SKILL_VERSION,
        "implementation_signature": _implementation_signature(),
        "input_signature": signature,
        "mode": "model" if use_model else "extractive",
        "model": used_model or selected_model,
        "model_payload_sha256": model_payload_sha256,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "availability": availability,
        "evidence_hashes": list(evidence_hashes),
        "candidate_counts": {
            domain: len(values) for domain, values in candidates_by_domain.items()
        },
        "validation": asdict(validation),
    }
    _atomic_write_json(target / MANIFEST_NAME, manifest)
    return PackageGenerationResult(
        ok=True,
        package_dir=str(package),
        output_dir=str(target),
        visible_id=str(record["visible_id"]),
        file_count=validation.file_count,
        availability=availability,
        evidence_hashes=evidence_hashes,
        input_signature=signature,
        skipped=False,
        model=used_model or selected_model,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("package_dir", type=Path)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--use-model", action="store_true")
    parser.add_argument("--model", default="")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = generate_package_bundle(
        args.package_dir,
        output_dir=args.output_dir,
        use_model=args.use_model,
        model=args.model,
    )
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
