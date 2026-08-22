"""Comparison-only evidence analysis and bounded-inference validation.

This module is deliberately isolated from ordinary QA, synthesis, search-only,
and formulation workflows.  It converts the evidence pool produced for a
``compare`` request into a language-independent contract, validates structured
LLM claims, and renders locale-specific prose without changing evidence facts.
"""

from __future__ import annotations

import json
import hashlib
import os
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

from .domain_ontology import (
    SCHEME_BY_ID,
    SCHEME_LABEL_ZH,
    entity_matches,
    resolve_scheme,
    text_supports_entity,
)
from .presentation import deduplicate_evidence, localize_term


COMPARISON_ANALYSIS_SCHEMA_VERSION = "2.0"
ALLOWED_CLAIM_TYPES = {
    "direct_comparison",
    "scheme_specific_evidence",
    "mechanism_support",
    "bounded_inference",
    "limitation",
}
MODEL_CLAIM_TYPES = ALLOWED_CLAIM_TYPES - {"direct_comparison"}
VALID_CONFIDENCE = {"low", "medium", "high"}

# Only these engineering measurements belong in the user-visible comparison
# matrix.  Synthesis descriptors such as initiator, filler, functional group,
# or an isolated reaction time may still support a mechanism claim, but showing
# them as performance metrics makes the report look more complete than the
# evidence actually is.
REPORTABLE_COMPARISON_METRICS = {
    "functionalization_degree",
    "tensile_strength",
    "elongation_at_break",
    "glass_transition_temperature",
    "tan_delta_0c",
    "tan_delta_60c",
    "payne_effect",
    "bound_rubber",
    "mooney_viscosity",
    "mixing_cure",
    "voc",
    "modulus",
    "hardness",
    "wet_grip",
    "rolling_resistance",
}

_COMPARISON_METRIC_LABELS = {
    "interfacial_mechanism": {"zh": "界面作用机理", "en": "Interfacial mechanism"},
    "bound_rubber": {"zh": "结合胶", "en": "Bound rubber"},
    "mooney_viscosity": {"zh": "门尼黏度", "en": "Mooney viscosity"},
    "mixing_cure": {"zh": "混炼与硫化性能", "en": "Mixing and cure behavior"},
    "voc": {"zh": "挥发性有机物（VOC）", "en": "Volatile organic compounds (VOC)"},
    "modulus": {"zh": "定伸应力", "en": "Modulus"},
    "hardness": {"zh": "硬度", "en": "Hardness"},
    "rolling_resistance": {"zh": "滚动阻力", "en": "Rolling resistance"},
}

CORE_COMPARISON_ROW_ORDER = (
    "interfacial_mechanism",
    "elongation_at_break",
    "tensile_strength",
    "glass_transition_temperature",
    "payne_effect",
    "tan_delta_0c",
    "tan_delta_60c",
)

# A model may synthesize mechanisms, but a named engineering outcome must be
# present in the cited evidence for every arm covered by that claim.  This
# prevents proxy promotion (for example, turning tan delta at 0 C in a
# polyurethane system into an observed tire wet-grip result) and prevents a
# one-sided Payne result from being phrased as a shared outcome.
_CLAIM_OUTCOME_CUES = {
    "payne_effect": (
        re.compile(r"\bpayne\b|佩恩", re.IGNORECASE),
        re.compile(r"\bpayne\b|佩恩", re.IGNORECASE),
    ),
    "wet_grip": (
        re.compile(r"wet[- ]?grip|wet traction|抗湿滑|湿地抓地", re.IGNORECASE),
        re.compile(r"wet[- ]?grip|wet traction|抗湿滑|湿地抓地", re.IGNORECASE),
    ),
    "rolling_resistance": (
        re.compile(r"rolling resistance|滚动阻力", re.IGNORECASE),
        re.compile(r"rolling resistance|滚动阻力", re.IGNORECASE),
    ),
    "dispersion": (
        re.compile(r"\bdispersion\b|分散", re.IGNORECASE),
        re.compile(r"\bdispersion\b|分散", re.IGNORECASE),
    ),
    "tensile_strength": (
        re.compile(r"tensile strength|拉伸强度", re.IGNORECASE),
        re.compile(r"tensile strength|拉伸强度", re.IGNORECASE),
    ),
    "elongation_at_break": (
        re.compile(r"elongation at break|断裂伸长|扯断伸长", re.IGNORECASE),
        re.compile(r"elongation at break|断裂伸长|扯断伸长", re.IGNORECASE),
    ),
    "mooney_viscosity": (
        re.compile(r"mooney viscosity|门尼黏度|门尼粘度", re.IGNORECASE),
        re.compile(r"mooney viscosity|门尼黏度|门尼粘度", re.IGNORECASE),
    ),
    "bound_rubber": (
        re.compile(r"bound rubber|结合胶", re.IGNORECASE),
        re.compile(r"bound rubber|结合胶", re.IGNORECASE),
    ),
    "voc": (
        re.compile(r"\bVOC\b|挥发性有机", re.IGNORECASE),
        re.compile(r"\bVOC\b|挥发性有机", re.IGNORECASE),
    ),
}

COMPARISON_CLAIM_SYSTEM_PROMPT = """You are the evidence-bound comparison analyst for SSBR materials.
Return JSON only.  Use only the supplied evidence IDs and evidence text.
Create bilingual Chinese and English versions of the same claims in one response.
text_zh must use Chinese prose (scientific acronyms such as SSBR/VOC are allowed),
and text_en must use English prose.  Never mix words such as "respective" into text_zh.
Do not invent numbers, magnitude, formulations, test conditions, or overall winners.
A named engineering outcome must be explicitly present in the cited evidence for
each arm to which the claim applies.  Do not promote tan delta or another proxy
to wet grip, rolling resistance, or tire performance unless the evidence itself
states that relationship.  If an outcome is evidenced for only one arm, describe
that arm separately instead of phrasing the outcome as shared by both arms.
A relative bounded inference requires qualified evidence for both comparison arms
in the same dimension.  One-sided evidence may describe only the supported arm.
The hydroxyl arm means hydroxyl-functionalized/terminated polymer or SSBR.  Never
treat silica surface hydroxyls, silanol groups, or a conventional silane reaction
with silica-OH as evidence for the hydroxyl-functionalized polymer arm.
"""


def _comparison_claim_cache_enabled() -> bool:
    return os.environ.get("RAG_COMPARISON_CLAIM_CACHE", "true").strip().lower() not in {
        "0", "false", "no", "off",
    }


def comparison_claim_cache_key(
    prompt: str,
    *,
    model: str,
    temperature: float,
) -> str:
    payload = {
        "schema_version": COMPARISON_ANALYSIS_SCHEMA_VERSION,
        "system_prompt": COMPARISON_CLAIM_SYSTEM_PROMPT,
        "prompt": str(prompt or ""),
        "model": str(model or ""),
        "temperature": float(temperature),
        "seed": os.environ.get("LLM_SEED", ""),
    }
    serialized = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def _comparison_claim_cache_path(cache_key: str) -> Path:
    return Path.home() / ".ssbr" / "comparison-claim-cache" / f"{cache_key}.json"


def load_comparison_claim_cache(cache_key: str) -> Optional[Dict[str, Any]]:
    """Load a validated claim payload shared by the zh/en worker processes."""

    if not _comparison_claim_cache_enabled():
        return None
    path = _comparison_claim_cache_path(cache_key)
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, TypeError, ValueError, json.JSONDecodeError):
        return None
    if not isinstance(payload, dict) or payload.get("schema_version") != COMPARISON_ANALYSIS_SCHEMA_VERSION:
        return None
    claims = payload.get("claims")
    return {"claims": claims} if isinstance(claims, list) else None


def store_comparison_claim_cache(cache_key: str, claims: Sequence[ComparisonClaim]) -> None:
    """Atomically persist only validated claims, never source evidence text."""

    if not _comparison_claim_cache_enabled():
        return
    path = _comparison_claim_cache_path(cache_key)
    temp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    payload = {
        "schema_version": COMPARISON_ANALYSIS_SCHEMA_VERSION,
        "claims": [claim.to_dict() for claim in claims],
    }
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temp.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        os.replace(temp, path)
    except OSError:
        try:
            temp.unlink(missing_ok=True)
        except OSError:
            pass


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, Mapping):
        return value.get(key, default)
    return getattr(value, key, default)


def _metadata(value: Any) -> Dict[str, Any]:
    raw = _get(value, "metadata", {}) or {}
    return dict(raw) if isinstance(raw, Mapping) else {}


def _values(value: Any) -> List[str]:
    if value in (None, ""):
        return []
    if isinstance(value, (list, tuple, set)):
        return [str(item).strip() for item in value if str(item).strip()]
    return [str(value).strip()]


def _pool_items(pool: Any) -> List[Any]:
    return list(_get(pool, "items", []) or [])


def comparison_pipeline_enabled() -> bool:
    """Return whether the isolated enhanced comparison path is active."""

    return os.environ.get("RAG_COMPARISON_PIPELINE", "enhanced").strip().lower() != "legacy"


def rich_comparison_matrix_enabled() -> bool:
    """Enable the comparison-only evidence-content matrix."""

    return os.environ.get("RAG_COMPARISON_RICH_MATRIX", "on").strip().lower() not in {
        "0",
        "false",
        "no",
        "off",
        "legacy",
    }


