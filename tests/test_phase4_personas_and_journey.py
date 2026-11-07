"""
HireSmart Task 2 - Phase 4 Personas & Journey Map Tests
Verifies persona structure, journey map stages, and pain point mappings.
"""

import os
import json
import unittest

class TestPhase4PersonasAndJourney(unittest.TestCase):

    def test_personas_json_structure(self):
        path = os.path.join("03_Analysis", "personas_definition.json")
        self.assertTrue(os.path.exists(path), f"Missing personas JSON: {path}")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        personas = data.get("personas", [])
        self.assertEqual(len(personas), 3, f"Expected 3 personas, found {len(personas)}")
        
        expected_names = {"Maya Lin", "Marcus Vance", "Priya Sharma"}
        actual_names = {p["name"] for p in personas}
        self.assertEqual(expected_names, actual_names)

        for p in personas:
            self.assertTrue(len(p.get("pain_points", [])) >= 3, f"Insufficient pain points for {p['name']}")
            self.assertTrue(len(p.get("verbatim_quote", "")) > 10, f"Missing quote for {p['name']}")
            self.assertTrue(len(p.get("targeted_interventions", [])) >= 2, f"Missing interventions for {p['name']}")

    def test_hiring_journey_map_structure(self):
        path = os.path.join("03_Analysis", "hiring_journey_map.json")
        self.assertTrue(os.path.exists(path), f"Missing journey map JSON: {path}")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        stages = data.get("journey_stages", [])
        self.assertEqual(len(stages), 6, f"Expected 6 journey stages, found {len(stages)}")

        stage_names = [s["stage_name"] for s in stages]
        self.assertIn("Resume Screening & Initial Triage", stage_names[1])
        self.assertIn("30-90 Day Team Enablement & Integration", stage_names[5])

        for s in stages:
            self.assertTrue("typical_duration_days" in s)
            self.assertTrue("sentiment_valence" in s)
            self.assertTrue(len(s.get("pain_points", [])) >= 2)
            self.assertTrue(len(s.get("recommended_solutions", [])) >= 2)

if __name__ == "__main__":
    unittest.main()
