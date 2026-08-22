"""Constrained user-query rewriting for SSBR RAG retrieval.

The rewriter is intentionally conservative: LLM output is treated as untrusted
until it passes drift checks that preserve explicit user constraints.
"""

from __future__ import annotations

import json
import os
import re
import time
from collections import OrderedDict
from dataclasses import asdict, dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

from .env import get_bool, get_int, load_project_env
from .llm_client import LLMConfig, UnifiedLLMClient
from rag_v2.bilingual import canonicalize_query


load_project_env()


SYSTEM_PROMPT = """You rewrite canonical SSBR RAG retrieval queries.
不要回答问题 / Do not answer the question.
Do not add facts, experimental results, sample IDs, paper conclusions, formulation ratios, or numeric values.
Preserve materials, performance metrics, processing conditions, sample IDs, DOI values, abbreviations, and constraints.
You may add bilingual domain aliases only to improve retrieval coverage.
Return the final JSON object only, without Markdown or analysis."""


TRIGGER_TERMS = (
    "如何",
    "怎么",
    "怎样",
    "改善",
    "提高",
    "提升",
    "降低",
    "减少",
    "对比",
    "比较",
    "解释",
    "为什么",
    "推荐",
    "设计",
    "how",
    "why",
    "improve",
    "increase",
    "decrease",
    "reduce",
    "compare",
    "recommend",
    "design",
    "explain",
)


DOMAIN_TERMS = (
    "SSBR",
    "S-SBR",
    "白炭黑",
    "二氧化硅",
    "炭黑",
    "硅烷",
    "偶联剂",
    "官能化",
    "端基",
    "环氧",
    "氨基",
    "羟基",
    "羧基",
    "DPHL",
    "POSS",
    "BEP",
    "TESPT",
    "Si69",
    "MPTES",
    "Tg",
    "Payne",
    "tanδ",
    "tan delta",
    "湿抓",
    "滚动阻力",
    "拉伸",
    "分散",
    "silica",
    "functionalization",
    "filler",
    "dispersion",
    "coupling",
    "wet grip",
    "rolling resistance",
    "tensile",
)


QUERY_REWRITE_SCHEMA_VERSION = "ssbr-query-rewrite-v1"

VALID_QUESTION_TYPES = {
    "direct_lookup",
    "mechanism_explanation",
    "numeric_evidence",
    "condition_extraction",
    "property_targeting",
    "formula_design",
    "comparison",
    "cross_kb_synthesis",
    "journal_only",
    "thesis_only",
    "patent_only",
    "abstention",
}


