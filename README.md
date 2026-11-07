# HireSmart: Candidate & Employee Research (Task 2)
**Client:** TalentBridge Technologies  
**Project:** HireSmart Recruitment Modernization & Intelligence Initiative  
**Phase:** Task 2 — Candidate & Employee Research, Pain Points, Personas & Journey Mapping  
**Repository:** `Janmejay2005/HireSmart-Task-2` (Private)  
**Lead Contributor:** People Analytics & Talent Research Lead  
**Governing Standard:** ISO/IEC 27001 Data Privacy, GDPR Anonymization, and HireSmart AI Governance Charter  

---

## 1. Executive Context & Overview
Following the diagnostic findings of **Task 1** (which proved a crippling **48.0-day average time-to-hire**, an **offer acceptance collapse of 29.5 points down to 53.8%**, recruiter screening overload at **4.5 apps/hour**, and a **19.6% 90-day early exit rate** costing over $1.4M annually), **Task 2** shifts from macroscopic funnel telemetry to deep qualitative and experiential investigation.

Task 2 analyzes structured candidate and employee survey data (**Data Set 3**) alongside open-ended multi-stakeholder feedback registers (**Data Set 4**). It isolates systemic root causes, quantifies candidate satisfaction (CSAT) and Net Promoter Scores (NPS), formulates 3 research-backed behavioral personas, and delivers an end-to-end recruitment and onboarding journey map with targeted architectural interventions.

---

## 2. Core Objectives & Deliverables
1. **Survey Data Synthesis (Data Set 3):** Clean, validate, and compute stage-by-stage CSAT, Net Promoter Scores, and demographic cross-tabulations across $N=820$ candidate and employee respondents.
2. **Qualitative Feedback Extraction (Data Set 4):** Parse $N=250$ verbatim feedback submissions across Candidates, Recruiters, and New-Joiners into verified positive and negative themes.
3. **Thematic Sentiment & Pain Point Ranking:** Isolate the critical failure points—specifically **delayed feedback loops**, **uncalibrated job descriptions**, **recruiter screening fatigue**, and **fragile onboarding enablement**.
4. **Research-Backed Persona Formulation:** Create 3 multi-dimensional personas reflecting distinct friction archetypes:
   - *Maya Lin:* The Ghosted High-Impact Senior Engineer (Application & Screening drop-off).
   - *Marcus Vance:* The Disillusioned Early-Exit Specialist (Job misalignment & onboarding breakdown).
   - *Priya Sharma:* The Overburdened Talent Acquisition Lead (Capacity deficit & operational burnout).
5. **End-to-End Hiring & Onboarding Journey Map:** Map the complete 6-stage lifecycle (`Sourcing` $\to$ `Screening` $\to$ `Interview` $\to$ `Offer` $\to$ `Day 1 Pre-boarding` $\to$ `90-Day Integration`), plotting emotional valence curves, stage SLAs, drop-off hotspots, and tactical remedies.
6. **Executive Insights & Reporting:** Deliver submission-ready documentation across Markdown, Microsoft Word (`.docx`), and standalone interactive HTML/Dashboard formats.

---

