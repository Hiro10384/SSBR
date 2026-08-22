import unittest
from pathlib import Path

import yaml


class RagV2GoldenQuerySetTests(unittest.TestCase):
    def test_v2_golden_query_set_covers_required_scope(self) -> None:
        path = Path("evaluation/test_queries_v2.yaml")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        queries = data["queries"]

        self.assertGreaterEqual(len(queries), 60)
        self.assertEqual(
            {item["task_type"] for item in queries},
            {"answer", "synthesize", "design_formula", "compare"},
        )
        self.assertEqual(
            {item["question_type"] for item in queries},
            {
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
                "abstention",
            },
        )


if __name__ == "__main__":
    unittest.main()