QUESTION_TYPE_REWRITE_STRATEGIES: Dict[str, Dict[str, Any]] = {
    "direct_lookup": {
        "strategy": "direct_lookup_expansion",
        "terms": ["SSBR", "材料体系", "文献证据", "样本摘要"],
        "focus": ["材料体系", "样本摘要", "来源证据"],
        "instruction": "Add only light retrieval context for SSBR material systems and evidence. Do not add mechanism claims, performance conclusions, or numbers.",
    },
    "mechanism_explanation": {
        "strategy": "mechanism_evidence_expansion",
        "terms": ["界面相互作用", "白炭黑分散", "填料-橡胶作用", "结合胶", "Payne effect", "微观结构", "机理证据"],
        "focus": ["界面相互作用", "填料分散", "Payne effect", "机理证据"],
        "instruction": "Rewrite toward evidence that explains the mechanism behind the requested change, not toward a final recommendation.",
    },
    "numeric_evidence": {
        "strategy": "numeric_metric_expansion",
        "terms": ["指标别名", "单位", "字段名", "实验条件", "页码", "来源证据", "tan delta at 0 C", "tan delta at 60 C", "Tg", "Payne effect", "tensile strength"],
        "focus": ["指标字段", "单位", "实验条件", "页码/来源证据"],
        "instruction": "Expand with metric aliases, units, field names, and evidence-location terms. Never add a numeric value that is absent from the user query.",
    },
    "condition_extraction": {
        "strategy": "condition_field_expansion",
        "terms": ["温度", "时间", "溶剂", "引发剂", "混炼", "硫化", "处理条件", "field index"],
        "focus": ["实验条件", "工艺条件", "字段索引"],
        "instruction": "Focus retrieval on experimental and processing conditions. Prefer field-index-friendly wording.",
    },
    "property_targeting": {
        "strategy": "property_goal_expansion",
        "terms": ["湿抓", "滚阻", "拉伸", "断裂伸长", "Tg", "Payne effect", "动态力学", "性能权衡", "官能化", "填料", "偶联策略"],
        "focus": ["目标性能", "官能化策略", "填料/偶联策略", "性能权衡证据"],
        "instruction": "Turn the target property into retrieval for relevant functionalization, filler, and coupling strategies with evidence.",
    },
    "formula_design": {
        "strategy": "formula_design_four_group_expansion",
        "terms": ["结构改性", "填料/偶联", "性能指标", "机理/工艺", "官能化", "白炭黑", "硅烷偶联剂", "动态力学"],
        "focus": ["结构改性", "填料/偶联", "性能指标", "机理/工艺"],
        "instruction": "Split retrieval intent into structure modification, filler/coupling, performance metrics, and mechanism/processing evidence. Do not invent exact formulation ratios.",
    },
    "comparison": {
        "strategy": "comparison_arm_expansion",
        "terms": ["对比方案", "共同指标", "性能差异", "来源证据", "trade-off"],
        "focus": ["comparison arms", "共同指标", "差异证据"],
        "instruction": "Preserve every comparison arm separately and add shared metrics only. Never merge arms into one retrieval object.",
    },
    "cross_kb_synthesis": {
        "strategy": "cross_kb_source_balance_expansion",
        "terms": ["多源覆盖", "期刊", "学位论文", "专利", "来源对照", "共同证据", "差异证据"],
        "focus": ["多源覆盖", "来源对照", "共同/差异证据"],
        "instruction": "Preserve source balance across the journal, thesis, and patent databases and retrieve both shared and divergent evidence.",
    },
    "journal_only": {
        "strategy": "journal_only_expansion",
        "terms": ["期刊文献", "论文证据", "样本摘要", "DOI"],
        "focus": ["期刊文献证据"],
        "instruction": "Keep retrieval inside the journal literature database only. Do not add thesis terms.",
    },
    "thesis_only": {
        "strategy": "thesis_only_expansion",
        "terms": ["学位论文", "章节证据", "页码", "实验条件"],
        "focus": ["学位论文证据", "页码/章节"],
        "instruction": "Keep retrieval inside the unified bilingual thesis database only. Do not add journal or patent terms.",
    },
    "patent_only": {
        "strategy": "patent_only_expansion",
        "terms": ["专利", "权利要求", "实施例", "页码证据", "publication number"],
        "focus": ["专利权利要求", "实施例/测试结果", "页码证据"],
        "instruction": "Keep retrieval inside the patent database only. Do not add journal or thesis terms.",
    },
    "abstention": {
        "strategy": "blocked_no_rewrite",
        "terms": [],
        "focus": [],
        "instruction": "Do not rewrite or expand abstention queries.",
    },
}