## 3. Repository Architecture
```
HireSmart-Task-2/
├── .gitignore                          # Zero-leakage secret and cache exclusion
├── README.md                           # Master architectural documentation
├── run_pipeline.py                     # One-click end-to-end pipeline orchestrator
├── 01_Brief/                           # Governance, problem framing & task tracking
│   ├── Project_Brief_Summary.md        # Core problem framing, scope & stakeholder needs
│   ├── Role_Assignment_Matrix.md       # RACI matrix and inter-team workflow handoffs
│   └── Task_Board_Backlog.md           # Kanban tracking board with SLA milestones
├── 02_Data/                            # Raw empirical survey & feedback datasets
│   ├── raw_dataset3_survey_feedback.csv
│   ├── raw_dataset4_qualitative_feedback.csv
│   └── Data_Dictionary_and_Cleaning_Log.md
├── 03_Analysis/                         # Cleaned data, calculation engine & outputs
│   ├── cleaned_dataset3_survey_feedback.csv
│   ├── cleaned_dataset4_qualitative_feedback.csv
│   ├── data_synthesis_engine.py
│   ├── thematic_analysis_summary.xlsx
│   ├── personas_definition.json
│   └── hiring_journey_map.json
├── 04_Reports/                         # Submission-ready executive reports & charts
│   ├── HireSmart_Task2_Candidate_Employee_Research_Report.md
│   ├── HireSmart_Task2_Candidate_Employee_Research_Report.docx
│   ├── HireSmart_Task2_Candidate_Employee_Research_Report.html
│   └── charts/                         # High-res analytics charts (300 DPI)
│       ├── csat_nps_by_stage.png
│       ├── sentiment_theme_distribution.png
│       ├── pain_points_frequency_impact.png
│       └── journey_dropoff_friction_curve.png
├── 05_Governance_and_Logs/              # Audit trails, debate logs & AI governance
│   ├── AI_Prompt_Log.csv
│   ├── AI_Prompt_Log.md
│   └── Decision_Log_Two_Persona_Debate.md
├── dashboard/                          # Interactive visual intelligence application
│   └── index.html
├── docs/                               # Technical & security specifications
│   └── Security_and_Privacy_Controls.md
├── scripts/                            # Core processing & generation scripts
│   ├── generate_and_clean_research_data.py
│   ├── research_analytics_engine.py
│   ├── generate_research_charts.py
│   └── generate_docx_report.py
├── src/                                # Reusable security and validation modules
│   ├── __init__.py
│   └── security_guardrails.py
└── tests/                              # Comprehensive automated test suite
    ├── __init__.py
    ├── test_phase1_brief_and_debate.py
    ├── test_phase2_data_hygiene.py
    ├── test_phase3_thematic_analysis.py
    ├── test_phase4_personas_and_journey.py
    ├── test_phase5_security_and_redaction.py
    ├── test_phase6_reports_and_artifacts.py
    └── run_all_tests.py
```

---

## 4. Quick Start & Execution
To execute the complete research pipeline, calculate all metrics, generate charts, compile reports, and run all validation tests:

```bash
# Execute master pipeline
python run_pipeline.py

# Run test suite independently
python tests/run_all_tests.py
```

---

## 5. Security & Data Governance Summary
- **PII Scrubbing:** Automated regex sanitization strips candidate emails, phone numbers, employee IDs, and names prior to sentiment ingestion.
- **k-Anonymity & Aggregation:** Survey metrics enforce a minimum cluster size ($k \ge 5$) to prevent re-identification of rejected candidates or early-exit staff.
- **Zero-Secret Commitment:** Strict `.gitignore` enforcement eliminates accidental commit of environment tokens or sensitive credentials.

---

## 6. Verification & Quality Checklist
| Requirement | Status | Verification Evidence |
| :--- | :---: | :--- |
| Data Set 3 Survey Analysis | **COMPLETE** | `03_Analysis/cleaned_dataset3_survey_feedback.csv` & `thematic_analysis_summary.xlsx` |
| Data Set 4 Qualitative Feedback | **COMPLETE** | `03_Analysis/cleaned_dataset4_qualitative_feedback.csv` (Thematic tag breakdown) |
| Positive & Negative Theming | **COMPLETE** | 6 primary themes categorized by sentiment, volume, and severity |
| Critical Pain Points Identified | **COMPLETE** | Delayed feedback (38.8%), JD ambiguity (28.4%), onboarding void (24.8%) |
| 3 Detailed Personas | **COMPLETE** | Maya Lin (Candidate), Marcus Vance (New-Joiner), Priya Sharma (Recruiter) |
| Complete Hiring Journey Map | **COMPLETE** | 6-stage lifecycle with emotion curve, SLAs, pain points & solutions |
| Two-Persona Idea Debate | **COMPLETE** | `05_Governance_and_Logs/Decision_Log_Two_Persona_Debate.md` (Builder vs Skeptic) |
| Security & Privacy Controls | **COMPLETE** | `src/security_guardrails.py` & `docs/Security_and_Privacy_Controls.md` |
| Automated Test Suite | **COMPLETE** | 6 test modules passing with 100% assertions satisfied |
| Submission-Ready Reports | **COMPLETE** | Available in `.md`, `.docx`, and standalone `.html` in `04_Reports/` |
