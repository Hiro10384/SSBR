"""Evidence sufficiency gates for strict SSBR RAG v2."""

from __future__ import annotations

from typing import List

from .rag_v2_models import EvidencePool, EvidenceSufficiencyReport, SSBRQueryPlan


class EvidenceSufficiencyEvaluator:
    """Decide whether fused evidence can support the requested answer."""

    def evaluate(self, plan: SSBRQueryPlan, pool: EvidencePool) -> EvidenceSufficiencyReport:
        missing: List[str] = []
        blocked: List[str] = []
        profile = plan.sufficiency_profile

        if not pool.items:
            return EvidenceSufficiencyReport(
                status="insufficient",
                missing_requirements=["no_retrieved_evidence"],
                allowed_answer_modes=["abstention"],
                blocked_claim_types=["all"],
                rationale="No fused evidence items are available.",
            )

        if len(pool.items) < profile.min_supporting_items:
            missing.append(f"min_supporting_items:{profile.min_supporting_items}")

        if pool.conflicts:
            blocked.append("conflicting_numeric_or_metric_claims")

        if profile.require_numeric_evidence:
            numeric_items = [item for item in pool.items if item.value and item.numeric_evidence_eligible]
            if not numeric_items:
                missing.append("numeric_evidence_with_unit_and_source")
                blocked.append("numeric_claims")
            thesis_bad = [
                item for item in pool.items
                if item.source_type == "thesis" and item.value and not item.page
            ]
            if thesis_bad and profile.require_page_for_thesis_numeric:
                missing.append("thesis_numeric_page_evidence")
                blocked.append("thesis_numeric_claims")

        for source in profile.require_source_coverage:
            if pool.source_distribution().get(source, 0) == 0:
                missing.append(f"source_coverage:{source}")

        for arm in profile.require_comparison_arms:
            if not any((item.comparison_arm or "").lower() == arm.lower() for item in pool.items):
                missing.append(f"comparison_arm:{arm}")
                blocked.append("comparative_superiority_claims")

        if profile.require_evidence_categories:
            categories = self._categories(pool)
            for category in profile.require_evidence_categories:
                if category not in categories:
                    missing.append(f"evidence_category:{category}")
            if missing:
                blocked.append("deterministic_formula_design")

        if pool.conflicts:
            status = "conflict"
            modes = ["conflict_summary", "abstention"]
            rationale = "Evidence contains conflicting metric values that must be surfaced rather than averaged."
        elif missing:
            status = "partial" if pool.items else "insufficient"
            modes = ["bounded_answer", "abstention"]
            rationale = "Evidence is available but does not satisfy all strict requirements."
        else:
            status = "sufficient"
            modes = ["direct_answer", "bounded_answer"]
            rationale = "Fused evidence satisfies the strict profile for this query type."

        return EvidenceSufficiencyReport(
            status=status,
            missing_requirements=sorted(set(missing)),
            allowed_answer_modes=modes,
            blocked_claim_types=sorted(set(blocked)),
            rationale=rationale,
        )

    def _categories(self, pool: EvidencePool) -> set[str]:
        categories: set[str] = set()
        for item in pool.items:
            fields = set(item.matched_fields)
            text = (item.evidence_text or "").lower()
            if fields & {"functional_group", "functionalization_degree", "mn", "mw", "pdi"}:
                categories.add("structure")
            if fields & {"tensile_strength", "elongation", "tg", "tan_delta_0c", "tan_delta_60c", "payne_effect", "hardness", "modulus"}:
                categories.add("performance")
            if fields & {"temperature", "time", "solvent", "initiator", "coupling_agent", "filler"}:
                categories.add("processing")
            if "mechanism" in text or "interaction" in text or "silica" in text or "filler" in text:
                categories.add("mechanism")
        return categories