def evidence_supports_comparison_arm(text: str, entity_id: str) -> bool:
    """Confirm scheme evidence without treating query provenance as evidence.

    Hydroxyl is intentionally stricter than other schemes because silica and
    silanol surface hydroxyls are ubiquitous and do not prove that the polymer
    itself is hydroxyl-functionalized.
    """

    content = re.sub(r"\s+", " ", str(text or "")).strip()
    if not content:
        return False
    if entity_id != "functionalization:hydroxyl":
        return text_supports_entity(content, entity_id)

    lowered = content.lower()
    # Explicit polymer-functionalization expressions are sufficient by
    # themselves.  Bare ``hydroxyl`` is deliberately not an alias here.
    explicit = re.search(
        r"\b(?:ht-?ssbr|ssbr-oh)\b"
        r"|(?:hydroxyl|hydroxy|oh)[- ](?:functional(?:ized|ised)|terminated|end[- ]functional(?:ized|ised))"
        r"(?:\s+(?:ssbr|s-sbr|styrene[- ]butadiene rubber|rubber|polymer|polybutadiene))"
        r"|(?:hydroxyl|hydroxy)[- ](?:modified|grafted)\s+(?:ssbr|s-sbr|rubber|polymer)"
        r"|(?:hydroxyl|hydroxy)[- ]containing\s+(?:ssbr|s-sbr|styrene[- ]butadiene rubber|polymer)"
        r"|hydroxylated\s+(?:ssbr|s-sbr|styrene[- ]butadiene rubber|polymer)"
        r"|(?:ssbr|s-sbr|rubber|polymer)(?:\s+chain)?\s+(?:functional(?:ized|ised)|terminated|modified|grafted)\s+(?:with\s+)?(?:hydroxyl|hydroxy|oh)"
        r"|(?:ssbr|s-sbr|styrene[- ]butadiene rubber|polymer)(?:\s+chains?)?\s+(?:bearing|containing|having|with)\s+(?:terminal\s+)?hydroxyl\s+groups?"
        r"|(?:hydroxyl|hydroxy|oh)\s+groups?\s+(?:grafted|introduced|incorporated|attached)\s+(?:onto|into|to)\s+(?:ssbr|s-sbr|rubber|polymer)"
        r"|(?:羟基官能化|羟基封端|端羟基|羟基端基|羟基改性|羟基接枝|含羟基)(?:的)?(?:ssbr|s-sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)"
        r"|(?:ssbr|s-sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)(?:经|的|进行)?(?:羟基官能化|羟基封端|羟基改性|羟基接枝)",
        lowered,
        flags=re.IGNORECASE,
    )
    if explicit:
        return True

    # For less standardized prose, require the polymer subject, hydroxyl
    # group, and an attachment/functionalization action in the same local
    # paragraph.  This rejects silica-OH, silanol, and glycol hydroxyls even
    # when a rubber name happens to occur elsewhere in the chunk.
    paragraphs = re.split(r"(?:\n\s*\n|(?<=[.!?。！？])\s+)", lowered)
    hydroxyl_cue = re.compile(r"\b(?:hydroxyl|hydroxy|oh)\b|羟基", re.IGNORECASE)
    polymer_cue = re.compile(
        r"\b(?:ssbr|s-sbr|essbr|rubber|polymer|polymer chain|chain end)\b"
        r"|溶聚丁苯|丁苯橡胶|聚合物|橡胶|链端|端基",
        re.IGNORECASE,
    )
    attachment_cue = re.compile(
        r"\b(?:functionaliz(?:e|ed|es|ing|ation)|functionalis(?:e|ed|es|ing|ation)|"
        r"graft(?:ed|ing)?|introduc(?:e|ed|ing)|incorporat(?:e|ed|ing)|attach(?:ed|ing)?|"
        r"terminat(?:e|ed|ing|ion)|end[- ]functionaliz(?:e|ed|ing|ation)|modif(?:y|ied|ication))\b"
        r"|官能化|引入|接枝|封端|改性|键合到|连接到",
        re.IGNORECASE,
    )
    foreign_hydroxyl = re.compile(
        r"(?:silica|silanol|silica[- ]oh|ethylene glycol|glycol).{0,45}(?:hydroxyl|hydroxy|oh)"
        r"|(?:hydroxyl|hydroxy|oh).{0,45}(?:silica|silanol|ethylene glycol|glycol)"
        r"|\bsurface\s+(?:hydroxyl|hydroxy|oh)\b"
        r"|(?:白炭黑|二氧化硅|硅醇|乙二醇|多元醇).{0,24}羟基|羟基.{0,24}(?:白炭黑|二氧化硅|硅醇|乙二醇|多元醇)",
        re.IGNORECASE,
    )
    return any(
        hydroxyl_cue.search(paragraph)
        and polymer_cue.search(paragraph)
        and attachment_cue.search(paragraph)
        and not foreign_hydroxyl.search(paragraph)
        for paragraph in paragraphs
    )


def evidence_has_comparison_study_support(text: str, entity_id: str) -> bool:
    """Require local experimental/result context, not a related-work citation."""

    content = " ".join(str(text or "").split())
    if not content:
        return False
    passages = [
        part.strip()
        for part in re.split(r"(?<=[.!?。！？])\s+|\n+", content)
        if part.strip()
    ] or [content]
    study_cues = re.compile(
        r"\b(?:this (?:study|work)|we (?:prepare|prepared|synthesize|synthesized|investigate|investigated)|"
        r"sample|compound|composite|exhibit|show|increase|decrease|improve|tensile|elongation|"
        r"tan\s*(?:delta|δ)|payne|mooney|bound rubber|glass transition|tg|dispersion|interaction|"
        r"crosslink|property|performance|measured|observed)\b"
        r"|本研究|本文|制备|合成|样品|复合材料|结果表明|提高|降低|拉伸|伸长|门尼|"
        r"玻璃化转变|分散|相互作用|性能",
        flags=re.IGNORECASE,
    )
    prior_art = re.compile(
        r"\b(?:previously|prior (?:work|study)|has been reported|have been reported|literature)\b"
        r"|参考文献|已有研究|文献报道",
        flags=re.IGNORECASE,
    )
    citation = re.compile(r"\[(?:\d+(?:\s*[-,]\s*\d+)*)\]")
    for passage in passages:
        if not evidence_supports_comparison_arm(passage, entity_id):
            continue
        if prior_art.search(passage):
            continue
        if citation.search(passage) and not re.search(
            r"\b(?:this (?:study|work)|we)\b|本研究|本文",
            passage,
            re.IGNORECASE,
        ):
            continue
        if study_cues.search(passage):
            return True
    return False


def evidence_has_primary_comparison_study_support(text: str, entity_id: str) -> bool:
    """Confirm that the target arm is part of the paper's own study statement."""

    content = " ".join(str(text or "").split())
    if not content:
        return False
    passages = [
        part.strip()
        for part in re.split(r"(?<=[.!?。！？])\s+|\n+", content)
        if part.strip()
    ] or [content]
    primary_cue = re.compile(
        r"\b(?:this (?:study|work|paper)|we (?:prepare|prepared|synthesize|synthesized|"
        r"investigate|investigated|report|reported|measure|measured|compare|compared))\b"
        r"|本研究|本文|本论文|我们(?:制备|合成|研究|报道|测定|比较)",
        flags=re.IGNORECASE,
    )
    return any(
        primary_cue.search(passage)
        and evidence_supports_comparison_arm(passage, entity_id)
        for passage in passages
    )


def comparison_text_is_bibliography_like(text: str) -> bool:
    """Detect reference-list chunks before document-level arm propagation."""

    lowered = str(text or "").lower()
    return bool(
        re.search(r"^\s*(?:\d+\s*)?(?:references|bibliography|参考文献)\b", lowered)
        or len(re.findall(r"\[j\]", lowered, flags=re.IGNORECASE)) >= 2
        or (
            len(re.findall(r"\[\d+\]", lowered)) >= 3
            and len(re.findall(r"\b(?:vol\.?|pp?\.?|et al\.)\b", lowered)) >= 2
        )
    )


def _comparison_assignment(item: Any, scheme_ids: Sequence[str]) -> Optional[str]:
    metadata = _metadata(item)
    # Attribution must be supported by the evidence sentence/local chunk
    # itself.  Joining a document title to an unrelated extracted field can
    # manufacture a false subject + functional-group match across boundaries.
    text = str(_get(item, "evidence_text", "") or "")
    lowered_text = text.lower()
    bibliography_like = bool(
        re.search(r"^\s*(?:\d+\s*)?(?:references|bibliography|参考文献)\b", lowered_text)
        or len(re.findall(r"\[j\]", lowered_text, flags=re.IGNORECASE)) >= 2
        or (
            len(re.findall(r"\[\d+\]", lowered_text)) >= 3
            and len(re.findall(r"\b(?:vol\.?|pp?\.|et al\.)\b", lowered_text)) >= 2
        )
    )
    if bibliography_like:
        return None
    document_arm = str(metadata.get("comparison_document_arm") or "")
    local_context_ids = set(
        _values(metadata.get("comparison_local_context_entity_ids"))
    )
    all_context_ids = set(
        _values(metadata.get("comparison_local_context_all_entity_ids"))
    )
    competing_functionalizations = {
        candidate
        for candidate in all_context_ids
        if candidate.startswith("functionalization:")
        and candidate not in {document_arm, "functionalization:dual_end"}
    }
    if (
        document_arm in scheme_ids
        and metadata.get("comparison_document_assignment_basis") == "primary_study_support"
        and local_context_ids == {document_arm}
        and not competing_functionalizations
    ):
        return document_arm
    explicit_ids: List[str] = []
    for key in ("indexed_entity_ids", "source_entity_ids"):
        explicit_ids.extend(_values(metadata.get(key)))
    explicit_matches = [
        scheme_id
        for scheme_id in scheme_ids
        if any(entity_matches(candidate, scheme_id) for candidate in explicit_ids)
    ]
    if len(explicit_matches) == 1:
        candidate = explicit_matches[0]
        if candidate != "functionalization:hydroxyl" or evidence_supports_comparison_arm(text, candidate):
            return candidate

    tagged = _values(_get(item, "entity_ids", []))
    tagged_matches = [
        scheme_id
        for scheme_id in scheme_ids
        if any(entity_matches(candidate, scheme_id) for candidate in tagged)
        and evidence_supports_comparison_arm(text, scheme_id)
    ]
    if len(tagged_matches) == 1:
        return tagged_matches[0]

    text_matches = [
        scheme_id for scheme_id in scheme_ids if evidence_supports_comparison_arm(text, scheme_id)
    ]
    if len(text_matches) != 1:
        return None
    candidate = text_matches[0]
    title = str(
        metadata.get("record_title")
        or metadata.get("canonical_title")
        or metadata.get("document_title")
        or ""
    )
    title_matches = {
        scheme_id
        for scheme_id in scheme_ids
        if evidence_supports_comparison_arm(title, scheme_id)
    }
    # A paper explicitly owned by the opposite scheme may still contain a
    # genuine head-to-head passage, but an introduction/reference-list mention
    # is not enough to reassign its extracted fields to the other arm.
    if title_matches and candidate not in title_matches:
        if not evidence_has_primary_comparison_study_support(text, candidate):
            return None
    return candidate


def _normalize_doi(value: Any) -> str:
    text = str(value or "").strip().lower()
    text = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)", "", text)
    match = re.search(r"10\.\d{4,9}/\S+", text)
    return match.group(0).rstrip(".,;)") if match else ""


def _normalize_title(value: Any) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(value or "").lower()).strip()


def _meaningful_title(value: Any) -> bool:
    title = _normalize_title(value)
    return len(title) >= 20 and title not in {"untitled", "microsoft word", "document"}


def assess_comparison_source_identity(item: Any) -> tuple[str, str]:
    """Conservatively quarantine only high-confidence source identity conflicts."""

    metadata = _metadata(item)
    record_doi = _normalize_doi(metadata.get("record_doi") or metadata.get("doi"))
    pdf_doi = _normalize_doi(metadata.get("pdf_doi") or metadata.get("pdf_metadata_doi"))
    if record_doi and pdf_doi and record_doi != pdf_doi:
        return "quarantined", "doi_conflict"

    record_title = (
        metadata.get("record_title")
        or metadata.get("canonical_title")
        or metadata.get("document_title")
        or _get(item, "document_title", "")
    )
    pdf_title = metadata.get("pdf_metadata_title") or metadata.get("pdf_title")
    source_file = metadata.get("source_file") or metadata.get("source_locator") or ""
    try:
        source_title = Path(str(source_file)).stem
    except (TypeError, ValueError):
        source_title = ""
    if all(_meaningful_title(value) for value in (record_title, pdf_title, source_title)):
        pdf_source = SequenceMatcher(None, _normalize_title(pdf_title), _normalize_title(source_title)).ratio()
        record_pdf = SequenceMatcher(None, _normalize_title(record_title), _normalize_title(pdf_title)).ratio()
        if pdf_source >= 0.75 and record_pdf < 0.35:
            return "quarantined", "title_identity_conflict"
    return "unknown", "insufficient_identity_metadata"