@dataclass(frozen=True)
class QueryRewriteResult:
    original_query: str
    rewritten_query: str
    retrieval_query: str
    preserved_terms: List[str]
    validation_status: str
    used: bool
    provider: str = ""
    model: str = ""
    elapsed_ms: int = 0
    fallback_reason: str = ""
    enabled: bool = True
    schema_version: str = QUERY_REWRITE_SCHEMA_VERSION
    question_type: str = ""
    rewrite_strategy: str = ""
    expanded_query: str = ""
    retrieval_focus: List[str] = field(default_factory=list)
    pre_plan: Dict[str, Any] = field(default_factory=dict)
    locked_question_type: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class QuestionRewriter:
    """LLM-backed, validation-gated query rewriter."""

    def __init__(
        self,
        llm_client: Optional[Any] = None,
        *,
        enabled: Optional[bool] = None,
        llm_client_factory: Optional[Callable[[], Any]] = None,
        cache_size: Optional[int] = None,
    ):
        self._enabled_override = enabled
        self.enabled = get_bool("RAG_QUERY_REWRITE_ENABLED", True) if enabled is None else enabled
        self.trigger_max_chars = get_int("RAG_QUERY_REWRITE_TRIGGER_MAX_CHARS", 120, minimum=1)
        self.max_tokens = get_int("RAG_QUERY_REWRITE_MAX_TOKENS", 800, minimum=1)
        self.timeout = _env_float("RAG_QUERY_REWRITE_TIMEOUT", 30.0)
        self.cache_size = cache_size if cache_size is not None else get_int("RAG_QUERY_REWRITE_CACHE_SIZE", 512, minimum=0)
        self._llm_client = llm_client
        self._llm_client_factory = llm_client_factory
        self._cache: OrderedDict[str, QueryRewriteResult] = OrderedDict()

    def rewrite(
        self,
        query: str,
        *,
        question_type: Optional[str] = None,
        plan: Any = None,
        task_type: str = "answer",
        constraints: Optional[Dict[str, Any]] = None,
    ) -> QueryRewriteResult:
        started = time.time()
        self.enabled = (
            get_bool("RAG_QUERY_REWRITE_ENABLED", True)
            if self._enabled_override is None
            else self._enabled_override
        )
        original_query = (query or "").strip()
        constraints = dict(constraints or {})
        pre_plan = _plan_summary(plan)
        resolved_question_type = _resolve_question_type(question_type, pre_plan)
        type_aware = bool(question_type or plan)
        strategy = _strategy_for(resolved_question_type) if type_aware else _empty_strategy()
        expanded_query = _build_expanded_query(original_query, strategy, pre_plan) if type_aware else ""
        retrieval_focus = _retrieval_focus(strategy, pre_plan)
        locked_question_type = resolved_question_type if type_aware else ""
        if type_aware and resolved_question_type == "abstention":
            return QueryRewriteResult(
                original_query=original_query,
                rewritten_query=original_query,
                retrieval_query=original_query,
                preserved_terms=_required_terms(original_query),
                validation_status="skipped",
                used=False,
                elapsed_ms=_elapsed_ms(started),
                fallback_reason="abstention",
                question_type=resolved_question_type,
                rewrite_strategy="blocked_no_rewrite",
                expanded_query="",
                retrieval_focus=[],
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )
        if constraints.get("deterministic_retrieval_plan"):
            return self._fallback(
                original_query,
                "deterministic_retrieval_plan",
                started,
                enabled=False,
                type_aware=type_aware,
                status="deterministic_type_plan",
                question_type=resolved_question_type,
                rewrite_strategy=strategy["strategy"],
                expanded_query=expanded_query,
                retrieval_focus=retrieval_focus,
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )
        if not self.enabled:
            return self._fallback(
                original_query,
                "disabled",
                started,
                enabled=False,
                type_aware=type_aware,
                question_type=resolved_question_type,
                rewrite_strategy=strategy["strategy"],
                expanded_query=expanded_query,
                retrieval_focus=retrieval_focus,
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )
        if not original_query:
            return self._fallback(
                original_query,
                "empty_query",
                started,
                type_aware=type_aware,
                question_type=resolved_question_type,
                rewrite_strategy=strategy["strategy"],
                expanded_query=expanded_query,
                retrieval_focus=retrieval_focus,
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )
        if not type_aware and not self._should_rewrite(original_query):
            return QueryRewriteResult(
                original_query=original_query,
                rewritten_query=original_query,
                retrieval_query=expanded_query or original_query,
                preserved_terms=_required_terms(original_query),
                validation_status="skipped",
                used=False,
                elapsed_ms=_elapsed_ms(started),
                fallback_reason="trigger_not_matched",
                question_type=resolved_question_type,
                rewrite_strategy=strategy["strategy"],
                expanded_query=expanded_query,
                retrieval_focus=retrieval_focus,
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )

        cache_key = _cache_key(original_query, resolved_question_type if type_aware else "", task_type if type_aware else "")
        cached = self._cache_get(cache_key)
        if cached is not None:
            return cached

        try:
            client = self._make_llm_client()
            raw_text, provider = client.chat(
                system_prompt=SYSTEM_PROMPT,
                user_prompt=_build_user_prompt(original_query, strategy=strategy, pre_plan=pre_plan, constraints=constraints),
            )
            payload = _parse_json_object(raw_text)
            rewritten = str(payload.get("rewritten_query", "")).strip()
            preserved_terms = _string_list(payload.get("preserved_terms")) or _required_terms(original_query)
            validation_status, fallback_reason = _validate_rewrite(
                original_query,
                rewritten,
                preserved_terms,
                question_type=resolved_question_type,
                constraints=constraints,
            )
            if validation_status != "accepted":
                result = self._fallback(
                    original_query,
                    fallback_reason,
                    started,
                    type_aware=type_aware,
                    status="fallback_type_expansion" if type_aware else validation_status,
                    question_type=resolved_question_type,
                    rewrite_strategy=strategy["strategy"],
                    expanded_query=expanded_query,
                    retrieval_focus=retrieval_focus,
                    pre_plan=pre_plan,
                    locked_question_type=locked_question_type,
                )
            else:
                retrieval_query = _build_retrieval_query(original_query, expanded_query, rewritten)
                llm_focus = _string_list(payload.get("retrieval_focus"))
                result = QueryRewriteResult(
                    original_query=original_query,
                    rewritten_query=rewritten,
                    retrieval_query=retrieval_query,
                    preserved_terms=preserved_terms,
                    validation_status=validation_status,
                    used=True,
                    provider=_provider_name(provider),
                    model=_model_name(client),
                    elapsed_ms=_elapsed_ms(started),
                    question_type=resolved_question_type,
                    rewrite_strategy=str(payload.get("rewrite_strategy") or strategy["strategy"]),
                    expanded_query=expanded_query,
                    retrieval_focus=_dedupe(retrieval_focus + llm_focus),
                    pre_plan=pre_plan,
                    locked_question_type=locked_question_type,
                )
        except Exception as exc:
            result = self._fallback(
                original_query,
                f"rewrite_error: {str(exc)[:200]}",
                started,
                type_aware=type_aware,
                status="fallback_type_expansion" if type_aware else "fallback",
                question_type=resolved_question_type,
                rewrite_strategy=strategy["strategy"],
                expanded_query=expanded_query,
                retrieval_focus=retrieval_focus,
                pre_plan=pre_plan,
                locked_question_type=locked_question_type,
            )

        self._cache_put(cache_key, result)
        return result

    def _should_rewrite(self, query: str) -> bool:
        if _looks_detailed_enough(query):
            return False
        lower = query.lower()
        if len(query) <= self.trigger_max_chars:
            return True
        return any(term.lower() in lower for term in TRIGGER_TERMS)

    def _make_llm_client(self) -> Any:
        if self._llm_client is not None:
            return self._llm_client
        if self._llm_client_factory is not None:
            return self._llm_client_factory()
        config = LLMConfig.from_env()
        config.max_tokens = self.max_tokens
        config.timeout = self.timeout
        config.temperature = 0.0
        return UnifiedLLMClient(config)

    def _fallback(
        self,
        original_query: str,
        reason: str,
        started: float,
        *,
        enabled: bool = True,
        type_aware: bool = False,
        status: Optional[str] = None,
        question_type: str = "",
        rewrite_strategy: str = "",
        expanded_query: str = "",
        retrieval_focus: Optional[List[str]] = None,
        pre_plan: Optional[Dict[str, Any]] = None,
        locked_question_type: str = "",
    ) -> QueryRewriteResult:
        validation_status = status or ("disabled" if not enabled else "fallback_type_expansion" if type_aware else "fallback")
        return QueryRewriteResult(
            original_query=original_query,
            rewritten_query=original_query,
            retrieval_query=expanded_query or original_query,
            preserved_terms=_required_terms(original_query),
            validation_status=validation_status,
            used=False,
            elapsed_ms=_elapsed_ms(started),
            fallback_reason=reason,
            enabled=enabled,
            question_type=question_type,
            rewrite_strategy=rewrite_strategy,
            expanded_query=expanded_query,
            retrieval_focus=list(retrieval_focus or []),
            pre_plan=dict(pre_plan or {}),
            locked_question_type=locked_question_type,
        )

    def _cache_get(self, cache_key: str) -> Optional[QueryRewriteResult]:
        if self.cache_size <= 0:
            return None
        value = self._cache.get(cache_key)
        if value is not None:
            self._cache.move_to_end(cache_key)
        return value

    def _cache_put(self, cache_key: str, result: QueryRewriteResult) -> None:
        if self.cache_size <= 0:
            return
        self._cache[cache_key] = result
        self._cache.move_to_end(cache_key)
        while len(self._cache) > self.cache_size:
            self._cache.popitem(last=False)


