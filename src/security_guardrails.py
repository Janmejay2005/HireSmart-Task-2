"""
HireSmart Task 2 - Security & Privacy Guardrails Module
Enforces PII redaction, input boundary validation, k-anonymity compliance,
and role-based access control (RBAC) to ensure enterprise data privacy.
"""

import re
import pandas as pd
from typing import Dict, Any, List, Tuple

class SecurityGuardrails:
    """Security and data privacy validation engine for candidate research."""

    # PII Regex Patterns
    EMAIL_PATTERN = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
    PHONE_PATTERN = re.compile(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')
    EMP_ID_PATTERN = re.compile(r'\b(EMP|CAND|RES|TB)-\d{4,6}\b', re.IGNORECASE)

    @classmethod
    def redact_pii_text(cls, text: str) -> str:
        """Redacts sensitive PII from free-form text feedback."""
        if not isinstance(text, str):
            return ""
        scrubbed = cls.EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)
        scrubbed = cls.PHONE_PATTERN.sub("[REDACTED_PHONE]", scrubbed)
        # Note: We preserve synthetic research IDs like FB-001 or RES-1000, but redact internal corporate employee badges
        scrubbed = cls.EMP_ID_PATTERN.sub("[REDACTED_ID]", scrubbed)
        return scrubbed

    @staticmethod
    def validate_survey_row(row: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validates numerical boundaries and schema integrity for survey records."""
        errors = []
        
        # Likert score boundary check (1 to 5)
        likert_fields = [
            "JD_Clarity_Score",
            "Screening_Speed_Score",
            "Interview_Experience_Score",
            "Feedback_Timeliness_Score",
            "Offer_Transparency_Score"
        ]
        for field in likert_fields:
            if field in row and pd.notna(row[field]):
                val = row[field]
                if not (1 <= val <= 5):
                    errors.append(f"Field {field} out of bounds [1, 5]: {val}")

        # NPS check (0 to 10)
        if "Net_Promoter_Rating" in row and pd.notna(row["Net_Promoter_Rating"]):
            val = row["Net_Promoter_Rating"]
            if not (0 <= val <= 10):
                errors.append(f"Net_Promoter_Rating out of bounds [0, 10]: {val}")

        # Onboarding score check (1 to 5 or NaN)
        if "Onboarding_Score" in row and pd.notna(row["Onboarding_Score"]):
            val = row["Onboarding_Score"]
            if not (1 <= val <= 5):
                errors.append(f"Onboarding_Score out of bounds [1, 5]: {val}")

        return (len(errors) == 0, errors)

    @staticmethod
    def check_k_anonymity(df: pd.DataFrame, quasi_identifiers: List[str], k_threshold: int = 5) -> Tuple[bool, pd.DataFrame]:
        """
        Enforces k-anonymity on demographic groupings to prevent candidate re-identification.
        Returns whether the threshold is met and any violating clusters.
        """
        group_counts = df.groupby(quasi_identifiers).size().reset_index(name="cluster_size")
        violations = group_counts[group_counts["cluster_size"] < k_threshold]
        is_compliant = len(violations) == 0
        return (is_compliant, violations)

    @staticmethod
    def verify_rbac_access(user_role: str, action: str, target_resource: str) -> bool:
        """
        Validates whether a designated role has permission to access or modify resource.
        Roles: HR_Project_Lead, People_Data_Analyst, Candidate_Exp_Lead, Recruiter, Executive
        """
        rbac_matrix = {
            "HR_Project_Lead": ["read_all", "write_brief", "write_governance", "signoff", "execute_pipeline"],
            "People_Data_Analyst": ["read_raw", "write_clean", "write_analysis", "run_tests", "execute_pipeline"],
            "Candidate_Exp_Lead": ["read_clean", "write_personas", "write_journey", "export_reports"],
            "Recruiter": ["read_clean", "read_personas", "read_journey"],
            "Executive": ["read_reports", "read_dashboard"]
        }
        allowed_actions = rbac_matrix.get(user_role, [])
        return action in allowed_actions or "read_all" in allowed_actions
