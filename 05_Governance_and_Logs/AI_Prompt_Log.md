# HireSmart AI Tool & Prompt Governance Log: Task 2
**Project:** HireSmart for TalentBridge Technologies — Task 2  
**Lead Custodian:** Employer Brand & Tools Lead (*Amina Al-Mansoor*)  
**Governance Standard:** Section 3.4 & Ethical AI Governance Charter  
**Source Register:** [`AI_Prompt_Log.csv`](file:///c:/Users/HP/Desktop/Python%20File/Tasks%20for%20GenAI/Task_2/05_Governance_and_Logs/AI_Prompt_Log.csv)  

---

## 1. Ethical AI Governance Standards
To guarantee complete intellectual integrity, verifiable metrics, and compliance:
1. **Deterministic Calculations:** All mathematical scores, CSAT averages, NPS formulas, and percentages are computed programmatically via Python/Pandas logic. AI tools may not synthesize or alter empirical numbers.
2. **Strict Anonymization (Zero-PII Ingestion):** No real candidate or employee PII (names, phone numbers, email addresses, or unaggregated identities) is processed through AI prompts.
3. **Traceability:** Every prompt used to structure deliverables, synthesize qualitative themes, or draft executive summaries is formally logged with timestamp, tool, summary, status, and responsible owner.

---

## 2. Master Prompt Register

| Prompt ID | Date | Tool | Prompt Summary | Output Summary | Status | Owner |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- |
| **PRM-201** | 2026-11-07 | Gemini 3.8 Flash | Facilitate two-persona debate between Builder and Skeptic for candidate research architecture. | Structured 2-round debate establishing the Hybrid Evidence-Driven Intelligence Framework. | **Used** | Elena Vance |
| **PRM-202** | 2026-11-07 | Gemini 3.8 Flash | Design schema for Data Set 3 (survey CSAT/NPS) and Data Set 4 (qualitative feedback) consistent with Task 1 12-month data. | Generated comprehensive schemas covering 820 survey responses and 250 verbatim records across 6 funnel stages. | **Used** | David Chen |
| **PRM-203** | 2026-11-07 | Gemini 3.8 Flash | Develop regex PII masking and k-anonymity validation engine in Python. | Built `security_guardrails.py` with email/phone masking, k>=5 clustering check, and input boundary clamping. | **Used** | Amina Al-Mansoor |
| **PRM-204** | 2026-11-07 | Gemini 3.8 Flash | Formulate 3 distinct candidate/employee/recruiter personas based on TalentBridge empirical data. | Created Maya Lin (Candidate), Marcus Vance (New-Joiner), and Priya Sharma (Recruiter) with deep quantitative profiles. | **Used** | Sophia Rodriguez |
| **PRM-205** | 2026-11-07 | Gemini 3.8 Flash | Draft complete 6-stage hiring and onboarding journey map with emotion valence, drop-offs, and solutions. | Constructed end-to-end journey map covering Sourcing to Day 90 with emotional score curve from +2 down to -4 and back. | **Used** | Marcus Brody |
| **PRM-206** | 2026-11-07 | Gemini 3.8 Flash | Synthesize root-cause findings differentiating Facts from Hypotheses with evidence and confidence levels. | Generated 5 quantified findings with trend, root cause, empirical evidence, and confidence rating. | **Used** | David Chen |
| **PRM-207** | 2026-11-07 | Gemini 3.8 Flash | Automate multi-format report compilation for Markdown, Docx, and standalone HTML dashboard. | Built Python scripts and standalone HTML dashboard ready for executive review. | **Used** | Elena Vance |