def _parse_json_object(text: str) -> Dict[str, Any]:
    cleaned = (text or "").strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        payload = json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not match:
            raise
        payload = json.loads(match.group(0))
    if not isinstance(payload, dict):
        raise ValueError("rewrite payload must be a JSON object")
    return payload


def _validate_rewrite(
    original_query: str,
    rewritten_query: str,
    preserved_terms: List[str],
    *,
    question_type: str = "",
    constraints: Optional[Dict[str, Any]] = None,
) -> Tuple[str, str]:
    if not rewritten_query:
        return "rejected", "empty_rewrite"
    if rewritten_query.strip() == original_query.strip():
        return "rejected", "rewrite_unchanged"
    if len(rewritten_query) > 260:
        return "rejected", "rewrite_too_long"

    missing_terms = [
        term for term in _required_terms(original_query)
        if not _contains_term(rewritten_query, term)
    ]
    declared_missing = [
        term for term in preserved_terms
        if term and _contains_term(original_query, term) and not _contains_term(rewritten_query, term)
    ]
    if missing_terms or declared_missing:
        missing = sorted(set(missing_terms + declared_missing))
        return "rejected", f"missing_preserved_terms: {', '.join(missing)}"

    added_ids = _set_difference(_sample_ids(rewritten_query), _sample_ids(original_query))
    if added_ids:
        return "rejected_new_identifier", f"rewrite added a sample or thesis identifier: {', '.join(sorted(added_ids))}"
    added_dois = _set_difference(_dois(rewritten_query), _dois(original_query))
    if added_dois:
        return "rejected_new_doi", f"rewrite added a DOI: {', '.join(sorted(added_dois))}"
    added_measurements = _set_difference(
        _measurement_tokens(rewritten_query),
        _measurement_tokens(original_query),
    )
    if added_measurements:
        return "rejected_new_numeric_value", f"rewrite added a numeric value: {', '.join(sorted(added_measurements))}"
    type_status, type_reason = _validate_type_specific_rewrite(
        original_query,
        rewritten_query,
        question_type=question_type,
        constraints=constraints,
    )
    if type_status != "accepted":
        return type_status, type_reason
    return "accepted", ""