def _canonical_metric(item: Any) -> str:
    raw = str(_get(item, "metric_name", "") or "").strip().lower()
    if not raw:
        return ""
    text = (raw + " " + str(_get(item, "condition", "") or "").lower()).replace("δ", "delta")
    if "payne" in text:
        return "payne_effect"
    if "tan" in text and "60" in text:
        return "tan_delta_60c"
    if "tan" in text and ("0" in text or "zero" in text):
        return "tan_delta_0c"
    if "tensile" in text or "拉伸强度" in text:
        return "tensile_strength"
    if "elongation" in text or "断裂伸长" in text:
        return "elongation_at_break"
    if "glass transition" in text or raw == "tg" or "玻璃化转变" in text:
        return "glass_transition_temperature"
    return re.sub(r"\s+", "_", raw)


def _reportable_metric(item: Any) -> str:
    metric = _canonical_metric(item)
    return metric if metric in REPORTABLE_COMPARISON_METRICS else ""


def _item_metric_ids(item: Any) -> List[str]:
    metadata = _metadata(item)
    metrics = [
        str(metric).strip()
        for metric in list(metadata.get("comparison_metrics", []) or [])
        if str(metric or "").strip() in REPORTABLE_COMPARISON_METRICS
    ]
    canonical = _reportable_metric(item)
    if canonical:
        metrics.append(canonical)
    return list(dict.fromkeys(metrics))


def _localized_comparison_metric(metric: str, locale: str) -> str:
    labels = _COMPARISON_METRIC_LABELS.get(str(metric or ""), {})
    return labels.get(locale) or localize_term(metric, locale, kind="metric")


def _dimensions(item: Any) -> List[str]:
    metric = _canonical_metric(item)
    if metric in {"tensile_strength", "elongation_at_break", "modulus", "hardness"}:
        return ["mechanical"]
    if metric in {"tan_delta_0c", "tan_delta_60c", "glass_transition_temperature"}:
        return ["dynamic_tire"]
    if metric in {"payne_effect", "bound_rubber", "filler"}:
        return ["dispersion_payne"]
    if metric in {"functionalization_degree", "functional_group", "styrene_content", "vinyl_content"}:
        return ["structure_synthesis"]
    if metric in {"mixing_cure", "mooney_viscosity", "time", "temperature", "voc"}:
        return ["processing_environment"]
    text = str(_get(item, "evidence_text", "") or "").lower()
    dimensions: List[str] = []
    cues = {
        "mechanism": ("hydrogen bond", "react", "coupling", "interaction", "silanol", "氢键", "反应", "界面"),
        "dispersion_payne": ("dispersion", "payne", "filler network", "分散", "填料网络"),
        "mechanical": ("tensile", "elongation", "modulus", "拉伸", "伸长", "模量"),
        "dynamic_tire": ("tan delta", "tanδ", "wet grip", "rolling resistance", "tg", "湿地", "滚动阻力"),
        "processing_environment": ("mooney", "viscosity", "processing", "voc", "门尼", "黏度", "加工"),
        "structure_synthesis": (
            "functionalization degree",
            "functional group",
            "synthesis",
            "characterization",
        ),
    }
    for dimension, aliases in cues.items():
        if any(alias in text for alias in aliases):
            dimensions.append(dimension)
    return dimensions or ["scheme_evidence"]


def _directly_comparable(left: Any, right: Any) -> bool:
    if not bool(_get(left, "numeric_evidence_eligible", False)):
        return False
    if not bool(_get(right, "numeric_evidence_eligible", False)):
        return False
    keys = ("material_system", "normalized_unit", "condition_signature")
    left_values = tuple(str(_get(left, key, "") or "").strip().lower() for key in keys)
    right_values = tuple(str(_get(right, key, "") or "").strip().lower() for key in keys)
    return all(left_values) and left_values == right_values


@dataclass
class ComparisonClaim:
    claim_id: str
    dimension: str
    claim_type: str
    scheme_ids: List[str]
    evidence_ids: List[str]
    confidence: str
    text_zh: str
    text_en: str
    conditions: str = ""
    limitations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "claim_id": self.claim_id,
            "dimension": self.dimension,
            "claim_type": self.claim_type,
            "scheme_ids": list(self.scheme_ids),
            "evidence_ids": list(self.evidence_ids),
            "confidence": self.confidence,
            "text_zh": self.text_zh,
            "text_en": self.text_en,
            "conditions": self.conditions,
            "limitations": list(self.limitations),
        }


@dataclass
class ComparisonMetricFinding:
    scheme_id: str
    metric_id: str
    evidence_status: str
    direction: str
    values: List[Dict[str, Any]]
    baseline: str
    conditions: str
    mechanism: Dict[str, str]
    evidence_ids: List[str]
    source_refs: List[str]
    confidence: str
    finding_zh: str
    finding_en: str
    applicability_zh: str
    applicability_en: str
    limitations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "scheme_id": self.scheme_id,
            "metric_id": self.metric_id,
            "evidence_status": self.evidence_status,
            "direction": self.direction,
            "values": list(self.values),
            "baseline": self.baseline,
            "conditions": self.conditions,
            "mechanism": dict(self.mechanism),
            "evidence_ids": list(self.evidence_ids),
            "source_refs": list(self.source_refs),
            "confidence": self.confidence,
            "finding_zh": self.finding_zh,
            "finding_en": self.finding_en,
            "applicability_zh": self.applicability_zh,
            "applicability_en": self.applicability_en,
            "limitations": list(self.limitations),
        }


@dataclass
class ComparisonMetricRow:
    metric_id: str
    findings_by_scheme: Dict[str, ComparisonMetricFinding]
    comparability: str
    comparison_claim_id: str
    comparison_zh: str
    comparison_en: str
    confidence: str
    limitations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        findings = {
            scheme_id: finding.to_dict()
            for scheme_id, finding in self.findings_by_scheme.items()
        }
        evidence_by_scheme = {
            scheme_id: list(finding.evidence_ids)
            for scheme_id, finding in self.findings_by_scheme.items()
        }
        # ``metric/category/evidence_by_scheme`` are retained for internal
        # backwards compatibility while the v2 contract uses the explicit names.
        return {
            "metric_id": self.metric_id,
            "metric": self.metric_id,
            "findings_by_scheme": findings,
            "comparability": self.comparability,
            "category": self.comparability,
            "comparison_claim_id": self.comparison_claim_id,
            "comparison_zh": self.comparison_zh,
            "comparison_en": self.comparison_en,
            "confidence": self.confidence,
            "limitations": list(self.limitations),
            "evidence_by_scheme": evidence_by_scheme,
        }


@dataclass
class ComparisonAnalysis:
    schema_version: str
    scheme_ids: List[str]
    scheme_labels: Dict[str, Dict[str, str]]
    coverage_by_scheme: Dict[str, Dict[str, Any]]
    metric_rows: List[Dict[str, Any]]
    dimension_rows: List[Dict[str, Any]] = field(default_factory=list)
    claims: List[ComparisonClaim] = field(default_factory=list)
    excluded_evidence_count: int = 0
    limitations: List[str] = field(default_factory=list)
    validation_issues: List[str] = field(default_factory=list)
    evidence_scheme_ids: Dict[str, str] = field(default_factory=dict, repr=False)
    evidence_dimensions: Dict[str, List[str]] = field(default_factory=dict, repr=False)
    recovery_diagnostics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "scheme_ids": list(self.scheme_ids),
            "scheme_labels": self.scheme_labels,
            "coverage_by_scheme": self.coverage_by_scheme,
            "metric_rows": self.metric_rows,
            "dimension_rows": self.dimension_rows,
            "claims": [claim.to_dict() for claim in self.claims],
            "excluded_evidence_count": self.excluded_evidence_count,
            "limitations": list(self.limitations),
            "validation_issues": list(self.validation_issues),
            "recovery_diagnostics": dict(self.recovery_diagnostics),
        }


def _source_identity(item: Any) -> str:
    return str(_get(item, "qualified_id", "") or _get(item, "evidence_id", "") or "")


def _item_metric_values(item: Any, metric: str = "") -> List[Dict[str, Any]]:
    raw = _metadata(item).get("comparison_metric_values", {}) or {}
    if not isinstance(raw, Mapping):
        return []
    selected: List[Any] = []
    if metric:
        selected = list(raw.get(metric, []) or [])
    else:
        for values in raw.values():
            selected.extend(list(values or []))
    required = ("value", "unit", "sample", "baseline", "condition", "page")
    return [
        dict(value)
        for value in selected
        if isinstance(value, Mapping)
        and all(str(value.get(key, "") or "").strip() for key in required)
    ]


def _metric_item_score(item: Any) -> tuple[int, int, float]:
    closed_numeric = int(
        bool(_item_metric_values(item))
        or (
            bool(_get(item, "numeric_evidence_eligible", False))
            and all(
                str(_get(item, key, "") or "").strip()
                for key in (
                    "value",
                    "unit",
                    "material_system",
                    "condition",
                    "control_group",
                    "page",
                )
            )
        )
    )
    metadata = _metadata(item)
    recovered = int(bool(metadata.get("comparison_recovered")))
    score_breakdown = _get(item, "score_breakdown", {}) or {}
    try:
        ranking = float(
            score_breakdown.get("final_score")
            or score_breakdown.get("ranking_score")
            or _get(item, "ranking_score", 0.0)
            or 0.0
        )
    except (TypeError, ValueError):
        ranking = 0.0
    return closed_numeric, recovered, ranking


def _select_metric_items(items: Sequence[Any], limit: int = 2) -> List[Any]:
    ordered = sorted(items, key=_metric_item_score, reverse=True)
    selected: List[Any] = []
    seen_sources: set[str] = set()
    for item in ordered:
        source = _source_identity(item)
        if source in seen_sources:
            continue
        selected.append(item)
        seen_sources.add(source)
        if len(selected) >= limit:
            return selected
    for item in ordered:
        if item in selected:
            continue
        selected.append(item)
        if len(selected) >= limit:
            break
    return selected


