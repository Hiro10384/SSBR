"""Rule-based SSBR query planner for strict RAG v2 retrieval."""

from __future__ import annotations

import re
from typing import Dict, List, Sequence

from utils.env import get_bool, get_int
from utils.query_expansion import normalize_query
from utils.retrieval_constraints import (
    extract_explicit_entities,
    required_sources_for_entities,
)

from .domain_ontology import resolve_scheme
from .models import (
    PlannedSubquery,
    QuestionType,
    RAGWorkflowRequest,
    RetrievalPolicy,
    SourcePolicy,
    SSBRQueryPlan,
    SufficiencyProfile,
)


NUMERIC_TERMS = (
    "value",
    "values",
    "reported",
    "number",
    "numeric",
    "tan",
    "tg",
    "payne",
    "tensile",
    "elongation",
    "hardness",
    "modulus",
    "mn",
    "mw",
    "pdi",
    "%",
    "mpa",
    "phr",
)

CONDITION_TERMS = ("condition", "conditions", "temperature", "time", "solvent", "initiator", "mixing", "cure")
MECHANISM_TERMS = ("why", "mechanism", "explain", "improve", "interaction", "dispersion", "reinforcement")
PROPERTY_TERMS = (
    "wet grip",
    "rolling resistance",
    "dynamic",
    "mechanical",
    "target",
    "property",
    "performance",
    "benefit",
    "advantage",
    "limitation",
    "application",
)

REQUEST_FACET_FIELDS: Dict[str, Sequence[str]] = {
    "process_conditions": (
        "temperature",
        "time",
        "solvent",
        "initiator",
        "mixing/cure condition",
    ),
    "efficiency": ("functionalization degree", "end-capping efficiency"),
    "dynamic_performance": (
        "tanδ@0℃",
        "tanδ@60℃",
        "Payne effect",
        "modulus",
    ),
    "quantitative_effect": (
        "tensile strength",
        "elongation at break",
        "Tg",
        "tanδ@0℃",
        "tanδ@60℃",
        "Payne effect",
    ),
    "formulation_boundaries": (
        "functionalization degree",
        "filler",
        "mixing/cure condition",
        "temperature",
        "time",
    ),
    "preparation": (
        "functionalization degree",
        "temperature",
        "time",
        "solvent",
        "initiator",
    ),
    "application": (
        "tensile strength",
        "elongation at break",
        "Tg",
        "tanδ@0℃",
        "tanδ@60℃",
        "Payne effect",
        "Mooney viscosity",
    ),
    "benefits": (
        "tensile strength",
        "tanδ@0℃",
        "tanδ@60℃",
        "Payne effect",
    ),
    "limitations": ("Mooney viscosity", "mixing/cure condition"),
}

FIELD_ALIASES: Dict[str, Sequence[str]] = {
    "styrene content": ("styrene",),
    "vinyl content": ("vinyl",),
    "Mn": ("mn", "number average"),
    "Mw": ("mw", "weight average"),
    "PDI": ("pdi", "polydispersity"),
    "functionalization degree": ("functionalization degree", "degree of functionalization"),
    "Tg": ("tg", "glass transition"),
    "tanδ@0℃": ("tan delta at 0", "tanδ@0", "wet grip"),
    "tanδ@60℃": ("tan delta at 60", "tanδ@60", "rolling resistance"),
    "Payne effect": ("payne", "delta g"),
    "tensile strength": ("tensile",),
    "elongation at break": ("elongation",),
    "hardness": ("hardness", "shore"),
    "modulus": ("modulus", "m100", "m300"),
    "temperature": ("temperature", "temp"),
    "time": ("time", "duration"),
    "solvent": ("solvent",),
    "initiator": ("initiator",),
    "mixing/cure condition": ("mixing", "cure", "curing", "vulcanization"),
    "end-capping efficiency": ("end-capping efficiency", "functionalization efficiency"),
    "Mooney viscosity": ("mooney", "mooney viscosity"),
}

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


