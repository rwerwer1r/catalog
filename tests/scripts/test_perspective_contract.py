"""Structural contracts for bounded, adversarial two-role reasoning.

These checks protect instructions and packaging, not independent reasoning quality.
"""
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[2] / "src" / "skills" / "rulesync"


class PerspectiveContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = {
            name: (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            for name in ("review", "debate")
        }

    def test_single_workflow_packaging_and_discovery(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                self.assertIn(f"name: {name}\n", entry)
                self.assertIn("description: Use when", entry)
                self.assertIn("Relevance gate", entry)
                self.assertIn("stop here", entry.lower())
                self.assertFalse((SKILLS / name / "references").exists())
                self.assertFalse((SKILLS / f"self-{name}").exists())

    def test_two_roles_and_ordered_dialectic(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                stages = (
                    "Proponent (thesis)", "Challenger (antithesis)",
                    "Cross-examine", "Synthesis",
                )
                offsets = [entry.index(stage) for stage in stages]
                self.assertEqual(offsets, sorted(offsets))
                self.assertIn("within one agent", entry)
                self.assertIn("not required", entry)
                self.assertIn("never call same-agent passes independent", entry)

    def test_review_searches_before_concluding(self):
        review = self.entries["review"]
        self.assertIn("Start from the target, not the provisional verdict", review)
        self.assertIn("Before any final verdict", review)
        self.assertIn("actively seek counter-hypotheses even if checks pass", review)
        self.assertIn("green check could hide failure", review)
        self.assertIn("a hypothesis is not a finding", review)
        self.assertIn("tries to disprove it", review)
        self.assertIn("confirmed, rejected or unresolved", review)
        self.assertIn("Zero findings is valid after challenge", review)

    def test_debate_searches_beyond_the_obvious_opposite(self):
        debate = self.entries["debate"]
        self.assertIn("strongest alternative on its own terms", debate)
        self.assertIn("actively seek counter-hypotheses", debate.lower())
        self.assertIn("invert a shared premise", debate)
        self.assertIn("surprising third option", debate)
        self.assertIn("discriminating observation", debate)
        self.assertIn("Each role steelmans", debate)
        self.assertIn("supported, rejected or unresolved", debate)
        self.assertIn("No forced compromise, false balance", debate)
        self.assertIn("No substantive opposition is a valid result after challenge", debate)

    def test_evidence_and_stop_boundaries(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                self.assertIn("cheapest sufficient authorized check", entry)
                self.assertIn("Stop without credible decision-changing gain", entry)
                self.assertIn("unresolved", entry)
                self.assertIn("grants no", entry)
                self.assertIn("never invent evidence or results", entry)

    def test_optional_integration_into_outer_loop(self):
        loop = (SKILLS / "general-purpose-loop" / "references" / "cycle.md").read_text(encoding="utf-8")
        self.assertIn("(../../debate/SKILL.md)", loop)
        self.assertIn("(../../review/SKILL.md)", loop)
        self.assertIn("optionally use", loop)
        self.assertIn("do not invoke them merely", loop)

    def test_portable_without_workspace_or_provider(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                for private in ("mols", "rwerwer1r", "github.com/"):
                    self.assertNotIn(private, entry.lower())


if __name__ == "__main__":
    unittest.main()
