import unittest

from scripts import doctor


class DoctorModeTests(unittest.TestCase):
    def test_default_mode_is_quick(self) -> None:
        args = doctor.parse_args([])
        self.assertEqual(doctor.mode_from_args(args), "quick")

    def test_online_and_full_modes_extend_quick_checks(self) -> None:
        quick = doctor.checks_for_mode("quick")
        online = doctor.checks_for_mode("online")
        full = doctor.checks_for_mode("full")

        self.assertGreater(len(online), len(quick))
        self.assertGreater(len(full), len(online))
        self.assertIn(("Embedding API", "check_embedding"), online)
        self.assertIn(("Reranker", "check_reranker"), full)

    def test_default_web_port_is_english_port(self) -> None:
        status, detail = doctor.check_web_entry()
        self.assertEqual(status, "PASS")
        self.assertIn("7862", detail)


if __name__ == "__main__":
    unittest.main()