def _metric_direction_text(items: Sequence[Any], metric: str) -> str:
    """Return only metric-local clauses so mechanism wording cannot flip a trend."""

    aliases = {
        "elongation_at_break": r"断裂伸长率|扯断伸长率|elongation(?:\s+at\s+break)?",
        "tensile_strength": r"拉伸强度|tensile\s+strength",
        "glass_transition_temperature": r"玻璃化(?:转变)?温度|\bTg\b|glass\s+transition",
        "payne_effect": r"Payne|ΔG[′']?|delta\s*G",
        "tan_delta_0c": r"(?:tan\s*(?:δ|delta|S).*?0\s*(?:°\s*C|℃|degrees?\s*C)|0\s*(?:°\s*C|℃|degrees?\s*C).*?tan\s*(?:δ|delta|S))",
        "tan_delta_60c": r"(?:tan\s*(?:δ|delta|S).*?60\s*(?:°\s*C|℃|degrees?\s*C)|60\s*(?:°\s*C|℃|degrees?\s*C).*?tan\s*(?:δ|delta|S))",
    }
    pattern = aliases.get(metric)
    texts: List[str] = []
    for item in items:
        raw = re.sub(r"\[[\d()（）\s,，;；-]+\]", "", str(_get(item, "evidence_text", "") or ""))
        if not pattern:
            texts.append(raw)
            continue
        clauses = re.split(r"(?<=[。.!?！？])|[，,；;]", raw)
        local = [clause for clause in clauses if re.search(pattern, clause, re.I)]
        if metric in {"tan_delta_0c", "tan_delta_60c"}:
            direct = [
                clause
                for clause in local
                if re.search(
                    r"SSBR|MPL|MHL|silica|相比|随着|呈现|低于|高于|有助于|"
                    r"compared|relative|increas|decreas|lower|higher",
                    clause,
                    re.I,
                )
            ]
            if direct:
                local = direct
        texts.extend(local or [raw])
    return " ".join(texts)


def _direction_from_items(items: Sequence[Any], metric: str = "") -> str:
    text = _metric_direction_text(items, metric)
    increase = bool(
        re.search(
            r"\b(?:increase[sd]?|higher|improve[sd]?|rise[sn]?)\b|增加|增大|升高|提高|增强|改善",
            text,
            re.IGNORECASE,
        )
    )
    decrease = bool(
        re.search(
            r"\b(?:decrease[sd]?|lower|reduce[sd]?|decline[sd]?|weaken(?:ed|s)?)\b|降低|下降|减小|减弱",
            text,
            re.IGNORECASE,
        )
    )
    if increase and decrease:
        return "mixed"
    if increase:
        return "increase"
    if decrease:
        return "decrease"
    if re.search(r"\b(?:unchanged|similar|no significant change)\b|基本不变|无显著变化", text, re.I):
        return "unchanged"
    return "unknown"


def _mechanism_from_items(items: Sequence[Any], scheme_id: str) -> Dict[str, str]:
    text = " ".join(str(_get(item, "evidence_text", "") or "") for item in items)
    if re.search(r"hydrogen bond|氢键", text, re.I):
        return {
            "zh": "文献将该现象与聚合物官能团和白炭黑之间的氢键及由此增强的橡胶-填料界面作用联系起来。",
            "en": "The source relates this observation to hydrogen bonding between polymer functional groups and silica and the resulting stronger rubber-filler interface.",
        }
    if scheme_id == "functionalization:epoxy" and re.search(
        r"react|reaction|chemical bond|covalent|coupling|反应|化学键|共价|耦合", text, re.I
    ):
        return {
            "zh": "文献将该现象与环氧基参与的反应型界面耦合或更强的化学作用联系起来。",
            "en": "The source relates this observation to reactive interfacial coupling involving epoxy groups or stronger chemical interactions.",
        }
    if re.search(r"interface|interaction|dispersion|filler network|界面|相互作用|分散|填料网络", text, re.I):
        return {
            "zh": "文献将该结果与橡胶-填料界面作用、填料分散或填料网络变化联系起来。",
            "en": "The source relates the result to rubber-filler interactions, filler dispersion, or changes in the filler network.",
        }
    return {"zh": "文献未在该证据段中给出可独立验证的机理解释。", "en": "The evidence passage does not provide an independently verifiable mechanism explanation."}


def _finding_text(
    metric: str,
    scheme_label_zh: str,
    scheme_label_en: str,
    direction: str,
    has_evidence: bool,
) -> tuple[str, str]:
    metric_zh = _localized_comparison_metric(metric, "zh")
    metric_en = _localized_comparison_metric(metric, "en")
    if not has_evidence:
        return (
            f"当前未找到{scheme_label_zh}关于{metric_zh}的合格方案特异性证据。",
            f"No qualified scheme-specific evidence for {metric_en} was found for {scheme_label_en}.",
        )
    if metric == "interfacial_mechanism":
        return (
            f"文献对{scheme_label_zh}的界面作用机理提供了方案特异性支持。",
            f"The literature provides scheme-specific support for the interfacial mechanism of {scheme_label_en}.",
        )
    zh_direction = {
        "increase": "升高或增强",
        "decrease": "降低或减弱",
        "mixed": "呈条件依赖或非单调变化",
        "unchanged": "未见显著变化",
        "unknown": "已有报告，但现有证据不足以确定统一方向",
    }[direction]
    en_direction = {
        "increase": "an increasing or strengthening trend",
        "decrease": "a decreasing or weakening trend",
        "mixed": "a condition-dependent or non-monotonic response",
        "unchanged": "no significant change",
        "unknown": "reported evidence, but no single direction can be established",
    }[direction]
    return (
        f"在所引文献的实验体系和比较基准下，{scheme_label_zh}的{metric_zh}{zh_direction}。",
        f"Under the formulation, test conditions, and baseline reported by the source, {metric_en} for {scheme_label_en} shows {en_direction}.",
    )


def _build_metric_finding(
    *,
    metric: str,
    scheme_id: str,
    scheme_labels: Dict[str, Dict[str, str]],
    items: Sequence[Any],
) -> ComparisonMetricFinding:
    evidence_ids = [
        str(_get(item, "evidence_id", "") or "")
        for item in items
        if str(_get(item, "evidence_id", "") or "")
    ]
    direction = _direction_from_items(items, metric) if items else "unknown"
    values: List[Dict[str, Any]] = []
    for item in items:
        table_values = _item_metric_values(item, metric)
        if table_values:
            evidence_id = str(_get(item, "evidence_id", "") or "")
            for table_value in table_values:
                values.append(
                    {
                        **table_value,
                        "evidence_id": evidence_id,
                    }
                )
            continue
        value = str(_get(item, "value", "") or "").strip()
        unit = str(_get(item, "unit", "") or "").strip()
        sample = str(_get(item, "material_system", "") or "").strip()
        condition = str(_get(item, "condition", "") or "").strip()
        baseline = str(_get(item, "control_group", "") or "").strip()
        page = str(_get(item, "page", "") or "").strip()
        if (
            not all((value, unit, sample, condition, baseline, page))
            or not bool(_get(item, "numeric_evidence_eligible", False))
        ):
            continue
        values.append(
            {
                "value": value,
                "unit": unit,
                "sample": sample,
                "condition": condition,
                "baseline": baseline,
                "page": page,
                "evidence_id": str(_get(item, "evidence_id", "") or ""),
            }
        )
    if values:
        evidence_status = "numeric"
    elif metric == "interfacial_mechanism" and items:
        evidence_status = "mechanism"
    elif items:
        evidence_status = "qualitative"
    else:
        evidence_status = "unknown"
    baselines = list(
        dict.fromkeys(
            str(_get(item, "control_group", "") or "").strip()
            for item in items
            if str(_get(item, "control_group", "") or "").strip()
        )
    )
    conditions = list(
        dict.fromkeys(
            str(_get(item, "condition", "") or "").strip()
            for item in items
            if str(_get(item, "condition", "") or "").strip()
        )
    )
    systems = list(
        dict.fromkeys(
            str(_get(item, "material_system", "") or "").strip()
            for item in items
            if str(_get(item, "material_system", "") or "").strip()
        )
    )
    labels = scheme_labels.get(scheme_id, {"zh": scheme_id, "en": scheme_id})
    finding_zh, finding_en = _finding_text(
        metric,
        labels.get("zh", scheme_id),
        labels.get("en", scheme_id),
        direction,
        bool(items),
    )
    system_text = "、".join(systems[:3])
    system_text_en = ", ".join(systems[:3])
    applicability_zh = (
        f"适用于文献所述{system_text}体系；不同配方、官能化程度或测试条件下不能直接外推。"
        if system_text
        else "仅适用于所引文献的材料和测试条件；缺少条件信息时不得定量外推。"
    )
    applicability_en = (
        f"Applicable to the reported {system_text_en} system; do not extrapolate directly across different formulations, functionalization levels, or test conditions."
        if system_text_en
        else "Applicable only to the cited material and test conditions; do not make quantitative extrapolations when conditions are missing."
    )
    sources = {_source_identity(item) for item in items if _source_identity(item)}
    limitations = []
    if len(sources) == 1 and items:
        limitations.append("single_source")
    if not items:
        limitations.append("no_qualified_evidence")
    confidence = "medium" if items else "low"
    if values and len(sources) >= 2:
        confidence = "high"
    return ComparisonMetricFinding(
        scheme_id=scheme_id,
        metric_id=metric,
        evidence_status=evidence_status,
        direction=direction,
        values=values,
        baseline="; ".join(baselines),
        conditions="; ".join(conditions),
        mechanism=_mechanism_from_items(items, scheme_id),
        evidence_ids=evidence_ids,
        source_refs=list(evidence_ids),
        confidence=confidence,
        finding_zh=finding_zh,
        finding_en=finding_en,
        applicability_zh=applicability_zh,
        applicability_en=applicability_en,
        limitations=limitations,
    )


def _row_comparison_text(
    comparability: str,
    scheme_ids: Sequence[str],
    scheme_labels: Dict[str, Dict[str, str]],
    findings: Dict[str, ComparisonMetricFinding],
) -> tuple[str, str, List[str]]:
    if comparability == "direct":
        return (
            "两侧材料体系、单位、基准和测试条件匹配，可进行该指标的直接比较；结论仅限所列条件。",
            "The material systems, units, baselines, and test conditions match, so a direct metric-level comparison is allowed only under the listed conditions.",
            [],
        )
    if comparability == "mismatched":
        return (
            "两侧均有有效证据，但材料体系、基准或测试条件不一致；数值可分别报告，不能直接排名。",
            "Both arms have valid evidence, but the material systems, baselines, or test conditions differ; values may be reported separately but must not be ranked directly.",
            ["conditions_mismatch"],
        )
    if comparability == "one_sided":
        supported = next(
            (scheme_id for scheme_id in scheme_ids if findings[scheme_id].evidence_ids),
            scheme_ids[0],
        )
        return (
            f"当前只有{scheme_labels[supported]['zh']}具有该项合格证据；不能据此判断另一方案更差。",
            f"Only {scheme_labels[supported]['en']} currently has qualified evidence for this item; this does not show that the other scheme performs worse.",
            ["one_sided_evidence"],
        )
    return (
        "两侧均未找到该项合格证据，当前不能形成比较结论。",
        "No qualified evidence for this item was found for either arm, so no comparison conclusion can be made.",
        ["no_qualified_evidence"],
    )


