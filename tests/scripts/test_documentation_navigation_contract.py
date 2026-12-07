"""Contract checks for documentation Skill ownership and navigation.

These test documented routes, not real agent behavior.
"""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src" / "skills" / "rulesync" / "documentation-authoring"


class DocumentationNavigationContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        cls.routes = cls.skill
        cls.entrypoints = (SKILL / "references" / "entrypoints.md").read_text(encoding="utf-8")
        cls.indexes = (SKILL / "references" / "indexes.md").read_text(encoding="utf-8")

    def test_entrypoint_and_index_rules_have_one_reusable_owner(self):
        self.assertIn("owns reader-facing entrypoint, index", self.skill)
        self.assertIn("(references/entrypoints.md)", self.routes)
        self.assertIn("(references/indexes.md)", self.routes)
        handbook = (
            ROOT / "docs" / "documentation" / "entrypoints.md"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "(../../src/skills/rulesync/documentation-authoring/references/entrypoints.md)", handbook
        )
        self.assertNotIn("INDEX.md", handbook)

    def test_asset_skill_delegates_document_navigation(self):
        asset = ROOT / "src" / "skills" / "rulesync" / "agent-asset-authoring"
        for file in ("author.md", "review.md"):
            with self.subTest(file=file):
                text = (asset / "references" / file).read_text(encoding="utf-8")
                self.assertIn("(../../documentation-authoring/SKILL.md)", text)

    def test_entrypoint_gate_and_metadata_are_consumer_oriented(self):
        for term in (
            "README.md", "SKILL.md", "description saying when to use it",
            "relevance gate", "stop", "single compact workflow",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.entrypoints)
        self.assertIn("discovery-metadata guidance", self.skill)

    def test_indexes_are_optional_and_follow_target_conventions(self):
        for term in (
            "Prefer native directory discovery",
            "only when the target requires one",
            "concrete discovery problem",
            "Do not add a generator to a manual index",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.indexes)

    def test_consumers_select_by_description_and_open_one_page(self):
        for term in (
            "when to read", "Consumers select using descriptions",
            "load the chosen page only", "never guess",
            "not factual verification",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.indexes)

    def test_no_duplicate_authoritative_index(self):
        for term in (
            "one canonical navigation source per role",
            "do not duplicate an existing inventory",
            "repair inbound links",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.indexes)


if __name__ == "__main__":
    unittest.main()
