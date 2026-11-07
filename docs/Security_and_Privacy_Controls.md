# HireSmart Security & Data Privacy Framework
**Project:** HireSmart for TalentBridge Technologies — Task 2  
**Owner:** Employer Brand & Tools Lead (*Amina Al-Mansoor*)  
**Standards:** ISO/IEC 27001, GDPR Article 32 (Security of Processing), and Equal Employment Opportunity Commission (EEOC) Compliance  

---

## 1. Threat Modeling & Risk Identification

| Threat Category | Specific Project Vulnerability | Likelihood | Impact | Applied Security Control |
| :--- | :--- | :---: | :---: | :--- |
| **Data Privacy (PII Leakage)** | Direct candidate contact info (emails, phone numbers, addresses) in qualitative feedback text. | High | Critical | Automated regex PII redaction engine (`SecurityGuardrails.redact_pii_text`) sanitizes text before analysis. |
| **Re-Identification of Detractors** | Cross-tabulating small demographic segments (e.g. 1 female engineer hired via Staffing Agency) could expose identity. | Medium | High | $k$-Anonymity threshold enforcement ($k \ge 5$). Sub-threshold cohorts are grouped into 'Other' categories. |
| **Access Control (Unauthorized Modification)** | Unrestricted editing of raw survey telemetry or report sign-off logs. | Medium | High | Strict Role-Based Access Control (RBAC) matrix separating Analyst, Exp Lead, Recruiter, and Lead sign-off. |
| **Secrets Handling (Credential Leakage)** | Accidental exposure of API tokens, database passwords, or `.env` credentials in source control. | High | Critical | Multi-tier `.gitignore` filtering; pre-commit verification guaranteeing zero secrets in the Git tree. |
| **Algorithmic & Evaluation Bias** | Skewed feedback datasets over-indexing on angry rejected applicants, misrepresenting general candidate reality. | Medium | Medium | Cohort weighting and separate reporting across Funnel Outcomes (Rejected vs Offer Declined vs Retained Hires). |

---

## 2. Implementation Specifications

### 2.1 PII Scrubbing Engine
Before qualitative feedback records from Data Set 4 are processed for thematic classification or displayed in dashboards, the text is passed through `SecurityGuardrails.redact_pii_text`. All email addresses, phone numbers, and identifying corporate badge IDs are dynamically replaced with anonymized tokens (`[REDACTED_EMAIL]`, `[REDACTED_PHONE]`, `[REDACTED_ID]`).

### 2.2 $k$-Anonymity Governance
In compliance with GDPR and workplace privacy guidelines, no survey data is published for demographic combinations where fewer than 5 respondents exist ($k < 5$). This prevents retaliatory action against dissatisfied employees or newly joined staff who submit negative ratings.

### 2.3 Role-Based Access Control (RBAC) Matrix
| System Role | Read Raw Data | Clean & Transform | Edit Personas/Journey | Run Pipeline & Tests | Final Sign-off |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **HR Project Lead** | Yes | Yes | Yes | Yes | **Yes** |
| **People Data Analyst** | **Yes** | **Yes** | View | **Yes** | No |
| **Candidate Exp Lead** | View Clean | View | **Yes** | View | No |
| **Talent Recruiter** | View Clean | No | View | No | No |
| **Executive Leadership**| View Summary | No | View Summary | No | No |

---

## 3. Verification & Compliance Sign-Off
- **Automated Validation:** Verified via `tests/test_phase5_security_and_redaction.py`.
- **Status:** **PASS (100% Controls Active)**.
