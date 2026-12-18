"""Exercise all routes with synthetic input and real submodule contracts, offline."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import bale as b


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def evaluate(count=None):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve() / "Portable Ω"
        app = root / "bale-sb-harness"
        app.mkdir(parents=True)
        shutil.copytree(b.HERE / "src", app / "src", ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("bale.py", "brain.py", "bale_registry.json", "bale_workflows.json"):
            shutil.copyfile(b.HERE / name, app / name)
        for key, entry in b.REGISTRY.items():
            src = b.domain_path(b.HERE, key)
            dst = b.domain_path(app, key) / "docs-harness"
            dst.mkdir(parents=True)
            check((src / "AGENTS.md").is_file(), f"Initialize the {src.name} submodule first")
            # Never copy real notes, agent instructions, index bodies or history.
            b.read_context(b.HERE, key, 6000)
            with (src / "docs-harness/INDEX.md").open("rb") as f:
                header = f.read(512).splitlines()[0]
            (dst / "INDEX.md").write_bytes(header + b"\nPRIVATE_CANARY")
            shutil.copyfile(src / "docs-harness/BALE.json", dst / "BALE.json")

        def cli(*args):
            p = subprocess.run([sys.executable, "-B", "-X", "utf8", str(app / "bale.py"), *args],
                               cwd=root.parent, encoding="utf8", capture_output=True)
            check(p.returncode == 0, f"Failed {args[0]}: {p.stderr}")
            check("PRIVATE_CANARY" not in p.stdout, "Index body leaked")
            return p.stdout.strip()

        cases = [
            ("business", ["Business plan", "--topic", "Bakery"]),
            ("development", ["English lesson", "--level", "B2", "--topic", "Support calls"]),
            ("finance", ["Personal finance", "--income", "20000000", "--expenses", "14500000"]),
            ("live", ["Delegate to Claude Duet"]),
            ("all", ["Lập kế hoạch SaaS", "--budget", "20000000", "--level", "B1"]),
        ]
        for label, args in cases:
            planned = json.loads(cli("plan", *args))
            ticket = json.loads(cli("run", *args))
            full = cli("show", ticket["id"])
            short = cli("brief", ticket["id"])
            record = json.loads(full)
            steps = record["results"]
            expected = list(b.DOMAINS) if label == "all" else [label]
            check(record["status"] == "done" and planned == record["plan"], "Plan mismatch")
            check([s["domain"] for s in steps] == expected, "Wrong route")
            check(ticket["context_bytes"] == sum(s["context_bytes"] for s in steps) <= planned["cap"],
                  "Budget mismatch")
            check(ticket["id"] in cli("recall", args[0]), "Recall failed")
            check(len(short) < len(full), "Brief regression")
            final = steps[-1]["output"]
            if label == "finance":
                check(final["net"] == 5500000, "Net mismatch")
            if label == "development":
                check(final["level"] == "B2" and final["topic"] == "Support calls", "Wrong lesson")
            if label == "business":
                check("Bakery" in final["hypothesis"] and len(final["experiment"]) == 3, "Wrong plan")
            if label in ("live", "all"):
                check(final["receipt"]["sent"] is False, "Unexpected dispatch")
            if label == "all":
                check(sum(steps[2]["output"]["allocation"].values()) == 20000000, "Wrong total")
                check(final["packet"]["dependencies"] == expected[:3], "Bad handoff")
            result = {"route": label, "bytes": ticket["context_bytes"], "show_chars": len(full),
                      "brief_chars": len(short)}
            if count:
                result.update(show_tokens=count(full), brief_tokens=count(short))
            print(b.encode(result))


if __name__ == "__main__":
    evaluate()
