"""Build a separate English SSBR knowledge base directly from English PDFs.

This follows skills/ssbr-english-literature-to-kb/SKILL.md while writing to a
separate output folder. It never writes to dataset/interpretations or
dataset_zh_source.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import pandas as pd
import yaml
from openai import OpenAI
from pypdf import PdfReader


if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "english_literature_kb"
REQUIRED_FILES = ("mechanical.md", "dsc.md", "nmr.md", "tem.md", "summary.md")
OPTIONAL_SECTIONS = ("dma", "payne", "stress_strain")
PDF_OVERRIDES = {
    "10.1002/marc.202200366": "Controllable Design and Preparation of Hydroxyl",
}


def load_dotenv() -> None:
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def today() -> str:
    return datetime.now().date().isoformat()


def now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def normalize_doi(value: Any) -> str:
    text = str(value or "").strip()
    text = re.sub(r"^(doi:|https?://doi\.org/)", "", text, flags=re.I)
    return text.lower()


def safe_key(text: str) -> str:
    key = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")
    return key or hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def words(text: str) -> List[str]:
    return re.findall(r"[a-z0-9]{3,}", str(text).lower())


def infer_title_from_citation(citation: str) -> str:
    text = str(citation or "")
    match = re.search(r"et al\.\s*(.+?)\[J\]", text)
    if match:
        return match.group(1).strip(" .")
    match = re.search(r"\.\s*([^.\[]+?)\[J\]", text)
    if match:
        return match.group(1).strip(" .")
    return text.strip()


def latest_by_key(path: Path, key: str) -> Dict[str, Dict[str, Any]]:
    latest: Dict[str, Dict[str, Any]] = {}
    if not path.exists():
        return latest
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        value = record.get(key)
        if value:
            latest[str(value)] = record
    return latest


def read_excel_rows(excel_path: Path) -> List[Dict[str, Any]]:
    long_df = pd.read_excel(excel_path, sheet_name="Sample DOI Long")
    wide_df = pd.read_excel(excel_path, sheet_name="Sample DOI Wide")
    sample_info: Dict[str, Dict[str, str]] = {}
    for _, row in wide_df.iterrows():
        sample_id = str(row.get("Sample", "")).strip()
        citation = str(row.get("Citation", "") or "")
        if sample_id:
            sample_info[sample_id] = {
                "citation": citation,
                "title_hint": infer_title_from_citation(citation),
                "primary_doi": normalize_doi(row.get("Primary DOI")),
            }

    rows: List[Dict[str, Any]] = []
    for _, row in long_df.iterrows():
        sample_id = str(row.get("Sample", "")).strip()
        doi = normalize_doi(row.get("DOI"))
        if not sample_id or not doi:
            continue
        info = sample_info.get(sample_id, {})
        rows.append(
            {
                "sample_id": sample_id,
                "doi": doi,
                "primary": str(row.get("Primary", "")).strip().lower() == "yes",
                "sources": str(row.get("Sources", "") or ""),
                "citation": info.get("citation", ""),
                "title_hint": info.get("title_hint", ""),
            }
        )
    return rows


def group_by_doi(rows: Sequence[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    for row in rows:
        grouped.setdefault(row["doi"], []).append(row)
    return grouped


def auto_pdf_root() -> Path:
    for candidate in PROJECT_ROOT.iterdir():
        if candidate.is_dir() and candidate.name.startswith("SSBR") and any(candidate.rglob("*.pdf")):
            return candidate
    raise FileNotFoundError("No SSBR PDF folder found under project root.")


@dataclass
class PdfMatch:
    doi: str
    main_pdf: Optional[Path]
    si_pdfs: List[Path]
    method: str
    score: float
    title_hint: str


class PdfMatcher:
    def __init__(self, pdf_root: Path):
        self.pdf_root = pdf_root
        self.files = sorted(pdf_root.rglob("*.pdf"))

    @staticmethod
    def is_si(path: Path) -> bool:
        name = path.name.lower()
        return bool(re.search(r"(^|[^a-z])si([^a-z]|$)", name) or re.search(r"support|supplement", name))

    @staticmethod
    def norm_name(path: Path) -> str:
        return re.sub(r"[^a-z0-9]+", "", path.name.lower())

    @staticmethod
    def doi_variants(doi: str) -> List[str]:
        doi = normalize_doi(doi)
        suffix = doi.split("/", 1)[-1]
        vals = {
            doi,
            suffix,
            doi.replace("/", "_"),
            doi.replace("/", "-"),
            doi.replace("/", ""),
            suffix.replace("/", "_"),
            suffix.replace("/", "-"),
            suffix.replace("/", ""),
        }
        vals |= {re.sub(r"[^a-z0-9]+", "", v) for v in list(vals)}
        return sorted([v for v in vals if v], key=len, reverse=True)

    def same_dir_si(self, main_pdf: Path) -> List[Path]:
        return [p for p in sorted(main_pdf.parent.glob("*.pdf")) if p != main_pdf and self.is_si(p)]

    def by_doi_filename(self, doi: str) -> Optional[Path]:
        variants = self.doi_variants(doi)
        for path in self.files:
            if self.is_si(path):
                continue
            name = path.name.lower()
            norm = self.norm_name(path)
            for variant in variants:
                vnorm = re.sub(r"[^a-z0-9]+", "", variant)
                if variant in name or (vnorm and vnorm in norm):
                    return path
        return None

    def by_title_filename(self, title_hint: str) -> Tuple[Optional[Path], float]:
        title_words = set(words(title_hint))
        if not title_words:
            return None, 0.0
        best_path: Optional[Path] = None
        best_score = 0.0
        for path in self.files:
            if self.is_si(path):
                continue
            file_words = set(words(path.stem))
            if not file_words:
                continue
            shared = len(title_words & file_words)
            jaccard = shared / len(title_words | file_words)
            title_coverage = shared / len(title_words)
            file_coverage = shared / len(file_words)
            score = max(jaccard, title_coverage * 0.9, file_coverage * 0.85)
            if score > best_score:
                best_score = score
                best_path = path
        return best_path, best_score

    def match(self, doi: str, title_hint: str) -> PdfMatch:
        override = PDF_OVERRIDES.get(normalize_doi(doi))
        if override:
            override_words = set(words(override))
            for path in self.files:
                if self.is_si(path):
                    continue
                name = path.name.lower()
                if override.lower() in name or override_words.issubset(set(words(path.stem))):
                    return PdfMatch(doi, path, self.same_dir_si(path), "doi_override", 1.0, title_hint)
        direct = self.by_doi_filename(doi)
        if direct:
            return PdfMatch(doi, direct, self.same_dir_si(direct), "doi_filename", 1.0, title_hint)
        fuzzy, score = self.by_title_filename(title_hint)
        if fuzzy and score >= 0.45:
            return PdfMatch(doi, fuzzy, self.same_dir_si(fuzzy), "title_filename", score, title_hint)
        return PdfMatch(
            doi,
            fuzzy,
            self.same_dir_si(fuzzy) if fuzzy else [],
            "low_confidence_title_filename" if fuzzy else "unmatched",
            score,
            title_hint,
        )


def extract_pdf_text(path: Path, max_pages: Optional[int] = None) -> str:
    reader = PdfReader(str(path))
    page_total = len(reader.pages)
    limit = min(max_pages or page_total, page_total)
    chunks: List[str] = []
    for idx in range(limit):
        try:
            text = reader.pages[idx].extract_text() or ""
        except Exception as exc:
            text = f"[Extraction failed: {exc}]"
        chunks.append(f"\n\n--- Page {idx + 1} ---\n{text}")
    return "\n".join(chunks)


def compact_source_text(main_text: str, si_texts: Sequence[Tuple[Path, str]], max_chars: int) -> str:
    text = "MAIN PAPER TEXT\n" + main_text
    if max_chars <= 0:
        if si_texts:
            text += "\n\nSUPPORTING INFORMATION TEXT\n"
            for path, si_text in si_texts:
                text += f"\n\n--- SI: {path.name} ---\n{si_text}"
        return text
    remaining = max_chars - len(text)
    if remaining > 2500 and si_texts:
        text += "\n\nSUPPORTING INFORMATION TEXT\n"
        for path, si_text in si_texts:
            if remaining <= 0:
                break
            add = f"\n\n--- SI: {path.name} ---\n{si_text[:remaining]}"
            text += add
            remaining -= len(add)
    if len(text) > max_chars:
        text = text[:max_chars] + "\n\n[TRUNCATED: source text exceeded max-pdf-chars]"
    return text


SYSTEM_PROMPT = """You are an SSBR polymer literature curation agent.

