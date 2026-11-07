"""
HireSmart Task 2 - Phase 2 Data Hygiene Tests
Verifies row counts, column schemas, de-duplication, and score boundaries.
"""

import os
import unittest
import pandas as pd

class TestPhase2DataHygiene(unittest.TestCase):

    def setUp(self):
        self.s3_clean_path = os.path.join("03_Analysis", "cleaned_dataset3_survey_feedback.csv")
        self.s4_clean_path = os.path.join("03_Analysis", "cleaned_dataset4_qualitative_feedback.csv")
        self.assertTrue(os.path.exists(self.s3_clean_path), "Missing clean dataset 3")
        self.assertTrue(os.path.exists(self.s4_clean_path), "Missing clean dataset 4")
        self.df_s3 = pd.read_csv(self.s3_clean_path)
        self.df_s4 = pd.read_csv(self.s4_clean_path)

    def test_row_counts(self):
        self.assertEqual(len(self.df_s3), 820, f"Expected 820 survey records, found {len(self.df_s3)}")
        self.assertEqual(len(self.df_s4), 250, f"Expected 250 qualitative feedback records, found {len(self.df_s4)}")

    def test_no_duplicate_respondents(self):
        self.assertEqual(self.df_s3["Respondent_ID"].nunique(), 820, "Duplicate respondent IDs detected in Data Set 3")
        self.assertEqual(self.df_s4["Feedback_ID"].nunique(), 250, "Duplicate feedback IDs detected in Data Set 4")

    def test_score_boundaries(self):
        likert_cols = [
            "JD_Clarity_Score",
            "Screening_Speed_Score",
            "Interview_Experience_Score",
            "Feedback_Timeliness_Score",
            "Offer_Transparency_Score"
        ]
        for col in likert_cols:
            self.assertTrue((self.df_s3[col] >= 1).all() and (self.df_s3[col] <= 5).all(), f"Out of bounds in {col}")

        # NPS check [0, 10]
        self.assertTrue((self.df_s3["Net_Promoter_Rating"] >= 0).all() and (self.df_s3["Net_Promoter_Rating"] <= 10).all())

        # Onboarding score check (for non-nulls)
        onb = self.df_s3["Onboarding_Score"].dropna()
        self.assertTrue((onb >= 1).all() and (onb <= 5).all())

    def test_sentiment_labels(self):
        valid_sentiments = {"Negative", "Neutral", "Positive"}
        actual_sentiments = set(self.df_s4["Sentiment_Label"].unique())
        self.assertTrue(actual_sentiments.issubset(valid_sentiments), f"Invalid sentiments: {actual_sentiments}")

if __name__ == "__main__":
    unittest.main()
