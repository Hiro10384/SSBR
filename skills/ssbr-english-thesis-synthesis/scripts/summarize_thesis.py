#!/usr/bin/env python3
"""Summarize one extracted English thesis with an OpenAI-compatible LLM."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any

import yaml

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def load_env(start: Path) -> None:
    for parent in [start, *start.parents]:
        env_path = parent / ".env"
        if not env_path.is_file():
            continue
        for line in env_path.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
        return


def filename_metadata(filename: str) -> tuple[str, str | None]:
    stem = Path(filename).stem
    stem = re.sub(r"\s*\(\d+\)$", "", stem)
    stem = stem.replace("_Final", "").replace("_final", "")
    parts = [part for part in stem.split("_") if part]
    if len(parts) >= 2 and re.fullmatch(r"[A-Z]?[A-Za-z.-]+", parts[0]):
        author = " ".join(parts[:2])
        title = " ".join(parts[2:]) or stem
        return title.strip(), author.strip()
    return stem.replace("_", " ").strip(), None


def extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    fenced = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, flags=re.DOTALL)
    if fenced:
        text = fenced.group(1)
    else:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            text = text[start : end + 1]
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("LLM JSON response must be an object")
    return data


def normalize_page(value: Any, pdf_pages: int) -> int:
    match = re.search(r"\d+", str(value or ""))
    if not match:
        raise ValueError(f"missing PDF page evidence: {value!r}")
    page = int(match.group())
    if page < 1 or page > pdf_pages:
        raise ValueError(f"PDF page {page} outside valid range 1-{pdf_pages}")
    return page


def normalize_degree(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    lowered = text.lower()
    if not text or lowered in {"null", "none", "not reliably extracted", "unknown"}:
        return None
    if any(token in lowered for token in ["phd", "ph.d", "doctor", "doctoral"]):
        return "PhD"
    if any(token in lowered for token in ["master", "msc", "m.sc", "m.s.", "ms "]):
        return "Master"
    return None


def normalize_year(value: Any) -> int | None:
    if isinstance(value, int) and 1900 <= value <= 2100:
        return value
    match = re.search(r"(19|20)\d{2}", str(value or ""))
    if not match:
        return None
    return int(match.group(0))


def validate_facts(facts: dict[str, Any], pdf_pages: int) -> None:
    if facts.get("title") in {None, "", "not reliably extracted"}:
        raise ValueError("missing required thesis title")
    normalize_page(facts.get("research_scope_page"), pdf_pages)
    relevance = facts.get("ssbr_relevance")
    if relevance not in {"high", "medium", "low"}:
        raise ValueError("ssbr_relevance must be high, medium, or low")
    systems = facts.get("systems")
    if systems is None:
        facts["systems"] = []
        systems = []
    if not isinstance(systems, list):
        raise ValueError("systems must be a list")
    if not systems and relevance != "low":
        raise ValueError("medium/high relevance summaries must contain at least one research system")
    for index, system in enumerate(systems, 1):
        if not isinstance(system, dict):
            raise ValueError(f"system {index} must be an object")
        normalize_page(system.get("mechanism_page"), pdf_pages)
        results = system.get("results")
        if not isinstance(results, list) or not results:
            raise ValueError(f"system {index} has no evidence-backed results")
        for result_index, result in enumerate(results, 1):
            if not isinstance(result, dict):
                raise ValueError(f"system {index} result {result_index} must be an object")
            normalize_page(result.get("page"), pdf_pages)
    normalize_page(facts.get("cross_system_page"), pdf_pages)


def clean(value: Any, default: str = "not reliably extracted") -> str:
    if value is None:
        return default
    if isinstance(value, list):
        items = [clean(item, "") for item in value]
        text = "; ".join(item for item in items if item)
        return text or default
    if isinstance(value, dict):
        text = "; ".join(f"{key}: {clean(item, '')}" for key, item in value.items())
        return text or default
    text = re.sub(r"\s+", " ", str(value)).strip()
    return text or default


def yaml_value(value: Any) -> Any:
    if value is None:
        return None
    text = str(value).strip()
    if text.lower() in {"", "null", "none", "not reliably extracted", "unknown"}:
        return None
    return value


def status_value(value: Any) -> str:
    text = str(value or "").strip().lower()
    return text if text in {"complete", "partial", "missing"} else "partial"


def render_summary(source: dict[str, Any], facts: dict[str, Any]) -> str:
    pdf_pages = int(source["pdf_pages"])
    title_hint, author_hint = filename_metadata(source["source_filename"])
    title = clean(facts.get("title"), title_hint)
    author = clean(facts.get("author"), author_hint or "not reliably extracted")
    systems = facts.get("systems") if isinstance(facts.get("systems"), list) else []
    systems = [item for item in systems if isinstance(item, dict)][:6]
    keywords = facts.get("keywords") if isinstance(facts.get("keywords"), list) else []
    keywords = [clean(item, "") for item in keywords if clean(item, "")]
    if not keywords:
        keywords = ["SSBR", "solution styrene-butadiene rubber", "silica", title]

    metadata = {
        "thesis_id": source["thesis_id"],
        "knowledge_base": "thesis",
        "language": "en",
        "title": title,
        "author": yaml_value(author),
        "institution": yaml_value(clean(facts.get("institution"))),
        "degree": normalize_degree(facts.get("degree")),
        "discipline": yaml_value(clean(facts.get("discipline"))),
        "advisor": yaml_value(clean(facts.get("advisor"))),
        "year": normalize_year(facts.get("year")),
        "source_pdf": source["source_pdf"].replace("\\", "/"),
        "source_sha256": source["sha256"],
        "pdf_pages": pdf_pages,
        "text_quality": source["quality_status"],
        "ssbr_relevance": facts.get("ssbr_relevance")
        if facts.get("ssbr_relevance") in {"high", "medium", "low"}
        else "medium",
        "research_system_count": len(systems),
        "keywords": keywords[:24],
        "created_at": date.today().isoformat(),
        "updated_at": date.today().isoformat(),
    }
    yaml_text = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).strip()

    scope_page = normalize_page(facts.get("research_scope_page"), pdf_pages)
    novelty = facts.get("novelty") if isinstance(facts.get("novelty"), list) else []
    novelty_lines = []
    for index, item in enumerate(novelty[:6], start=1):
        if isinstance(item, dict):
            text = clean(item.get("text"))
            page = normalize_page(item.get("page"), pdf_pages)
        else:
            text = clean(item)
            page = scope_page
        novelty_lines.append(f"{index}. {text} (PDF p.{page}, L2, reported)")
    if not novelty_lines:
        novelty_lines.append("1. No independent novelty claim was reliably extracted; the summary does not replace missing evidence with speculation.")

    system_blocks = []
    for index, system in enumerate(systems, start=1):
        results = system.get("results") if isinstance(system.get("results"), list) else []
        result_rows = []
        for result in results[:10]:
            if not isinstance(result, dict):
                continue
            page = normalize_page(result.get("page"), pdf_pages)
            level = result.get("level") if result.get("level") in {"L1", "L2", "L3", "L4"} else "L2"
            result_rows.append(
                "| {metric} | {condition} | {finding} | {comparison} | PDF p.{page}, {level}, reported |".format(
                    metric=clean(result.get("metric")).replace("|", "/"),
                    condition=clean(result.get("condition"), "-").replace("|", "/"),
                    finding=clean(result.get("finding")).replace("|", "/"),
                    comparison=clean(result.get("comparison"), "-").replace("|", "/"),
                    page=page,
                    level=level,
                )
            )
        mechanism_page = normalize_page(system.get("mechanism_page"), pdf_pages)
        if not result_rows:
            result_rows.append("| not reliably extracted | - | No evidence-backed result was rendered. | - | - |")
        block = f"""### SYS-{index:02d}: {clean(system.get("name"), f"Research system {index}")}

