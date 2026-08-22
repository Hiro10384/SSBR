"""Render and generate page-cited bilingual patent summaries."""

from __future__ import annotations

import json
import hashlib
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

from .models import PatentExtraction
from .validate import ValidationResult, validate_fact_bundle


load_dotenv(Path(__file__).resolve().parents[2] / ".env")


@dataclass(frozen=True)
class PatentSummaryBundle:
    facts: dict[str, Any]
    summary_zh: str
    summary_en: str
    validation: ValidationResult
    model: str


def _value(value: Any, fallback: str) -> str:
    text = str(value or "").strip()
    return text or fallback


def _items(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def _bullet_lines(values: list[Any], *, fallback: str) -> str:
    lines = [f"- {str(item).strip()}" for item in values if str(item).strip()]
    return "\n".join(lines) if lines else f"- {fallback}"


def _front_matter(
    facts: dict[str, Any], *, visible_id: str, locale: str
) -> str:
    english = locale == "en"
    publication_date = str(facts.get("publication_date") or "")
    year_match = re.search(r"\b(19|20)\d{2}\b", publication_date)
    localized_suffix = "en" if english else "zh"
    inventors = (
        _items(facts.get(f"inventors_{localized_suffix}"))
        or _items(facts.get("inventors"))
    )
    applicants = (
        _items(facts.get(f"applicants_{localized_suffix}"))
        or _items(facts.get("applicants"))
    )
    metadata = {
        "visible_id": visible_id,
        "library": "patent",
        "document_type": "patent",
        "language": "en" if english else "zh-CN",
        "source_language": facts.get("source_language") or "unknown",
        "summary_locale": "en" if english else "zh-CN",
        "title": facts.get("title_en") if english else facts.get("title_zh"),
        "publication_number": facts.get("publication_number"),
        "jurisdiction": facts.get("jurisdiction"),
        "kind_code": facts.get("kind_code"),
        "application_number": facts.get("application_number"),
        "filing_date": facts.get("filing_date"),
        "publication_date": facts.get("publication_date"),
        "applicants": applicants,
        "inventors": inventors,
        "author": "、".join(str(item) for item in inventors if str(item).strip()),
        "year": int(year_match.group(0)) if year_match else None,
        "keywords": _items(
            facts.get("keywords_en") if english else facts.get("keywords_zh")
        ),
        "quality_status": "accepted",
    }
    return "---\n" + yaml.safe_dump(
        metadata, allow_unicode=True, sort_keys=False
    ).rstrip() + "\n---\n"


def render_summary(
    facts: dict[str, Any],
    *,
    visible_id: str,
    locale: str,
) -> str:
    english = str(locale).lower().startswith("en")
    loc = "en" if english else "zh"
    missing = "Not reliably extracted" if english else "未可靠提取"
    title = _value(facts.get(f"title_{loc}"), facts.get("title_original") or missing)
    publication = _value(facts.get("publication_number"), missing)
    applicants = _bullet_lines(
        _items(facts.get(f"applicants_{loc}"))
        or _items(facts.get("applicants")),
        fallback=missing,
    )
    inventors = _bullet_lines(
        _items(facts.get(f"inventors_{loc}"))
        or _items(facts.get("inventors")),
        fallback=missing,
    )
    priorities = _bullet_lines(_items(facts.get("priority_claims")), fallback=missing)
    classifications = _bullet_lines(_items(facts.get("classifications")), fallback=missing)

    claim_lines: list[str] = []
    for claim in _items(facts.get("independent_claims")):
        if not isinstance(claim, dict):
            continue
        number = _value(claim.get("claim_number"), "?")
        subject = _value(claim.get(f"subject_{loc}"), missing)
        limitations = _value(claim.get(f"limitations_{loc}"), missing)
        claim_lines.append(f"### {'Claim' if english else '权利要求'} {number}: {subject}\n\n{limitations}")
    claims = "\n\n".join(claim_lines) or missing

    example_lines: list[str] = []
    for example in _items(facts.get("examples")):
        if not isinstance(example, dict):
            continue
        name = _value(
            example.get(f"name_{loc}"),
            example.get("name") or ("Example" if english else "实施例"),
        )
        description = _value(example.get(f"description_{loc}"), missing)
        example_lines.append(f"### {name}\n\n{description}")
    examples = "\n\n".join(example_lines) or missing

    result_lines: list[str] = []
    for result in _items(facts.get("key_results")):
        if not isinstance(result, dict):
            continue
        metric = _value(
            result.get(f"metric_{loc}"), result.get("metric") or missing
        )
        value = str(
            result.get(f"value_{loc}") or result.get("value") or ""
        ).strip()
        finding = _value(result.get(f"finding_{loc}"), missing)
        result_lines.append(
            f"- **{metric}:** {value + '. ' if value else ''}{finding}"
        )
    results = "\n".join(result_lines) or f"- {missing}"
    limitations = _bullet_lines(
        _items(facts.get(f"limitations_{loc}")), fallback=missing
    )
    keywords = "、".join(_items(facts.get(f"keywords_{loc}"))) if not english else ", ".join(
        _items(facts.get(f"keywords_{loc}"))
    )

    if english:
        body = f"""
# {visible_id} — {title}

## Bibliographic snapshot

- **Publication number:** {publication}
- **Application number:** {_value(facts.get('application_number'), missing)}
- **Filing date:** {_value(facts.get('filing_date'), missing)}
- **Publication date:** {_value(facts.get('publication_date'), missing)}
- **Applicants / assignees:**
{applicants}
- **Inventors:**
{inventors}
- **Priority claims:**
{priorities}
- **Classifications:**
{classifications}

## Technical problem

{_value(facts.get('technical_problem_en'), missing)}

## Claimed technical solution

{_value(facts.get('technical_solution_en'), missing)}

## Independent claims

{claims}

## Examples and comparative examples

{examples}

## Quantified results

{results}

## Industrial applicability

{_value(facts.get('industrial_applicability_en'), missing)}

## Scope boundaries and limitations

{limitations}

## Keywords

{keywords or missing}
"""
    else:
        body = f"""
# {visible_id} — {title}

## 书目信息

- **公开（公告）号：** {publication}
- **申请号：** {_value(facts.get('application_number'), missing)}
- **申请日：** {_value(facts.get('filing_date'), missing)}
- **公开（公告）日：** {_value(facts.get('publication_date'), missing)}
- **申请人 / 专利权人：**
{applicants}
- **发明人：**
{inventors}
- **优先权：**
{priorities}
- **分类号：**
{classifications}

## 技术问题

{_value(facts.get('technical_problem_zh'), missing)}

## 权利要求限定的技术方案

{_value(facts.get('technical_solution_zh'), missing)}

## 独立权利要求

{claims}

## 实施例与对比例

{examples}

## 量化结果

{results}

## 工业适用性

{_value(facts.get('industrial_applicability_zh'), missing)}

## 保护范围边界与局限

{limitations}

## 关键词

{keywords or missing}
"""
    return _front_matter(facts, visible_id=visible_id, locale="en" if english else "zh") + body.strip() + "\n"


def _pack_evidence(
    extraction: PatentExtraction,
    *,
    mode: str,
    max_chars: int | None = None,
) -> str:
    pages = list(extraction.pages)
    if mode == "claims":
        return _pack_claim_evidence(pages, max_chars=max_chars or 56_000)

    max_chars = max_chars or 18_000
    terms = (
        "example", "comparative", "table", "figure", "test", "result",
        "实施例", "对比例", "表", "附图", "测试", "性能", "结果",
    )
    scored = []
    for page in pages:
        lower = page.text.casefold()
        score = (8 if page.page_number <= 3 else 0) + sum(
            3 for term in terms if term.casefold() in lower
        )
        scored.append((score, page))
    selected_map: dict[int, Any] = {}
    used = 0
    for _score, page in sorted(
        scored, key=lambda item: (-item[0], item[1].page_number)
    ):
        if used >= max_chars:
            break
        selected_map[page.page_number] = page
        used += len(page.text)
    selected = [selected_map[number] for number in sorted(selected_map)]
    return "\n\n".join(
        f"<!-- PDF_PAGE:{page.page_number} -->\n## PDF p.{page.page_number}\n{page.text}"
        for page in selected
    )[:max_chars]


_EXPLICIT_CLAIMS_RE = re.compile(
    r"(?im)(?:\bwhat\s+is\s+claimed\s+is\s*:?"
    r"|^\s*claims?\s*$"
    r"|^\s*权利要求(?:书)?\s*$)"
)


def _claim_page_excerpt(
    text: str,
    *,
    limit: int,
    explicit_claims: bool,
) -> str:
    """Keep a bounded page excerpt without dropping its claims section."""

    value = str(text or "").strip()
    if len(value) <= limit:
        return value
    match = _EXPLICIT_CLAIMS_RE.search(value) if explicit_claims else None
    if match:
        start = max(0, match.start() - 500)
        return value[start : start + limit]
    marker = "\n\n[... middle of this PDF page omitted for context budget ...]\n\n"
    content_budget = max(2, limit - len(marker))
    head = max(1, content_budget // 2)
    tail = max(1, content_budget - head)
    return value[:head] + marker + value[-tail:]


def _pack_claim_evidence(pages: list[Any], *, max_chars: int) -> str:
    """Pack identity and claims pages first, without a final global truncation.

    Patent claims normally appear at the end of a publication. The former
    packer selected those pages, sorted them by page number, and then sliced
    the combined string. Long early pages therefore silently removed selected
    claims pages. This version budgets each page before appending it and gives
    explicit and terminal claims pages guaranteed priority.
    """

    if not pages or max_chars <= 0:
        return ""
    total_pages = max(page.page_number for page in pages)
    explicit_numbers = {
        page.page_number
        for page in pages
        if _EXPLICIT_CLAIMS_RE.search(str(page.text or ""))
    }
    terminal_numbers = {
        page.page_number
        for page in pages
        if page.page_number > max(0, total_pages - 4)
    }
    claim_terms = (
        "claim",
        "claims",
        "abstract",
        "background",
        "summary",
        "权利要求",
        "摘要",
        "背景技术",
        "发明内容",
        "技术领域",
    )
    ranked = sorted(
        pages,
        key=lambda page: (
            -sum(
                1
                for term in claim_terms
                if term.casefold() in str(page.text or "").casefold()
            ),
            page.page_number,
        ),
    )
    priority_numbers: list[int] = []
    for number in (
        [page.page_number for page in pages if page.page_number <= 2]
        + sorted(explicit_numbers)
        + sorted(terminal_numbers)
        + [page.page_number for page in ranked]
    ):
        if number not in priority_numbers:
            priority_numbers.append(number)

    by_number = {page.page_number: page for page in pages}
    packed: list[str] = []
    used = 0
    for number in priority_numbers:
        page = by_number[number]
        header = f"<!-- PDF_PAGE:{number} -->\n## PDF p.{number}\n"
        remaining = max_chars - used - len(header)
        if remaining < 400:
            break
        high_priority = number in explicit_numbers or number in terminal_numbers
        page_limit = min(9_000 if high_priority else 6_500, remaining)
        excerpt = _claim_page_excerpt(
            page.text,
            limit=page_limit,
            explicit_claims=number in explicit_numbers,
        )
        block = header + excerpt
        packed.append(block)
        used += len(block) + 2
    return "\n\n".join(packed)


_SYSTEM_PROMPT = """You are an SSBR patent evidence analyst. Use only the supplied page-addressable patent text.
Return one complete JSON object and no Markdown fence. Never invent a bibliographic field, formulation, result, comparison, claim limitation, or page.
Write paired Chinese and English narrative fields with the same facts, numbers, units, direction, and scope. Every narrative fact must end with one or more citations formatted exactly [PDF p.N].
Distinguish abstract statements, claim limitations, examples, comparative examples, and measured results. An abstract statement is not experimental proof. A dependent-claim limitation is not automatically mandatory for the broadest independent claim.
Use empty strings or empty lists when evidence is unavailable. Keep the response compact."""

_CLAIMS_TASK = """Extract ONLY bibliographic identity, technical scope, and independent claims.
Required JSON keys:
publication_number, jurisdiction, kind_code, source_language, title_original, title_zh, title_en,
application_number, filing_date, publication_date, priority_claims,
applicants, applicants_zh, applicants_en, inventors, inventors_zh, inventors_en, classifications,
technical_problem_zh, technical_problem_en, technical_problem_pages:[integer],
technical_solution_zh, technical_solution_en, technical_solution_pages:[integer],
independent_claims:[{claim_number,subject_zh,subject_en,limitations_zh,limitations_en,evidence_pages:[integer]}],
limitations_zh:[string], limitations_en:[string].
For a Chinese source, translate the title and transliterate party/person names faithfully into English; for an English source, translate the title and party roles faithfully into Chinese. Preserve applicants and inventors as the original-script arrays.
Read the explicit claims section when it is present. Include each independent claim supplied by that section (normally claim 1 and any later claim that does not refer back to another claim). Never return an empty independent_claims array when the evidence contains an explicit numbered claim."""

_RESULTS_TASK = """Extract ONLY worked examples, comparative examples, measured results, and industrial applicability.
Required JSON keys:
examples:[{name,name_zh,name_en,description_zh,description_en,evidence_pages:[integer]}],
key_results:[{metric,metric_zh,metric_en,value,value_zh,value_en,finding_zh,finding_en,evidence_pages:[integer]}],
industrial_applicability_zh, industrial_applicability_en, industrial_applicability_pages:[integer],
keywords_zh:[string], keywords_en:[string].
Do not turn a claimed range into a measured result. A key_result must come from an example, table, figure, or explicit measurement."""


def _model_candidates(model: str | None) -> list[str]:
    values = [
        model,
        os.environ.get("PATENT_LLM_MODEL"),
        os.environ.get("JOURNAL_LLM_MODEL"),
        os.environ.get("OPENAI_MODEL"),
        os.environ.get("JOURNAL_LLM_FALLBACK_MODEL"),
    ]
    output: list[str] = []
    for value in values:
        normalized = str(value or "").strip()
        if normalized and normalized not in output:
            output.append(normalized)
    return output or ["gpt-4.1-mini"]


def _chat_json(
    task_prompt: str,
    evidence_prompt: str,
    *,
    model: str | None = None,
    cache_path: Path | None = None,
) -> tuple[dict[str, Any], str]:
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required")
    base_url = os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1"
    attempts = max(1, int(os.environ.get("PATENT_LLM_MAX_ATTEMPTS", "2")))
    timeout = int(
        os.environ.get(
            "PATENT_LLM_TIMEOUT",
            min(180, int(os.environ.get("LLM_TIMEOUT", "180"))),
        )
    )
    failures: list[str] = []
    signature = hashlib.sha256(
        (
            _SYSTEM_PROMPT
            + "\0"
            + task_prompt
            + "\0"
            + evidence_prompt
            + "\0"
            + "|".join(_model_candidates(model))
        ).encode("utf-8")
    ).hexdigest()
    if cache_path is not None and cache_path.is_file():
        try:
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            cached = {}
        if cached.get("signature") == signature and isinstance(cached.get("facts"), dict):
            return cached["facts"], str(cached.get("model") or "cached")
    for model_name in _model_candidates(model):
        for attempt in range(1, attempts + 1):
            user_prompt = task_prompt + "\n\n" + evidence_prompt
            if attempt > 1:
                user_prompt += (
                    "\n\nThe previous response was invalid. Return a smaller complete JSON object. "
                    "Keep at most 4 independent claims, 8 examples, and 12 key results."
                )
            payload: dict[str, Any] = {
                "model": model_name,
                "messages": [
                    {"role": "system", "content": _SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.1,
                "max_tokens": int(os.environ.get("PATENT_SUMMARY_MAX_TOKENS", "6000")),
                "response_format": {"type": "json_object"},
            }
            if model_name.lower().startswith("qwen"):
                payload["enable_thinking"] = (
                    os.environ.get("PATENT_LLM_ENABLE_THINKING", "0") == "1"
                )
            request = urllib.request.Request(
                base_url.rstrip("/") + "/chat/completions",
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    result = json.loads(response.read().decode("utf-8"))
                content = str(result["choices"][0]["message"]["content"]).strip()
                content = re.sub(r"\A```(?:json)?\s*|\s*```\Z", "", content)
                facts = json.loads(content)
                if not isinstance(facts, dict):
                    raise ValueError("response is not an object")
                if cache_path is not None:
                    cache_path.parent.mkdir(parents=True, exist_ok=True)
                    cache_path.write_text(
                        json.dumps(
                            {
                                "signature": signature,
                                "model": model_name,
                                "facts": facts,
                            },
                            ensure_ascii=False,
                            indent=2,
                        )
                        + "\n",
                        encoding="utf-8",
                    )
                return facts, model_name
            except (Exception, urllib.error.HTTPError) as exc:
                failures.append(f"{model_name}: {type(exc).__name__}: {exc}")
                if attempt < attempts:
                    time.sleep(min(8, 2**attempt))
    raise RuntimeError("Patent summarization failed: " + failures[-1])


def _append_page_citations(value: Any, pages: Any) -> str:
    if isinstance(value, list):
        text = "\n".join(
            f"- {str(item).strip()}" for item in value if str(item).strip()
        )
    else:
        text = str(value or "").strip()
    if not text:
        return ""
    strength_replacements = (
        ("显著高于", "高于"),
        ("显著低于", "低于"),
        ("明显高于", "高于"),
        ("明显低于", "低于"),
        ("远高于", "高于"),
        ("证明", "表明"),
        ("significantly higher than", "higher than"),
        ("significantly lower than", "lower than"),
        ("much higher than", "higher than"),
        ("proving", "indicating"),
        ("superior to", "higher than"),
    )
    for source, target in strength_replacements:
        text = text.replace(source, target)
    existing = {
        int(item) for item in re.findall(r"\[PDF p\.(\d+)\]", text)
    }
    normalized_pages: list[int] = []
    for item in pages if isinstance(pages, list) else []:
        try:
            page = int(item)
        except (TypeError, ValueError):
            continue
        if page > 0 and page not in normalized_pages:
            normalized_pages.append(page)
    suffix = " ".join(
        f"[PDF p.{page}]" for page in normalized_pages if page not in existing
    )
    return f"{text} {suffix}".strip()


def _ground_fact_citations(facts: dict[str, Any]) -> dict[str, Any]:
    """Project declared evidence-page arrays into their paired narrative fields."""

    grounded = dict(facts)
    for prefix in ("technical_problem", "technical_solution"):
        pages = grounded.get(f"{prefix}_pages")
        for locale in ("zh", "en"):
            field = f"{prefix}_{locale}"
            grounded[field] = _append_page_citations(grounded.get(field), pages)
    industrial_pages = grounded.get("industrial_applicability_pages")
    for locale in ("zh", "en"):
        field = f"industrial_applicability_{locale}"
        grounded[field] = _append_page_citations(
            grounded.get(field), industrial_pages
        )
    grouped = (
        ("independent_claims", ("limitations_zh", "limitations_en")),
        ("examples", ("description_zh", "description_en")),
        ("key_results", ("finding_zh", "finding_en")),
    )
    for group_name, fields in grouped:
        normalized_items: list[Any] = []
        for item in grounded.get(group_name) or []:
            if not isinstance(item, dict):
                normalized_items.append(item)
                continue
            normalized = dict(item)
            for field in fields:
                normalized[field] = _append_page_citations(
                    normalized.get(field), normalized.get("evidence_pages")
                )
            normalized_items.append(normalized)
        grounded[group_name] = normalized_items
    claims = [
        item
        for item in grounded.get("independent_claims") or []
        if isinstance(item, dict)
    ]
    for locale in ("zh", "en"):
        limitations_field = f"limitations_{locale}"
        limitations = [
            str(item).strip()
            for item in grounded.get(limitations_field) or []
            if str(item).strip()
        ]
        if not limitations or any(
            not re.search(r"\[PDF p\.\d+\]", item) for item in limitations
        ):
            limitations = [
                str(claim.get(f"limitations_{locale}") or "").strip()
                for claim in claims
                if str(claim.get(f"limitations_{locale}") or "").strip()
            ]
        grounded[limitations_field] = limitations
    return grounded


def _normalize_localized_fact_terms(facts: dict[str, Any]) -> dict[str, Any]:
    """Normalize narrow, domain-stable bilingual terminology.

    Symbols such as ``tan δ`` are language-neutral, but a Chinese presentation
    still needs a Chinese metric label.  This transformation adds the standard
    rubber-testing term without changing the measured value or evidence.
    """

    normalized = dict(facts)
    results: list[Any] = []
    for item in normalized.get("key_results") or []:
        if not isinstance(item, dict):
            results.append(item)
            continue
        value = dict(item)
        metric_zh = str(value.get("metric_zh") or "").strip()
        if metric_zh and not re.search(r"[\u3400-\u9fff]", metric_zh):
            if re.search(r"(?i)\btan\s*(?:delta|δ)\b", metric_zh):
                value["metric_zh"] = f"损耗因子（{metric_zh}）"
        results.append(value)
    normalized["key_results"] = results
    return normalized


def summarize_patent(
    extraction: PatentExtraction,
    *,
    visible_id: str,
    model: str | None = None,
    cache_dir: str | Path | None = None,
) -> PatentSummaryBundle:
    claims_evidence = _pack_evidence(extraction, mode="claims")
    results_evidence = _pack_evidence(extraction, mode="results")
    context = (
        f"Expected publication number: {extraction.publication_number}\n"
        f"Detected source language: {extraction.source_language}\n"
        f"Total PDF pages: {extraction.page_count}\n\n"
    )
    cache_root = Path(cache_dir).resolve() if cache_dir is not None else None
    claims_facts, claims_model = _chat_json(
        _CLAIMS_TASK,
        context + f"PATENT CLAIM EVIDENCE:\n{claims_evidence}",
        model=model,
        cache_path=cache_root / "claims.json" if cache_root is not None else None,
    )
    results_facts, results_model = _chat_json(
        _RESULTS_TASK,
        context + f"PATENT EXAMPLE/RESULT EVIDENCE:\n{results_evidence}",
        model=model,
        cache_path=cache_root / "results.json" if cache_root is not None else None,
    )
    facts = _ground_fact_citations(
        _normalize_localized_fact_terms({**claims_facts, **results_facts})
    )
    facts["publication_number"] = extraction.publication_number
    facts["source_language"] = extraction.source_language
    validation = validate_fact_bundle(facts, page_count=extraction.page_count)
    if not validation.ok:
        raise ValueError(
            "Patent fact bundle failed validation: " + ", ".join(validation.errors)
        )
    return PatentSummaryBundle(
        facts=facts,
        summary_zh=render_summary(facts, visible_id=visible_id, locale="zh"),
        summary_en=render_summary(facts, visible_id=visible_id, locale="en"),
        validation=validation,
        model=claims_model if claims_model == results_model else f"{claims_model},{results_model}",
    )


__all__ = [
    "PatentSummaryBundle",
    "render_summary",
    "summarize_patent",
]


