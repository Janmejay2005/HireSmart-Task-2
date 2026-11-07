"""
HireSmart Task 2 - Research Analytics & Thematic Synthesis Engine
Performs statistical computation of CSAT, Net Promoter Scores (NPS),
thematic feedback frequencies, severity cross-tabulations, and exports
a comprehensive multi-tab Excel workbook for audit and reporting.
"""

import os
import pandas as pd
import numpy as np

# Load Cleaned Datasets
s3_path = os.path.join("03_Analysis", "cleaned_dataset3_survey_feedback.csv")
s4_path = os.path.join("03_Analysis", "cleaned_dataset4_qualitative_feedback.csv")

df_s3 = pd.read_csv(s3_path)
df_s4 = pd.read_csv(s4_path)

print(f"Loaded Clean Survey Data (Data Set 3): {len(df_s3)} rows")
print(f"Loaded Clean Qualitative Feedback (Data Set 4): {len(df_s4)} rows")

# -------------------------------------------------------------------------
# 1. QUANTITATIVE SURVEY ANALYSIS (Data Set 3)
# -------------------------------------------------------------------------
likert_cols = [
    "JD_Clarity_Score",
    "Screening_Speed_Score",
    "Interview_Experience_Score",
    "Feedback_Timeliness_Score",
    "Offer_Transparency_Score",
    "Onboarding_Score"
]

# Overall Likert Means
overall_means = df_s3[likert_cols].mean().round(2).to_dict()

# NPS Calculation Function
def calc_nps(series):
    total = len(series)
    if total == 0:
        return 0.0
    promoters = (series >= 9).sum()
    detractors = (series <= 6).sum()
    return round(((promoters - detractors) / total) * 100, 1)

overall_nps = calc_nps(df_s3["Net_Promoter_Rating"])

# Cohort-specific Metrics
cohort_summary = []
for status, group in df_s3.groupby("Candidate_Status"):
    rec = {
        "Candidate_Status": status,
        "Respondent_Count": len(group),
        "Pct_of_Total": round((len(group) / len(df_s3)) * 100, 1),
        "Avg_JD_Clarity": round(group["JD_Clarity_Score"].mean(), 2),
        "Avg_Screening_Speed": round(group["Screening_Speed_Score"].mean(), 2),
        "Avg_Interview_Exp": round(group["Interview_Experience_Score"].mean(), 2),
        "Avg_Feedback_Timeliness": round(group["Feedback_Timeliness_Score"].mean(), 2),
        "Avg_Offer_Transparency": round(group["Offer_Transparency_Score"].mean(), 2),
        "Avg_Onboarding": round(group["Onboarding_Score"].dropna().mean(), 2) if not group["Onboarding_Score"].dropna().empty else np.nan,
        "NPS_Score": calc_nps(group["Net_Promoter_Rating"])
    }
    cohort_summary.append(rec)

df_cohort_summary = pd.DataFrame(cohort_summary).sort_values("Respondent_Count", ascending=False)

# Sourcing Channel Breakdown
channel_summary = []
for channel, group in df_s3.groupby("Sourcing_Channel"):
    rec = {
        "Sourcing_Channel": channel,
        "Respondent_Count": len(group),
        "Avg_JD_Clarity": round(group["JD_Clarity_Score"].mean(), 2),
        "Avg_Screening_Speed": round(group["Screening_Speed_Score"].mean(), 2),
        "Avg_Feedback_Timeliness": round(group["Feedback_Timeliness_Score"].mean(), 2),
        "NPS_Score": calc_nps(group["Net_Promoter_Rating"])
    }
    channel_summary.append(rec)

df_channel_summary = pd.DataFrame(channel_summary).sort_values("Respondent_Count", ascending=False)

# -------------------------------------------------------------------------
# 2. QUALITATIVE THEMATIC ANALYSIS (Data Set 4)
# -------------------------------------------------------------------------
theme_counts = df_s4["Primary_Theme"].value_counts().reset_index()
theme_counts.columns = ["Primary_Theme", "Feedback_Count"]
theme_counts["Pct_Share"] = round((theme_counts["Feedback_Count"] / len(df_s4)) * 100, 1)

# Sentiment breakdown
sentiment_counts = df_s4["Sentiment_Label"].value_counts().reset_index()
sentiment_counts.columns = ["Sentiment_Label", "Count"]
sentiment_counts["Pct_Share"] = round((sentiment_counts["Count"] / len(df_s4)) * 100, 1)

# Severity breakdown
severity_counts = df_s4["Severity_Rating"].value_counts().reset_index()
severity_counts.columns = ["Severity_Rating", "Count"]
severity_counts["Pct_Share"] = round((severity_counts["Count"] / len(df_s4)) * 100, 1)

