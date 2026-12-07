"""Regression tests for Agent Skills metadata, route coverage, and links."""
import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import KINDS, RULESYNC_KINDS, validate


class SkillRoutingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        src = self.root / "src"
        src.mkdir()
        (src / "README.md").write_text("# Source\n")
        for kind in KINDS:
            category = src / kind
            category.mkdir()
            (category / "README.md").write_text(f"# {kind}\n")
        native = src / "rulesync"
        native.mkdir()
        (native / "README.md").write_text("# Rulesync exports\n")
        for kind in RULESYNC_KINDS:
            (native / kind).mkdir()
        local = self.root / ".rulesync" / "rules"
        local.mkdir(parents=True)
        (local / "overview.md").write_text(
            '---\nroot: true\ndescription: Local rule\n---\n\n# Local\n'
        )
        (self.root / "AGENTS.md").write_text("# Local\n")
        self.skill = native / "skills" / "example"
        self.skill.mkdir()
        (self.skill / "references").mkdir()
        self.entry = self.skill / "SKILL.md"
        self.entry.write_text(
            "---\nname: example\n"
            "description: Use for an example agent workflow.\n"
            "---\n\n# Example\n\n[Write](references/write.md)\n"
        )
        (self.skill / "references" / "write.md").write_text("# Write\n\nUse repository rules.\n")

    def tearDown(self):
        self.tmp.cleanup()

    def issues(self):
        return validate(self.root)

    def test_complete_skill_passes(self):
        self.assertEqual(self.issues(), [])

    def test_missing_frontmatter_fails(self):
        self.entry.write_text("# Example\n\n[Write](references/write.md)\n")
        self.assertTrue(any("missing Agent Skills YAML frontmatter" in e for e in self.issues()))

    def test_mismatched_name_fails(self):
        self.entry.write_text(self.entry.read_text().replace("name: example", "name: wrong"))
        self.assertTrue(any("mismatched Skill name" in e for e in self.issues()))

    def test_missing_description_fails(self):
        self.entry.write_text(
            self.entry.read_text().replace(
                "description: Use for an example agent workflow.\n", ""
            )
        )
        self.assertTrue(any("Skill description" in e for e in self.issues()))

    def test_missing_route_file_fails(self):
        (self.skill / "references" / "write.md").unlink()
        self.assertTrue(any("missing Skill link target" in e for e in self.issues()))

    def test_unlinked_reference_fails(self):
        self.entry.write_text(self.entry.read_text().replace("[Write](references/write.md)", "No route."))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_plain_marker_does_not_count_as_entrypoint_link(self):
        self.entry.write_text(self.entry.read_text().replace("[Write](references/write.md)", "See (references/write.md)."))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_fenced_marker_does_not_count_as_route_link(self):
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)",
            "\x60\x60\x60markdown\n[Write](references/write.md)\n\x60\x60\x60",
        ))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_external_only_routes_are_rejected(self):
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)", "[Remote](https://example.com/write.md)",
        ))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_sibling_skill_is_not_an_internal_procedure(self):
        other = self.root / "src" / "rulesync" / "skills" / "other"
        other.mkdir()
        (other / "SKILL.md").write_text(
            "---\nname: other\ndescription: Other workflow.\n---\n\n# Other\n"
        )
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)", "[Other](../other/SKILL.md)",
        ))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_standalone_routing_indexes_are_rejected(self):
        for path in ("INDEX.md", "index.md", "references/INDEX.md", "references/index.md", "references/INDEX.tsv"):
            with self.subTest(path=path):
                file = self.skill / path
                file.write_text("# Duplicate routes\n")
                self.assertTrue(any("remove standalone index" in e for e in self.issues()))
                file.unlink()

    def test_root_level_support_markdown_is_rejected(self):
        (self.skill / "legacy.md").write_text("# Legacy procedure\n")
        self.assertTrue(any(
            "Skill support Markdown belongs in references/" in e for e in self.issues()
        ))

    def test_route_cannot_point_outside_references(self):
        (self.skill / "legacy.md").write_text("# Legacy procedure\n")
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)", "[Legacy](legacy.md)",
        ))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_nested_reference_procedure_is_valid(self):
        folder = self.skill / "references" / "details"
        folder.mkdir()
        (folder / "check.md").write_text("# Check\n")
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)", "[Check](references/details/check.md)",
        ))
        self.assertEqual(self.issues(), [])

    def test_link_to_entrypoint_is_not_a_procedure(self):
        self.entry.write_text(self.entry.read_text().replace(
            "[Write](references/write.md)", "[Gate](SKILL.md)",
        ))
        self.assertTrue(any("no direct local procedure targets" in e for e in self.issues()))

    def test_missing_required_dependency_fails(self):
        with self.entry.open("a") as file:
            file.write("\n[Required Skill](../missing/SKILL.md)\n")
        self.assertTrue(any("missing Skill link target" in e for e in self.issues()))

    def test_remote_and_fenced_examples_are_ignored(self):
        with self.entry.open("a") as file:
            file.write("\n[Official spec](https://agentskills.io/specification)\n")
            file.write("\n" + chr(96) * 3 + "markdown\n")
            file.write("[Not a link](nonexistent.md)\n" + chr(96) * 3 + "\n")
        self.assertEqual(self.issues(), [])

    def test_empty_skill_without_routes_is_valid(self):
        (self.skill / "references" / "write.md").unlink()
        self.entry.write_text(self.entry.read_text().replace("[Write](references/write.md)", ""))
        self.assertEqual(self.issues(), [])


if __name__ == "__main__":
    unittest.main()