# Comparison-only retrieval profiles.  Each profile is independently embedded,
# retrieved, and reranked so a broad "performance" query cannot consume all of
# an arm's quota before less common metrics (for example Payne effect or VOC)
# are considered.  The final public result count remains controlled by
# ``top_k_per_scheme``; these profiles only enrich the internal evidence pool.
COMPARISON_QUERY_PROFILES = (
    {
        "metric": "",
        "dimension": "mechanism",
        "fields": (),
        "terms": (
            "SSBR polymer functionalization silica interface interaction dispersion "
            "reaction mechanism hydrogen bonding chemical coupling morphology"
        ),
    },
    {
        "metric": "functionalization_degree",
        "dimension": "structure_synthesis",
        "fields": ("functionalization degree",),
        "terms": "SSBR functionalization degree content conversion synthesis characterization",
    },
    {
        "metric": "tensile_strength",
        "dimension": "mechanical",
        "fields": ("tensile strength",),
        "terms": "SSBR silica compound tensile strength stress reinforcement mechanical properties",
    },
    {
        "metric": "elongation_at_break",
        "dimension": "mechanical",
        "fields": ("elongation at break",),
        "terms": "SSBR silica compound elongation at break strain ductility mechanical properties",
    },
    {
        "metric": "glass_transition_temperature",
        "dimension": "dynamic_tire",
        "fields": ("Tg",),
        "terms": "SSBR glass transition temperature Tg DSC dynamic properties",
    },
    {
        "metric": "tan_delta_0c",
        "dimension": "dynamic_tire",
        "fields": ("tan delta at 0",),
        "terms": "SSBR tan delta at 0 C wet grip skid resistance dynamic mechanical analysis",
    },
    {
        "metric": "tan_delta_60c",
        "dimension": "dynamic_tire",
        "fields": ("tan delta at 60",),
        "terms": "SSBR tan delta at 60 C rolling resistance hysteresis dynamic mechanical analysis",
    },
    {
        "metric": "payne_effect",
        "dimension": "dispersion_payne",
        "fields": ("Payne effect",),
        "terms": "SSBR silica Payne effect delta G filler network dispersion aggregation",
    },
    {
        "metric": "mixing_cure",
        "dimension": "processing_environment",
        "fields": ("mixing/cure condition",),
        "terms": "SSBR Mooney viscosity processing mixing cure vulcanization scorch torque",
    },
    {
        "metric": "bound_rubber",
        "dimension": "dispersion_payne",
        "fields": (),
        "terms": "SSBR silica bound rubber polymer filler interaction dispersion",
    },
    {
        "metric": "voc",
        "dimension": "processing_environment",
        "fields": (),
        "terms": "SSBR silica VOC volatile organic compounds ethanol emission silane processing",
    },
)


