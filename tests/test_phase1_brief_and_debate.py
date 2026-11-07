"""
HireSmart Task 2 - Phase 1 Verification Tests
Tests brief documentation, role governance matrix, and two-persona debate log.
"""

import os
import unittest

class TestPhase1BriefAndDebate(unittest.TestCase):

    def test_brief_summary_exists(self):
        path = os.path.join("01_Brief", "Project_Brief_Summary.md")
        self.assertTrue(os.path.exists(path), f"Missing brief summary: {path}")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("HireSmart", content)
        self.assertIn("TalentBridge", content)
        self.assertIn("48.0", content)

    def test_role_matrix_coverage(self):
        path = os.path.join("01_Brief", "Role_Assignment_Matrix.md")
        self.assertTrue(os.path.exists(path), f"Missing role matrix: {path}")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        for role in ["Elena Vance", "David Chen", "Marcus Brody", "Sophia Rodriguez", "Amina Al-Mansoor"]:
            self.assertIn(role, content)

    def test_two_persona_debate_integrity(self):
        path = os.path.join("05_Governance_and_Logs", "Decision_Log_Two_Persona_Debate.md")
        self.assertTrue(os.path.exists(path), f"Missing debate log: {path}")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("The Builder", content)
        self.assertIn("The Skeptic", content)
        self.assertIn("Round 1", content)
        self.assertIn("Round 2", content)
        self.assertIn("Hybrid Evidence-Driven Intelligence Framework", content)

if __name__ == "__main__":
    unittest.main()
