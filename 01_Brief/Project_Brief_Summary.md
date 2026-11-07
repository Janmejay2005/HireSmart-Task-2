# HireSmart Project Brief Summary: Task 2
**Project Name:** HireSmart for TalentBridge Technologies  
**Scope:** Task 2 — Candidate & Employee Research, Persona Creation & Journey Mapping  
**Document Owner:** HR Project Lead (*Elena Vance*)  
**Lead Contributor:** Candidate & Employee Experience Lead (*Sophia Rodriguez*)  
**Sign-off Authority:** Executive Steering Committee  
**Document Version:** 2.0 (Official Release)  
**Date:** November 2026  

---

## 1. Executive Context & Transition from Task 1
In Task 1, TalentBridge diagnosed severe macroeconomic friction across its 12-month recruitment telemetry:
1. **Prolonged 48.0-Day Time-to-Hire:** Expanding steadily from 38.0 days in January to 56.0 days in December, with **16.5 days lost in manual resume screening** alone.
2. **Offer Acceptance Collapse:** A catastrophic drop from 83.3% to 53.8% ($r = -1.00$ with cycle time), driving top candidate loss to faster competitors.
3. **Severe Recruiter Capacity Strain:** Recruiters reviewing non-standardized resumes at 4.5 apps/hour, with overloaded recruiters carrying up to 42 active requisitions.
4. **Elevated 90-Day Early Exits:** 19.6% overall new-hire churn (76 exits out of 388 hires), peaking at 26.3% for hires sourced from general job portals.

**Task 2 Mandate:** Transition from quantitative macro-metrics to qualitative and experiential root-cause analysis. Through **Data Set 3** (quantitative survey feedback) and **Data Set 4** (qualitative verbatim records), Task 2 isolates why candidates drop out, why new hires resign, and how recruiters become paralyzed by operational bottlenecks.

---

## 2. Core Problem Statements for Task 2
1. **The "Black Hole" Communication Gap:** Candidates experience protracted silence post-application (average 16.5-day initial screening lag) and vague rejection templates, damaging brand reputation and depressing candidate NPS.
2. **Job Description Misalignment & Expectation Gap:** Job postings list outdated or generic technical requirements, resulting in mismatched candidate expectations that emerge either during technical rounds or post-hire, fueling 90-day churn.
3. **Severe Recruiter Throughput Bottleneck:** Manual screening demands force recruiters to triage candidates under extreme pressure, preventing proactive candidate updates and personalized relationship-building.
4. **Fragmented & Passive Onboarding Experience:** Day 1 to Day 30 onboarding lacks structured technical enablement, team integration, and milestone tracking, causing early-hire disorientation and disillusionment.

---

## 3. Scope & Key Deliverables
| Deliverable | Description | Primary Owner | Target Phase |
| :--- | :--- | :--- | :--- |
| **Survey Analysis (Data Set 3)** | Clean, synthesize, and compute CSAT & NPS across 820 survey respondents segmented by hiring outcome. | People Data Analyst | Phase 2 |
| **Thematic Qualitative Analysis (Data Set 4)** | Categorize 250 verbatim responses into positive & negative themes across candidates, recruiters, and new joiners. | Candidate Exp. Lead | Phase 3 |
| **3 Behavioral Personas** | Develop 3 detailed archetype personas (Candidate, New-Joiner, Recruiter) capturing goals, frustrations, and interventions. | Candidate Exp. Lead | Phase 4 |
| **Hiring & Onboarding Journey Map** | Complete 6-stage lifecycle map with emotional sentiment curves, stage SLAs, friction drivers, and solutions. | Talent Acquisition Lead | Phase 4 |
| **Security & Privacy Framework** | PII redaction engine, role-based access matrix, and k-anonymity compliance to safeguard employee/candidate data. | Tools & Governance Lead | Phase 5 |
| **Executive Research Report** | Comprehensive, publication-grade analytical briefing delivered in Markdown, Word (.docx), and interactive HTML. | Working Group | Phase 6 |

---

## 4. Stakeholder Needs & Success Metrics
- **Job Candidates:** Predictable timelines (< 5 business days for screening feedback), transparent job expectations, and constructive interview feedback.
- **New Joiners:** Cohesive Day-1 workstation readiness, dedicated peer mentorship ("Buddy System"), and clear 30-60-90 day performance goals.
- **Recruiters:** Automated screening triage to reclaim $\ge 15$ hours/week from manual CV review, capped requisition loads ($\le 25$ reqs), and centralized applicant communication.
- **Hiring Managers:** Calibrated candidate shortlists matching true team requirements, reducing interview waste and post-hire mismatch.
- **Executive Leadership:** Measurable reduction in early-exit financial bleed ($>\$1.4\text{M}$ saved) and restoration of offer acceptance rates to $>75\%$.

---

## 5. Budget, Tooling & Ethical Governance Constraints
- **Infrastructure Budget:** **$0 (Zero-Cost Tooling Constraint)**. All analysis, dashboards, and reports must leverage open-source Python, Markdown, standard web technologies, and local compute.
- **PII Protection Mandate:** Under no circumstances may candidate or employee names, email addresses, or phone numbers be ingested into AI prompts or committed to source control.
- **Verification Rule:** Every finding must cite explicit empirical support from Data Set 3 or Data Set 4, differentiating observable facts from analytical hypotheses.