Rules:
1. Read the supplied English paper text directly. Do not use translated corpus content.
2. Never invent values, units, sample labels, reagents, figures, tables, DOI, or claims.
3. Preserve numeric values and units exactly as reported by the paper.
4. If a field is absent, write "not reported".
5. Cite a figure, table, section, caption, or page marker for every factual claim.
6. Output English only.
7. Return valid JSON only. Do not wrap it in Markdown fences.
"""


def build_prompt(doi: str, rows: Sequence[Dict[str, Any]], match: PdfMatch, source_text: str) -> str:
    sample_ids = [row["sample_id"] for row in rows]
    citation = rows[0].get("citation", "")
    title_hint = rows[0].get("title_hint", "")
    pdf_path = str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else "not found"
    si_paths = [str(p.relative_to(PROJECT_ROOT)) for p in match.si_pdfs]
    return f"""Create direct-English-literature SSBR knowledge-base records for these requested sample IDs:
{json.dumps(sample_ids, ensure_ascii=False)}

Paper DOI: {doi}
Citation hint: {citation}
Title hint: {title_hint}
Matched main PDF: {pdf_path}
Matched SI PDFs: {json.dumps(si_paths, ensure_ascii=False)}

Mapping instruction:
- Use the sample IDs exactly as provided.
- If several sample IDs share this DOI, split the paper's distinct SSBR-relevant materials/formulations into the same number of records when the paper supports it.
- If the paper does not clearly map one formulation to a requested sample ID, keep the sample ID, mark uncertain fields as "not reported", and add a limitation noting DOI-to-formulation ambiguity.

