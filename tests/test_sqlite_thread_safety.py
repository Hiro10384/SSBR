import tempfile
import threading
import unittest
from pathlib import Path

from scripts.utils.field_index import FieldIndex
from scripts.utils.lexical_index import LexicalIndex


class SQLiteThreadSafetyTests(unittest.TestCase):
    def _assert_usable_from_worker(self, index, source_type: str) -> None:
        index.source_count(source_type)
        errors = []

        def worker() -> None:
            try:
                index.source_count(source_type)
            except Exception as exc:  # pragma: no cover - assertion below reports the original error
                errors.append(exc)

        thread = threading.Thread(target=worker)
        thread.start()
        thread.join(timeout=10)
        self.assertFalse(thread.is_alive(), "SQLite worker thread did not complete")
        self.assertEqual(errors, [])

    def test_lexical_index_uses_a_connection_per_thread(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self._assert_usable_from_worker(LexicalIndex(Path(tmp) / "lexical.sqlite"), "journal")

    def test_field_index_uses_a_connection_per_thread(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self._assert_usable_from_worker(FieldIndex(Path(tmp) / "field.sqlite"), "journal")


if __name__ == "__main__":
    unittest.main()