def _validate_type_specific_rewrite(
    original_query: str,
    rewritten_query: str,
    *,
    question_type: str = "",
    constraints: Optional[Dict[str, Any]] = None,
) -> Tuple[str, str]:
    constraints = dict(constraints or {})
    if question_type == "comparison":
        arms = _comparison_arms(original_query, constraints)
        missing = [arm for arm in arms if not _contains_term(rewritten_query, arm)]
        if missing:
            return "rejected_missing_comparison_arm", f"missing comparison arms: {', '.join(missing)}"

    blocked_terms = _new_source_scope_terms(original_query, rewritten_query, question_type)
    if blocked_terms:
        return "rejected_source_scope_expansion", f"source scope expanded: {', '.join(blocked_terms)}"
    return "accepted", ""


def _comparison_arms(query: str, constraints: Dict[str, Any]) -> List[str]:
    explicit = constraints.get("scheme_names")
    if isinstance(explicit, list):
        arms = [str(item).strip() for item in explicit if str(item).strip()]
        if len(arms) >= 2:
            return _dedupe(arms)

    text = re.sub(r"\bcompare\b|比较|对比", " ", query or "", flags=re.IGNORECASE)
    parts = re.split(r"\s*(?:vs\.?|versus|和|与|及|and)\s*", text, flags=re.IGNORECASE)
    arms = [part.strip(" ，,;；。:：?？") for part in parts if len(part.strip(" ，,;；。:：?？")) >= 2]
    return _dedupe(arms[:4]) if len(arms) >= 2 else []


def _new_source_scope_terms(original_query: str, rewritten_query: str, question_type: str) -> List[str]:
    blocklist = {
        "journal_only": ["thesis", "dissertation", "学位论文", "硕士", "博士", "patent", "专利"],
        "thesis_only": ["journal", "期刊", "doi", "direct-english", "article", "patent", "专利"],
        "patent_only": ["journal", "期刊", "article", "thesis", "dissertation", "学位论文"],
    }
    terms = blocklist.get(question_type, [])
    if not terms:
        return []
    original_lower = (original_query or "").lower()
    rewritten_lower = (rewritten_query or "").lower()
    return [
        term for term in terms
        if term.lower() in rewritten_lower and term.lower() not in original_lower
    ]


