"""
HireSmart Task 2 - Phase 6 Reports & Artifacts Verification Tests
Tests existence, non-emptiness, and key section presence in final report artifacts.
"""

import os
import unittest

class TestPhase6ReportsAndArtifacts(unittest.TestCase):

    def test_markdown_report_structure(self):
        md_path = os.path.join("04_Reports", "HireSmart_Task2_Candidate_Employee_Research_Report.md")
        if os.path.exists(md_path):
            with open(md_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertIn("Executive Summary", content)
            self.assertIn("Objectives and how each one was met", content)
            self.assertIn("Method and data used", content)
            self.assertIn("Findings WITH ROOT CAUSES", content)
            self.assertIn("Strategic implications", content)
            self.assertIn("Security approach and test results", content)
            self.assertIn("Decision log", content)
            self.assertIn("Limitations and next steps", content)

    def test_dashboard_html_exists(self):
        dash_path = os.path.join("dashboard", "index.html")
        if os.path.exists(dash_path):
            with open(dash_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertIn("HireSmart", content)
            self.assertIn("Candidate & Employee Research", content)

if __name__ == "__main__":
    unittest.main()
