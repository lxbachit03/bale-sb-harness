"""BALE local coordinator. No shell, network, credentials or background workers."""
import argparse
import json
import re
import secrets
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

import brain

from src.routing import (ACTIONS, DOMAINS, HERE, REGISTRY, SECRET, Pause, encode,
                         fingerprint, mentions, plain, plan, require, route, stated_cap)


def file_at(root, name):
    path = root / name
    require(path.resolve() == path and path.is_relative_to(root), "Path escape or linked file.")
    return path


def domain_path(workspace, domain):
    """Only the checkout in the vault is authoritative, even if an outer copy exists."""
    entry = REGISTRY[domain]
    name, alias = entry["repo"], entry["alias"]
    require(re.fullmatch(r"[a-z-]+-harness", name), "Invalid repository name.")
    require(re.fullmatch(r"[A-Z]{3}", alias), "Invalid harness alias.")
    return file_at(workspace, Path("harness-vault") / brain.HARNESSES / alias)


def read_context(workspace, domain, remaining):
    repo = domain_path(workspace, domain)
    name = REGISTRY[domain]["repo"]
    pieces = {}
    for rel in ("docs-harness/INDEX.md", "docs-harness/BALE.json"):
        path = file_at(repo, rel)
        require(path.is_file(), f"Missing {domain} {rel} in {repo.name}. Check the vault checkout or run git submodule update --init --recursive -- harness-vault on a clean checkout, then resume.")
        with path.open("rb") as f:
            data = f.read(512 if rel.endswith(".md") else 4097)
        require(len(data) <= 4096 and data.strip(), "Invalid context size.")
        if rel.endswith(".md"):
            # Only the index title enters the worker context.
            pieces["index"] = data.splitlines()[0].decode("utf8").lstrip("\ufeff")[:100]
        else:
            pieces["contract"] = json.loads(data)
    c = pieces["contract"]
    require(isinstance(c, dict) and c.get("domain") == domain and c.get("role"), "Mismatched contract.")
    payload = encode(pieces)
    require(not SECRET.search(payload), "Secret-like material in contract.")
    used = len(payload.encode())
    require(used <= remaining, "Context budget exhausted. Review the contract or start with a larger cap.")
    return c, {"repo": name, "context_bytes": used, "context_sha256": fingerprint(pieces),
               "role": c["role"]}


def handoff(provider, task_id, completed, c):
    require(c["mode"] == "simulation" and provider in c["providers"]
            and c["protocol"] == "bale.task.v1", "Unsupported adapter or live dispatch.")
    # Transport allowlist. No free-form user input or repository text crosses this boundary.
    packet = {"schema": c["protocol"], "id": task_id, "provider": provider,
              "operation": "review_plan" if completed else "prepare_checklist",
              "dependencies": list(completed), "mode": "simulation"}
    if "business" in completed:
        packet["test_count"] = len(completed["business"]["experiment"])
    if "finance" in completed:
        packet["budget_checked"] = True
    packet["acceptance"] = ["Flag unsupported assumptions", "List unresolved risks"]
    receipt = {"id": task_id, "provider": provider, "digest": fingerprint(packet),
               "status": "simulated", "sent": False}
    return {"packet": packet, "receipt": receipt}


