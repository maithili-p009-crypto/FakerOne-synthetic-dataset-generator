
import unittest
import os

from src.report_generator import generate_data_quality_report


class TestReportGenerator(unittest.TestCase):

    def test_html_report_exists(self):
        generate_data_quality_report()

        report_path = "reports/data_quality_report.html"

        self.assertTrue(os.path.exists(report_path))

    def test_html_report_has_content(self):
        report_path = "reports/data_quality_report.html"

        with open(report_path, "r", encoding="utf-8") as file:
            content = file.read()

        self.assertGreater(len(content), 0)
        self.assertIn("<html", content.lower())
        self.assertIn("Distribution Evaluation", content)
        self.assertIn("Correlation", content)


if __name__ == "__main__":
    unittest.main()