class SSBRQueryPlanner:
    """Build executable retrieval plans from user-facing task requests."""

    def plan(self, request: RAGWorkflowRequest) -> SSBRQueryPlan:
        normalized = normalize_query(request.query)
        request_facets = _request_facets(request, normalized)
        explicit_entities = extract_explicit_entities(
            f"{request.original_query or ''} {normalized}"
        )
        inferred_question_type = self._question_type(request, normalized)
        locked_question_type = str((request.constraints or {}).get("locked_question_type") or "")
        if locked_question_type in VALID_QUESTION_TYPES:
            question_type = locked_question_type
            type_lock_applied = locked_question_type != inferred_question_type
        else:
            question_type = inferred_question_type
            type_lock_applied = False
        required_fields = self._required_fields(normalized, question_type, request_facets)
        preclassified_fields = _preclassified_required_fields(request)
        if locked_question_type in VALID_QUESTION_TYPES and preclassified_fields:
            required_fields = preclassified_fields
        source_policy = self._source_policy(normalized, question_type)
        source_policy_origin = "recomputed"
        if explicit_entities:
            source_policy = _source_policy_for_entities(explicit_entities)
            source_policy_origin = "explicit_entities"
        preclassified_source_policy = _preclassified_source_policy(request)
        if locked_question_type in VALID_QUESTION_TYPES and preclassified_source_policy is not None:
            source_policy = _narrow_source_policy(preclassified_source_policy, normalized)
            source_policy_origin = "preclassified"
            if explicit_entities:
                source_policy = _source_policy_for_entities(explicit_entities)
                source_policy_origin = "explicit_entities"
        subqueries = self._subqueries(request, normalized, question_type, required_fields, source_policy)
        if question_type == "comparison":
            # Comparison retrieval is capped at sixty candidates per arm.  The
            # two arms remain separate until their independent rerank passes.
            # Each scheme×metric profile needs only a compact local pool; the
            # former 120 hits *per profile* produced over a thousand rows and
            # dominated latency without improving the final 60-per-arm pool.
            comparison_profile_k = get_int(
                "RAG_COMPARISON_PROFILE_TOP_K", 24, minimum=4
            )
            retrieval_policy = RetrievalPolicy(
                dense_top_k=max(comparison_profile_k * 2, 16),
                lexical_top_k=max(comparison_profile_k * 2, 16),
                field_top_k=max(comparison_profile_k, 12),
                candidate_pool_size=max(request.top_k * 12, 120),
                strict_index=get_bool("RAG_V2_STRICT_INDEX", True),
            )
        else:
            retrieval_policy = RetrievalPolicy(
                dense_top_k=max(request.top_k * 20, get_int("RAG_V2_DENSE_TOP_K", 80, minimum=1)),
                lexical_top_k=max(request.top_k * 20, get_int("RAG_V2_LEXICAL_TOP_K", 80, minimum=1)),
                field_top_k=max(request.top_k * 10, get_int("RAG_V2_FIELD_TOP_K", 40, minimum=1)),
                candidate_pool_size=max(request.top_k * 30, get_int("RAG_V2_CANDIDATE_POOL_SIZE", 120, minimum=1)),
                strict_index=get_bool("RAG_V2_STRICT_INDEX", True),
            )
        return SSBRQueryPlan(
            original_query=request.original_query or request.query,
            normalized_query=normalized,
            task_type=request.task_type,
            question_type=question_type,
            subqueries=subqueries,
            required_fields=required_fields,
            source_policy=source_policy,
            retrieval_policy=retrieval_policy,
            sufficiency_profile=self._sufficiency_profile(request, question_type, required_fields),
            explicit_entities=explicit_entities,
            request_facets=request_facets,
            diagnostics={
                "preclassified_question_type": (request.constraints or {}).get("preclassified_question_type", ""),
                "inferred_question_type": inferred_question_type,
                "final_question_type": question_type,
                "type_lock_applied": type_lock_applied,
                "required_fields": required_fields,
                "source_policy": source_policy.to_dict(),
                "source_policy_origin": source_policy_origin,
                "explicit_entities": explicit_entities,
                "request_facets": request_facets,
            },
        )

    def _question_type(self, request: RAGWorkflowRequest, normalized: str) -> QuestionType:
        if not normalized or len(normalized) < 3:
            return "abstention"
        if any(term in normalized for term in ("invent", "secret", "nonexistent", "unsupported exact", "without evidence")):
            return "abstention"
        if request.task_type == "design_formula" and any(
            term in normalized for term in ("exact percentages", "precise formulation", "exact recipe")
        ):
            return "abstention"
        if request.task_type == "design_formula":
            return "formula_design"
        if request.task_type == "compare":
            return "comparison"
        has_thesis = any(
            term in normalized
            for term in (
                "thesis",
                "dissertation",
                "doctoral",
                "master",
                "学位论文",
                "中文论文",
                "英文论文",
            )
        )
        has_patent = any(
            term in normalized for term in ("patent", "专利", "权利要求", "claims")
        ) or bool(
            re.search(
                r"\b(?:CN|EP|US|WO)[A-Z0-9]{6,}\b",
                normalized,
                flags=re.IGNORECASE,
            )
        )
        has_extended = any(term in normalized for term in ("extended", "extension", "supplement", "expanded literature"))
        has_journal = any(term in normalized for term in ("journal", "paper", "literature", "direct-english", "doi", "sample"))
        source_hits = sum((has_journal, has_thesis, has_patent))
        if source_hits >= 2 and any(
            term in normalized
            for term in ("both", "combine", "cross", "综合", "一起", "and", ",")
        ):
            return "cross_kb_synthesis"
        if any(term in normalized for term in ("compare", "versus", " vs ", "trade-off", "trade off", "balance")):
            return "comparison"
        if any(term in normalized for term in CONDITION_TERMS):
            return "condition_extraction"
        if any(term in normalized for term in NUMERIC_TERMS):
            return "numeric_evidence"
        if any(term in normalized for term in PROPERTY_TERMS):
            return "property_targeting"
        if any(term in normalized for term in MECHANISM_TERMS):
            return "mechanism_explanation"
        if has_patent and not has_journal and not has_thesis:
            return "patent_only"
        if has_thesis and not has_journal:
            return "thesis_only"
        if has_extended and not has_thesis and not has_journal and not has_patent:
            return "journal_only"
        if has_journal and not has_thesis and not has_patent and "thesis" not in normalized:
            if any(term in normalized for term in ("only", "direct-english", "journal evidence")):
                return "journal_only"
        return "direct_lookup"

    def _required_fields(
        self,
        normalized: str,
        question_type: QuestionType,
        request_facets: Sequence[str] = (),
    ) -> List[str]:
        fields: List[str] = []
        for canonical, aliases in FIELD_ALIASES.items():
            if canonical.lower() in normalized or any(alias in normalized for alias in aliases):
                fields.append(canonical)
        if question_type == "comparison":
            for field in (
                "functionalization degree",
                "tensile strength",
                "elongation at break",
                "Tg",
                "tan delta at 0",
                "tan delta at 60",
                "Payne effect",
                "mixing/cure condition",
            ):
                if field not in fields:
                    fields.append(field)
        if question_type == "numeric_evidence" and not fields:
            fields.extend(["tensile strength", "elongation at break", "Tg", "tanδ@0℃", "tanδ@60℃", "Payne effect"])
        if question_type == "condition_extraction":
            for field in ("temperature", "time", "solvent", "initiator", "mixing/cure condition"):
                if field not in fields:
                    fields.append(field)
        if question_type == "formula_design":
            for field in (
                "functionalization degree",
                "silica",
                "coupling agent",
                "tensile strength",
                "tanδ@0℃",
                "tanδ@60℃",
                "Payne effect",
                "mixing/cure condition",
            ):
                if field not in fields:
                    fields.append(field)
        for facet in request_facets:
            for field in REQUEST_FACET_FIELDS.get(facet, ()):
                if field not in fields:
                    fields.append(field)
        return fields

    def _source_policy(self, normalized: str, question_type: QuestionType) -> SourcePolicy:
        if question_type == "journal_only":
            return SourcePolicy(mode="journal_only", require_journal=True)
        if question_type == "thesis_only":
            return SourcePolicy(mode="thesis_only", require_thesis=True)
        if question_type == "patent_only":
            return SourcePolicy(mode="patent_only", require_patent=True)
        if question_type == "cross_kb_synthesis" or "both" in normalized:
            return SourcePolicy(
                mode="balanced",
                require_journal=True,
                require_thesis=True,
                require_patent=True,
            )
        return SourcePolicy(mode="any")

    def _subqueries(
        self,
        request: RAGWorkflowRequest,
        normalized: str,
        question_type: QuestionType,
        required_fields: List[str],
        source_policy: SourcePolicy,
    ) -> List[PlannedSubquery]:
        if question_type == "abstention":
            return [
                PlannedSubquery(
                    subquery_id="sq-abstention",
                    query=normalized,
                    route="field",
                    required_fields=[],
                    source_scope="all",
                )
            ]
        if question_type == "comparison":
            entities = self._comparison_entities(request, normalized)
            subqueries = []
            for index, entity in enumerate(entities, 1):
                resolved = resolve_scheme(entity)
                alias_query = " ".join(resolved.aliases)
                if resolved.entity_id == "functionalization:hydroxyl":
                    alias_query = (
                        f"{alias_query} OH-functionalized SSBR hydroxyl-terminated SSBR "
                        "hydroxyl-containing SSBR hydroxylated SSBR SSBR bearing hydroxyl groups "
                        "HTSSBR HT-SSBR SSBR-OH SSBR-g-MPL SSBR-g-MHL "
                        "羟基官能化SSBR 端羟基SSBR 链中羟基SSBR"
                    )
                identity = f"{entity} {alias_query}".strip()
                for profile in COMPARISON_QUERY_PROFILES:
                    metric = str(profile["metric"])
                    dimension = str(profile["dimension"])
                    profile_fields = list(profile["fields"])
                    profile_query = str(profile["terms"])
                    profile_id = metric or "mechanism"
                    subqueries.append(
                        PlannedSubquery(
                            subquery_id=f"sq-compare-{index}-{profile_id}",
                            # Deliberately exclude comparison_description here:
                            # it contains both arms and previously cross-tagged
                            # evidence retrieved for a single scheme.
                            query=f"{identity} {profile_query}".strip(),
                            route="hybrid",
                            required_fields=profile_fields,
                            target_entity=resolved.entity_id,
                            entity_id=resolved.entity_id,
                            entity_label=entity,
                            entity_aliases=list(resolved.aliases),
                            evidence_category=("mechanism" if not metric else "performance_metrics"),
                            comparison_dimension=dimension,
                            comparison_metric=metric,
                            source_scope=self._scope_for_policy(source_policy),
                            must_keep_field_hits=bool(profile_fields),
                        )
                    )
            return subqueries
        if question_type == "formula_design":
            profiles = (
                ("structure_modification", "structure_modification", "SSBR functionalization structure modification functional group reagent"),
                ("filler_coupling", "filler_coupling", "silica filler loading coupling agent TESPT Si69 silane"),
                ("wet_grip", "performance_metrics", "wet grip wet skid tan delta at 0 C glass transition temperature"),
                ("rolling_resistance", "performance_metrics", "rolling resistance tan delta at 60 C hysteresis heat build-up"),
                ("formula_parameters", "structure_modification", "functionalization degree filler phr coupling agent loading formulation ratio"),
                ("process_conditions", "mechanism", "mixing cure condition temperature time silica dispersion Payne effect bound rubber"),
            )
            return [
                PlannedSubquery(
                    subquery_id=f"sq-formula-{name}",
                    query=f"{normalized} {query_terms}",
                    route="hybrid",
                    required_fields=required_fields,
                    target_entity=name,
                    evidence_category=evidence_category,
                    source_scope=self._scope_for_policy(source_policy),
                    must_keep_field_hits=True,
                )
                for name, evidence_category, query_terms in profiles
            ]
        if question_type == "cross_kb_synthesis":
            synthesis_evidence_terms = (
                "mechanism interaction process conditions quantitative performance "
                "benefits limitations evidence boundary"
            )
            return [
                PlannedSubquery(
                    subquery_id="sq-cross-journal",
                    query=f"{normalized} {synthesis_evidence_terms}",
                    route="hybrid",
                    required_fields=required_fields,
                    source_scope="journal",
                    must_keep_field_hits=bool(required_fields),
                ),
                PlannedSubquery(
                    subquery_id="sq-cross-thesis",
                    query=f"{normalized} {synthesis_evidence_terms}",
                    route="hybrid",
                    required_fields=required_fields,
                    source_scope="thesis",
                    must_keep_field_hits=bool(required_fields),
                ),
                PlannedSubquery(
                    subquery_id="sq-cross-patent",
                    query=f"{normalized} {synthesis_evidence_terms}",
                    route="hybrid",
                    required_fields=required_fields,
                    source_scope="patent",
                    must_keep_field_hits=bool(required_fields),
                ),
            ]
        return [
            PlannedSubquery(
                subquery_id="sq-main",
                query=normalized,
                route="hybrid",
                required_fields=required_fields,
                source_scope=self._scope_for_policy(source_policy),
                must_keep_field_hits=question_type in {"numeric_evidence", "condition_extraction"} or bool(required_fields),
            )
        ]

    def _comparison_entities(self, request: RAGWorkflowRequest, normalized: str) -> List[str]:
        schemes = request.constraints.get("scheme_names")
        if isinstance(schemes, list) and schemes:
            return [str(scheme).strip() for scheme in schemes if str(scheme).strip()]
        text = re.sub(r"\bcompare\b", "", normalized).strip()
        parts = re.split(r"\s+(?:versus|vs\.?|and|with)\s+", text)
        entities = [part.strip(" .,;") for part in parts if len(part.strip(" .,;")) >= 3]
        return entities[:4] if len(entities) >= 2 else [normalized]

    def _scope_for_policy(self, source_policy: SourcePolicy) -> str:
        if source_policy.mode == "journal_only":
            return "journal"
        if source_policy.mode == "thesis_only":
            return "thesis"
        if source_policy.mode == "patent_only":
            return "patent"
        return "all"

    def _sufficiency_profile(
        self,
        request: RAGWorkflowRequest,
        question_type: QuestionType,
        required_fields: List[str],
    ) -> SufficiencyProfile:
        comparison_sides = (
            [
                resolve_scheme(entity).entity_id
                for entity in self._comparison_entities(request, normalize_query(request.query))
            ]
            if question_type == "comparison"
            else []
        )
        return SufficiencyProfile(
            require_numeric=question_type == "numeric_evidence",
            require_comparison_sides=comparison_sides if len(comparison_sides) >= 2 else [],
            require_formula_categories=(
                ["structure_modification", "filler_coupling", "performance_metrics", "mechanism"]
                if question_type == "formula_design"
                else []
            ),
            require_cross_kb=question_type == "cross_kb_synthesis",
            minimum_evidence_items=max(1, min(4, len(required_fields) or 1)),
        )