- **Purpose**: {clean(system.get("purpose"))}
- **Base rubber and fillers**: {clean(system.get("materials"))}
- **Modification / functionalization route**: {clean(system.get("route"))}
- **Variables and controls**: {clean(system.get("variables"))}
- **Key processing conditions**: {clean(system.get("conditions"))}
- **Characterization methods**: {clean(system.get("methods"))}

#### Key Results

| Property or structure metric | Sample / condition | Value or trend | Control | Evidence |
|---|---|---|---|---|
{chr(10).join(result_rows)}

#### Structure-Property Mechanism

{clean(system.get("mechanism"))} (PDF p.{mechanism_page}, L4, reported)

#### Application Value And Limits

{clean(system.get("application_limits"))}
"""
        system_blocks.append(block)

    systems_text = "\n".join(system_blocks)
    if not systems_text:
        systems_text = "No evidence-backed SSBR research system was reliably extracted from the selected evidence pages."

    recommendation = facts.get("recommendation") if isinstance(facts.get("recommendation"), dict) else {}
    completeness = facts.get("completeness") if isinstance(facts.get("completeness"), dict) else {}
    quality_note = "; ".join(source.get("quality_notes") or []) or "Automatic text extraction coverage is recorded in source.json."
    original = source["source_pdf"].replace("\\", "/")

    return f"""---
{yaml_text}
---

