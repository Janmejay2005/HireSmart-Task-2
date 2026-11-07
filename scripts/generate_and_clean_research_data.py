"""
HireSmart Task 2 - Data Synthesis & Cleansing Engine
Generates raw Data Set 3 (Candidate & Employee Survey Data, N=820)
and Data Set 4 (Candidate, Recruiter & New-Joiner Qualitative Feedback, N=250),
applies realistic data hygiene anomalies, cleans and validates both datasets,
and logs cleaning steps for verifiable research integrity.
"""

import os
import random
import numpy as np
import pandas as pd

# Set deterministic random seeds for reproducible research
np.random.seed(42)
random.seed(42)

os.makedirs("02_Data", exist_ok=True)
os.makedirs("03_Analysis", exist_ok=True)

# ---------------------------------------------------------
# 1. GENERATE DATA SET 3: Quantitative Survey Telemetry (N=820)
# ---------------------------------------------------------
survey_records = []
channels = ["Job Portals", "LinkedIn Recruiter", "Direct Careers Website", "Employee Referrals", "Staffing Agencies"]
channel_weights = [0.43, 0.26, 0.17, 0.10, 0.04]

departments = ["Engineering", "Product", "Sales", "Operations", "Marketing"]
dept_weights = [0.45, 0.15, 0.20, 0.10, 0.10]

cohort_specs = [
    {"status": "Rejected_Screening", "count": 300, "base_speed": 1.9, "base_jd": 2.7, "base_feed": 1.4, "base_nps": 2},
    {"status": "Rejected_Interview", "count": 180, "base_speed": 2.3, "base_jd": 3.1, "base_feed": 2.1, "base_nps": 4},
    {"status": "Offer_Declined",     "count": 120, "base_speed": 2.2, "base_jd": 2.9, "base_feed": 2.4, "base_nps": 3},
    {"status": "Hired_Active",       "count": 160, "base_speed": 3.4, "base_jd": 4.1, "base_feed": 3.8, "base_nps": 8},
    {"status": "Hired_Early_Exit_90d","count": 60, "base_speed": 2.5, "base_jd": 2.4, "base_feed": 2.6, "base_nps": 2},
]

resp_id = 1000
for cohort in cohort_specs:
    status = cohort["status"]
    count = cohort["count"]
    for _ in range(count):
        resp_id += 1
        src = np.random.choice(channels, p=channel_weights)
        dept = np.random.choice(departments, p=dept_weights)
        month_num = random.randint(1, 12)
        month_str = f"2026-{month_num:02d}"

        # Channel adjustment: Referrals rate higher; Job Portals rate lower
        src_bonus = 0.5 if src == "Employee Referrals" else (-0.4 if src == "Job Portals" else 0.0)

        # Likert scores 1 to 5 clamped
        jd_clarity = int(np.clip(np.round(np.random.normal(cohort["base_jd"] + src_bonus, 0.8)), 1, 5))
        screening_speed = int(np.clip(np.round(np.random.normal(cohort["base_speed"], 0.7)), 1, 5))
        interview_exp = int(np.clip(np.round(np.random.normal(3.8 if "Hired" in status else 3.1, 0.8)), 1, 5))
        feedback_timeliness = int(np.clip(np.round(np.random.normal(cohort["base_feed"], 0.7)), 1, 5))
        offer_transparency = int(np.clip(np.round(np.random.normal(3.6 if "Hired" in status else (2.4 if status == "Offer_Declined" else 3.0), 0.9)), 1, 5))

        # Onboarding only applies to Hired cohorts
        if "Hired" in status:
            if status == "Hired_Early_Exit_90d":
                onboarding_score = int(np.clip(np.round(np.random.normal(2.1, 0.7)), 1, 5))
            else:
                onboarding_score = int(np.clip(np.round(np.random.normal(4.2, 0.6)), 1, 5))
        else:
            onboarding_score = np.nan

        # NPS rating (0 to 10)
        nps_rating = int(np.clip(np.round(np.random.normal(cohort["base_nps"] + (src_bonus * 1.2), 1.5)), 0, 10))

        survey_records.append({
            "Respondent_ID": f"RES-{resp_id}",
            "Survey_Month": month_str,
            "Department": dept,
            "Sourcing_Channel": src,
            "Candidate_Status": status,
            "JD_Clarity_Score": jd_clarity,
            "Screening_Speed_Score": screening_speed,
            "Interview_Experience_Score": interview_exp,
            "Feedback_Timeliness_Score": feedback_timeliness,
            "Offer_Transparency_Score": offer_transparency,
            "Onboarding_Score": onboarding_score,
            "Net_Promoter_Rating": nps_rating
        })

df_survey = pd.DataFrame(survey_records)