def _preclassified_required_fields(request: RAGWorkflowRequest) -> List[str]:
    rewrite = (request.constraints or {}).get("query_rewrite")
    if not isinstance(rewrite, dict):
        return []
    pre_plan = rewrite.get("pre_plan")
    if not isinstance(pre_plan, dict):
        return []
    fields = pre_plan.get("required_fields")
    if not isinstance(fields, list):
        return []
    return [str(field) for field in fields if str(field).strip()]


def _request_facets(request: RAGWorkflowRequest, normalized: str) -> List[str]:
    constraints = request.constraints or {}
    canonical = constraints.get("canonical_query")
    if isinstance(canonical, dict) and isinstance(canonical.get("request_facets"), list):
        facets = [str(value) for value in canonical["request_facets"] if str(value).strip()]
        if facets:
            return list(dict.fromkeys(facets))
    rewrite = constraints.get("query_rewrite")
    if isinstance(rewrite, dict):
        pre_plan = rewrite.get("pre_plan")
        if isinstance(pre_plan, dict):
            facets = pre_plan.get("request_facets")
            if isinstance(facets, list) and facets:
                return list(dict.fromkeys(str(value) for value in facets if str(value).strip()))

    canonical_tokens = {
        facet: facet.replace("_", " ")
        for facet in REQUEST_FACET_FIELDS
    }
    canonical_tokens.update(
        {
            "mechanism": "mechanism",
            "evidence_roles": "evidence roles",
            "recommendation": "recommendation",
        }
    )
    return [
        facet
        for facet, token in canonical_tokens.items()
        if token in normalized
    ]


