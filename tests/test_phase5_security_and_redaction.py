"""
HireSmart Task 2 - Phase 5 Security & Data Governance Tests
Tests PII redaction engine, boundary checks, k-anonymity validation, and RBAC matrix.
"""

import unittest
import pandas as pd
from src.security_guardrails import SecurityGuardrails

class TestPhase5SecurityAndRedaction(unittest.TestCase):

    def test_email_redaction(self):
        sample_text = "Please reach out to john.doe@example.com for further updates."
        redacted = SecurityGuardrails.redact_pii_text(sample_text)
        self.assertNotIn("john.doe@example.com", redacted)
        self.assertIn("[REDACTED_EMAIL]", redacted)

    def test_phone_redaction(self):
        sample_text = "Call candidate at +1-555-839-2918 regarding technical interview."
        redacted = SecurityGuardrails.redact_pii_text(sample_text)
        self.assertNotIn("555-839-2918", redacted)
        self.assertIn("[REDACTED_PHONE]", redacted)

    def test_employee_id_redaction(self):
        sample_text = "Assigned recruiter badge EMP-9824 to requisition TB-4091."
        redacted = SecurityGuardrails.redact_pii_text(sample_text)
        self.assertNotIn("EMP-9824", redacted)
        self.assertIn("[REDACTED_ID]", redacted)

    def test_boundary_validation_failure(self):
        invalid_row = {
            "JD_Clarity_Score": 6,  # Invalid: > 5
            "Screening_Speed_Score": 3,
            "Net_Promoter_Rating": 12 # Invalid: > 10
        }
        is_valid, errors = SecurityGuardrails.validate_survey_row(invalid_row)
        self.assertFalse(is_valid)
        self.assertEqual(len(errors), 2)

    def test_k_anonymity_check(self):
        # Create small test dataset
        data = {
            "Department": ["Sales", "Sales", "Sales", "Sales", "Sales", "Engineering", "Engineering"],
            "Location": ["Remote", "Remote", "Remote", "Remote", "Remote", "HQ", "HQ"]
        }
        df = pd.DataFrame(data)
        # Sales cluster has 5 (passes), Engineering has 2 (violates k=5)
        is_compliant, violations = SecurityGuardrails.check_k_anonymity(df, ["Department", "Location"], k_threshold=5)
        self.assertFalse(is_compliant)
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations.iloc[0]["Department"], "Engineering")

    def test_rbac_permissions(self):
        # Lead has signoff, Analyst does not
        self.assertTrue(SecurityGuardrails.verify_rbac_access("HR_Project_Lead", "signoff", "reports"))
        self.assertFalse(SecurityGuardrails.verify_rbac_access("People_Data_Analyst", "signoff", "reports"))
        self.assertTrue(SecurityGuardrails.verify_rbac_access("People_Data_Analyst", "write_analysis", "reports"))

if __name__ == "__main__":
    unittest.main()