# {title}

## One-Sentence Summary

{clean(facts.get("overview"))}

## Thesis Information

| Field | Content |
|---|---|
| Author | {author} |
| Institution | {clean(facts.get("institution"))} |
| Degree / Discipline | {clean(normalize_degree(facts.get("degree")))} / {clean(facts.get("discipline"))} |
| Advisor | {clean(facts.get("advisor"))} |
| Year | {clean(normalize_year(facts.get("year")))} |
| Source file | `{original}` |

## Research Scope And Problem

{clean(facts.get("research_scope"))} (PDF p.{scope_page}, L2, reported)

## Core Novelty

{chr(10).join(novelty_lines)}

## Research Systems

{systems_text}

## Cross-System Conclusions

{clean(facts.get("cross_system_conclusion"))} (PDF p.{normalize_page(facts.get("cross_system_page"), pdf_pages)}, L4, reported)

## Knowledge For SSBR Recommendation

- **Reusable strategy**: {clean(recommendation.get("reusable_strategy"))}
- **Applicable conditions**: {clean(recommendation.get("applicable_conditions"))}
- **Expected benefits**: {clean(recommendation.get("expected_benefits"))}
- **Potential trade-offs**: {clean(recommendation.get("tradeoffs"))}
- **Non-transferable scope**: {clean(recommendation.get("non_transferable_scope"))}

## Data Completeness And Extraction Limits

| Item | Status | Notes |
|---|---|---|
| Metadata | {status_value(completeness.get("metadata_status"))} | {clean(completeness.get("metadata_note"))} |
| Formulation and processing | {status_value(completeness.get("process_status"))} | {clean(completeness.get("process_note"))} |
| Mechanical properties | {status_value(completeness.get("mechanical_status"))} | {clean(completeness.get("mechanical_note"))} |
| Dynamic properties | {status_value(completeness.get("dynamic_status"))} | {clean(completeness.get("dynamic_note"))} |
| Structural characterization | {status_value(completeness.get("structure_status"))} | {clean(completeness.get("structure_note"))} |
| Morphology characterization | {status_value(completeness.get("morphology_status"))} | {clean(completeness.get("morphology_note"))} |

Text extraction quality is `{source["quality_status"]}`. {quality_note}

## Search Keywords

{", ".join(keywords)}

## Sources

- Original PDF: `{original}`
- SHA-256: `{source["sha256"]}`
- Page reference basis: `PDF_PAGE`, meaning PDF file order

---

*Generated by `ssbr-english-thesis-synthesis`; format version v1.0.*
"""


SYSTEM_PROMPT = """You are an expert extractor for English SSBR-related theses.
Use only the page-tagged evidence supplied by the user. Do not invent values, units, sample names, reagents, thesis metadata, or page numbers.
Return one JSON object only. Do not return Markdown. Missing information must be null or "not reliably extracted".
All page fields must use PDF p.N from the evidence.
Distinguish author-reported facts from your own reasoning; this extraction should record author-reported content. Do not fabricate precise values.

Split systems by independent thesis chapter, experimental program, material system, filler/rubber system, or major variable. Prefer 1-6 systems.
If the thesis has low SSBR relevance, systems may be empty, but explain the limitation in research_scope and cross_system_conclusion.
For results, prioritize explicit numeric values from tables/body text; if values are unreadable, record a directional trend only when the author states it.