def _preclassified_source_policy(request: RAGWorkflowRequest) -> SourcePolicy | None:
    rewrite = (request.constraints or {}).get("query_rewrite")
    if not isinstance(rewrite, dict):
        return None
    pre_plan = rewrite.get("pre_plan")
    if not isinstance(pre_plan, dict):
        return None
    policy = pre_plan.get("source_policy")
    if not isinstance(policy, dict):
        return None
    mode = str(policy.get("mode") or "any")
    if mode == "extended_only":
        mode = "journal_only"
    if mode in {"cn_thesis_only", "en_thesis_only"}:
        mode = "thesis_only"
    if mode not in {
        "journal_only",
        "thesis_only",
        "patent_only",
        "balanced",
        "any",
    }:
        mode = "any"
    return SourcePolicy(
        mode=mode,  # type: ignore[arg-type]
        require_journal=bool(policy.get("require_journal", mode == "journal_only")),
        require_thesis=bool(policy.get("require_thesis", mode == "thesis_only")),
        require_patent=bool(policy.get("require_patent", mode == "patent_only")),
        min_per_required_source=int(policy.get("min_per_required_source", 1) or 1),
    )


def _narrow_source_policy(preclassified: SourcePolicy, normalized: str) -> SourcePolicy:
    explicit = _explicit_source_policy(normalized)
    return explicit or preclassified