def build_comparison_analysis(pool: Any, scheme_names: Iterable[str]) -> ComparisonAnalysis:
    schemes = [str(value).strip() for value in scheme_names if str(value).strip()][:2]
    scheme_ids = [resolve_scheme(value).entity_id or value for value in schemes]
    labels: Dict[str, Dict[str, str]] = {}
    for scheme_id, fallback in zip(scheme_ids, schemes):
        definition = SCHEME_BY_ID.get(scheme_id)
        labels[scheme_id] = {
            "zh": SCHEME_LABEL_ZH.get(
                scheme_id,
                definition.label_zh if definition else fallback,
            ),
            "en": definition.label_en if definition else fallback,
        }

    matched: Dict[str, List[Any]] = {scheme_id: [] for scheme_id in scheme_ids}
    excluded = 0
    evidence_scheme_ids: Dict[str, str] = {}
    evidence_dimensions: Dict[str, List[str]] = {}
    for item in deduplicate_evidence(_pool_items(pool)):
        identity_status, _reason = assess_comparison_source_identity(item)
        if identity_status == "quarantined":
            excluded += 1
            continue
        assignment = _comparison_assignment(item, scheme_ids)
        if not assignment:
            excluded += 1
            continue
        evidence_id = str(_get(item, "evidence_id", "") or "").strip()
        if not evidence_id:
            excluded += 1
            continue
        matched[assignment].append(item)
        evidence_scheme_ids[evidence_id] = assignment
        evidence_dimensions[evidence_id] = _dimensions(item)

    coverage: Dict[str, Dict[str, Any]] = {}
    for scheme_id in scheme_ids:
        items = matched[scheme_id]
        representative_evidence_ids: List[str] = []
        represented_sources: set[str] = set()
        for item in items:
            evidence_id = str(_get(item, "evidence_id", "") or "").strip()
            source_id = str(_get(item, "qualified_id", "") or evidence_id).strip()
            if not evidence_id or source_id in represented_sources:
                continue
            represented_sources.add(source_id)
            representative_evidence_ids.append(evidence_id)
        coverage[scheme_id] = {
            "evidence_count": len(items),
            "source_count": len(represented_sources),
            "metric_count": len({metric for item in items for metric in _item_metric_ids(item)}),
            "evidence_ids": [str(_get(item, "evidence_id", "")) for item in items],
            "representative_evidence_ids": representative_evidence_ids,
            "dimensions": list(
                dict.fromkeys(
                    dimension
                    for item in items
                    for dimension in _dimensions(item)
                )
            ),
        }

    discovered_metrics = {
        metric
        for side_items in matched.values()
        for item in side_items
        for metric in _item_metric_ids(item)
    }
    metrics = [*CORE_COMPARISON_ROW_ORDER]
    metrics.extend(sorted(discovered_metrics - set(metrics)))
    metric_rows: List[Dict[str, Any]] = []
    for metric in metrics:
        if metric == "interfacial_mechanism":
            by_side = {
                scheme_id: _select_metric_items(
                    [item for item in matched[scheme_id] if "mechanism" in _dimensions(item)]
                )
                for scheme_id in scheme_ids
            }
        else:
            by_side = {
                scheme_id: _select_metric_items(
                    [item for item in matched[scheme_id] if metric in _item_metric_ids(item)]
                )
                for scheme_id in scheme_ids
            }
        left = by_side[scheme_ids[0]][0] if by_side[scheme_ids[0]] else None
        right = by_side[scheme_ids[1]][0] if len(scheme_ids) > 1 and by_side[scheme_ids[1]] else None
        category = "unknown"
        confidence = "low"
        if left is not None and right is not None:
            if metric != "interfacial_mechanism" and _directly_comparable(left, right):
                category, confidence = "direct", "medium"
            else:
                category, confidence = "mismatched", "low"
        elif left is not None or right is not None:
            category = "one_sided"
        findings = {
            scheme_id: _build_metric_finding(
                metric=metric,
                scheme_id=scheme_id,
                scheme_labels=labels,
                items=by_side[scheme_id],
            )
            for scheme_id in scheme_ids
        }
        if metric != "interfacial_mechanism":
            for scheme_id, finding in findings.items():
                if not finding.evidence_ids or not finding.mechanism["en"].startswith(
                    "The evidence passage does not"
                ):
                    continue
                mechanism_items = _select_metric_items(
                    [item for item in matched[scheme_id] if "mechanism" in _dimensions(item)],
                    limit=1,
                )
                linked = _mechanism_from_items(mechanism_items, scheme_id)
                if linked["en"].startswith("The evidence passage does not"):
                    continue
                finding.mechanism = {
                    "zh": "同一实验体系的机理证据进一步表明：" + linked["zh"],
                    "en": "Mechanism evidence from the same experimental system further indicates: " + linked["en"],
                }
                finding.source_refs = list(
                    dict.fromkeys(
                        [
                            *finding.source_refs,
                            *(
                                str(_get(item, "evidence_id", "") or "")
                                for item in mechanism_items
                                if str(_get(item, "evidence_id", "") or "")
                            ),
                        ]
                    )
                )
        comparison_zh, comparison_en, row_limitations = _row_comparison_text(
            category,
            scheme_ids,
            labels,
            findings,
        )
        metric_rows.append(
            ComparisonMetricRow(
                metric_id=metric,
                findings_by_scheme=findings,
                comparability=category,
                comparison_claim_id="",
                comparison_zh=comparison_zh,
                comparison_en=comparison_en,
                confidence=confidence,
                limitations=row_limitations,
            ).to_dict()
        )

    dimension_order = (
        "mechanism",
        "structure_synthesis",
        "dispersion_payne",
        "dynamic_tire",
        "mechanical",
        "processing_environment",
        "scheme_evidence",
    )
    dimension_rows: List[Dict[str, Any]] = []
    for dimension in dimension_order:
        by_scheme = {
            scheme_id: [
                str(_get(item, "evidence_id", ""))
                for item in matched[scheme_id]
                if dimension in _dimensions(item)
            ]
            for scheme_id in scheme_ids
        }
        if not any(by_scheme.values()):
            continue
        dimension_rows.append(
            {
                "dimension": dimension,
                "coverage": (
                    "two_sided" if all(by_scheme.values()) else "one_sided"
                ),
                "evidence_by_scheme": by_scheme,
            }
        )

    limitations: List[str] = []
    for scheme_id in scheme_ids:
        if not coverage[scheme_id]["evidence_count"]:
            limitations.append(f"missing_scheme_evidence:{scheme_id}")
    if not any(row["category"] == "direct" for row in metric_rows):
        limitations.append("no_matched_head_to_head_metric")
    if excluded:
        limitations.append("comparison_evidence_excluded")

    return ComparisonAnalysis(
        schema_version=COMPARISON_ANALYSIS_SCHEMA_VERSION,
        scheme_ids=scheme_ids,
        scheme_labels=labels,
        coverage_by_scheme=coverage,
        metric_rows=metric_rows,
        dimension_rows=dimension_rows,
        excluded_evidence_count=excluded,
        limitations=limitations,
        evidence_scheme_ids=evidence_scheme_ids,
        evidence_dimensions=evidence_dimensions,
    )


def build_comparison_claim_prompt(analysis: ComparisonAnalysis, pool: Any) -> str:
    # Keep the generation context bounded, arm-balanced, dimension-diverse,
    # and source-diverse.  A larger internal evidence set is intentional: the
    # public sample list remains 5+5, while the analyst may use up to ten
    # qualified evidence items per arm.
    pool_by_id = {
        str(_get(item, "evidence_id", "") or ""): item
        for item in deduplicate_evidence(_pool_items(pool))
    }
    prompt_ids: List[str] = []
    dimension_order = (
        "mechanism",
        "structure_synthesis",
        "dispersion_payne",
        "dynamic_tire",
        "mechanical",
        "processing_environment",
        "scheme_evidence",
    )
    for scheme_id in analysis.scheme_ids:
        arm_ids = list(analysis.coverage_by_scheme[scheme_id].get("evidence_ids", []))
        selected: List[str] = []
        source_counts: Dict[str, int] = {}

        def add_evidence(evidence_id: str) -> bool:
            item = pool_by_id.get(evidence_id)
            if item is None or evidence_id in selected:
                return False
            source = str(_get(item, "qualified_id", "") or evidence_id)
            if source_counts.get(source, 0) >= 2:
                return False
            selected.append(evidence_id)
            source_counts[source] = source_counts.get(source, 0) + 1
            return True

        for dimension in dimension_order:
            for evidence_id in arm_ids:
                if dimension in analysis.evidence_dimensions.get(evidence_id, []):
                    if add_evidence(evidence_id):
                        break
        for evidence_id in arm_ids:
            add_evidence(evidence_id)
        prompt_ids.extend(selected[:10])
    usable = set(prompt_ids)
    evidence = []
    for item in deduplicate_evidence(_pool_items(pool)):
        evidence_id = str(_get(item, "evidence_id", "") or "")
        if evidence_id not in usable:
            continue
        metadata = _metadata(item)
        evidence.append(
            {
                "evidence_id": evidence_id,
                "scheme_id": analysis.evidence_scheme_ids[evidence_id],
                "dimensions": analysis.evidence_dimensions.get(evidence_id, []),
                "metric_name": _get(item, "metric_name"),
                "value": _get(item, "value"),
                "unit": _get(item, "unit"),
                "condition": _get(item, "condition"),
                "page": _get(item, "page"),
                "document_title": metadata.get("document_title") or metadata.get("title") or "",
                "evidence_text": _focused_scheme_excerpt(
                    str(_get(item, "evidence_text", "") or ""),
                    analysis.evidence_scheme_ids[evidence_id],
                ),
            }
        )
    schema = {
        "claims": [
            {
                "dimension": "mechanism",
                "claim_type": "mechanism_support or bounded_inference or scheme_specific_evidence or limitation",
                "scheme_ids": analysis.scheme_ids,
                "evidence_ids": ["ev-example"],
                "confidence": "low or medium",
                "text_zh": "Chinese claim",
                "text_en": "English claim with identical meaning",
                "conditions": "",
                "limitations": ["Evidence limitation"],
            }
        ]
    }
    shared_dimensions = [
        row["dimension"]
        for row in analysis.dimension_rows
        if row.get("coverage") == "two_sided"
    ]
    return (
        "Produce at most six useful claims. Cover both schemes symmetrically: up to two "
        "scheme-specific or mechanism claims per supported arm across distinct dimensions, then up to "
        "three bounded_inference claims for distinct shared dimensions. A bounded inference may describe "
        "a directional mechanism or engineering trade-off, but must not rank overall performance or compare "
        "numbers measured under different conditions. A named outcome such as Payne effect, dispersion, "
        "wet grip, rolling resistance, tensile strength, or Mooney viscosity must appear explicitly in the "
        "cited evidence for every arm to which the claim applies; do not promote a proxy metric into a tire "
        "performance result. Do not repeat the evidence table. "
        "Put every user-visible applicability boundary into both "
        "text_zh and text_en; leave conditions empty unless it is a language-neutral formula or code. "
        "Return exactly one JSON object matching this shape:\n"
        + json.dumps(schema, ensure_ascii=False)
        + "\n\nComparison contract:\n"
        + json.dumps(
            {
                "scheme_ids": analysis.scheme_ids,
                "coverage_by_scheme": analysis.coverage_by_scheme,
                "metric_rows": analysis.metric_rows,
                "dimension_rows": analysis.dimension_rows,
                "shared_dimensions": shared_dimensions,
                "limitations": analysis.limitations,
            },
            ensure_ascii=False,
        )
        + "\n\nQualified evidence:\n"
        + json.dumps(evidence, ensure_ascii=False)
    )


