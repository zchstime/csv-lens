import tempfile
import unittest
from pathlib import Path

from csv_lens.__main__ import infer, markdown, profile


class ISOColumns(unittest.TestCase):
    def test_report_and_missing_values(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.csv"
            path.write_text(
                "day,created\n"
                "2024-02-29,2024-02-29T12:30:45Z\n"
                ",2024-03-01T04:05:06.789+01:00\n"
            )
            result = profile(path)
        report = markdown(result)
        self.assertIn("| day | date | 1 | 2 | — | no |", report)
        self.assertIn("| created | datetime | 0 | 2 | — | no |", report)

    def test_mixed_or_invalid_values_stay_text(self):
        for values in [
            ["2024-01-01", "2024-01-02", "01/03/2024"],
            ["2024-01-01", "2024-01-01T00:00"],
            ["2023-02-29"],
            ["2024-01-01T25:00:00"],
            ["2024-01-01x12:00"],
        ]:
            with self.subTest(values=values):
                self.assertEqual(infer(values), "text")

    def test_existing_types(self):
        self.assertEqual(infer(["20240101", "20240102"]), "integer")
        self.assertEqual(infer(["555-010-1234"]), "phone")
        self.assertEqual(infer(["555-010-1234", "555-010-5678", "2024-02-29"]), "phone")
        self.assertEqual(infer(["", "  "]), "empty")