JSON fields:
title, author, institution, degree(PhD/Master/null), discipline, advisor, year(integer/null),
ssbr_relevance(high/medium/low), overview, research_scope, research_scope_page,
novelty:[{text,page}],
systems:[{name,purpose,materials,route,variables,conditions,methods,
results:[{metric,condition,finding,comparison,page,level(L1/L2/L3/L4)}],
mechanism,mechanism_page,application_limits}],
cross_system_conclusion, cross_system_page,
recommendation:{reusable_strategy,applicable_conditions,expected_benefits,tradeoffs,non_transferable_scope},
completeness:{metadata_status,metadata_note,process_status,process_note,mechanical_status,mechanical_note,
dynamic_status,dynamic_note,structure_status,structure_note,morphology_status,morphology_note},
keywords:[string]."""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thesis_dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--model")
    parser.add_argument(
        "--reuse-response",
        action="store_true",
        help="Render the saved full-model response without another API call",
    )
    args = parser.parse_args()
    thesis_dir = args.thesis_dir.resolve()
    summary_path = thesis_dir / "summary.md"
    if summary_path.exists() and not args.overwrite:
        print(json.dumps({"status": "exists", "summary": str(summary_path)}, ensure_ascii=False))
        return 0

    load_env(Path.cwd())
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    base_url = os.environ.get("OPENAI_BASE_URL")
    model = args.model or os.environ.get("THESIS_LLM_MODEL") or os.environ.get("OPENAI_MODEL") or "deepseek-v4-flash-0731"
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required")

    source = json.loads((thesis_dir / "source.json").read_text(encoding="utf-8"))
    if args.reuse_response:
        response_path = thesis_dir / "last_llm_response.txt"
        if not response_path.exists():
            raise RuntimeError(f"saved LLM response is missing: {response_path}")
        facts = extract_json(response_path.read_text(encoding="utf-8"))
        validate_facts(facts, int(source["pdf_pages"]))
        facts["generation_method"] = "llm_structured"
        (thesis_dir / "facts.json").write_text(
            json.dumps(facts, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        summary_path.write_text(render_summary(source, facts), encoding="utf-8")
        print(json.dumps({
            "status": "summarized_from_saved_response",
            "thesis_id": source["thesis_id"],
            "summary": str(summary_path),
        }, ensure_ascii=False))
        return 0

    evidence_path = thesis_dir / "evidence.md"
    if not evidence_path.exists():
        raise RuntimeError(f"evidence.md is missing: {evidence_path}")
    evidence = evidence_path.read_text(encoding="utf-8")
    title_hint, author_hint = filename_metadata(source["source_filename"])
    user_prompt = (
        f"Filename title hint: {title_hint}\n"
        f"Filename author hint: {author_hint}\n"
        f"PDF page count: {source['pdf_pages']}\n\n{evidence}"
    )
    if not base_url:
        base_url = "https://api.openai.com/v1"
    endpoint = base_url.rstrip("/") + "/chat/completions"
    last_error = None
    for _attempt in range(3):
        try:
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.1,
                "max_tokens": 7000,
                "response_format": {"type": "json_object"},
            }
            if model.lower() == "deepseek-v4-flash-0731":
                payload["enable_thinking"] = True
            request = urllib.request.Request(
                endpoint,
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=240) as response:
                response_data = json.loads(response.read().decode("utf-8"))
            message = response_data["choices"][0]["message"]
            raw = message.get("content") or ""
            if not raw:
                raw = message.get("reasoning_content") or ""
            (thesis_dir / "last_llm_response.txt").write_text(raw, encoding="utf-8")
            facts = extract_json(raw)
            validate_facts(facts, int(source["pdf_pages"]))
            facts["generation_method"] = "llm_structured"
            (thesis_dir / "facts.json").write_text(
                json.dumps(facts, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            summary_path.write_text(render_summary(source, facts), encoding="utf-8")
            print(json.dumps({
                "status": "summarized",
                "thesis_id": source["thesis_id"],
                "model": model,
                "summary": str(summary_path),
            }, ensure_ascii=False))
            return 0
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            last_error = RuntimeError(f"HTTP {exc.code}: {detail[:1000]}")
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f"summary generation failed after 3 attempts: {last_error}")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)