def _source_policy_for_entities(explicit_entities: List[str]) -> SourcePolicy:
    sources = required_sources_for_entities(explicit_entities)
    if sources == ["journal"]:
        return SourcePolicy(mode="journal_only", require_journal=True)
    if sources == ["thesis"]:
        return SourcePolicy(mode="thesis_only", require_thesis=True)
    if sources == ["patent"]:
        return SourcePolicy(mode="patent_only", require_patent=True)
    return SourcePolicy(
        mode="balanced",
        require_journal="journal" in sources,
        require_thesis="thesis" in sources,
        require_patent="patent" in sources,
        min_per_required_source=1,
    )


def _explicit_source_policy(normalized: str) -> SourcePolicy | None:
    has_thesis_id = bool(
        re.search(
            r"\b(?:Thesis-\d{3,}|CN_Thesis-\d{3,}|EN_Thesis-\d{3,}|THESIS-[A-Fa-f0-9-]+)\b",
            normalized,
            flags=re.IGNORECASE,
        )
    )
    has_journal_id = bool(
        re.search(r"\b(?:Journal-\d{3,}|SSBR-\d{3,}|EXT-[A-Fa-f0-9-]+)\b", normalized, flags=re.IGNORECASE)
    )
    has_patent_id = bool(
        re.search(
            r"\b(?:Patent-\d{3,}|PATENT-[A-Fa-f0-9-]+|(?:CN|EP|US|WO)[A-Z0-9]{6,})\b",
            normalized,
            flags=re.IGNORECASE,
        )
    )
    if has_thesis_id and not has_journal_id and not has_patent_id:
        return SourcePolicy(mode="thesis_only", require_thesis=True)
    if has_patent_id and not has_journal_id and not has_thesis_id:
        return SourcePolicy(mode="patent_only", require_patent=True)
    if has_journal_id and not has_thesis_id and not has_patent_id:
        return SourcePolicy(mode="journal_only", require_journal=True)
    if sum((has_journal_id, has_thesis_id, has_patent_id)) >= 2:
        return SourcePolicy(
            mode="balanced",
            require_journal=has_journal_id,
            require_thesis=has_thesis_id,
            require_patent=has_patent_id,
        )
    return None