Return exactly this JSON shape:
{{
  "paper": {{
    "title": "...",
    "authors": "...",
    "journal": "...",
    "year": "...",
    "doi": "{doi}",
    "ssbr_relevant": true,
    "target_application": "...",
    "modification_type": "in_chain|chain_end|filler_modification|copolymerization|blend|none|not_reported",
    "si_available": true
  }},
  "samples": [
    {{
      "sample_id": "SSBR-XXX",
      "status": "complete|partial|rejected",
      "sample_label_in_paper": "...",
      "polymer_type": "...",
      "base_polymer": {{"styrene_content": "...", "vinyl_content": "...", "mn_mw_pdi": "...", "commercial_grade": "...", "source": "..."}},
      "functionalization": {{"is_functionalized": true, "type": "in_chain|chain_end|filler_modification|copolymerization|none|not_reported", "reagent": "...", "reaction_group": "...", "functional_group": "...", "degree": "...", "method": "...", "source": "..."}},
      "filler_system": "...",
      "application": "...",
      "mechanical": {{"evidence_level": "L1|L2|L3|not_reported", "properties": [{{"name": "...", "value": "...", "unit": "...", "condition": "...", "source": "..."}}], "interpretation": "...", "limitations": ["..."]}},
      "dsc": {{"evidence_level": "L1|L2|L3|not_reported", "tg": {{"value": "...", "unit": "...", "condition": "...", "source": "..."}}, "other_transitions": "...", "interpretation": "...", "limitations": ["..."]}},
      "nmr": {{"evidence_level": "L1|L2|L3|not_reported", "methods": ["..."], "characteristic_evidence": [{{"method": "...", "signal_or_peak": "...", "assignment": "...", "source": "..."}}], "interpretation": "...", "limitations": ["..."]}},
      "tem": {{"evidence_level": "L1|L2|L3|not_reported", "methods": ["..."], "morphology_observations": [{{"observation": "...", "source": "..."}}], "dispersion_quality": "...", "limitations": ["..."]}},
      "dma": {{"evidence_level": "L1|L2|L3|not_reported", "tan_delta_0c": {{"value": "...", "source": "..."}}, "tan_delta_60c": {{"value": "...", "source": "..."}}, "storage_loss_modulus": "...", "interpretation": "..."}},
      "payne": {{"evidence_level": "L1|L2|L3|not_reported", "delta_g_prime": {{"value": "...", "unit": "...", "source": "..."}}, "filler_network_interpretation": "..."}},
      "stress_strain": {{"evidence_level": "L1|L2|L3|not_reported", "curve_source": "...", "curve_behavior": "...", "interpretation": "..."}},
      "summary": {{"one_sentence": "...", "core_performance_features": [{{"feature": "...", "evidence": "...", "source": "..."}}], "application_relevance": "...", "limitations": ["..."], "keywords": ["SSBR", "solution-polymerized styrene-butadiene rubber"]}},
      "source_traceability": ["..."]
    }}
  ]
}}

