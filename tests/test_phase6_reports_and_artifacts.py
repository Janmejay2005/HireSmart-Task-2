"""
HireSmart Task 2 - Phase 6 Reports & Artifacts Verification Tests
Tests existence, non-emptiness, and key section presence in final report artifacts.
"""

import os
import unittest

class TestPhase6ReportsAndArtifacts(unittest.TestCase):

    def test_markdown_report_structure(self):
        md_path = os.path.join("04_Reports", "HireSmart_Task2_Candidate_Employee_Research_Report.md")
        self.assertTrue(os.path.exists(md_path), f"Missing markdown report: {md_path}")
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read().lower()

        required_sections = [
            "executive summary",
            "objectives and how each one was met",
            "methodology and data used",
            "findings with root causes",
            "strategic implications",
            "security approach and test verification results",
            "decision log",
            "limitations and next steps"
        ]
        for section in required_sections:
            self.assertIn(section, content, f"Missing required section in report: {section}")

    def test_docx_report_exists(self):
        docx_path = os.path.join("04_Reports", "HireSmart_Task2_Candidate_Employee_Research_Report.docx")
        self.assertTrue(os.path.exists(docx_path), f"Missing docx report: {docx_path}")
        self.assertGreater(os.path.getsize(docx_path), 10000, "Docx report is suspiciously small")

    def test_dashboard_html_exists(self):
        dash_path = os.path.join("dashboard", "index.html")
        self.assertTrue(os.path.exists(dash_path), f"Missing dashboard index.html: {dash_path}")
        with open(dash_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("HireSmart", content)
        self.assertIn("Candidate & Employee Research", content)

if __name__ == "__main__":
    unittest.main()
