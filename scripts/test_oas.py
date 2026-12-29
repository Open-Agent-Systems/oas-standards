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
        for value in ("AGENTS.md", "agents.md/nested"):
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