Paper text:
{source_text}
"""


def make_client(timeout: float) -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required.")
    kwargs: Dict[str, Any] = {"api_key": api_key, "timeout": timeout}
    base_url = os.environ.get("OPENAI_BASE_URL")
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs)


def parse_json(text: str) -> Dict[str, Any]:
    raw = text.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        start = raw.find("{")
        end = raw.rfind("}")
        if start >= 0 and end > start:
            return json.loads(raw[start : end + 1])
        raise


def call_llm(client: OpenAI, model: str, prompt: str, max_tokens: int, temperature: float, retries: int) -> Dict[str, Any]:
    configured_fallbacks = os.environ.get("DIRECT_KB_FALLBACK_MODELS") or os.environ.get(
        "LLM_FALLBACK_MODELS", ""
    )
    model_candidates = tuple(
        dict.fromkeys(
            [
                model,
                *(
                    item.strip()
                    for item in configured_fallbacks.split(",")
                    if item.strip()
                ),
            ]
        )
    )
    disable_thinking = os.environ.get("LLM_DISABLE_THINKING", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }
    errors: List[str] = []
    for model_name in model_candidates:
        last_error: Optional[Exception] = None
        for attempt in range(1, max(1, retries) + 1):
            try:
                request: Dict[str, Any] = {
                    "model": model_name,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": prompt},
                    ],
                    "max_tokens": max_tokens,
                    "temperature": temperature,
                }
                if disable_thinking:
                    request["extra_body"] = {"enable_thinking": False}
                elif model_name.lower() == "deepseek-v4-flash-0731":
                    request["extra_body"] = {"enable_thinking": True}
                try:
                    response = client.chat.completions.create(
                        **request, response_format={"type": "json_object"}
                    )
                except Exception:
                    response = client.chat.completions.create(**request)
                content = response.choices[0].message.content or ""
                if not content.strip():
                    raise RuntimeError(f"model {model_name} returned an empty response")
                return parse_json(content)
            except Exception as exc:
                last_error = exc
                if attempt < max(1, retries):
                    time.sleep(min(10, attempt))
        errors.append(f"{model_name}: {last_error}")
    raise RuntimeError("LLM extraction failed for all configured models: " + "; ".join(errors))


def evidence_level(data: Dict[str, Any]) -> str:
    value = str((data or {}).get("evidence_level", "not_reported"))
    return value if value in {"L1", "L2", "L3", "not_reported"} else "not_reported"


def front_matter(data: Dict[str, Any]) -> str:
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000) + "---\n\n"


def bulletize(value: Any) -> str:
    if not value:
        return "- not reported\n"
    if isinstance(value, str):
        return f"- {value}\n"
    if isinstance(value, dict):
        return "\n".join(f"- **{k}**: {v}" for k, v in value.items()) + "\n"
    lines: List[str] = []
    for item in value:
        if isinstance(item, dict):
            lines.append("- " + "; ".join(f"**{k}**: {v}" for k, v in item.items()))
        else:
            lines.append(f"- {item}")
    return "\n".join(lines) + "\n"


def section_title(name: str) -> str:
    return {
        "mechanical": "Mechanical Interpretation",
        "dsc": "DSC And Thermal Interpretation",
        "nmr": "NMR And Chemical-Structure Interpretation",
        "tem": "Morphology Interpretation",
        "dma": "DMA Interpretation",
        "payne": "Payne-Effect Interpretation",
        "stress_strain": "Stress-Strain Interpretation",
    }[name]


def skill_for_section(name: str) -> str:
    return {
        "mechanical": "ssbr-mechanical-interpretation",
        "dsc": "ssbr-dsc-interpretation",
        "nmr": "ssbr-nmr-interpretation",
        "tem": "ssbr-tem-interpretation",
        "dma": "ssbr-dma-interpretation",
        "payne": "ssbr-payne-interpretation",
        "stress_strain": "ssbr-stress-strain-interpretation",
    }[name]


def render_interpretation(sample: Dict[str, Any], paper: Dict[str, Any], section: str, output_root: Path) -> str:
    sample_id = sample.get("sample_id", "not reported")
    data = sample.get(section, {}) or {}
    fm = {
        "sample_id": sample_id,
        "language": "en",
        "source_type": "english_literature_pdf",
        "paper_title": paper.get("title", "not reported"),
        "doi": paper.get("doi", "not reported"),
        "interpretation_type": section,
        "skill_used": skill_for_section(section),
        "skill_version": "3.0.0-en",
        "created_at": today(),
        "updated_at": today(),
        "evidence_level": evidence_level(data),
        "source_kb_root": str(output_root.relative_to(PROJECT_ROOT)),
    }
    body = f"# {sample_id} {section_title(section)}\n\n"
    body += "## Sample Context\n\n"
    body += f"- **Paper label**: {sample.get('sample_label_in_paper', 'not reported')}\n"
    body += f"- **Polymer type**: {sample.get('polymer_type', 'not reported')}\n"
    body += f"- **Filler system**: {sample.get('filler_system', 'not reported')}\n"
    body += f"- **Application**: {sample.get('application', paper.get('target_application', 'not reported'))}\n\n"
    if section == "nmr":
        body += "## Functionalization And Base Polymer\n\n"
        body += bulletize(sample.get("functionalization"))
        body += "\n"
        body += bulletize(sample.get("base_polymer"))
        body += "\n"
    body += "## Extracted Evidence\n\n"
    for key, value in data.items():
        if key == "evidence_level":
            continue
        body += f"### {key.replace('_', ' ').title()}\n\n{bulletize(value)}\n"
    body += "## Source Traceability\n\n"
    body += bulletize(sample.get("source_traceability"))
    body += "\n## Literature Source\n\n"
    body += f"- **Paper title**: {paper.get('title', 'not reported')}\n"
    body += f"- **DOI**: {paper.get('doi', 'not reported')}\n"
    return front_matter(fm) + body


def render_summary(sample: Dict[str, Any], paper: Dict[str, Any], output_root: Path) -> str:
    sample_id = sample.get("sample_id", "not reported")
    summary = sample.get("summary", {}) or {}
    func = sample.get("functionalization", {}) or {}
    fm = {
        "sample_id": sample_id,
        "language": "en",
        "source_type": "english_literature_pdf",
        "doi": paper.get("doi", "not reported"),
        "paper_title": paper.get("title", "not reported"),
        "polymer_type": sample.get("polymer_type", "not reported"),
        "functionalization": {
            "is_functionalized": func.get("is_functionalized", "not reported"),
            "type": func.get("type", "not_reported"),
            "reagent": func.get("reagent", "not reported"),
            "reaction_group": func.get("reaction_group", "not reported"),
            "functional_group": func.get("functional_group", "not reported"),
            "degree": func.get("degree", "not reported"),
            "method": func.get("method", "not reported"),
        },
        "filler_system": sample.get("filler_system", "not reported"),
        "application": sample.get("application", paper.get("target_application", "not reported")),
        "data_completeness": {
            key: evidence_level(sample.get(key, {})) != "not_reported"
            for key in ("mechanical", "dsc", "nmr", "tem", "dma", "payne")
        },
        "keywords": summary.get("keywords", ["SSBR", "solution-polymerized styrene-butadiene rubber"]),
        "created_at": today(),
        "updated_at": today(),
        "skill_used": "ssbr-summary-generator",
        "skill_version": "3.0.0-en",
        "source_kb_root": str(output_root.relative_to(PROJECT_ROOT)),
    }
    body = f"# {sample_id} Comprehensive Profile\n\n"
    body += "## One-Sentence Summary\n\n"
    body += f"{summary.get('one_sentence', 'not reported')}\n\n"
    body += "## Functionalization Information\n\n"
    body += f"- **Functionalization reagent**: {func.get('reagent', 'not reported')}\n"
    body += f"- **Reaction group**: {func.get('reaction_group', 'not reported')}\n"
    body += f"- **Core functional group**: {func.get('functional_group', 'not reported')}\n"
    body += f"- **Functionalization degree**: {func.get('degree', 'not reported')}\n"
    body += f"- **Modification method**: {func.get('method', 'not reported')}\n"
    body += f"- **Evidence source**: {func.get('source', 'not reported')}\n\n"
    body += "## Core Performance Features\n\n"
    features = summary.get("core_performance_features", []) or []
    if features:
        for index, feature in enumerate(features, start=1):
            if isinstance(feature, dict):
                body += f"### Feature {index}: {feature.get('feature', 'not reported')}\n\n"
                body += f"{feature.get('evidence', 'not reported')} Source: {feature.get('source', 'not reported')}\n\n"
            else:
                body += f"### Feature {index}\n\n{feature}\n\n"
    else:
        body += "not reported\n\n"
    body += "## Mechanical Properties\n\n"
    body += str((sample.get("mechanical", {}) or {}).get("interpretation", "not reported")) + "\n\n"
    body += "## Thermal And Dynamic-Mechanical Properties\n\n"
    body += str((sample.get("dsc", {}) or {}).get("interpretation", "not reported")) + "\n\n"
    body += str((sample.get("dma", {}) or {}).get("interpretation", "not reported")) + "\n\n"
    body += "## Morphology And Dispersion\n\n"
    body += str((sample.get("tem", {}) or {}).get("dispersion_quality", "not reported")) + "\n\n"
    body += "## Application Relevance\n\n"
    body += f"{summary.get('application_relevance', sample.get('application', 'not reported'))}\n\n"
    body += "## Limitations\n\n"
    body += bulletize(summary.get("limitations"))
    body += "\n## Literature Source\n\n"
    body += f"- **Paper title**: {paper.get('title', 'not reported')}\n"
    body += f"- **DOI**: {paper.get('doi', 'not reported')}\n"
    body += "- **Source traceability**:\n"
    body += bulletize(sample.get("source_traceability"))
    return front_matter(fm) + body


def write_sample(output_root: Path, paper: Dict[str, Any], sample: Dict[str, Any]) -> List[str]:
    sample_id = sample.get("sample_id")
    if not sample_id:
        raise ValueError("sample record missing sample_id")
    sample_dir = output_root / "interpretations" / sample_id
    sample_dir.mkdir(parents=True, exist_ok=True)
    files: Dict[str, str] = {
        "mechanical.md": render_interpretation(sample, paper, "mechanical", output_root),
        "dsc.md": render_interpretation(sample, paper, "dsc", output_root),
        "nmr.md": render_interpretation(sample, paper, "nmr", output_root),
        "tem.md": render_interpretation(sample, paper, "tem", output_root),
        "summary.md": render_summary(sample, paper, output_root),
    }
    for section in OPTIONAL_SECTIONS:
        if sample.get(section) and evidence_level(sample.get(section, {})) != "not_reported":
            files[f"{section}.md"] = render_interpretation(sample, paper, section, output_root)
    for name, content in files.items():
        (sample_dir / name).write_text(content, encoding="utf-8")
    return sorted(files)


def manifest_record(sample: Dict[str, Any], paper: Dict[str, Any], match: PdfMatch, files: Sequence[str], output_root: Path) -> Dict[str, Any]:
    sample_id = sample.get("sample_id", "not reported")
    return {
        "sample_id": sample_id,
        "source_type": "english_literature_pdf",
        "pdf_path": str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else None,
        "si_pdf_paths": [str(p.relative_to(PROJECT_ROOT)) for p in match.si_pdfs],
        "paper_title": paper.get("title", "not reported"),
        "doi": paper.get("doi", match.doi),
        "sample_label_in_paper": sample.get("sample_label_in_paper", "not reported"),
        "target_dir": str((output_root / "interpretations" / sample_id).relative_to(PROJECT_ROOT)),
        "files_created": list(files),
        "created_at": now_iso(),
        "status": sample.get("status", "partial"),
        "match_method": match.method,
        "match_score": round(match.score, 4),
        "notes": "; ".join((sample.get("summary", {}) or {}).get("limitations", []) or []),
    }


def append_jsonl(path: Path, record: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def existing_complete(output_root: Path, sample_id: str) -> bool:
    sample_dir = output_root / "interpretations" / sample_id
    return all((sample_dir / name).exists() for name in REQUIRED_FILES)


def verify_output(output_root: Path, sample_ids: Sequence[str]) -> Dict[str, Any]:
    missing: Dict[str, List[str]] = {}
    chinese_suspect: List[str] = []
    for sample_id in sample_ids:
        sample_dir = output_root / "interpretations" / sample_id
        absent = [name for name in REQUIRED_FILES if not (sample_dir / name).exists()]
        if absent:
            missing[sample_id] = absent
            continue
        summary = (sample_dir / "summary.md").read_text(encoding="utf-8", errors="replace")
        body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", summary, flags=re.S)
        chars = [ch for ch in body if not ch.isspace()]
        cjk = [ch for ch in chars if "\u4e00" <= ch <= "\u9fff"]
        if chars and len(cjk) / len(chars) > 0.1:
            chinese_suspect.append(sample_id)
    return {
        "sample_count": len(sample_ids),
        "complete_count": len(sample_ids) - len(missing),
        "missing": missing,
        "chinese_suspect": chinese_suspect,
    }


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Build a direct English-literature SSBR KB in a separate folder.")
    parser.add_argument("--excel", type=Path, default=PROJECT_ROOT / "SSBR_sample_doi_list_multi.xlsx")
    parser.add_argument("--pdf-root", type=Path, default=None)
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT)
    parser.add_argument("--model", default=os.environ.get("DIRECT_KB_MODEL") or os.environ.get("TRANSLATION_MODEL") or os.environ.get("OPENAI_MODEL", "deepseek-v4-flash-0731"))
    parser.add_argument("--max-pdf-chars", type=int, default=60000, help="Maximum source text chars per DOI group. Use 0 for no truncation.")
    parser.add_argument("--max-tokens", type=int, default=8000)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--sleep", type=float, default=0.0)
    parser.add_argument("--samples", nargs="*", help="Optional sample IDs to process.")
    parser.add_argument("--limit", type=int, default=None, help="Limit DOI groups processed.")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()

    output_root = args.output_root if args.output_root.is_absolute() else PROJECT_ROOT / args.output_root
    rows = read_excel_rows(args.excel)
    if args.samples:
        wanted = set(args.samples)
        rows = [row for row in rows if row["sample_id"] in wanted]
    sample_ids = sorted({row["sample_id"] for row in rows})

    if args.verify_only:
        result = verify_output(output_root, sample_ids)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if not result["missing"] and not result["chinese_suspect"] else 1

    pdf_root = args.pdf_root or auto_pdf_root()
    matcher = PdfMatcher(pdf_root)
    grouped = group_by_doi(rows)
    if args.limit:
        grouped = dict(list(grouped.items())[: args.limit])

    print("Direct English literature KB builder")
    print(f"Excel: {args.excel}")
    print(f"PDF root: {pdf_root}")
    print(f"Output root: {output_root}")
    print(f"Samples: {len(sample_ids)}")
    print(f"DOI groups: {len(grouped)}")
    print(f"Model: {args.model}")

    plan_rows: List[Tuple[str, List[str], PdfMatch]] = []
    for doi, doi_rows in grouped.items():
        match = matcher.match(doi, doi_rows[0].get("title_hint", ""))
        plan_rows.append((doi, [row["sample_id"] for row in doi_rows], match))

    weak = [row for row in plan_rows if row[2].main_pdf is None or row[2].method.startswith("low_confidence")]
    print(f"High-confidence PDF matches: {len(plan_rows) - len(weak)}/{len(plan_rows)}")
    if weak:
        print("Low-confidence/unmatched PDF groups:")
        for doi, samples, match in weak:
            candidate = str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else "None"
            print(f"  {doi} samples={','.join(samples)} method={match.method} score={match.score:.3f} candidate={candidate}")

    report_dir = output_root / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    mapping_path = report_dir / "doi_pdf_mapping.json"
    mapping_path.write_text(
        json.dumps(
            [
                {
                    "doi": doi,
                    "samples": samples,
                    "main_pdf": str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else None,
                    "si_pdfs": [str(p.relative_to(PROJECT_ROOT)) for p in match.si_pdfs],
                    "method": match.method,
                    "score": match.score,
                    "title_hint": match.title_hint,
                }
                for doi, samples, match in plan_rows
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Mapping report: {mapping_path.relative_to(PROJECT_ROOT)}")
    if args.dry_run:
        return 0

    client = make_client(args.timeout)
    manifest_path = output_root / "manifest" / "english_literature_manifest.jsonl"
    error_path = output_root / "manifest" / "errors.jsonl"
    completed = latest_by_key(manifest_path, "sample_id")

    for index, (doi, samples, match) in enumerate(plan_rows, start=1):
        print(f"\n[{index}/{len(plan_rows)}] DOI {doi} -> {', '.join(samples)}")
        if not match.main_pdf or match.method.startswith("low_confidence"):
            append_jsonl(
                error_path,
                {
                    "doi": doi,
                    "samples": samples,
                    "status": "rejected",
                    "reason": "PDF match missing or low confidence",
                    "candidate": str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else None,
                    "match_method": match.method,
                    "match_score": match.score,
                    "created_at": now_iso(),
                },
            )
            print("  SKIP: PDF match missing or low confidence")
            continue
        if not args.force and all(existing_complete(output_root, sample_id) and sample_id in completed for sample_id in samples):
            print("  SKIP: all samples already complete")
            continue

        try:
            main_text = extract_pdf_text(match.main_pdf)
            si_texts = [(p, extract_pdf_text(p)) for p in match.si_pdfs]
            source_text = compact_source_text(main_text, si_texts, args.max_pdf_chars)
            source_dir = output_root / "source_text"
            source_dir.mkdir(parents=True, exist_ok=True)
            (source_dir / f"{safe_key(doi)}.txt").write_text(source_text, encoding="utf-8")

            prompt = build_prompt(doi, grouped[doi], match, source_text)
            result = call_llm(client, args.model, prompt, args.max_tokens, args.temperature, args.retries)
            paper = result.get("paper", {}) or {}
            paper["doi"] = doi
            samples_by_id = {
                sample.get("sample_id"): sample
                for sample in result.get("samples", [])
                if isinstance(sample, dict) and sample.get("sample_id")
            }
            for sample_id in samples:
                sample = samples_by_id.get(sample_id) or {
                    "sample_id": sample_id,
                    "status": "partial",
                    "sample_label_in_paper": "not reported",
                    "summary": {
                        "one_sentence": "not reported",
                        "limitations": ["The LLM response did not include this requested sample ID."],
                        "keywords": ["SSBR", "solution-polymerized styrene-butadiene rubber"],
                    },
                    "source_traceability": ["not reported"],
                }
                files = write_sample(output_root, paper, sample)
                append_jsonl(manifest_path, manifest_record(sample, paper, match, files, output_root))
                print(f"  OK {sample_id}: {', '.join(files)}")

            raw_dir = output_root / "raw_llm_json"
            raw_dir.mkdir(parents=True, exist_ok=True)
            (raw_dir / f"{safe_key(doi)}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as exc:
            append_jsonl(
                error_path,
                {
                    "doi": doi,
                    "samples": samples,
                    "status": "failed",
                    "reason": str(exc),
                    "pdf_path": str(match.main_pdf.relative_to(PROJECT_ROOT)) if match.main_pdf else None,
                    "created_at": now_iso(),
                },
            )
            print(f"  FAIL: {exc}")
        if args.sleep:
            time.sleep(args.sleep)

    verification = verify_output(output_root, sample_ids)
    verify_path = report_dir / "verification.json"
    verify_path.write_text(json.dumps(verification, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nVerification:")
    print(json.dumps(verification, ensure_ascii=False, indent=2))
    print(f"Report: {verify_path.relative_to(PROJECT_ROOT)}")
    return 0 if not verification["missing"] and not verification["chinese_suspect"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