def execute(domain, p, c, prior, task_id):
    subject = p["topic"] or ("SaaS pilot" if "saas" in brain.norm(p["request"]).split()
                             else "Customer discovery" if domain == "business" else "Workplace English")
    if domain == "business":
        return {"hypothesis": f"Customers will pay for a pilot of {subject}.",
                "assumed_topic": not bool(p["topic"]),
                "experiment": c["stages"], "decision": c["gate"],
                "allocation_percent": c["shares"]}
    if domain == "development":
        level = p["level"] or "B1"
        return {"level": level, "assumed": not p["level"], "topic": subject,
                "practice": c["lessons"][level], "rubric": c["rubric"],
                "assignment": prior["business"]["experiment"][0] if "business" in prior else subject}
    if domain == "finance":
        require(c["unit"] == "VND", "Unexpected currency.")
        result = {"unit": "VND", "checks": c["checks"], "simulation": True}
        if p["budget"]:
            shares = prior["business"]["allocation_percent"]
            amounts = {k: p["budget"] * n // 100 for k, n in shares.items()}
            amounts["reserve"] += p["budget"] - sum(amounts.values())
            result.update(cap=p["budget"], allocation=amounts, committed=p["budget"]-amounts["reserve"])
            result["decision"] = prior["business"]["decision"]
        else:
            net = p["income"] - p["expenses"]
            result.update(income=p["income"], expenses=p["expenses"], net=net,
                          shortfall=max(0, -net), surplus=max(0, net))
            result["review"] = ("Identify recurring costs behind the shortfall." if net < 0 else
                                "Check irregular expenses before allocating the surplus." if net else
                                "Break-even. Check for unplanned costs.")
        return result
    require(domain == "live", "Unknown worker.")
    return handoff(adapter(p), task_id, prior, c)


def adapter(p):
    return p["provider"] or ("claude-duet" if "claude duet" in brain.norm(p["request"]) else "codex-dot")


def verify(domain, result, p, prior, task_id):
    if domain == "business":
        require(isinstance(result["experiment"], list) and len(result["experiment"]) >= 3
                and all(plain(x) for x in result["experiment"]) and plain(result["decision"]),
                "Incomplete experiment.")
        shares = result["allocation_percent"]
        require(isinstance(shares, dict) and set(shares) == {"discovery", "prototype", "pilot", "reserve"}
                and all(type(v) is int and v >= 0 for v in shares.values()) and sum(shares.values()) == 100,
                "Invalid allocation.")
    elif domain == "development":
        require(result["level"] == (p["level"] or "B1") and plain(result["practice"]) and
                isinstance(result["rubric"], list) and result["rubric"] and all(plain(x) for x in result["rubric"]),
                "Incomplete learning task.")
    elif domain == "finance":
        require(result["unit"] == "VND" and result["simulation"] is True and
                isinstance(result["checks"], list) and result["checks"] and all(plain(x) for x in result["checks"]),
                "Missing finance checks.")
        if p["budget"]:
            a = result["allocation"]
            require(sum(a.values()) == p["budget"] and min(a.values()) >= 0 and
                    result["committed"] + a["reserve"] == p["budget"], "Budget mismatch.")
        else:
            require(result["net"] == p["income"] - p["expenses"] and
                    result["surplus"] - result["shortfall"] == result["net"], "Cash flow mismatch.")
    else:
        packet, receipt = result["packet"], result["receipt"]
        require(packet["provider"] == receipt["provider"] == adapter(p) and packet["mode"] == "simulation"
                and packet["dependencies"] == list(prior) and packet["id"] == receipt["id"] == task_id
                and receipt["digest"] == fingerprint(packet) and receipt["sent"] is False
                and receipt["status"] == "simulated", "Invalid simulated receipt.")


def database():
    folder = file_at(HERE, ".local")
    folder.mkdir(exist_ok=True)
    db = sqlite3.connect(file_at(folder, "bale.sqlite"))
    db.execute("CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, state TEXT NOT NULL)")
    return db


def summary(job):
    """Compact evidence for a host agent. Keep full traces out of routine chat."""
    short = {}
    for row in job["results"]:
        domain, data = row["domain"], row["output"]
        fields = {"business": ("hypothesis", "decision"), "development": ("topic", "level", "practice"),
                  "finance": ("unit", "net", "shortfall", "review", "cap", "allocation"),
                  "live": ("receipt",)}
        short[domain] = {k: data[k] for k in fields[domain] if k in data}
    return {"id": job["id"], "status": job["status"], "steps": short, "reason": job.get("reason")}


def load(db, key):
    row = db.execute("SELECT state FROM jobs WHERE id=?", (key,)).fetchone()
    require(row, "Unknown job.")
    return json.loads(row[0])


def checkpoint(db, job, event):
    job["history"].append([datetime.now(timezone.utc).isoformat(timespec="seconds"), event])
    db.execute("UPDATE jobs SET state=? WHERE id=?", (encode(job), job["id"]))
    db.commit()


def start(db, p):
    require(not p["missing"], "Missing inputs: " + ", ".join(p["missing"]))
    key = secrets.token_hex(8)
    job = {"id": key, "plan": p, "status": "pending", "results": [], "history": []}
    db.execute("INSERT INTO jobs VALUES (?,?)", (key, encode(job)))
    checkpoint(db, job, "planned")
    return key


def run(db, key, workspace):
    workspace = workspace.resolve()
    while True:
        db.execute("BEGIN IMMEDIATE")
        job = load(db, key)
        if job["status"] == "done":
            db.rollback()
            return job
        p = job["plan"]
        prior = {}
        remaining = p["cap"]
        try:
            for step, item in zip(p["steps"], job["results"]):
                d = step["domain"]
                require(item["domain"] == d and item["hash"] == fingerprint(item["output"]),
                        "Checkpoint mismatch. Inspect before restarting.")
                verify(d, item["output"], p, prior, key)
                prior[d] = item["output"]
                remaining -= item["context_bytes"]
            if len(prior) == len(p["steps"]):
                job["status"] = "done"
                job["context_bytes"] = p["cap"] - remaining
                checkpoint(db, job, "verified")
                return job
            step = p["steps"][len(prior)]
            d = step["domain"]
            require(set(step["needs"]) <= prior.keys(), "Dependency missing.")
            contract, source = read_context(workspace, d, remaining)
            output = execute(d, p, contract, prior, key)
            verify(d, output, p, prior, key)
            job["results"].append(dict(source, domain=d, output=output, hash=fingerprint(output),
                                       inputs={k: fingerprint(prior[k]) for k in step["needs"]}))
            job["status"] = "running"
            job.pop("reason", None)
            checkpoint(db, job, d + " verified")
        except (ValueError, KeyError, TypeError, OSError, IndexError, AttributeError) as exc:
            job["status"] = "paused"
            job["reason"] = str(exc) if isinstance(exc, Pause) else "Invalid or unreadable domain contract."
            checkpoint(db, job, "paused")
            return job


def save(job):
    require(job["status"] == "done", "Finish the job before saving.")
    vault = file_at(HERE, "harness-vault")
    require(file_at(vault, "Home.md").is_file() and file_at(vault, ".git").exists(),
            "Initialize the private vault first.")
    inbox = file_at(vault, brain.INBOX)
    require(inbox.is_dir(), "Missing inbox.")
    lines = ["Local planning exercise. No external action was taken.", ""]
    for item in job["results"]:
        lines += ["## " + item["domain"].title(), "", "```json", json.dumps(
            item["output"], ensure_ascii=False, indent=2), "```", ""]
    title = "BALE " + job["id"]
    return brain.capture(vault, title, "\n".join(lines), datetime.fromisoformat(
        job["history"][0][0]).astimezone(brain.LOCAL).date())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ACTIONS:
        cmd = sub.add_parser(action)
        if action in ("plan", "run"):
            cmd.add_argument("request")
            for k in ("level", "topic", "provider"):
                cmd.add_argument("--" + k)
            for k in ("income", "expenses", "budget", "cap"):
                cmd.add_argument("--" + k, type=int, default=6000 if k == "cap" else None)
        elif action == "route":
            cmd.add_argument("request")
        elif action == "recall":
            cmd.add_argument("query")
        else:
            cmd.add_argument("id")
    args = vars(parser.parse_args())
    action = args.pop("action")
    if action == "route":
        print(encode(route(**args)))
        return 0
    if action in ("plan", "run"):
        p = plan(**args)
        if action == "plan":
            print(encode(p))
            return 0
    db = database()
    try:
        if action in ("run", "resume"):
            key = start(db, p) if action == "run" else args["id"]
            result = run(db, key, HERE)
            print(encode({k: result[k] for k in ("id", "status", "reason", "context_bytes") if k in result}))
            return 0 if result["status"] == "done" else 2
        if action == "recall":
            q = brain.norm(plain(args["query"]))
            require(q, "Empty search.")
            matches = []
            for key, raw in db.execute("SELECT id,state FROM jobs ORDER BY rowid DESC"):
                if q in brain.norm(raw):
                    item = json.loads(raw)
                    matches.append([key, item["status"], item["plan"]["request"][:90]])
                    if len(matches) == 5:
                        break
            print(encode(matches))
        else:
            item = load(db, args["id"])
            if action == "save":
                print(save(item).relative_to(HERE))
            else:
                print(encode(summary(item) if action == "brief" else item))
        return 0
    finally:
        db.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError, sqlite3.Error) as exc:
        sys.exit(str(exc) if isinstance(exc, Pause) else "Local operation failed. Check existing job and file permissions.")
