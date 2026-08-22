"""Evidence sufficiency evaluator with graded comparison/formula output."""

from __future__ import annotations

import os
from typing import Dict, List

from .domain_ontology import entity_matches
from .formula_analysis import analyze_formula_evidence
from .models import EvidencePool, EvidenceSufficiencyReport, SSBRQueryPlan


class EvidenceSufficiencyEvaluator:
    """Apply hard numeric safety while allowing useful evidence-bounded output."""

    def evaluate(self, plan: SSBRQueryPlan, evidence_pool: EvidencePool) -> EvidenceSufficiencyReport:
        policy = os.environ.get("RAG_V2_EVIDENCE_POLICY", "graded").strip().lower()
        if policy != "strict" and plan.question_type == "comparison":
            return self._graded_comparison(plan, evidence_pool)
        if policy != "strict" and plan.question_type == "formula_design":
            return self._graded_formula(plan, evidence_pool)
        return self._strict_report(plan, evidence_pool)

    def _graded_comparison(
        self, plan: SSBRQueryPlan, pool: EvidencePool
    ) -> EvidenceSufficiencyReport:
        required = list(plan.sufficiency_profile.require_comparison_sides)
        covered = [side for side in required if self._has_entity(pool, side)]
        missing = [side for side in required if side not in covered]
        coverage = self._coverage("comparison_sides", required, covered)
        warnings = self._conflict_warnings(pool)

        if not pool.items or (required and not covered):
            return EvidenceSufficiencyReport(
                status="insufficient",
                missing_requirements=[
                    "no_retrieved_evidence" if not pool.items else "no_qualified_comparison_evidence",
                    *[f"comparison_side:{side}" for side in missing],
                ],
                allowed_answer_modes=["no_evidence"],
                blocked_claim_types=["all"],
                rationale="No qualified evidence supports either requested comparison side.",
                coverage=coverage,
                output_mode="no_evidence",
                scoped_conflicts=list(pool.conflicts),
                warnings=warnings,
            )
        if required and len(covered) == len(required):
            mode = "comparison_with_warnings" if pool.conflicts else "evidence_comparison"
            status = "sufficient"
            allowed = ["evidence_comparison", "qualitative_comparison"]
            rationale = "Evidence is available for every normalized comparison side."
        else:
            mode = "one_sided_comparison" if covered else "comparison_guidance"
            status = "partial"
            allowed = ["one_sided_comparison", "qualitative_comparison"]
            rationale = "Only part of the requested comparison is supported by evidence."
        blocked = ["unsupported_numeric_claims"]
        if missing:
            blocked.append("comparative_superiority_for_missing_sides")
        if pool.conflicts:
            blocked.append("conflicting_metric_context_claims")
        return EvidenceSufficiencyReport(
            status=status,
            missing_requirements=[f"comparison_side:{side}" for side in missing],
            allowed_answer_modes=allowed,
            blocked_claim_types=blocked,
            rationale=rationale,
            coverage=coverage,
            output_mode=mode,
            scoped_conflicts=list(pool.conflicts),
            warnings=warnings,
        )

    def _graded_formula(
        self, plan: SSBRQueryPlan, pool: EvidencePool
    ) -> EvidenceSufficiencyReport:
        required = list(plan.sufficiency_profile.require_formula_categories)
        available = {
            category for item in pool.items for category in item.evidence_categories
        }
        covered = [category for category in required if category in available]
        missing = [category for category in required if category not in available]
        coverage = self._coverage("formula_categories", required, covered)
        warnings = self._conflict_warnings(pool)
        analysis = analyze_formula_evidence(pool)
        decision = dict(analysis.get("decision_coverage", {}) or {})
        decision_missing = list(decision.get("missing", []) or [])

        if not pool.items or not analysis.get("facts"):
            return EvidenceSufficiencyReport(
                status="insufficient",
                missing_requirements=[
                    "no_retrieved_evidence" if not pool.items else "no_qualified_formula_evidence",
                    *[f"formula_category:{category}" for category in missing],
                ],
                allowed_answer_modes=["no_evidence"],
                blocked_claim_types=["all"],
                rationale="No qualified formula evidence category is available.",
                coverage=coverage,
                formula_decision_coverage=decision,
                output_mode="no_evidence",
                scoped_conflicts=list(pool.conflicts),
                warnings=warnings,
            )
        coherent_candidate = bool(decision.get("primary_route") and decision.get("filler_coupling"))
        both_targets = bool(decision.get("wet_grip") and decision.get("rolling_resistance"))
        at_least_one_target = bool(decision.get("wet_grip") or decision.get("rolling_resistance"))
        if coherent_candidate and both_targets:
            status = "sufficient"
            output_mode = "evidence_formula"
            allowed = ["evidence_formula", "qualitative_formula"]
            rationale = "A coherent SSBR candidate covers both requested performance targets."
        elif coherent_candidate and at_least_one_target:
            status = "partial"
            output_mode = "qualitative_formula"
            allowed = ["qualitative_formula", "evidence_guidance"]
            rationale = "A coherent SSBR candidate is available, but part of the target or parameter evidence is missing."
        else:
            status = "insufficient"
            output_mode = "formula_evidence_guidance"
            allowed = ["evidence_guidance"]
            rationale = "Retrieved formula evidence is fragmented and does not form a coherent SSBR candidate."
        blocked = ["unsupported_numeric_claims", "exact_formula_values_without_evidence"]
        if pool.conflicts:
            blocked.append("conflicting_metric_context_claims")
        return EvidenceSufficiencyReport(
            status=status,
            missing_requirements=[
                *[f"formula_category:{category}" for category in missing],
                *[f"formula_decision:{field}" for field in decision_missing],
            ],
            allowed_answer_modes=allowed,
            blocked_claim_types=blocked,
            rationale=rationale,
            coverage=coverage,
            formula_decision_coverage=decision,
            output_mode=output_mode,
            scoped_conflicts=list(pool.conflicts),
            warnings=warnings,
        )

    @staticmethod
    def _coverage(kind: str, required: List[str], covered: List[str]) -> Dict[str, object]:
        missing = [item for item in required if item not in covered]
        return {
            "kind": kind,
            "required": required,
            "covered": covered,
            "missing": missing,
            "required_count": len(required),
            "covered_count": len(covered),
            "ratio": len(covered) / len(required) if required else 1.0,
        }

    @staticmethod
    def _has_entity(pool: EvidencePool, required_entity: str) -> bool:
        return any(
            entity_matches(entity_id, required_entity)
            for item in pool.items
            for entity_id in item.entity_ids
        )

    @staticmethod
    def _conflict_warnings(pool: EvidencePool) -> List[str]:
        return [
            "Conflicting values are limited to metric/context scope: "
            f"{item.get('metric_name')} ({item.get('condition_signature')})."
            for item in pool.conflicts
        ]

    def _strict_report(
        self, plan: SSBRQueryPlan, evidence_pool: EvidencePool
    ) -> EvidenceSufficiencyReport:
        missing: List[str] = []
        blocked: List[str] = []
        items = evidence_pool.items

        if len(items) < plan.sufficiency_profile.minimum_evidence_items:
            missing.append(
                f"at least {plan.sufficiency_profile.minimum_evidence_items} evidence item(s); found {len(items)}"
            )
        if evidence_pool.conflicts:
            blocked.append("conflicting_numeric_conclusion")
        if plan.sufficiency_profile.require_numeric:
            numeric_items = [
                item
                for item in items
                if item.value and item.unit and item.evidence_text and item.numeric_evidence_eligible
            ]
            if not numeric_items:
                missing.append("numeric value with unit, source, evidence_text, and eligibility")
                blocked.append("numeric_claim")
            thesis_without_page = [
                item
                for item in items
                if item.source_type == "thesis" and item.value and item.unit and not item.page
            ]
            if thesis_without_page:
                missing.append("page evidence for thesis numeric values")
                blocked.append("thesis_numeric_calculation")
        for side in plan.sufficiency_profile.require_comparison_sides:
            if not self._has_entity(evidence_pool, side):
                missing.append(f"supporting evidence for comparison object: {side}")
                blocked.append("comparative_superiority")
        categories = {
            category for item in items for category in item.evidence_categories
        }
        for category in plan.sufficiency_profile.require_formula_categories:
            if category not in categories:
                missing.append(f"formula evidence category: {category}")
        if any(req.startswith("formula evidence category") for req in missing):
            blocked.append("definitive_formula")
        if plan.sufficiency_profile.require_cross_kb:
            distribution = evidence_pool.source_distribution()
            if distribution.get("journal", 0) <= 0:
                missing.append("journal evidence for cross-kb synthesis")
            if distribution.get("thesis", 0) <= 0:
                missing.append("thesis evidence for cross-kb synthesis")
            if distribution.get("patent", 0) <= 0:
                missing.append("patent evidence for cross-kb synthesis")

        if evidence_pool.conflicts:
            status = "conflict"
            allowed = ["conflict-aware summary", "evidence table"]
            rationale = "Conflicting metric values were found; no automatic averaging is allowed."
        elif missing:
            status = "partial" if items else "insufficient"
            allowed = ["bounded answer", "insufficiency explanation"]
            rationale = "Required evidence is missing: " + "; ".join(missing)
        else:
            status = "sufficient"
            allowed = ["evidence-bound answer"]
            rationale = "All hard evidence requirements for this query plan are satisfied."
        return EvidenceSufficiencyReport(
            status=status,  # type: ignore[arg-type]
            missing_requirements=missing,
            allowed_answer_modes=allowed,
            blocked_claim_types=sorted(set(blocked)),
            rationale=rationale,
            coverage={},
            output_mode="strict",
            scoped_conflicts=list(evidence_pool.conflicts),
            warnings=self._conflict_warnings(evidence_pool),
        )