def _required_terms(query: str) -> List[str]:
    terms: List[str] = []
    for extractor in (_sample_ids, _dois, _measurement_tokens, _abbreviations):
        terms.extend(extractor(query))
    lower = query.lower()
    for term in DOMAIN_TERMS:
        if term.lower() in lower:
            terms.append(term)
    return _dedupe(terms)


def _looks_detailed_enough(query: str) -> bool:
    if _sample_ids(query) or _dois(query):
        return False
    lower = (query or "").lower()
    domain_hits = sum(1 for term in DOMAIN_TERMS if term.lower() in lower)
    english_words = re.findall(r"[A-Za-z][A-Za-z0-9\-]*", query or "")
    if len(english_words) >= 8 and domain_hits >= 2:
        return True
    if len(query) >= 60 and domain_hits >= 2:
        return True
    return False


def _sample_ids(text: str) -> List[str]:
    from .retrieval_constraints import extract_explicit_entities

    return [
        entity.split("::", 1)[-1]
        for entity in extract_explicit_entities(text or "")
    ]


def _dois(text: str) -> List[str]:
    return [item.rstrip(".,;，。；") for item in re.findall(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", text or "")]


def _abbreviations(text: str) -> List[str]:
    items = re.findall(r"\b[A-Z][A-Z0-9][A-Z0-9\-/]{1,}\b", text or "")
    return [item for item in items if len(item) >= 3]


def _measurement_tokens(text: str) -> List[str]:
    tokens: List[str] = []
    pattern = (
        r"\b\d+(?:\.\d+)?\s*(?:MPa|phr|wt%|mol%|%|g/mol|kg/mol|"
        r"min|h|s|K|℃|°C|C)\b"
    )
    for match in re.finditer(pattern, text or "", flags=re.IGNORECASE):
        token = re.sub(r"\s+", "", match.group(0))
        if _is_allowed_metric_temperature(text or "", match.start(), match.end(), token):
            continue
        tokens.append(token.lower())
    return tokens


def _is_allowed_metric_temperature(text: str, start: int, end: int, token: str) -> bool:
    normalized = token.lower().replace("°", "").replace("℃", "c")
    if normalized not in {"0c", "60c"}:
        return False
    window = text[max(0, start - 20): min(len(text), end + 20)].lower()
    return "tan" in window or "湿抓" in window or "滚动阻力" in window


def _contains_term(text: str, term: str) -> bool:
    if not term:
        return True
    if re.search(r"[A-Za-z0-9]", term):
        haystack = (text or "").lower()
        needle = term.lower()
        compact_haystack = re.sub(r"\s+", "", haystack)
        compact_needle = re.sub(r"\s+", "", needle)
        return needle in haystack or compact_needle in compact_haystack
    return term in (text or "")


def _set_difference(left: List[str], right: List[str]) -> set[str]:
    return {item.lower() for item in left} - {item.lower() for item in right}


def _dedupe(items: List[str]) -> List[str]:
    output: List[str] = []
    seen: set[str] = set()
    for item in items:
        key = item.lower()
        if key not in seen:
            output.append(item)
            seen.add(key)
    return output


def _string_list(value: Any) -> List[str]:
    if not isinstance(value, list):
        return []
    return [str(item).strip() for item in value if str(item).strip()]


def _provider_name(provider: Any) -> str:
    return str(getattr(provider, "value", provider) or "")


def _model_name(client: Any) -> str:
    getter = getattr(client, "get_model_name", None)
    if callable(getter):
        return str(getter())
    return ""


def _elapsed_ms(started: float) -> int:
    return int((time.time() - started) * 1000)


def _env_float(name: str, default: float) -> float:
    value = os.environ.get(name)
    if value is None:
        return default
    try:
        parsed = float(value)
    except ValueError as exc:
        raise ValueError(f"{name} must be a float, got {value!r}") from exc
    if parsed <= 0:
        raise ValueError(f"{name} must be > 0, got {parsed}")
    return parsed


def _build_user_prompt(
    query: str,
    *,
    strategy: Optional[Dict[str, Any]] = None,
    pre_plan: Optional[Dict[str, Any]] = None,
    constraints: Optional[Dict[str, Any]] = None,
) -> str:
    strategy = strategy or _empty_strategy()
    pre_plan = pre_plan or {}
    constraints = constraints or {}
    return (
        "Rewrite the following canonical query for SSBR RAG retrieval.\n"
        "Output schema: {\"rewritten_query\":\"...\",\"preserved_terms\":[\"...\"],"
        "\"retrieval_focus\":[\"...\"],\"rewrite_strategy\":\"...\",\"confidence\":0.0}\n"
        f"question_type: {pre_plan.get('question_type', '')}\n"
        f"rewrite_strategy: {strategy.get('strategy', '')}\n"
        f"strategy_instruction: {strategy.get('instruction', '')}\n"
        f"required_fields: {', '.join(pre_plan.get('required_fields', []) or [])}\n"
        f"source_policy: {pre_plan.get('source_policy', {})}\n"
        f"constraints: {constraints}\n\n"
        f"用户原始问题 / canonical_query: {query}"
    )


def _build_retrieval_query(original_query: str, expanded_query: str = "", rewritten_query: str = "") -> str:
    parts = _dedupe([
        (original_query or "").strip(),
        (expanded_query or "").strip(),
        (rewritten_query or "").strip(),
    ])
    return " ".join(part for part in parts if part)


def _empty_strategy() -> Dict[str, Any]:
    return {"strategy": "", "terms": [], "focus": [], "instruction": ""}


def _resolve_question_type(question_type: Optional[str], pre_plan: Dict[str, Any]) -> str:
    candidate = str(question_type or pre_plan.get("question_type") or "").strip()
    return candidate if candidate in VALID_QUESTION_TYPES else ""


def _strategy_for(question_type: str) -> Dict[str, Any]:
    strategy = QUESTION_TYPE_REWRITE_STRATEGIES.get(
        question_type,
        QUESTION_TYPE_REWRITE_STRATEGIES["direct_lookup"],
    )
    if question_type == "formula_design":
        return {
            **strategy,
            "terms": [
                "structure modification",
                "filler/coupling",
                "performance metrics",
                "mechanism/processing",
                "functionalization",
                "silica",
                "silane coupling agent",
                "dynamic mechanical properties",
            ],
            "focus": [
                "structure modification",
                "filler/coupling",
                "performance metrics",
                "mechanism/processing",
            ],
        }
    return strategy


def _plan_summary(plan: Any) -> Dict[str, Any]:
    if plan is None:
        return {}
    data = plan.to_dict() if hasattr(plan, "to_dict") else dict(plan) if isinstance(plan, dict) else {}
    source_policy = data.get("source_policy")
    if hasattr(source_policy, "to_dict"):
        source_policy = source_policy.to_dict()
    return {
        "question_type": data.get("question_type", ""),
        "required_fields": list(data.get("required_fields", []) or []),
        "source_policy": source_policy if isinstance(source_policy, dict) else {},
        "missing_constraints": list(data.get("missing_constraints", []) or []),
    }


def _retrieval_focus(strategy: Dict[str, Any], pre_plan: Dict[str, Any]) -> List[str]:
    return _dedupe(
        [str(item) for item in strategy.get("focus", []) if str(item).strip()]
        + [str(item) for item in pre_plan.get("required_fields", []) if str(item).strip()]
    )


def _build_expanded_query(original_query: str, strategy: Dict[str, Any], pre_plan: Dict[str, Any]) -> str:
    if not original_query or strategy.get("strategy") == "blocked_no_rewrite":
        return original_query
    terms = [str(item).strip() for item in strategy.get("terms", []) if str(item).strip()]
    fields = [str(item).strip() for item in pre_plan.get("required_fields", []) if str(item).strip()]
    focus = [str(item).strip() for item in strategy.get("focus", []) if str(item).strip()]
    additions = _dedupe(terms + fields + focus)
    if not additions:
        return original_query
    return _build_retrieval_query(original_query, " ".join(additions))


def _cache_key(query: str, question_type: str = "", task_type: str = "") -> str:
    base = canonicalize_query(query, task_type=task_type or "answer").semantic_key
    suffix = "|".join(part for part in (question_type, task_type) if part)
    return f"{base}|{suffix}" if suffix else base


_question_rewriter_instance: Optional[QuestionRewriter] = None


def get_question_rewriter() -> QuestionRewriter:
    global _question_rewriter_instance
    if _question_rewriter_instance is None:
        _question_rewriter_instance = QuestionRewriter()
    return _question_rewriter_instance


def reset_question_rewriter() -> None:
    global _question_rewriter_instance
    _question_rewriter_instance = None