# Stakeholder cross-tabulation
stakeholder_theme_crosstab = pd.crosstab(
    df_s4["Primary_Theme"],
    df_s4["Stakeholder_Type"],
    margins=True,
    margins_name="Total"
)

# Stage cross-tabulation
stage_theme_crosstab = pd.crosstab(
    df_s4["Hiring_Stage"],
    df_s4["Primary_Theme"],
    margins=True,
    margins_name="Total"
)

# Thematic Details Table (Theme, Sentiment, Severity, Sample Quote)
theme_details = []
for theme, group in df_s4.groupby("Primary_Theme"):
    sample_quote = group.iloc[0]["Verbatim_Feedback"]
    primary_sentiment = group["Sentiment_Label"].mode()[0]
    critical_pct = round(((group["Severity_Rating"] == "Critical").sum() / len(group)) * 100, 1)
    theme_details.append({
        "Primary_Theme": theme,
        "Total_Mentions": len(group),
        "Pct_Share": round((len(group) / len(df_s4)) * 100, 1),
        "Primary_Sentiment": primary_sentiment,
        "Critical_Severity_Pct": critical_pct,
        "Representative_Verbatim": sample_quote
    })

df_theme_details = pd.DataFrame(theme_details).sort_values("Total_Mentions", ascending=False)

# -------------------------------------------------------------------------
# 3. CONSOLIDATED KPI DICTIONARY
# -------------------------------------------------------------------------
kpi_dict = {
    "Total_Survey_Respondents_N": len(df_s3),
    "Total_Feedback_Records_N": len(df_s4),
    "Overall_Candidate_NPS": overall_nps,
    "Mean_JD_Clarity": overall_means["JD_Clarity_Score"],
    "Mean_Screening_Speed": overall_means["Screening_Speed_Score"],
    "Mean_Interview_Exp": overall_means["Interview_Experience_Score"],
    "Mean_Feedback_Timeliness": overall_means["Feedback_Timeliness_Score"],
    "Mean_Offer_Transparency": overall_means["Offer_Transparency_Score"],
    "Mean_Onboarding_Retained": round(df_s3[df_s3["Candidate_Status"] == "Hired_Active"]["Onboarding_Score"].mean(), 2),
    "Mean_Onboarding_EarlyExit": round(df_s3[df_s3["Candidate_Status"] == "Hired_Early_Exit_90d"]["Onboarding_Score"].mean(), 2),
    "Offer_Declined_NPS": df_cohort_summary[df_cohort_summary["Candidate_Status"] == "Offer_Declined"]["NPS_Score"].values[0],
    "Rejected_Screening_NPS": df_cohort_summary[df_cohort_summary["Candidate_Status"] == "Rejected_Screening"]["NPS_Score"].values[0],
    "Referral_NPS": df_channel_summary[df_channel_summary["Sourcing_Channel"] == "Employee Referrals"]["NPS_Score"].values[0],
    "Job_Portal_NPS": df_channel_summary[df_channel_summary["Sourcing_Channel"] == "Job Portals"]["NPS_Score"].values[0],
    "Negative_Sentiment_Pct": sentiment_counts[sentiment_counts["Sentiment_Label"] == "Negative"]["Pct_Share"].values[0],
    "Positive_Sentiment_Pct": sentiment_counts[sentiment_counts["Sentiment_Label"] == "Positive"]["Pct_Share"].values[0],
    "Neutral_Sentiment_Pct": sentiment_counts[sentiment_counts["Sentiment_Label"] == "Neutral"]["Pct_Share"].values[0],
}

print("\n=== RESEARCH KPI SUMMARY SCORECARD ===")
for k, v in kpi_dict.items():
    print(f"  {k:30s}: {v}")

# -------------------------------------------------------------------------
# 4. EXPORT TO MULTI-TAB EXCEL WORKBOOK
# -------------------------------------------------------------------------
excel_path = os.path.join("03_Analysis", "thematic_analysis_summary.xlsx")
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    pd.DataFrame(list(kpi_dict.items()), columns=["KPI_Metric", "Value"]).to_excel(writer, sheet_name="Master_KPIs", index=False)
    df_cohort_summary.to_excel(writer, sheet_name="CSAT_by_Cohort", index=False)
    df_channel_summary.to_excel(writer, sheet_name="CSAT_by_Channel", index=False)
    df_theme_details.to_excel(writer, sheet_name="Thematic_Feedback", index=False)
    stakeholder_theme_crosstab.to_excel(writer, sheet_name="Stakeholder_Crosstab")
    stage_theme_crosstab.to_excel(writer, sheet_name="Stage_Crosstab")

print(f"\nSuccessfully generated multi-sheet summary workbook: {excel_path}")
