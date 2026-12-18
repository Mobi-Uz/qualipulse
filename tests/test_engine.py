import unittest
from qualipulse.engine import QualityEngine, QualityReport

class TestQualityEngine(unittest.TestCase):
    def test_empty_dataset(self):
        engine = QualityEngine([])
        report = engine.evaluate()
        self.assertEqual(report.total_rows, 0)
        self.assertEqual(report.score, 0.0)
        self.assertIn("Dataset is empty", report.anomalies)

    def test_valid_dataset(self):
        data = [
            {"id": 1, "name": "Alice", "age": 30},
            {"id": 2, "name": "Bob", "age": 25},
            {"id": 3, "name": None, "age": 35}
        ]
        engine = QualityEngine(data)
        report = engine.evaluate()
        self.assertEqual(report.total_rows, 3)
        self.assertGreater(report.score, 0.0)
        self.assertIn("name", report.metrics)
        self.assertIn("age", report.metrics)

    def test_invalid_input_type(self):
        with self.assertRaises(TypeError):
            QualityEngine("not-a-list")

    def test_report_to_dict(self):
        report = QualityReport(1, 100.0, [], {"test": 1})
        d = report.to_dict()
        self.assertEqual(d["total_rows"], 1)
        self.assertEqual(d["score"], 100.0)
        self.assertEqual(d["anomalies"], [])
        self.assertEqual(d["metrics"], {"test": 1})

if __name__ == "__main__":
    unittest.main()
