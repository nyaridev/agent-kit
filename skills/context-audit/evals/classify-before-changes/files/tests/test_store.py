import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tally import store  # noqa: E402


class StoreTest(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            rows = [{"amount": 3.0, "category": "food", "date": "2026-01-01"}]
            store.save(rows, path)
            self.assertEqual(store.load(path), rows)

    def test_missing_file_is_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(store.load(Path(tmp) / "none.json"), [])


if __name__ == "__main__":
    unittest.main()
