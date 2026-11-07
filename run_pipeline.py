"""
HireSmart Task 2 - Master End-to-End Pipeline Runner
Orchestrates data generation, cleaning, analytics synthesis, chart generation,
report compilation, and full test suite verification.
"""

import sys
import subprocess

def run_step(step_name, command):
    print("\n" + "=" * 70)
    print(f"PIPELINE STEP: {step_name}")
    print("=" * 70)
    result = subprocess.run([sys.executable] + command, check=False)
    if result.returncode != 0:
        print(f"\n[ERROR] Pipeline failed at step: {step_name} (Code: {result.returncode})")
        sys.exit(result.returncode)
    print(f"[SUCCESS] {step_name} completed successfully.")

def main():
    print("*" * 70)
    print("HIRESMART FOR TALENTBRIDGE: TASK 2 MASTER PIPELINE")
    print("Candidate & Employee Research, Personas & Journey Mapping")
    print("*" * 70)

    # 1. Data Generation & Cleaning
    run_step("1. Ingest, Synthesize & Clean Datasets 3 and 4", ["scripts/generate_and_clean_research_data.py"])

    # 2. Analytics & Thematic Synthesis Engine
    run_step("2. Execute Quantitative & Thematic Analytics Engine", ["scripts/research_analytics_engine.py"])

    # 3. High-Resolution Visualizations
    run_step("3. Generate 300-DPI Publication Charts", ["scripts/generate_research_charts.py"])

    # 4. Executive Word Report Compilation
    run_step("4. Compile Executive Microsoft Word (.docx) Report", ["scripts/generate_docx_report.py"])

    # 5. Master Automated Verification Test Suite
    run_step("5. Execute Master Automated Verification Test Suite", ["tests/run_all_tests.py"])

    print("\n" + "*" * 70)
    print(">>> ALL HIRESMART TASK 2 PIPELINE DELIVERABLES COMPLETED & VERIFIED! <<<")
    print("*" * 70)

if __name__ == "__main__":
    main()
