"""
HireSmart Task 2 - Master Test Runner
Orchestrates automated verification across all phases: Brief, Data Hygiene,
Thematic Analytics, Personas, Security, and Final Artifacts.
"""

import os
import sys
import unittest

# Ensure workspace root is in sys.path
workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if workspace_root not in sys.path:
    sys.path.insert(0, workspace_root)

def run_all_suites():
    print("=" * 70)
    print("HIRESMART TASK 2: MASTER AUTOMATED VERIFICATION TEST RUNNER")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Discover and add all phase tests
    test_modules = [
        "tests.test_phase1_brief_and_debate",
        "tests.test_phase2_data_hygiene",
        "tests.test_phase3_thematic_analysis",
        "tests.test_phase4_personas_and_journey",
        "tests.test_phase5_security_and_redaction",
        "tests.test_phase6_reports_and_artifacts"
    ]

    for mod in test_modules:
        try:
            suite.addTests(loader.loadTestsFromName(mod))
            print(f" Loaded test module: {mod}")
        except Exception as e:
            print(f" Failed to load test module {mod}: {e}")

    print("-" * 70)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("-" * 70)
    print(f"Tests Run: {result.testsRun} | Failures: {len(result.failures)} | Errors: {len(result.errors)}")
    if result.wasSuccessful():
        print(">>> ALL TASK 2 VERIFICATION TESTS PASSED SUCCESSFULLY! <<<")
        return 0
    else:
        print(">>> CRITICAL TEST FAILURES DETECTED <<<")
        return 1

if __name__ == "__main__":
    sys.exit(run_all_suites())