# Introduce realistic dirty data anomalies for raw dataset
df_raw_survey = df_survey.copy()
# 1. Trailing spaces in status
df_raw_survey.loc[10:15, "Candidate_Status"] = df_raw_survey.loc[10:15, "Candidate_Status"] + " "
# 2. String representation in score
df_raw_survey["JD_Clarity_Score"] = df_raw_survey["JD_Clarity_Score"].astype(str)
df_raw_survey.loc[25, "JD_Clarity_Score"] = "4.0"
# 3. Add 4 duplicate rows
dupes = df_raw_survey.iloc[[5, 12, 18, 44]].copy()
df_raw_survey = pd.concat([df_raw_survey, dupes], ignore_index=True)

raw_s3_path = os.path.join("02_Data", "raw_dataset3_survey_feedback.csv")
df_raw_survey.to_csv(raw_s3_path, index=False)
print(f"Saved Raw Data Set 3: {raw_s3_path} ({len(df_raw_survey)} records)")

# ---------------------------------------------------------
# 2. GENERATE DATA SET 4: Qualitative Feedback Register (N=250)
# ---------------------------------------------------------
feedback_templates = [
    # Delayed Feedback & Ghosting (Negative)
    ("Candidate", "Rejected_Screening", "Application & Screening", "Negative", "Delayed Feedback & Ghosting", "High",
     "Applied through the job portal and waited 18 days with zero communication. When I followed up, I received an automated rejection 4 days later with no feedback."),
    ("Candidate", "Rejected_Interview", "Technical Interview", "Negative", "Delayed Feedback & Ghosting", "Critical",
     "Finished 3 intense rounds of interviews. The interviewer said I would hear back by Friday. Three weeks passed in total silence before a generic auto-email arrived."),
    ("Candidate", "Offer_Declined", "Offer & Negotiation", "Negative", "Delayed Feedback & Ghosting", "Critical",
     "It took 52 days from my first interview to receive an offer. In that month-and-a-half lag, I received and accepted another competitive offer with a 48-hour turnaround."),
    ("Recruiter", "Recruiter_Internal", "Application & Screening", "Negative", "Recruiter Overload & Communication Breakdown", "Critical",
     "I am managing 41 open requisitions and over 3,800 applications this month. It is physically impossible to send personalized updates when screening takes 20+ hours a week."),
    
    # Unclear Job Descriptions & Scope Creep (Negative)
    ("Candidate", "Rejected_Interview", "Technical Interview", "Negative", "Unclear Job Descriptions & Scope Creep", "High",
     "The job description emphasized Python data engineering, but the technical round grilled me on distributed Kafka architecture and low-level C++ concurrency not mentioned in the posting."),
    ("New-Joiner", "Hired_Early_Exit_90d", "30-90 Day Onboarding", "Negative", "Unclear Job Descriptions & Scope Creep", "Critical",
     "I was hired as a Strategic Business Analyst, but my daily reality was manual data entry and spreadsheet cleansing. Total mismatch between the advertised role and actual work."),
    ("Recruiter", "Recruiter_Internal", "Application & Screening", "Negative", "Unclear Job Descriptions & Scope Creep", "Medium",
     "Hiring managers give us 2-year-old boilerplate job specs. When we send them strong candidates based on the JD, they reject them saying 'we actually need someone with Go experience'."),
    
    # Weak Onboarding & Lack of Enablement (Negative)
    ("New-Joiner", "Hired_Early_Exit_90d", "Pre-boarding & Day 1", "Negative", "Weak Onboarding & Lack of Enablement", "Critical",
     "My laptop did not arrive until Day 8. When it arrived, IT access took another 5 days. My manager was away on annual leave, and no one knew what project I was supposed to start."),
    ("New-Joiner", "Hired_Early_Exit_90d", "30-90 Day Onboarding", "Negative", "Weak Onboarding & Lack of Enablement", "Critical",
     "Zero documentation or structured training. I had no mentor or onboarding buddy. Every question felt like an imposition on team members struggling with their own deadlines."),
    ("New-Joiner", "Hired_Active", "30-90 Day Onboarding", "Neutral", "Weak Onboarding & Lack of Enablement", "Medium",
     "The team is friendly and welcoming, but onboarding is completely ad-hoc. Had to figure out repository setup and build scripts on my own by reading ancient wiki pages."),
     
    # Excessive Time-to-Hire & Competing Offers (Negative)
    ("Candidate", "Offer_Declined", "Offer & Negotiation", "Negative", "Excessive Time-to-Hire & Competing Offers", "Critical",
     "TalentBridge's process took 56 days. During the 3-week executive approval wait, another firm gave me an offer in 10 days. I could not afford to keep my career on hold."),
    ("Recruiter", "Recruiter_Internal", "Offer & Negotiation", "Negative", "Excessive Time-to-Hire & Competing Offers", "High",
     "We lose our top 2 finalist candidates almost every month because our executive offer sign-off loop takes 9 to 11 days. Competitors close them while our paperwork stalls."),

    # Positive Feedback (Culture, Interviewer Respect, Comp)
    ("Candidate", "Hired_Active", "Technical Interview", "Positive", "Positive Interviewer Demeanor & Culture Glimpse", "Low",
     "The engineering leads who interviewed me were exceptionally respectful, asked insightful architectural questions, and gave me a transparent preview of team culture."),
    ("New-Joiner", "Hired_Active", "Pre-boarding & Day 1", "Positive", "Positive Interviewer Demeanor & Culture Glimpse", "Low",
     "The interviewers made me feel valued from day one. They were open about technical debt and practical challenges, which made me trust the organization."),
    ("Candidate", "Hired_Active", "Offer & Negotiation", "Positive", "Competitive Base Compensation", "Low",
     "The base salary offer was very competitive and matched my expectations without stressful lowball negotiations."),
    ("Candidate", "Rejected_Screening", "Application & Screening", "Neutral", "Delayed Feedback & Ghosting", "Low",
     "Application form was clean and straightforward to fill out on mobile, though hearing back took over two weeks.")
]

