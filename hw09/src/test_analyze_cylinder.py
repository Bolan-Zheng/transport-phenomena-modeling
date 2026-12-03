"""Small regression tests; run: python -m unittest discover -s hw09/src -p 'test_*.py'."""
import tempfile
from pathlib import Path
import unittest
from analyze_cylinder import read_export, merge, time_mean, frequency, statistics, build_outputs


class CylinderTests(unittest.TestCase):
    def test_time_weighted_mean(self):
        self.assertAlmostEqual(time_mean([0, 1, 3], [0, 2, 2]), 5 / 3)

    def test_misaligned_exports_rejected(self):
        with self.assertRaises(ValueError):
            merge([("0", "1"), ("1", "2")], [("0", "3"), ("2", "4")])

    def test_constant_tail_has_no_frequency(self):
        self.assertIsNone(frequency([0, 1, 2, 3], [1, 1 + 1e-14, 1, 1], 1))

    def test_crossing_frequency(self):
        self.assertAlmostEqual(frequency(list(range(9)), [-1, 1, -1, 1, -1, 1, -1, 1, -1], 0), .5)

    def test_missing_window_endpoint_rejected(self):
        with self.assertRaises(ValueError):
            statistics([("0", "1", "2"), ("2", "1", "2")], 1, 2)

    def test_bad_csv_rejected(self):
        for text in ("0,1\n0,2\n", "0,nan\n1,2\n", "% Nodes,3\n0,1\n1,2\n"):
            with self.subTest(text=text), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "bad.csv"
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read_export(path)

    def test_repository_exports(self):
        outputs = build_outputs()
        self.assertEqual(len(outputs), 3)
        summary = next(value for path, value in outputs.items() if path.name.endswith("Summary.csv"))
        self.assertIn("CL_Strouhal", summary)


if __name__ == "__main__":
    unittest.main()