def _focused_scheme_excerpt(text: str, scheme_id: str, max_chars: int = 700) -> str:
    """Return a local scheme-confirming passage instead of a mixed full page."""

    content = re.sub(r"\s+", " ", str(text or "")).strip()
    if not content:
        return ""
    sentences = [part.strip() for part in re.split(r"(?<=[.!?。！？])\s+", content) if part.strip()]
    candidates: List[str] = []
    for index, sentence in enumerate(sentences):
        for start, end in ((index, index + 1), (max(0, index - 1), min(len(sentences), index + 2))):
            passage = " ".join(sentences[start:end])
            if evidence_supports_comparison_arm(passage, scheme_id):
                candidates.append(passage)
    if candidates:
        # Prefer the shortest self-contained confirming passage so unrelated
        # surface chemistry from the same page does not enter the model prompt.
        content = min(candidates, key=len)
    return content[:max_chars].rstrip()


def parse_comparison_claim_payload(raw_text: str) -> Dict[str, Any]:
    text = str(raw_text or "").strip()
    if not text:
        return {"claims": []}
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.DOTALL | re.IGNORECASE)
    candidate = fenced.group(1) if fenced else text
    if not fenced:
        start, end = candidate.find("{"), candidate.rfind("}")
        candidate = candidate[start : end + 1] if start >= 0 and end > start else candidate
    try:
        payload = json.loads(candidate)
    except (TypeError, ValueError, json.JSONDecodeError):
        return {"claims": []}
    return payload if isinstance(payload, dict) else {"claims": []}


