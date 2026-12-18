"""Fixed synthetic bilingual cases. Compare the entire ordered route."""
import unittest
from pathlib import Path

from src.routing import Pause, route


def score():
    cases = {}
    errors = []
    for row in Path(__file__).with_name("routes.tsv").read_text("utf8").splitlines():
        target, *queries = row.split("\t")
        for query in queries:
            if query in cases:
                raise ValueError("Duplicate case")
            cases[query] = target
            try:
                result = route(query)
                actual = ",".join(result.get("domains", [])) or result["target"]
            except Pause:
                actual = "pause"
            if actual != target:
                errors.append((query, target, actual))
    return len(cases), errors


class Routing(unittest.TestCase):
    def test_matrix(self):
        total, errors = score()
        self.assertGreaterEqual(total, 100)
        self.assertFalse(errors, errors)

    def test_no_leak(self):
        self.assertNotIn("canary", str(route("find canary")))
        with self.assertRaises(Pause):
            route("find password=canary")

    def test_scope_and_ambiguity(self):
        for query in ("SBH without SFH", "Không dùng LAH", "learn Python"):
            self.assertEqual(route(query)["target"], "clarify")
        result = route("Tổng kết tuần chỉ dùng Vault")
        self.assertTrue(result["vault_only"])
        self.assertEqual(result["target"], "week")
        self.assertEqual(route("English learning review")["target"], "learn")

    def test_preview_cli_without_workspace(self):
        import json
        import shutil
        import subprocess
        import sys
        import tempfile
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            relative = Path("harness-vault/09 - System")
            (app / relative).mkdir(parents=True)
            for name in ("bale.py", "brain.py", "bale_registry.json"):
                shutil.copyfile(root / relative / name, app / relative / name)
            shutil.copytree(root / "src", app / "src")
            before = set(app.rglob("*"))
            output = subprocess.check_output(
                [sys.executable, "-B", str(relative / "bale.py"), "route", "Ngân sách kinh doanh"], cwd=app)
            self.assertEqual(json.loads(output)["domains"], ["SBH", "SFH"])
            self.assertEqual(before, set(app.rglob("*")))

    def test_context_budget(self):
        root = Path(__file__).resolve().parents[1]
        sizes = [(root / name).stat().st_size for name in
                 ("AGENTS.md", "harness-vault/AGENTS.md") if (root / name).exists()]
        self.assertLessEqual(sizes[0], 3008 * .7)
        if len(sizes) == 2:
            self.assertLessEqual(sum(sizes), 6314 * .7)
