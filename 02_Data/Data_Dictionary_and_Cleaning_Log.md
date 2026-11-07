# HireSmart Data Dictionary & Data Cleaning Log: Task 2
**Project:** HireSmart for TalentBridge Technologies — Task 2  
**Dataset Custodian:** People Data Analyst (*David Chen*)  
**Governance Standard:** Section 4.2 Data Hygiene Protocol  

---

## 1. Data Dictionary: Data Set 3 (Candidate & Employee Survey Data)
`raw_dataset3_survey_feedback.csv` $\to$ `cleaned_dataset3_survey_feedback.csv`  
**Sample Population:** $N = 820$ candidate and employee survey respondents across 12-month cohort.

| Field Name | Data Type | Permissible Range | Description |
| :--- | :--- | :--- | :--- |
| `Respondent_ID` | String | `RES-1001` to `RES-1824` | Unique anonymized survey identifier. |
| `Survey_Month` | String (ISO) | `2026-01` to `2026-12` | Month survey response was recorded. |
| `Department` | String | Engineering, Product, Sales, Operations, Marketing | Target functional department. |
| `Sourcing_Channel` | String | Job Portals, LinkedIn, Careers Site, Referrals, Staffing | Candidate origin channel. |
| `Candidate_Status` | String | `Rejected_Screening`, `Rejected_Interview`, `Offer_Declined`, `Hired_Active`, `Hired_Early_Exit_90d` | Funnel outcome category. |
| `JD_Clarity_Score` | Integer | $1 - 5$ (Likert) | Rating of job description clarity and role transparency. |
| `Screening_Speed_Score` | Integer | $1 - 5$ (Likert) | Rating of initial screening responsiveness. |
| `Interview_Experience_Score` | Integer | $1 - 5$ (Likert) | Quality, professionalism, and relevance of interviews. |
| `Feedback_Timeliness_Score` | Integer | $1 - 5$ (Likert) | Timeliness and constructiveness of stage feedback. |
| `Offer_Transparency_Score` | Integer | $1 - 5$ (Likert) | Clarity of offer, compensation, and team expectations. |
| `Onboarding_Score` | Float/Null | $1 - 5$ (Likert) or `NaN` | Day 1–30 onboarding enablement (only for Hired cohorts). |
| `Net_Promoter_Rating` | Integer | $0 - 10$ | Likelihood to recommend TalentBridge to peers. |
| `NPS_Category` | String | Promoter (9-10), Passive (7-8), Detractor (0-6) | Standard Net Promoter segmentation. |

---

## 2. Data Dictionary: Data Set 4 (Candidate, Recruiter & New-Joiner Feedback)
`raw_dataset4_qualitative_feedback.csv` $\to$ `cleaned_dataset4_qualitative_feedback.csv`  
**Sample Population:** $N = 250$ multi-stakeholder qualitative feedback records.

| Field Name | Data Type | Permissible Values | Description |
| :--- | :--- | :--- | :--- |
| `Feedback_ID` | String | `FB-101` to `FB-352` | Unique feedback tracking key. |
| `Stakeholder_Type` | String | Candidate, New-Joiner, Recruiter | Category of feedback contributor. |
| `Candidate_Status` | String | Funnel outcome or `Recruiter_Internal` | Contextual outcome status. |
| `Hiring_Stage` | String | Screening, Interview, Offer, Day 1, Onboarding | Specific stage evaluated. |
| `Sourcing_Channel` | String | Sourcing source or `Internal` | Candidate channel or recruiter designation. |
| `Department` | String | Functional department | Target team. |
| `Sentiment_Label` | String | Negative, Neutral, Positive | Coded sentiment valence. |
| `Primary_Theme` | String | 6 Core Themes | Standardized thematic category. |
| `Severity_Rating` | String | Critical, High, Medium, Low | Operational urgency ranking. |
| `Verbatim_Feedback` | String | Free-form text (anonymized) | Exact quote capturing lived experience. |

---

## 3. Data Cleaning & Hygiene Audit Log
The data hygiene engine executed the following transformations on raw files:

| Step # | File Target | Anomaly Detected | Corrective Action Applied | Verification Result |
| :---: | :--- | :--- | :--- | :--- |
| **CL-01** | Data Set 3 | 4 duplicate rows inserted in raw ingestion | Identified identical respondent attributes and executed `.drop_duplicates()` | Clean row count restored to $N=820$ exactly |
| **CL-02** | Data Set 3 | Trailing whitespace in `Candidate_Status` strings (rows 10–15) | Applied `.str.strip()` normalization across all string categorical columns | Zero trailing whitespace matches |
| **CL-03** | Data Set 3 | String representation ("4.0") in integer column `JD_Clarity_Score` | Coerced using `pd.to_numeric().astype(int)` with boundary validation | 100% integer types validated |
| **CL-04** | Data Set 3 | Unbounded raw NPS entries | Applied `.clip(0, 10)` and mapped into formal Promoters, Passives, and Detractors | All NPS records between 0 and 10 |
| **CL-05** | Data Set 4 | Inconsistent case in `Sentiment_Label` ("negative", "positive") | Applied `.str.capitalize()` | Uniform values: Negative, Neutral, Positive |
| **CL-06** | Data Set 4 | 2 duplicate rows in qualitative feedback | Executed `.drop_duplicates()` on Feedback_ID | Clean row count restored to $N=250$ |
| **CL-07** | Data Set 4 | Trailing whitespace in `Primary_Theme` ("Delayed Feedback & Ghosting  ") | Normalized using `.str.strip()` | Standard thematic grouping verified |
