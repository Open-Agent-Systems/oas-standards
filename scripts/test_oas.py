import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class CliTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.project = self.base / "my project"

    def cli(self, *args, fail=False):
        result = subprocess.run([sys.executable, "-B", ROOT / "scripts/oas.py", *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode != 0, fail, result)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def snapshot(self):
        return {p: (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                for p in self.project.rglob("*")}

    def test_install(self):
        args = [self.project, "--docs", "notes/specs"]
        self.cli("init", *args, "--preview")
        self.assertFalse(self.project.exists())
        self.cli("check", *args, fail=True)
        self.assertFalse(self.project.exists())
        self.cli("init", *args)
        before = self.snapshot()
        self.assertNotIn("add ", self.cli("init", *args))
        self.cli("check", *args)
        self.assertEqual(before, self.snapshot())

    def test_starter_notice(self):
        name = "OAS-STANDARDS-LICENSE.txt"
        license_bytes = (ROOT / "LICENSE").read_bytes()
        self.assertEqual((ROOT / "starter" / name).read_bytes(), license_bytes)
        self.assertIn(b"Copyright (c) 2026 Open Agent Systems contributors", license_bytes)
        self.assertIn(name, self.cli("init", self.project, "--preview"))
        self.assertFalse(self.project.exists())
        self.cli("init", self.project)
        self.assertEqual((self.project / name).read_bytes(), license_bytes)
        self.assertFalse((self.project / "LICENSE").exists())

    def test_notice_upgrade(self):
        self.project.mkdir()
        license_path = self.project / "LICENSE"
        license_path.write_text("Project terms")
        (self.project / "AGENTS.md").write_text("custom")
        args = [self.project, "--docs", "handbook", "--migrations"]
        self.cli("init", *args)
        self.assertEqual(license_path.read_text(), "Project terms")
        self.assertEqual((self.project / "AGENTS.md").read_text(), "custom")
        self.assertEqual((self.project / "OAS-STANDARDS-LICENSE.txt").read_bytes(),
                         (ROOT / "LICENSE").read_bytes())
        self.assertTrue((self.project / "handbook/migrations/TEMPLATE.md").is_file())
        before = self.snapshot()
        self.cli("init", *args)
        self.cli("check", self.project, "--docs", "handbook")
        self.assertEqual(self.snapshot(), before)

    def test_notice_conflict(self):
        self.project.mkdir()
        notice = self.project / "OAS-STANDARDS-LICENSE.txt"
        notice.write_text("unrelated")
        before = self.snapshot()
        for flags in (["--preview"], []):
            self.cli("init", self.project, "--migrations", *flags, fail=True)
            self.assertEqual(self.snapshot(), before)
        notice.unlink()
        notice.symlink_to(ROOT / "LICENSE")
        self.cli("init", self.project, fail=True)
        self.assertEqual(list(self.project.iterdir()), [notice])

    def test_existing(self):
        docs = self.project / "docs"
        docs.mkdir(parents=True)
        for path in (docs / "README.md", self.project / "AGENTS.md", self.project / "README.md"):
            path.write_text("custom")
        self.cli("init", self.project)
        self.cli("check", self.project, fail=True)
        for path in (docs / "README.md", self.project / "AGENTS.md", self.project / "README.md"):
            self.assertEqual(path.read_text(), "custom")
        (docs / "README.md").write_text("custom\n[Architecture](architecture/README.md)")
        self.cli("check", self.project)

    def test_conflicting_docs(self):
        for value in ("AGENTS.md", "agents.md/nested", "LICENSE", "oas-standards-license.txt/x"):
            for flags in (["--preview"], []):
                self.cli("init", self.project, "--docs", value, *flags, fail=True)
                self.assertFalse(self.project.exists())

    def test_inline_example_is_not_navigation(self):
        self.cli("init", self.project)
        index = self.project / "docs/README.md"
        index.write_text("`[Architecture](architecture/README.md)`")
        self.cli("check", self.project, fail=True)

    def test_escape(self):
        for value in ("../bad", str(self.base), ".", ".git"):
            self.cli("init", self.project, "--docs", value, fail=True)
        self.assertFalse(self.project.exists())

    def test_symlinks(self):
        other = self.base / "other"
        other.mkdir()
        self.project.symlink_to(other)
        self.cli("init", self.project, fail=True)
        self.project.unlink()
        docs = self.project / "docs"
        docs.mkdir(parents=True)
        (docs / "adr").symlink_to(other)
        self.cli("init", self.project, fail=True)
        self.assertFalse(list(other.iterdir()))
        (docs / "adr").unlink()
        (docs / "README.md").symlink_to(other / "missing")
        self.cli("init", self.project, fail=True)
        self.cli("check", self.project, fail=True)
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_optional_upgrade(self):
        self.cli("init", self.project)
        before = self.snapshot()
        self.cli("init", self.project, "--migrations", "--preview")
        self.assertEqual(before, self.snapshot())
        self.cli("init", self.project, "--migrations")
        template = self.project / "docs/migrations/TEMPLATE.md"
        self.assertTrue(template.is_file())
        template.write_text("custom")
        upgraded = self.snapshot()
        self.cli("init", self.project, "--migrations")
        self.cli("check", self.project)
        self.assertEqual(upgraded, self.snapshot())

    def test_migration_links(self):
        docs = self.project / "docs"
        shutil.copytree(ROOT / "examples/bookmarks/docs", docs)
        mig = next((docs / "migrations").glob("MIG-*"))
        adr = next((docs / "adr").glob("ADR-0002*"))
        feature = next((docs / "features").glob("FEAT-0003*"))
        for path, old, new in (
            (mig, "Verified", "Planned"),
            (mig, "SHA256: ", "SHA256: x"),
            (mig, "SHA256:", "SHA256: duplicate\nSHA256:"),
            (mig, "Script:", "Missing:"),
            (mig, "Evidence:", "Missing:"),
            (mig, "Feature:", "Decision:"),
            (adr, "Migration:", "Missing:"),
            (feature, "Migration:", "Missing:"),
            (feature, "../migrations", "../features"),
            (docs / "README.md", "[MIG-0001]", "Missing"),
        ):
            with self.subTest(path=path, old=old):
                original = path.read_text()
                self.assertIn(old, original)
                path.write_text(original.replace(old, new, 1))
                self.cli("check", self.project, fail=True)
                path.write_text(original)

    def test_migration_decision_consistency(self):
        docs = self.project / "docs"
        shutil.copytree(ROOT / "examples/bookmarks/docs", docs)
        feature = next((docs / "features").glob("FEAT-0003*"))
        feature.write_text(feature.read_text().replace("Status: Done", "Status: Ready"))
        adr = next((docs / "adr").glob("ADR-0002*"))
        original = adr.read_text()
        adr.write_text(original.replace("Accepted", "Proposed"))
        self.cli("check", self.project, fail=True)
        adr.write_text(original)

        # Keep both FEAT/ADR pairs reciprocal but move only the migration decision.
        migration = next((docs / "migrations").glob("MIG-*"))
        first = next((docs / "adr").glob("ADR-0001*"))
        backlink = next(line for line in original.splitlines() if line.startswith("Migration:"))
        first.write_text(first.read_text() + "\n" + backlink)
        adr.write_text(original.replace(backlink, ""))
        migration.write_text(migration.read_text().replace("ADR-0002", "ADR-0001")
                             .replace("ADR-0001-title-key", "ADR-0001-local-search"))
        self.cli("check", self.project, fail=True)

    def test_optional_handoff(self):
        docs = self.project / "docs"
        shutil.copytree(ROOT / "examples/session-search/docs", docs)
        self.cli("check", self.project, "--strict")
        feature = next((docs / "features").glob("FEAT*"))
        original = feature.read_text()
        for field in ("Candidate:", "Verification:", "Guide:", "../search.md"):
            feature.write_text(original.replace(field, "old"))
            self.cli("check", self.project)
            self.cli("check", self.project, "--strict", fail=True)
        feature.write_text(original.replace("../search.md", "../../outside.md"))
        self.cli("check", self.project, "--strict", fail=True)

    def test_records(self):
        shutil.copytree(ROOT / "examples/bookmarks/docs", self.project / "docs")
        self.cli("check", self.project)
        feature = next((self.project / "docs/features").glob("FEAT-0001*"))
        index = self.project / "docs/README.md"
        for path, old, new in (
            (index, "[FEAT-0001]", "missing"),
            (index, "features/", "broken/"),
            (feature, "# FEAT-0001", "# FEAT-0002"),
            (feature, "Status: Done", "Status: Open"),
            (feature, "Evidence:", "Missing:"),
            (feature, "../adr", "../other"),
            (feature, "Decision:", "Decision: None -"),
            (feature, "Decision:", "Missing:"),
        ):
            with self.subTest(new=new):
                original = path.read_text()
                path.write_text(original.replace(old, new, 1))
                self.cli("check", self.project, fail=True)
                path.write_text(original)
        shutil.copy(feature, feature.with_name("FEAT-0001-copy.md"))
        self.cli("check", self.project, fail=True)
