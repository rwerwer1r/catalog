"""Tests for directory-first source discovery."""
import tempfile
import unittest
from pathlib import Path
from scripts.validate_catalog import KINDS, RULESYNC_KINDS, validate


class SourceLayoutTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        src = self.root / "src"
        src.mkdir()
        (src / "README.md").write_text("# Source\n")
        for kind in KINDS:
            folder = src / kind
            folder.mkdir()
            (folder / "README.md").write_text(f"# {kind}\n")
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
        self.rule = native / "rules/example.md"
        self.rule.write_text("---\nroot: false\ndescription: Example rule\n---\n\n# Example\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid(self):
        self.assertEqual(validate(self.root), [])

    def test_standalone_source_indexes_are_rejected(self):
        for path in ("src/INDEX.md", "src/index.md", "src/rulesync/rules/INDEX.md", "src/INDEX.tsv"):
            with self.subTest(path=path):
                file = self.root / path
                file.write_text("# Index\n")
                self.assertTrue(any("remove standalone index" in e for e in validate(self.root)))
                file.unlink()

    def test_new_asset_needs_no_inventory_update(self):
        self.rule.rename(self.rule.with_name("other.md"))
        self.assertEqual(validate(self.root), [])

    def test_missing_category_readme(self):
        (self.root / "src/templates/README.md").unlink()
        self.assertTrue(any("missing or unsafe category" in e for e in validate(self.root)))

    def test_invalid_name(self):
        self.rule.rename(self.rule.with_name("Bad Name.md"))
        self.assertTrue(any("invalid asset filename" in e for e in validate(self.root)))

    def test_missing_heading(self):
        self.rule.write_text("no heading\n")
        self.assertTrue(any("missing Markdown heading" in e for e in validate(self.root)))

    def test_missing_skill_entrypoint(self):
        (self.root / "src/rulesync/skills/other").mkdir()
        self.assertTrue(any("missing or unsafe asset entrypoint" in e for e in validate(self.root)))

    def test_missing_local_projection_fails(self):
        (self.root / "AGENTS.md").unlink()
        self.assertTrue(any("AGENTS.md: missing or unsafe entrypoint" in e for e in validate(self.root)))

    def test_local_projection_can_include_multiple_rules(self):
        (self.root / ".rulesync/rules/extra.md").write_text(
            "---\nroot: false\ndescription: Extra rule\n---\n\n# Extra\n"
        )
        (self.root / "AGENTS.md").write_text("# Local\n\n# Extra\n")
        self.assertEqual(validate(self.root), [])

    def test_export_cannot_be_a_root_rule(self):
        self.rule.write_text(self.rule.read_text().replace("root: false", "root: true"))
        self.assertTrue(any("expected root: false" in e for e in validate(self.root)))

    def test_rule_directory_has_no_navigation_markdown(self):
        (self.rule.parent / "README.md").write_text("# Navigation\n")
        self.assertTrue(any("invalid asset filename" in e for e in validate(self.root)))

    def test_legacy_native_directory_is_rejected(self):
        (self.root / "src/skills").mkdir()
        self.assertTrue(any("unexpected source entry" in e for e in validate(self.root)))


if __name__ == "__main__":
    unittest.main()