def _numbers(text: str) -> set[str]:
    return set(re.findall(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?", str(text or "")))


def validate_comparison_claims(
    payload: Mapping[str, Any],
    analysis: ComparisonAnalysis,
    pool: Any,
) -> List[ComparisonClaim]:
    """Validate LLM-proposed claims against scheme, evidence, and numeric boundaries."""

    analysis.validation_issues.clear()
    evidence_by_id = {
        str(_get(item, "evidence_id", "") or ""): item for item in _pool_items(pool)
    }
    raw_claims = payload.get("claims", []) if isinstance(payload, Mapping) else []
    if not isinstance(raw_claims, list):
        analysis.validation_issues.append("claims_not_a_list")
        return []

    accepted: List[ComparisonClaim] = []
    forbidden = re.compile(
        r"overall\s+(?:better|best|superior)|best\s+scheme|globally\s+superior"
        r"|总体更优|整体更优|全面优于|最佳方案",
        flags=re.IGNORECASE,
    )
    for index, raw in enumerate(raw_claims, 1):
        if not isinstance(raw, Mapping):
            analysis.validation_issues.append(f"claim_{index}:not_an_object")
            continue
        claim_type = str(raw.get("claim_type") or "")
        dimension = str(raw.get("dimension") or "").strip()
        scheme_ids = list(dict.fromkeys(_values(raw.get("scheme_ids"))))
        evidence_ids = list(dict.fromkeys(_values(raw.get("evidence_ids"))))
        confidence = str(raw.get("confidence") or "low").lower()
        text_zh = str(raw.get("text_zh") or "").strip()
        text_en = str(raw.get("text_en") or "").strip()
        text_zh = re.sub(r"\brespectively\b", "分别", text_zh, flags=re.IGNORECASE)
        text_zh = re.sub(r"\brespective\b", "相应的", text_zh, flags=re.IGNORECASE)
        if claim_type not in MODEL_CLAIM_TYPES:
            analysis.validation_issues.append(f"claim_{index}:blocked_claim_type")
            continue
        if confidence not in VALID_CONFIDENCE:
            analysis.validation_issues.append(f"claim_{index}:invalid_confidence")
            continue
        if not text_zh or not text_en:
            analysis.validation_issues.append(f"claim_{index}:missing_bilingual_text")
            continue
        if re.search(r"[\u4e00-\u9fff]", text_en) or re.search(
            r"\b(?:the|and|respectively|respective|therefore|however|whereas|because)\b",
            text_zh,
            flags=re.IGNORECASE,
        ):
            analysis.validation_issues.append(f"claim_{index}:mixed_language_text")
            continue
        if forbidden.search(text_zh) or forbidden.search(text_en):
            analysis.validation_issues.append(f"claim_{index}:global_superiority")
            continue
        if any(scheme_id not in analysis.scheme_ids for scheme_id in scheme_ids):
            analysis.validation_issues.append(f"claim_{index}:unknown_scheme")
            continue
        if (
            "functionalization:hydroxyl" in scheme_ids
            and not evidence_supports_comparison_arm(
                f"{text_zh}\n{text_en}",
                "functionalization:hydroxyl",
            )
        ):
            analysis.validation_issues.append(
                f"claim_{index}:hydroxyl_polymer_subject_missing"
            )
            continue
        if not evidence_ids or any(evidence_id not in analysis.evidence_scheme_ids for evidence_id in evidence_ids):
            analysis.validation_issues.append(f"claim_{index}:unknown_or_unqualified_evidence")
            continue
        evidence_schemes = {analysis.evidence_scheme_ids[evidence_id] for evidence_id in evidence_ids}
        if not evidence_schemes.issubset(set(scheme_ids)):
            analysis.validation_issues.append(f"claim_{index}:evidence_scheme_mismatch")
            continue
        if claim_type in {"scheme_specific_evidence", "mechanism_support"} and evidence_schemes != set(scheme_ids):
            analysis.validation_issues.append(f"claim_{index}:scheme_specific_arm_mismatch")
            continue
        text_mentioned_schemes = {
            scheme_id
            for scheme_id in analysis.scheme_ids
            if evidence_supports_comparison_arm(f"{text_zh}\n{text_en}", scheme_id)
        }
        if not text_mentioned_schemes.issubset(set(scheme_ids)):
            analysis.validation_issues.append(f"claim_{index}:unscoped_other_arm")
            continue
        if claim_type == "bounded_inference":
            if set(scheme_ids) != set(analysis.scheme_ids) or evidence_schemes != set(analysis.scheme_ids):
                analysis.validation_issues.append(f"claim_{index}:bounded_inference_requires_both_arms")
                continue
            dimensions_by_scheme: Dict[str, set[str]] = {
                scheme_id: set() for scheme_id in analysis.scheme_ids
            }
            for evidence_id in evidence_ids:
                dimensions_by_scheme[analysis.evidence_scheme_ids[evidence_id]].update(
                    analysis.evidence_dimensions[evidence_id]
                )
            shared_dimensions = set.intersection(*dimensions_by_scheme.values())
            if not dimension or dimension not in shared_dimensions:
                analysis.validation_issues.append(f"claim_{index}:no_shared_dimension")
                continue
            if confidence == "high":
                analysis.validation_issues.append(f"claim_{index}:bounded_inference_confidence_too_high")
                continue
        evidence_text = " ".join(
            " ".join(
                str(value or "")
                for value in (
                    _get(evidence_by_id[evidence_id], "evidence_text", ""),
                    _get(evidence_by_id[evidence_id], "value", ""),
                    _get(evidence_by_id[evidence_id], "unit", ""),
                    _get(evidence_by_id[evidence_id], "condition", ""),
                    json.dumps(
                        _item_metric_values(evidence_by_id[evidence_id]),
                        ensure_ascii=False,
                        sort_keys=True,
                    ),
                )
            )
            for evidence_id in evidence_ids
        )
        combined_claim_text = f"{text_zh}\n{text_en}"
        unsupported_outcome = ""
        for outcome, (claim_pattern, evidence_pattern) in _CLAIM_OUTCOME_CUES.items():
            if not claim_pattern.search(combined_claim_text):
                continue
            for scheme_id in scheme_ids:
                arm_evidence_text = " ".join(
                    str(_get(evidence_by_id[evidence_id], "evidence_text", "") or "")
                    for evidence_id in evidence_ids
                    if analysis.evidence_scheme_ids[evidence_id] == scheme_id
                )
                if not evidence_pattern.search(arm_evidence_text):
                    unsupported_outcome = outcome
                    break
            if unsupported_outcome:
                break
        if unsupported_outcome:
            analysis.validation_issues.append(
                f"claim_{index}:unsupported_outcome:{unsupported_outcome}"
            )
            continue
        if (_numbers(text_zh) | _numbers(text_en)) - _numbers(evidence_text):
            analysis.validation_issues.append(f"claim_{index}:unsupported_number")
            continue
        accepted.append(
            ComparisonClaim(
                claim_id=f"cmp-claim-{len(accepted) + 1}",
                dimension=dimension or "scheme_evidence",
                claim_type=claim_type,
                scheme_ids=scheme_ids,
                evidence_ids=evidence_ids,
                confidence=confidence,
                text_zh=text_zh,
                text_en=text_en,
                conditions=str(raw.get("conditions") or "").strip(),
                limitations=_values(raw.get("limitations")),
            )
        )
    return accepted


def _label(analysis: ComparisonAnalysis, scheme_id: str, locale: str) -> str:
    return analysis.scheme_labels.get(scheme_id, {}).get(locale, scheme_id)


def _localized_limitation(code: str, analysis: ComparisonAnalysis, locale: str) -> str:
    if code.startswith("missing_scheme_evidence:"):
        scheme_id = code.split(":", 1)[1]
        return (
            f"尚未找到{_label(analysis, scheme_id, locale)}的合格方案特异性证据。"
            if locale == "zh"
            else f"No qualified scheme-specific evidence was found for {_label(analysis, scheme_id, locale)}."
        )
    labels = {
        "no_matched_head_to_head_metric": {
            "zh": "目前没有材料体系、指标、单位和测试条件同时匹配的成对数据，不能判定总体优胜方。",
            "en": "No paired data currently match material system, metric, unit, and test conditions, so no overall winner can be declared.",
        },
        "comparison_evidence_excluded": {
            "zh": "部分证据因方案归属不唯一或来源身份信息冲突而未用于结论。",
            "en": "Some evidence was excluded because scheme attribution was ambiguous or source identity metadata conflicted.",
        },
    }
    return labels.get(code, {}).get(locale, code)


def _render_legacy_comparison_analysis(analysis: ComparisonAnalysis, locale: str = "zh") -> str:
    locale = "en" if str(locale).lower().startswith("en") else "zh"
    legacy_metric_rows = [
        row
        for row in analysis.metric_rows
        if any((row.get("evidence_by_scheme", {}) or {}).values())
    ]
    if locale == "zh":
        lines = ["### 结论摘要与主要权衡"]
        coverage = "；".join(
            f"{_label(analysis, scheme_id, locale)}：{analysis.coverage_by_scheme[scheme_id]['evidence_count']}条证据/"
            f"{analysis.coverage_by_scheme[scheme_id]['source_count']}个来源"
            for scheme_id in analysis.scheme_ids
        )
        lines.append(f"- **证据覆盖：** {coverage}。")
        direct = sum(row.get("category") == "direct" for row in legacy_metric_rows)
        lines.append(
            f"- **总体判断：** 当前有{direct}个指标满足直接比较条件；其余内容仅作方案特异性证据或审慎外推，不能据此宣布整体优胜方。"
        )
    else:
        lines = ["### Decision Summary and Main Trade-offs"]
        coverage = "; ".join(
            f"{_label(analysis, scheme_id, locale)}: {analysis.coverage_by_scheme[scheme_id]['evidence_count']} evidence items/"
            f"{analysis.coverage_by_scheme[scheme_id]['source_count']} sources"
            for scheme_id in analysis.scheme_ids
        )
        lines.append(f"- **Evidence coverage:** {coverage}.")
        direct = sum(row.get("category") == "direct" for row in legacy_metric_rows)
        lines.append(
            f"- **Overall finding:** {direct} metric(s) currently satisfy direct-comparison requirements; all other statements are scheme-specific evidence or bounded inference and do not establish an overall winner."
        )

    direct_rows = [row for row in legacy_metric_rows if row.get("category") == "direct"]
    if direct_rows:
        lines.extend(["", "### 可直接比较的指标" if locale == "zh" else "### Directly Comparable Metrics"])
        for row in direct_rows:
            metric = localize_term(row.get("metric", ""), locale, kind="metric")
            citations = " ".join(
                f"[{evidence_id}]"
                for scheme_id in analysis.scheme_ids
                for evidence_id in row.get("evidence_by_scheme", {}).get(scheme_id, [])[:1]
            )
            lines.append(
                (f"- **{metric}：** 条件匹配，可进行指标级比较。 {citations}" if locale == "zh" else
                 f"- **{metric}:** Conditions match for a metric-level comparison. {citations}").rstrip()
            )

    # Keep scheme coverage visible independently of model generation.  These
    # citations are selected from the already-qualified, arm-owned evidence
    # IDs, so a failed LLM call still produces a useful traceable report.
    if any(analysis.coverage_by_scheme[scheme_id].get("evidence_ids") for scheme_id in analysis.scheme_ids):
        lines.extend(["", "### 双方案分别获得的文献支持" if locale == "zh" else "### Literature Support by Scheme"])
        for scheme_id in analysis.scheme_ids:
            coverage = analysis.coverage_by_scheme[scheme_id]
            representative_ids = coverage.get("representative_evidence_ids") or coverage.get("evidence_ids", [])
            citations = " ".join(f"[{evidence_id}]" for evidence_id in representative_ids[:2])
            label = _label(analysis, scheme_id, locale)
            if locale == "zh":
                lines.append(
                    f"- **{label}：** {coverage.get('evidence_count', 0)}条合格证据，"
                    f"来自{coverage.get('source_count', 0)}个不同来源。 {citations}".rstrip()
                )
            else:
                lines.append(
                    f"- **{label}:** {coverage.get('evidence_count', 0)} qualified evidence items from "
                    f"{coverage.get('source_count', 0)} distinct sources. {citations}".rstrip()
                )

    # Dimension rows are a deterministic fallback when model generation fails.
    # Validated claims already cite these same evidence IDs, so printing both
    # would duplicate references without adding information.
    if analysis.dimension_rows and not analysis.claims:
        dimension_labels = {
            "mechanism": {"zh": "界面作用机理", "en": "Interfacial mechanism"},
            "structure_synthesis": {"zh": "结构与官能化", "en": "Structure and functionalization"},
            "dispersion_payne": {"zh": "填料分散与Payne效应", "en": "Filler dispersion and Payne effect"},
            "dynamic_tire": {"zh": "动态轮胎性能", "en": "Dynamic tire performance"},
            "mechanical": {"zh": "力学性能", "en": "Mechanical performance"},
            "processing_environment": {"zh": "加工与环境", "en": "Processing and environment"},
            "scheme_evidence": {"zh": "方案特异证据", "en": "Scheme-specific evidence"},
        }
        for scheme_id in analysis.scheme_ids:
            for row in analysis.dimension_rows:
                evidence_ids = row.get("evidence_by_scheme", {}).get(scheme_id, [])
                if not evidence_ids:
                    continue
                dimension = str(row.get("dimension") or "scheme_evidence")
                dimension_label = dimension_labels.get(dimension, {}).get(locale, dimension)
                citations = " ".join(f"[{evidence_id}]" for evidence_id in evidence_ids[:3])
                label = _label(analysis, scheme_id, locale)
                lines.append(f"  - **{label} — {dimension_label}:** {citations}")

    if analysis.claims:
        lines.extend(["", "### 机理解释与审慎外推" if locale == "zh" else "### Mechanism Interpretation and Bounded Inference"])
        for claim in analysis.claims:
            text = claim.text_zh if locale == "zh" else claim.text_en
            confidence = {"low": "低", "medium": "中", "high": "高"}.get(claim.confidence, claim.confidence) if locale == "zh" else claim.confidence.title()
            citations = " ".join(f"[{evidence_id}]" for evidence_id in claim.evidence_ids)
            kind = (
                "审慎外推" if claim.claim_type == "bounded_inference" else "文献支持"
            ) if locale == "zh" else (
                "Bounded Inference" if claim.claim_type == "bounded_inference" else "Evidence Support"
            )
            lines.append(
                (f"- **{kind}（{confidence}）：** {text} {citations}" if locale == "zh" else
                 f"- **{kind} ({confidence}):** {text} {citations}").rstrip()
            )
            condition_has_zh = bool(re.search(r"[\u4e00-\u9fff]", claim.conditions))
            condition_matches_locale = condition_has_zh if locale == "zh" else not condition_has_zh
            if claim.conditions and condition_matches_locale:
                lines.append(
                    f"  - 适用边界：{claim.conditions}"
                    if locale == "zh"
                    else f"  - Applicability: {claim.conditions}"
                )

    if analysis.limitations:
        lines.extend(["", "### 证据边界与下一步" if locale == "zh" else "### Evidence Boundaries and Next Step"])
        for code in analysis.limitations:
            lines.append(f"- {_localized_limitation(code, analysis, locale)}")
        lines.append(
            "- 建议在相同SSBR/填料配方和统一测试条件下补测共同性能指标，再进行定量排序。"
            if locale == "zh"
            else "- Measure shared performance metrics in the same SSBR/filler formulation under matched test conditions before quantitative ranking."
        )

    if legacy_metric_rows:
        lines.extend(["", "### 证据分级对比" if locale == "zh" else "### Evidence-Graded Comparison"])
        left_id, right_id = analysis.scheme_ids[:2]
        left_label, right_label = _label(analysis, left_id, locale), _label(analysis, right_id, locale)
        headers = (
            ["指标", left_label, right_label, "可比性"]
            if locale == "zh"
            else ["Metric", left_label, right_label, "Comparability"]
        )
        lines.extend([
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join(["---"] * 4) + " |",
        ])
        category_labels = {
            "direct": {"zh": "直接可比", "en": "Direct"},
            "mismatched": {"zh": "条件不一致", "en": "Conditions differ"},
            "one_sided": {"zh": "单侧证据", "en": "One-sided"},
        }
        for row in legacy_metric_rows:
            metric = _localized_comparison_metric(row.get("metric", ""), locale)
            by_scheme = row.get("evidence_by_scheme", {})
            cells = []
            for scheme_id in (left_id, right_id):
                ids = by_scheme.get(scheme_id, [])
                cells.append(" ".join(f"[{evidence_id}]" for evidence_id in ids[:2]) or "—")
            category = category_labels.get(row.get("category"), {}).get(locale, "—")
            lines.append(f"| {metric} | {cells[0]} | {cells[1]} | {category} |")

        lines.extend([
            "",
            (
                "**判读原则：** 证据数量不等于性能优势；仅当材料体系、指标、单位和测试条件均匹配时，才允许直接排序。"
                if locale == "zh"
                else "**Interpretation rule:** Evidence volume does not imply better performance; direct ranking requires matched material system, metric, unit, and test conditions."
            ),
        ])
    return "\n".join(lines)


def _table_text(value: Any) -> str:
    return (
        str(value or "")
        .replace("\r", " ")
        .replace("\n", "<br>")
        .replace("|", r"\|")
        .strip()
    )


def _claim_for_finding(
    analysis: ComparisonAnalysis,
    finding: Mapping[str, Any],
    scheme_id: str,
    used_claim_ids: set[str],
) -> Optional[ComparisonClaim]:
    evidence_ids = set(finding.get("evidence_ids", []) or [])
    if not evidence_ids:
        return None
    for claim in analysis.claims:
        if claim.claim_id in used_claim_ids or scheme_id not in claim.scheme_ids:
            continue
        cited = set(claim.evidence_ids)
        if cited and cited.issubset(evidence_ids):
            return claim
    return None


def _localized_condition(value: Any, locale: str) -> str:
    raw = str(value or "").strip()
    labels = {
        "same_document_experimental_series": {
            "zh": "同一文献、同一实验章节和同一样品系列",
            "en": "Same document, experimental section, and sample series",
        },
    }
    return labels.get(raw, {}).get(locale, raw)


def _finding_cell(
    analysis: ComparisonAnalysis,
    finding: Mapping[str, Any],
    scheme_id: str,
    locale: str,
    used_claim_ids: set[str],
) -> str:
    zh = locale == "zh"
    finding_text = finding.get("finding_zh" if zh else "finding_en", "")
    mechanism = (finding.get("mechanism") or {}).get(locale, "")
    applicability = finding.get("applicability_zh" if zh else "applicability_en", "")
    values = list(finding.get("values", []) or [])
    if values:
        value_parts: List[str] = []
        for value in values:
            unit = str(value.get("unit", "") or "")
            if zh and unit.casefold() == "dimensionless":
                unit = "无量纲"
            measurement = f"{value.get('value', '')} {unit}".strip()
            value_condition = value.get("condition_zh" if zh else "condition_en") or value.get(
                "condition", ""
            )
            qualifiers = [
                value.get("sample", ""),
                (f"基准：{value.get('baseline')}" if zh else f"baseline: {value.get('baseline')}")
                if value.get("baseline") else "",
                value_condition,
                value.get("page", ""),
            ]
            qualifiers = [str(part).strip() for part in qualifiers if str(part).strip()]
            value_parts.append(
                f"{measurement}" + (f"（{'；'.join(qualifiers)}）" if zh and qualifiers else
                                     f" ({'; '.join(qualifiers)})" if qualifiers else "")
            )
        data_text = "；".join(value_parts) if zh else "; ".join(value_parts)
    else:
        data_text = (
            "未形成‘样品—指标—数值—单位—基准—条件’闭合记录；仅报告经验证的定性趋势。"
            if zh else
            "No closed sample–metric–value–unit–baseline–condition record was available; only the verified qualitative trend is reported."
        )

    condition_parts = [
        _localized_condition(finding.get("conditions", ""), locale),
        (("比较基准：" if zh else "Comparison baseline: ") + str(finding.get("baseline", "") or "").strip())
        if finding.get("baseline") else "",
        str(applicability or "").strip(),
    ]
    condition_text = "；".join(part for part in condition_parts if part) if zh else "; ".join(
        part for part in condition_parts if part
    )
    status_labels = {
        "numeric": {"zh": "数值证据", "en": "Numeric evidence"},
        "qualitative": {"zh": "定性趋势", "en": "Qualitative trend"},
        "mechanism": {"zh": "机理支持", "en": "Mechanism support"},
        "unknown": {"zh": "未知", "en": "Unknown"},
    }
    confidence_labels = {
        "low": {"zh": "低", "en": "Low"},
        "medium": {"zh": "中", "en": "Medium"},
        "high": {"zh": "高", "en": "High"},
    }
    status = status_labels.get(str(finding.get("evidence_status", "unknown")), status_labels["unknown"])[locale]
    confidence = confidence_labels.get(str(finding.get("confidence", "low")), confidence_labels["low"])[locale]
    evidence_ids = list(dict.fromkeys(finding.get("source_refs", []) or finding.get("evidence_ids", []) or []))
    sources = " ".join(f"[{evidence_id}]" for evidence_id in evidence_ids)
    if not sources:
        sources = "当前无合格来源" if zh else "No qualified source currently available"

    colon = "：" if zh else ":"
    separator = "；" if zh else "; "
    lines = [
        f"**{'结论' if zh else 'Finding'}{colon}** {_table_text(finding_text)}",
        f"**{'数据' if zh else 'Data'}{colon}** {_table_text(data_text)}",
        f"**{'机理' if zh else 'Mechanism'}{colon}** {_table_text(mechanism)}",
        f"**{'条件' if zh else 'Conditions'}{colon}** {_table_text(condition_text)}",
        f"**{'证据' if zh else 'Evidence'}{colon}** {status}{separator}{'置信度' if zh else 'Confidence'}{colon}{confidence}",
        f"**{'来源' if zh else 'Source'}{colon}** {sources}",
    ]
    claim = _claim_for_finding(analysis, finding, scheme_id, used_claim_ids)
    if claim is not None:
        used_claim_ids.add(claim.claim_id)
        claim_text = claim.text_zh if zh else claim.text_en
        claim_sources = " ".join(f"[{evidence_id}]" for evidence_id in claim.evidence_ids)
        lines.insert(
            1,
            f"**{'经验证分析' if zh else 'Validated analysis'}{colon}** {_table_text(claim_text)} {claim_sources}".rstrip(),
        )
    return "<br>".join(lines)


def _row_claim(
    analysis: ComparisonAnalysis,
    row: Mapping[str, Any],
    used_claim_ids: set[str],
) -> Optional[ComparisonClaim]:
    row_ids = {
        evidence_id
        for ids in (row.get("evidence_by_scheme", {}) or {}).values()
        for evidence_id in (ids or [])
    }
    if not row_ids:
        return None
    required_schemes = set(analysis.scheme_ids)
    for claim in analysis.claims:
        if claim.claim_id in used_claim_ids:
            continue
        if claim.claim_type not in {"direct_comparison", "bounded_inference"}:
            continue
        if set(claim.scheme_ids) != required_schemes:
            continue
        cited = set(claim.evidence_ids)
        if cited and cited.issubset(row_ids):
            return claim
    return None


def _render_rich_comparison_analysis(analysis: ComparisonAnalysis, locale: str) -> str:
    zh = locale == "zh"
    lines = ["### 结论摘要与主要权衡" if zh else "### Decision Summary and Main Trade-offs"]
    coverage_parts = []
    for scheme_id in analysis.scheme_ids:
        coverage = analysis.coverage_by_scheme.get(scheme_id, {})
        if zh:
            coverage_parts.append(
                f"{_label(analysis, scheme_id, locale)}：{coverage.get('evidence_count', 0)}条证据/"
                f"{coverage.get('source_count', 0)}个来源"
            )
        else:
            coverage_parts.append(
                f"{_label(analysis, scheme_id, locale)}: {coverage.get('evidence_count', 0)} evidence items/"
                f"{coverage.get('source_count', 0)} sources"
            )
    lines.append(
        f"- **{'证据覆盖：' if zh else 'Evidence coverage:'}** " + ("；" if zh else "; ").join(coverage_parts) + ("。" if zh else ".")
    )
    direct_count = sum(row.get("comparability") == "direct" for row in analysis.metric_rows)
    lines.append(
        (f"- **总体判断：** 当前有{direct_count}个指标满足直接比较条件；单侧或条件不一致的有效证据仍完整显示，但不据此宣布总体优胜方。"
         if zh else
         f"- **Overall finding:** {direct_count} metric(s) satisfy direct-comparison requirements. Valid one-sided or condition-mismatched evidence is still shown in full, but it does not establish an overall winner.")
    )

    if any(analysis.coverage_by_scheme.get(scheme_id, {}).get("evidence_ids") for scheme_id in analysis.scheme_ids):
        lines.extend(["", "### 双方案分别获得的文献支持" if zh else "### Literature Support by Scheme"])
        for scheme_id in analysis.scheme_ids:
            coverage = analysis.coverage_by_scheme.get(scheme_id, {})
            representative = coverage.get("representative_evidence_ids") or coverage.get("evidence_ids", [])
            citations = " ".join(f"[{evidence_id}]" for evidence_id in representative[:3])
            if zh:
                lines.append(
                    f"- **{_label(analysis, scheme_id, locale)}：** {coverage.get('evidence_count', 0)}条合格证据，"
                    f"来自{coverage.get('source_count', 0)}个不同来源。 {citations}".rstrip()
                )
            else:
                lines.append(
                    f"- **{_label(analysis, scheme_id, locale)}:** {coverage.get('evidence_count', 0)} qualified evidence items from "
                    f"{coverage.get('source_count', 0)} distinct sources. {citations}".rstrip()
                )

    lines.extend(["", "### 证据分级对比" if zh else "### Evidence-Graded Comparison"])
    left_id, right_id = analysis.scheme_ids[:2]
    headers = (
        ["指标", _label(analysis, left_id, locale) + "文献结论", _label(analysis, right_id, locale) + "文献结论", "对比结论与可比性"]
        if zh else
        ["Metric", _label(analysis, left_id, locale) + " Literature Finding", _label(analysis, right_id, locale) + " Literature Finding", "Comparison and Comparability"]
    )
    lines.extend(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * 4) + " |"])
    used_claim_ids: set[str] = set()
    comparability_labels = {
        "direct": {"zh": "直接可比", "en": "Directly comparable"},
        "mismatched": {"zh": "条件不一致，不能直接排名", "en": "Conditions differ; no direct ranking"},
        "one_sided": {"zh": "单侧证据，不能推断另一侧更差", "en": "One-sided evidence; the other arm cannot be inferred to be worse"},
        "unknown": {"zh": "未知", "en": "Unknown"},
    }
    for row in analysis.metric_rows:
        metric_id = str(row.get("metric_id") or row.get("metric") or "")
        findings = row.get("findings_by_scheme", {}) or {}
        left_cell = _finding_cell(analysis, findings.get(left_id, {}), left_id, locale, used_claim_ids)
        right_cell = _finding_cell(analysis, findings.get(right_id, {}), right_id, locale, used_claim_ids)
        comparability = str(row.get("comparability") or row.get("category") or "unknown")
        label = comparability_labels.get(comparability, comparability_labels["unknown"])[locale]
        comparison = row.get("comparison_zh" if zh else "comparison_en", "")
        comparison_parts = [f"**{'可比性：' if zh else 'Comparability:'}** {label}", _table_text(comparison)]
        claim = _row_claim(analysis, row, used_claim_ids)
        if claim is not None:
            used_claim_ids.add(claim.claim_id)
            claim_text = claim.text_zh if zh else claim.text_en
            citations = " ".join(f"[{evidence_id}]" for evidence_id in claim.evidence_ids)
            claim_label = (
                "审慎外推" if zh and claim.claim_type == "bounded_inference" else
                "经验证对比" if zh else
                "Bounded Inference" if claim.claim_type == "bounded_inference" else
                "Validated comparison"
            )
            comparison_parts.append(
                f"**{claim_label}{'：' if zh else ':'}** {_table_text(claim_text)} {citations}".rstrip()
            )
        lines.append(
            "| " + " | ".join(
                [
                    _table_text(_localized_comparison_metric(metric_id, locale)),
                    left_cell,
                    right_cell,
                    "<br>".join(comparison_parts),
                ]
            ) + " |"
        )

    remaining_claims = [claim for claim in analysis.claims if claim.claim_id not in used_claim_ids]
    if remaining_claims:
        lines.extend(["", "### 机理解释与审慎外推" if zh else "### Mechanism Interpretation and Bounded Inference"])
        for claim in remaining_claims:
            text = claim.text_zh if zh else claim.text_en
            confidence = {"low": "低", "medium": "中", "high": "高"}.get(claim.confidence, claim.confidence) if zh else claim.confidence.title()
            citations = " ".join(f"[{evidence_id}]" for evidence_id in claim.evidence_ids)
            lines.append(
                (f"- **{'审慎外推' if claim.claim_type == 'bounded_inference' else '文献支持'}（{confidence}）：** {text} {citations}"
                 if zh else
                 f"- **{'Bounded Inference' if claim.claim_type == 'bounded_inference' else 'Evidence Support'} ({confidence}):** {text} {citations}").rstrip()
            )

    if analysis.limitations:
        lines.extend(["", "### 证据边界与下一步" if zh else "### Evidence Boundaries and Next Step"])
        for code in analysis.limitations:
            lines.append(f"- {_localized_limitation(code, analysis, locale)}")
        lines.append(
            "- 建议在相同SSBR/白炭黑配方、官能化程度和统一测试条件下补测共同指标，再进行定量排序。"
            if zh else
            "- Measure shared metrics in the same SSBR/silica formulation, functionalization range, and test conditions before quantitative ranking."
        )

    lines.extend([
        "",
        ("**判读原则：** 条件不一致时仍显示两侧有效事实，但不得直接相减或排名；证据数量也不等于性能优势。"
         if zh else
         "**Interpretation rule:** Valid facts from both arms remain visible when conditions differ, but they must not be subtracted or ranked directly; evidence volume also does not imply performance superiority."),
    ])
    return "\n".join(lines)


def render_comparison_analysis(analysis: ComparisonAnalysis, locale: str = "zh") -> str:
    locale = "en" if str(locale).lower().startswith("en") else "zh"
    if not rich_comparison_matrix_enabled():
        return _render_legacy_comparison_analysis(analysis, locale=locale)
    return _render_rich_comparison_analysis(analysis, locale=locale)
