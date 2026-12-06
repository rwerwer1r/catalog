"""Tests for directory-first source discovery."""
import tempfile
import unittest
from pathlib import Path
from scripts.validate_catalog import KINDS, validate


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
        self.rule = src / "rules/example.md"
        self.rule.write_text("# Example\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid(self):
        self.assertEqual(validate(self.root), [])

    def test_standalone_source_indexes_are_rejected(self):
        for path in ("src/INDEX.md", "src/index.md", "src/rules/INDEX.md", "src/INDEX.tsv"):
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
        (self.root / "src/skills/other").mkdir()
        self.assertTrue(any("missing or unsafe asset entrypoint" in e for e in validate(self.root)))

    def test_module(self):
        entry = self.root / "src/modules/example/README.md"
        entry.parent.mkdir()
        entry.write_text("# Example\n")
        (entry.parent / "lib.ts").write_text("export const x = 1;\n")
        self.assertEqual(validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
