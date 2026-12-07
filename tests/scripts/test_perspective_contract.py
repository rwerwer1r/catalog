"""Static contracts for compact two-role Skills, not agent behavior tests."""
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[2] / "src" / "skills" / "rulesync"


class PerspectiveContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = {
            name: (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            for name in ("tj-review", "tj-debate")
        }

    def test_single_workflow_packaging(self):
        for name in self.entries:
            with self.subTest(skill=name):
                self.assertFalse((SKILLS / name / "references").exists())
                self.assertFalse((SKILLS / name.removeprefix("tj-")).exists())
                self.assertFalse((SKILLS / f"self-{name.removeprefix('tj-')}").exists())

    def test_ordered_two_role_protocol(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                stages = ("Proponent", "Challenger", "Cross-examine", "Synthesis")
                offsets = [entry.index(stage) for stage in stages]
                self.assertEqual(offsets, sorted(offsets))
                self.assertIn("within one agent", entry)

    def test_challenge_and_evidence_boundaries(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                self.assertIn("disprov", entry)
                self.assertIn("unresolved", entry)
                self.assertIn("authorized check", entry)
        self.assertIn("counter-hypotheses", self.entries["tj-review"])
        self.assertIn("Zero findings", self.entries["tj-review"])
        self.assertIn("third option", self.entries["tj-debate"])

    def test_optional_integration_into_outer_loop(self):
        loop = (SKILLS / "general-purpose-loop" / "references" / "cycle.md").read_text(encoding="utf-8")
        self.assertIn("(../../tj-debate/SKILL.md)", loop)
        self.assertIn("(../../tj-review/SKILL.md)", loop)
        self.assertIn("optionally use", loop)

    def test_portability(self):
        for name, entry in self.entries.items():
            with self.subTest(skill=name):
                for private in ("mols", "rwerwer1r", "github.com/"):
                    self.assertNotIn(private, entry.lower())


if __name__ == "__main__":
    unittest.main()