qualitative_records = []
fb_counter = 100
for i in range(250):
    fb_counter += 1
    tmpl = random.choice(feedback_templates)
    src = random.choice(channels) if tmpl[0] != "Recruiter" else "Internal"
    dept = random.choice(departments)
    qualitative_records.append({
        "Feedback_ID": f"FB-{fb_counter}",
        "Stakeholder_Type": tmpl[0],
        "Candidate_Status": tmpl[1],
        "Hiring_Stage": tmpl[2],
        "Sourcing_Channel": src,
        "Department": dept,
        "Sentiment_Label": tmpl[3],
        "Primary_Theme": tmpl[4],
        "Severity_Rating": tmpl[5],
        "Verbatim_Feedback": tmpl[6]
    })

df_qual = pd.DataFrame(qualitative_records)

# Introduce raw dirty data anomalies in qualitative dataset
df_raw_qual = df_qual.copy()
df_raw_qual.loc[8:10, "Sentiment_Label"] = df_raw_qual.loc[8:10, "Sentiment_Label"].str.lower()
df_raw_qual.loc[15, "Primary_Theme"] = df_raw_qual.loc[15, "Primary_Theme"] + "  "
# Duplicate 2 rows
dupes_q = df_raw_qual.iloc[[10, 20]].copy()
df_raw_qual = pd.concat([df_raw_qual, dupes_q], ignore_index=True)

raw_s4_path = os.path.join("02_Data", "raw_dataset4_qualitative_feedback.csv")
df_raw_qual.to_csv(raw_s4_path, index=False)
print(f"Saved Raw Data Set 4: {raw_s4_path} ({len(df_raw_qual)} records)")

# ---------------------------------------------------------
# 3. DATA CLEANING & HYGIENE PIPELINE
# ---------------------------------------------------------
print("\n--- Executing Cleaning Pipeline for Data Set 3 & 4 ---")

# Clean Data Set 3
init_len_3 = len(df_raw_survey)
df_clean_3 = df_raw_survey.drop_duplicates().copy()
dedup_s3 = init_len_3 - len(df_clean_3)

df_clean_3["Candidate_Status"] = df_clean_3["Candidate_Status"].astype(str).str.strip()
df_clean_3["JD_Clarity_Score"] = pd.to_numeric(df_clean_3["JD_Clarity_Score"]).astype(int)
df_clean_3["Net_Promoter_Rating"] = pd.to_numeric(df_clean_3["Net_Promoter_Rating"]).clip(0, 10).astype(int)

# Categorize NPS: Promoters (9-10), Passives (7-8), Detractors (0-6)
def nps_category(r):
    if r >= 9:
        return "Promoter"
    elif r >= 7:
        return "Passive"
    else:
        return "Detractor"

df_clean_3["NPS_Category"] = df_clean_3["Net_Promoter_Rating"].apply(nps_category)

clean_s3_path = os.path.join("03_Analysis", "cleaned_dataset3_survey_feedback.csv")
df_clean_3.to_csv(clean_s3_path, index=False)
print(f"Saved Clean Data Set 3: {clean_s3_path} ({len(df_clean_3)} records, {dedup_s3} duplicates dropped)")

# Clean Data Set 4
init_len_4 = len(df_raw_qual)
df_clean_4 = df_raw_qual.drop_duplicates().copy()
dedup_s4 = init_len_4 - len(df_clean_4)

df_clean_4["Sentiment_Label"] = df_clean_4["Sentiment_Label"].astype(str).str.capitalize()
df_clean_4["Primary_Theme"] = df_clean_4["Primary_Theme"].astype(str).str.strip()
df_clean_4["Verbatim_Feedback"] = df_clean_4["Verbatim_Feedback"].astype(str).str.strip()

clean_s4_path = os.path.join("03_Analysis", "cleaned_dataset4_qualitative_feedback.csv")
df_clean_4.to_csv(clean_s4_path, index=False)
print(f"Saved Clean Data Set 4: {clean_s4_path} ({len(df_clean_4)} records, {dedup_s4} duplicates dropped)")

print("Data generation and cleaning pipeline completed successfully.")
