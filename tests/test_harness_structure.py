"""Exercise the public checker without copying private submodules."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class PublicHarness(unittest.TestCase):
    def test_standalone_and_broken_link(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp)
            for name in ("AGENTS.md", "README.md"):
                shutil.copyfile(root / name, copy / name)
            for name in (".agents", ".claude", "docs-harness", "R&D", "harness-improvements",
                         "src", "tests"):
                shutil.copytree(root / name, copy / name,
                                ignore=shutil.ignore_patterns("settings*.json", "__pycache__"))
            command = [sys.executable, "-I", "-B", ".agents/skills/harness-check/scripts/check.py"]
            result = subprocess.run(command, cwd=copy, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            with (copy / "docs-harness/INDEX.md").open("a", encoding="utf8") as page:
                page.write("\n[Missing](missing-page.md)\n")
            result = subprocess.run(command, cwd=copy, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"missing-page.md", result.stderr)
            adapter = copy / ".claude/skills/rnd/SKILL.md"
            adapter.write_text(adapter.read_text("utf8").replace("/skills/rnd/", "/skills/bale-review/"),
                               encoding="utf8")
            result = subprocess.run(command, cwd=copy, capture_output=True)
            self.assertIn(b"Wrong adapter", result.stderr)
