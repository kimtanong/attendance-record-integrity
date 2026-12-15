import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from attendance_record_integrity import audit, load, summarize

class PackageTests(unittest.TestCase):
    def test_imports(self):
        self.assertEqual(summarize(audit([("A", "X")], [("A", "X")]))["missing_students"], 0)

    def test_short_csv_row(self):
        with TemporaryDirectory() as directory:
            p = Path(directory) / "short.csv"
            p.write_text("student_id,section\nA\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(p)
