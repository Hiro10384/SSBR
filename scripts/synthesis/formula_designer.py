"""Evidence-grounded formulation recommendations for the English SSBR KB."""

import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from models import SampleSummary, FormulaRecommendation, ConfidenceTag


KNOWN_CONFLICTS = [
    ("tensile strength", "elongation at break", "higher reinforcement can reduce extensibility"),
    ("wet grip", "rolling resistance", "both indicators require an evidence-based balance"),
    ("hardness", "elasticity", "higher hardness can reduce elasticity"),
]


class FormulaDesigner:
    """Build recommendations without inventing unreported groups or ranges."""

    def __init__(self, min_supporting_samples: int = 2):
        self.min_supporting_samples = min_supporting_samples

    def detect_conflicts(
        self, target_properties: Dict[str, str]
    ) -> List[Tuple[str, str, str]]:
        normalized = {str(k).lower(): str(v).lower() for k, v in target_properties.items()}
        conflicts = []
        for prop1, prop2, reason in KNOWN_CONFLICTS:
            if prop1 not in normalized or prop2 not in normalized:
                continue
            value1, value2 = normalized[prop1], normalized[prop2]
            extreme1 = any(word in value1 for word in ("high", "best", "max"))
            extreme2 = any(word in value2 for word in ("high", "low", "best", "min", "max"))
            if extreme1 and extreme2:
                conflicts.append((prop1, prop2, reason))
        return conflicts

    def design_formula(
        self,
        target_properties: Dict[str, str],
        samples: List[SampleSummary],
        constraints: Optional[Dict[str, str]] = None,
    ) -> FormulaRecommendation:
        usable = [sample for sample in samples if not self._is_rejected(sample)]
        best_match = self._find_best_match(target_properties, usable)
        selected = best_match or (usable[0] if usable else None)

        if selected:
            group = self._reported(selected.functional_group)
            degree = self._reported(selected.functionalization_degree)
            supporting = [selected.sample_id]
            confidence = (
                ConfidenceTag.MEDIUM
                if len(usable) >= self.min_supporting_samples
                else ConfidenceTag.LOW
            )
        else:
            group = "not reported"
            degree = "not reported"
            supporting = []
            confidence = ConfidenceTag.LOW

        conflicts = self.detect_conflicts(target_properties)
        trade_offs = [
            f"{prop1} and {prop2} require a trade-off: {reason}"
            for prop1, prop2, reason in conflicts
        ]
        rationale = [
            f"Reported candidate strategy: {group}; reported degree: {degree}.",
            (
                f"The recommendation is limited to evidence in {len(usable)} retrieved "
                "samples; unreported formulation parameters remain unspecified."
            ),
        ]

        return FormulaRecommendation(
            target_properties=target_properties,
            recommended_functional_group=group,
            recommended_degree=degree,
            recommended_filler=self._reported_filler(selected),
            expected_performance=self._reported_performance(selected),
            rationale=rationale,
            supporting_samples=supporting,
            trade_offs=trade_offs,
            warnings=self._safety_warnings(selected),
            confidence=confidence,
        )

    def _find_best_match(
        self, target_properties: Dict[str, str], samples: List[SampleSummary]
    ) -> Optional[SampleSummary]:
        best_sample = None
        best_score = -1
        for sample in samples:
            evidence = " ".join(
                value for value in [
                    sample.evidence_summary,
                    sample.mechanical_evidence,
                    sample.thermal_dynamic_evidence,
                    sample.morphology_evidence,
                    sample.application,
                ] if value
            ).lower()
            score = sum(
                1
                for prop in target_properties
                if any(token in evidence for token in re.findall(r"[a-z]+", prop.lower()))
            )
            score += int(sample.quality_score * 2)
            if score > best_score:
                best_score, best_sample = score, sample
        return best_sample

    def _reported_performance(
        self, sample: Optional[SampleSummary]
    ) -> Dict[str, str]:
        if not sample:
            return {}
        expected: Dict[str, str] = {}
        for field, label in [
            ("tensile_strength", "tensile strength"),
            ("elongation", "elongation at break"),
            ("tg", "Tg"),
            ("tan_delta_0c", "tan delta at 0 C"),
            ("tan_delta_60c", "tan delta at 60 C"),
            ("payne_effect", "Payne effect"),
        ]:
            value = getattr(sample, field, None)
            if value and str(value).lower() not in {"not reported", "unknown", "-"}:
                expected[label] = str(value)
        if not expected and sample.evidence_summary:
            expected["qualitative evidence"] = sample.evidence_summary
        return expected

    def _reported_filler(self, sample: Optional[SampleSummary]) -> Optional[str]:
        if not sample:
            return None
        value = self._reported(sample.filler_system)
        return None if value == "not reported" else value

    def _safety_warnings(self, sample: Optional[SampleSummary]) -> List[str]:
        if not sample:
            return []
        text = f"{sample.reagent} {sample.functional_group}".lower()
        warnings = []
        if "isocyanate" in text:
            warnings.append("Isocyanates require appropriate ventilation and exposure controls.")
        if "acrylic acid" in text:
            warnings.append("Acrylic acid is corrosive and requires appropriate PPE.")
        return warnings

    def _reported(self, value: Optional[str]) -> str:
        if value is None or not str(value).strip():
            return "not reported"
        text = str(value).strip()
        return "not reported" if text.lower() in {"unknown", "-", "n/a", "none"} else text

    def _is_rejected(self, sample: SampleSummary) -> bool:
        return (sample.kb_status or "").lower() == "rejected"

    def _extract_numeric(self, text: Any) -> Optional[float]:
        match = re.search(r"(-?\d+\.?\d*)", str(text)) if text is not None else None
        return float(match.group(1)) if match else None


_designer_instance: Optional[FormulaDesigner] = None


def get_formula_designer(min_supporting_samples: int = 2) -> FormulaDesigner:
    global _designer_instance
    if _designer_instance is None:
        _designer_instance = FormulaDesigner(min_supporting_samples)
    return _designer_instance
