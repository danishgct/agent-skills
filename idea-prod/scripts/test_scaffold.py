"""Tests for scaffold.py. Run: python3 scripts/test_scaffold.py"""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("scaffold.py")


class ScaffoldTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "my app"

    def run_script(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.root), *args], capture_output=True, text=True
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8")

    def index_rows(self, name):
        return [line for line in self.read("docs/README.md").splitlines() if f"/{name}" in line]

    def test_each_platform_gets_only_its_own_app(self):
        for app in ("web", "ios", "android", "api"):
            with self.subTest(app):
                self.root = self.root.with_name(app)
                self.run_script("--app", app)
                self.assertEqual([p.name for p in (self.root / "apps").iterdir()], [app])
                self.assertEqual(self.read(f"apps/{app}/CLAUDE.md"), "@AGENTS.md\n")

    def test_no_placeholders_left(self):
        self.run_script("--all")
        for path in self.root.rglob("*"):
            if path.is_file():
                self.assertNotIn("{{", path.read_text(encoding="utf-8"), path)

    def test_dry_run_writes_nothing(self):
        self.run_script("--all", "--dry-run")
        self.assertFalse(self.root.exists())

    def test_existing_files_are_kept(self):
        self.root.mkdir()
        (self.root / "README.md").write_text("mine")
        self.run_script("--app", "web")
        self.assertEqual(self.read("README.md"), "mine")

    def test_gitignore_covers_secrets_and_local_data(self):
        self.run_script("--app", "web")
        lines = self.read(".gitignore").splitlines()
        for pattern in (".env", "*.db", "node_modules/", "build/"):
            self.assertIn(pattern, lines)

    def test_adding_a_document_replaces_its_optional_row(self):
        self.run_script()
        self.run_script("--with", "DATA_MODEL.md")
        rows = self.index_rows("DATA_MODEL.md")
        self.assertEqual(len(rows), 1, rows)
        self.assertIn("Not started", rows[0])

    def test_adding_a_document_after_a_formatter_padded_the_table(self):
        self.run_script()
        index = self.root / "docs/README.md"
        index.write_text(re.sub(r" \|", "      |", index.read_text(encoding="utf-8")))
        self.run_script("--with", "DATA_MODEL.md")
        rows = self.index_rows("DATA_MODEL.md")
        self.assertEqual(len(rows), 1, rows)
        self.assertIn("Not started", rows[0])

    def test_new_row_goes_in_the_status_table(self):
        self.run_script()
        index = self.root / "docs/README.md"
        text = index.read_text(encoding="utf-8")
        text = "\n".join(l for l in text.splitlines() if "/DATA_MODEL.md" not in l)
        index.write_text(text + "\n\n## Links\n\n| [Other](x) | y |\n")
        self.run_script("--with", "DATA_MODEL.md")
        text = self.read("docs/README.md")
        self.assertLess(text.index("/DATA_MODEL.md"), text.index("## Links"))

    def test_tasks_list_only_the_projects_platforms(self):
        self.run_script("--app", "ios", "--app", "api", "--feature", "001-overview")
        tasks = self.read("specs/001-overview/tasks.md")
        self.assertIn("## iOS", tasks)
        self.assertNotIn("## Web", tasks)
        self.assertNotIn("## Android", tasks)
        self.assertEqual(re.findall(r"T\d+", tasks), ["T1", "T2"])

    def test_tasks_for_a_later_feature_use_existing_apps(self):
        self.run_script("--app", "web")
        self.run_script("--app", "android")
        self.run_script("--feature", "002-login")
        tasks = self.read("specs/002-login/tasks.md")
        self.assertIn("## Web", tasks)
        self.assertIn("## Android", tasks)
        self.assertNotIn("## iOS", tasks)

    def test_tasks_keep_every_platform_until_an_app_is_chosen(self):
        self.run_script()
        tasks = self.read("specs/001-feature-name/tasks.md")
        for title in ("## Web", "## iOS", "## Android"):
            self.assertIn(title, tasks)

    def test_unknown_names_are_refused(self):
        self.assertIn("unknown optional entry", self.run_script("--with", "nope", ok=False))
        self.assertIn("unknown app", self.run_script("--app", "nope", ok=False))
        self.assertFalse(self.root.exists())


if __name__ == "__main__":
    unittest.main()
