"""Run synthetic requests through the real CLI in a disposable workspace."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import bale as b


class Flow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "New machine Ω"
        self.app = self.root / "bale-sb-harness"
        self.app.mkdir(parents=True)
        shutil.copytree(b.HERE / "src", self.app / "src", ignore=shutil.ignore_patterns("__pycache__"))
        system = self.app / "harness-vault" / "09 - System"
        system.mkdir(parents=True)
        for name in ("bale.py", "brain.py", "bale_registry.json", "bale_workflows.json"):
            shutil.copyfile(b.SYSTEM / name, system / name)
        self.files = {}
        for key, entry in b.REGISTRY.items():
            source = b.domain_path(b.HERE, key) / "docs-harness" / "BALE.json"
            dest = b.domain_path(self.app, key) / "docs-harness"
            dest.mkdir(parents=True)
            (dest / "INDEX.md").write_text("# Synthetic domain\nSECRET_CANARY", encoding="utf8")
            self.files[key] = dest / source.name
            if source.is_file():
                shutil.copyfile(source, self.files[key])
            else:
                fixture = {
                    "business": dict(stages=["Research", "Build", "Test"], gate="Check demand",
                                     shares=dict(discovery=15, prototype=45, pilot=20, reserve=20)),
                    "development": dict(lessons={k:k for k in ("A2","B1","B2")}, rubric=["Verify"]),
                    "finance": dict(unit="VND", checks=["Verify"]),
                    "live": dict(mode="simulation", protocol="bale.task.v1", providers=["codex-dot","claude-duet"])
                }
                self.files[key].write_text(b.encode(dict(domain=key, role=key, **fixture[key])), encoding="utf8")
        self.vault = self.app / "harness-vault"
        (self.vault / b.brain.INBOX).mkdir(parents=True)
        (self.vault / "INDEX.md").touch()
        (self.vault / ".git").touch()

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, "-X", "utf8", "-B", str(self.app / "harness-vault" / "09 - System" / "bale.py"), *args],
                                cwd=self.root.parent, capture_output=True, encoding="utf8")
        self.assertEqual(result.returncode, code, result.stderr + result.stdout)
        return result.stdout.strip()

    def job(self, *args):
        result = json.loads(self.cli("run", *args))
        record = json.loads(self.cli("show", result["id"]))
        self.assertEqual(record["status"], "done")
        self.assertLessEqual(record["context_bytes"], record["plan"]["cap"])
        self.assertNotIn("SECRET_CANARY", b.encode(record))
        return record

    def test_business_and_memory(self):
        self.files["live"].unlink()
        self.cli("plan", "Kế hoạch kinh doanh")
        self.assertFalse((self.app / ".local").exists())
        j = self.job("Kế hoạch kinh doanh", "--topic", "Bakery")
        self.assertEqual([r["domain"] for r in j["results"]], ["business"])
        self.assertIn("Bakery", j["results"][0]["output"]["hypothesis"])
        self.assertEqual(json.loads(self.cli("recall", "bakery"))[0][0], j["id"])
        self.assertEqual(self.cli("save", j["id"]), self.cli("save", j["id"]))
        notes = list((self.vault / b.brain.INBOX).glob("*.md"))
        self.assertEqual(len(notes), 1)
        self.assertIn("Bakery", notes[0].read_text("utf8"))
        self.assertEqual(b.brain.find(self.vault, "Bakery")[0][1], "00 - Inbox/" + notes[0].name)

    def test_english(self):
        practices = []
        for level in ("A2", "B2"):
            rows = self.job("Luyện tiếng Anh", "--level", level, "--topic", "Support calls")["results"]
            self.assertEqual([r["domain"] for r in rows], ["development"])
            out = rows[0]["output"]
            self.assertEqual((out["level"], out["topic"]), (level, "Support calls"))
            practices.append(out["practice"])
        self.assertNotEqual(*practices)

    def test_finance(self):
        for n, m in [(23, 12), (10, 18), (20, 20)]:
            rows = self.job("Personal finance", "--income", str(n), "--expenses", str(m))["results"]
            self.assertEqual([r["domain"] for r in rows], ["finance"])
            result = rows[0]["output"]
            self.assertEqual(result["net"], n-m)
            self.assertEqual(result["shortfall"], max(0, m-n))

    def test_cloud(self):
        for name in ["Claude Duet", "Codex Dot"]:
            rows = self.job("Delegate sensitive-example to " + name)["results"]
            self.assertEqual([r["domain"] for r in rows], ["live"])
            out = rows[0]["output"]
            self.assertNotIn("sensitive-example", b.encode(out))
            self.assertEqual(out["receipt"]["provider"], name.lower().replace(" ", "-"))
            self.assertFalse(out["receipt"]["sent"])
            self.assertEqual(out["receipt"]["digest"], b.fingerprint(out["packet"]))

    def test_saas(self):
        rows = self.job("Lập kế hoạch SaaS", "--budget", "20000000", "--level", "B1")["results"]
        self.assertEqual([r["domain"] for r in rows], list(b.DOMAINS))
        self.assertEqual(rows[1]["output"]["assignment"], rows[0]["output"]["experiment"][0])
        self.assertEqual(rows[2]["output"]["allocation"],
                         dict(discovery=3000000, prototype=9000000, pilot=4000000, reserve=4000000))
        self.assertEqual(rows[-1]["inputs"], {r["domain"]:r["hash"] for r in rows[:-1]})
        self.assertTrue(rows[-1]["output"]["packet"]["budget_checked"])
        brief = self.cli("brief", rows[-1]["output"]["receipt"]["id"])
        self.assertIn("9000000", brief)
        self.assertNotIn("context_sha256", brief)

    def test_no_unsafe_fallback(self):
        self.files["finance"].unlink()
        job = json.loads(self.cli("run", "Finance", "--income", "100", "--expenses", "50", code=2))
        self.assertIn("Missing finance", job["reason"])
        j = self.job("Business plan")
        (self.vault / ".git").unlink()
        self.cli("save", j["id"], code=1)
        self.assertFalse(list(self.vault.rglob("BALE *.md")))

    def test_invalid_budget_and_provider(self):
        path = self.files["business"]
        data = json.loads(path.read_text("utf8"))
        data["shares"]["pilot"] = -5
        path.write_text(b.encode(data), encoding="utf8")
        self.assertIn("Invalid allocation", self.cli("run","Plan SaaS","--budget","1000",code=2))
        self.cli("run","Claude Duet and Codex Dot",code=1)

    def test_checkpoint_repair(self):
        path = self.files["finance"]
        data = path.read_bytes()
        path.write_text("{}")
        run = json.loads(self.cli("run", "Plan SaaS", "--budget", "999", code=2))
        before = json.loads(self.cli("show", run["id"]))
        self.assertEqual(len(before["results"]), 2)
        self.cli("save", run["id"], code=1)
        path.write_bytes(data)
        for _ in range(2):
            self.cli("resume", run["id"])
        after = json.loads(self.cli("show", run["id"]))
        self.assertEqual(before["results"], after["results"][:2])
        self.assertEqual(len(after["results"]), 4)
        self.assertEqual(sum(after["results"][2]["output"]["allocation"].values()), 999)
        self.assertEqual(sum(e == "verified" for _, e in after["history"]), 1)

    def test_missing_submodule_never_uses_old_sibling(self):
        name = b.REGISTRY["business"]["repo"]
        nested = b.domain_path(self.app, "business")
        sibling = self.app / name
        nested.rename(sibling)
        job = json.loads(self.cli("run", "Business plan", code=2))
        self.assertIn("git submodule update --init --recursive -- harness-vault", job["reason"])
        shutil.copytree(sibling, nested)
        (sibling / "docs-harness" / "BALE.json").write_text("{}")
        self.assertEqual(json.loads(self.cli("resume", job["id"]))["status"], "done")

    def test_cap_and_isolation(self):
        before = {d:f.read_bytes() for d,f in self.files.items()}
        job = json.loads(self.cli("run", "SaaS plan", "--budget", "100", "--cap", "800", code=2))
        self.assertIn("budget exhausted", job["reason"])
        self.assertEqual(before, {d:f.read_bytes() for d,f in self.files.items()})
        self.assertEqual(list((self.vault / b.brain.INBOX).iterdir()), [])
        self.files["live"].write_text('{"domain":"live", "role":"api_key=test"}')
        self.assertIn("Secret-like", self.cli("run", "Cloud agent", code=2))
        self.assertNotIn("api_key", self.cli("recall", "test"))

    def test_vault_aliases_and_search_boundary(self):
        for alias, key in (("SBH", "business"), ("SDH", "development"),
                           ("SFH", "finance"), ("LAH", "live")):
            self.assertEqual([s["domain"] for s in b.plan(alias)["steps"]], [key])
            self.assertEqual(self.files[key].parents[1], self.vault / "10 - Harnesses" / alias)
        with self.assertRaises(b.Pause):
            b.plan("BaleSBH")
        with patch.dict(b.REGISTRY["business"], alias="../SBH"):
            with self.assertRaises(b.Pause):
                b.domain_path(self.app, "business")
        home = self.vault / "INDEX.md"
        home.write_text("[[10 - Harnesses/SBH/docs-harness/INDEX|SBH]]", encoding="utf8")
        self.assertFalse(b.brain.find(self.vault, "SECRET_CANARY"))
        self.assertEqual(list(b.brain.check(self.vault)), [])
        self.files["business"].with_name("INDEX.md").unlink()
        self.assertTrue(any("SBH" in s for s in b.brain.check(self.vault)))


class Guard(unittest.TestCase):
    def test_natural_requests(self):
        p = b.plan("Lập kế hoạch SaaS với ngân sách 20 triệu đồng")
        self.assertEqual(p["budget"], 20000000)
        self.assertEqual([s["domain"] for s in p["steps"]], list(b.DOMAINS))
        self.assertEqual(b.plan("Practice English at B2")["level"], "B2")
        for text in ("20-30 million VND", "20 million USD", "20.5 million VND", "10 or 20 million VND"):
            self.assertTrue(b.plan("SaaS plan with budget " + text)["missing"])
        with self.assertRaises(b.Pause):
            b.plan("SaaS plan 20 million VND", budget=21)
        self.assertTrue(b.plan("SaaS plan 10–20 million VND")["missing"])
        self.assertTrue(b.plan("SaaS plan for A2 and B2", budget=100)["missing"])

    def test_receipt_and_checkpoint_integrity(self):
        request = b.plan("Cloud agent")
        contract = dict(mode="simulation", providers=["codex-dot"], protocol="bale.task.v1")
        result = b.handoff("codex-dot", "test", {}, contract)
        result["packet"]["operation"] = "unexpected"
        with self.assertRaises(b.Pause):
            b.verify("live", result, request, {}, "test")

    def test_previews_and_restricted_routes(self):
        for text in ("Send email business", "Deploy SaaS", "Publish English", "Install cloud agent",
                     "Finance buy stock", "Finance token=example", "activate schedule business"):
            with self.subTest(text=text), self.assertRaises(b.Pause):
                b.plan(text)
        self.assertEqual([s["domain"] for s in b.plan("Giao việc cho Cloud Agent")["steps"]], ["live"])
        self.assertTrue(b.plan("Phân tích kế hoạch tiết kiệm")["missing"])

    def test_gate(self):
        for task in ("send email business", "finance transfer money", "xóa English", "deploy SaaS",
                     "install cloud agent", "business password=example", "unknown"):
            with self.assertRaises(b.Pause, msg=task):
                b.plan(task)
        for kwargs in [dict(cap=0), dict(income=-1, expenses=1), dict(provider="bad"), dict(level="D1")]:
            with self.assertRaises(b.Pause):
                b.plan("Plan SaaS", **kwargs)
        with self.assertRaises(b.Pause):
            b.start(None, b.plan("English"))
        with patch.dict(b.REGISTRY["finance"], repo="../outside"):
            with self.assertRaises(b.Pause):
                b.read_context(b.HERE, "finance", 1000)

    def test_no_live_execution(self):
        with self.assertRaises(b.Pause):
            b.handoff("codex-dot", "123", {}, {"mode":"live"})
        schedules = json.loads((b.SYSTEM / "bale_workflows.json").read_text("utf8"))["schedules"]
        self.assertTrue(all(not s["enabled"] and s["preview"][0]=="plan" for s in schedules))
