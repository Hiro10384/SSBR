import unittest

from scripts.report_quality_remediation import build_report, choose_action
from scripts.quality_scorer import _parse_frontmatter_anywhere


class QualityRemediationTests(unittest.TestCase):
    def test_markdown_horizontal_rules_are_not_treated_as_yaml_mapping(self) -> None:
        content = "Retrieved evidence\n\n---\n\nEnglish prose only\n\n---\n"
        self.assertEqual(_parse_frontmatter_anywhere(content), {})

    def test_rejected_records_are_excluded_by_default(self) -> None:
        action = choose_action(
            {"overall_score": 0.04, "missing_fields": ["kb_status: rejected"]},
            {"status": "rejected"},
        )
        self.assertIn("keep rejected", action)
        self.assertIn("explicit validity queries", action)

    def test_missing_source_metadata_gets_metadata_action(self) -> None:
        action = choose_action(
            {"overall_score": 0.45, "missing_fields": ["doi", "paper_title"]},
            {"status": "partial"},
        )
        self.assertIn("fix source metadata", action)
        self.assertIn("review partial manifest status", action)

    def test_report_contains_ordered_lowest_samples(self) -> None:
        scores = {
            "SSBR-002": {"overall_score": 0.90, "missing_fields": []},
            "SSBR-100": {"overall_score": 0.04, "missing_fields": ["kb_status: rejected"]},
        }
        manifest = {
            "SSBR-002": {"status": "complete"},
            "SSBR-100": {"status": "rejected"},
        }

        report = build_report(scores, manifest, top_n=2)

        self.assertIn("Average score: 47.0%", report)
        self.assertIn("| 1 | SSBR-100 | 4.0% | rejected |", report)
        self.assertIn("| 2 | SSBR-002 | 90.0% | complete |", report)


if __name__ == "__main__":
    unittest.main()
