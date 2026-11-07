"""
HireSmart Task 2 - Phase 3 Thematic & Analytics Tests
Verifies KPI calculation accuracy, Excel summary generation, and theme completeness.
"""

import os
import unittest
import pandas as pd

class TestPhase3ThematicAnalysis(unittest.TestCase):

    def setUp(self):
        self.excel_path = os.path.join("03_Analysis", "thematic_analysis_summary.xlsx")
        self.assertTrue(os.path.exists(self.excel_path), f"Missing summary excel: {self.excel_path}")
        self.xl = pd.ExcelFile(self.excel_path)

    def test_required_excel_sheets(self):
        expected_sheets = {"Master_KPIs", "CSAT_by_Cohort", "CSAT_by_Channel", "Thematic_Feedback", "Stakeholder_Crosstab", "Stage_Crosstab"}
        actual_sheets = set(self.xl.sheet_names)
        self.assertTrue(expected_sheets.issubset(actual_sheets), f"Missing sheets: {expected_sheets - actual_sheets}")

    def test_core_themes_represented(self):
        df_themes = pd.read_excel(self.excel_path, sheet_name="Thematic_Feedback")
        theme_names = set(df_themes["Primary_Theme"].values)
        required_themes = [
            "Delayed Feedback & Ghosting",
            "Weak Onboarding & Lack of Enablement",
            "Unclear Job Descriptions & Scope Creep",
            "Excessive Time-to-Hire & Competing Offers",
            "Recruiter Overload & Communication Breakdown",
            "Positive Interviewer Demeanor & Culture Glimpse"
        ]
        for rt in required_themes:
            self.assertIn(rt, theme_names, f"Missing primary theme: {rt}")

    def test_nps_mathematical_range(self):
        df_kpi = pd.read_excel(self.excel_path, sheet_name="Master_KPIs")
        kpi_map = dict(zip(df_kpi["KPI_Metric"], df_kpi["Value"]))
        overall_nps = kpi_map.get("Overall_Candidate_NPS")
        self.assertIsNotNone(overall_nps)
        self.assertTrue(-100.0 <= float(overall_nps) <= 100.0, f"NPS out of range: {overall_nps}")
        # In our diagnosed bottleneck environment, NPS should be negative
        self.assertLess(float(overall_nps), 0.0)

if __name__ == "__main__":
    unittest.main()
