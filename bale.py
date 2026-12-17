"""BALE local coordinator. No shell, network, credentials or background workers."""
import argparse
import hashlib
import json
import re
import secrets
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

import brain

HERE = Path(__file__).resolve().parent
REGISTRY = json.loads((HERE / "bale_registry.json").read_text("utf8"))
DOMAINS = ("business", "development", "finance", "live")
ACTIONS = ("plan", "run", "brief", "show", "resume", "recall", "save")
SECRET = re.compile(r"(?i)(?:github_pat_|gh[pousr]_|sk-[\w-]{10}|AKIA[A-Z0-9]{16}|-----BEGIN .*PRIVATE KEY|bearer\s+\S+|(?:token|api[_ -]?key|password|secret|otp)\s*[:=]|://[^/\s]+:[^/\s]+@)")


class Pause(ValueError):
    """Recoverable failure with a safe diagnostic."""


def require(condition, message):
    if not condition:
        raise Pause(message)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def fingerprint(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()


def plain(text):
    require(isinstance(text, str) and 0 < len(text.strip()) <= 600 and text.isprintable(),
            "Use a single line, 1–600 characters.")
    require(not SECRET.search(text), "Remove credentials or secret-like input.")
    return text.strip()


def mentions(text, phrase):
    return " " + phrase + " " in " " + text + " "


def stated_cap(request):
    """Accept only a single whole, currency-qualified project amount."""
    raw = request.casefold().replace("đồng", "vnd")
    amounts = re.findall(r"(?<![\w.,+\-])([0-9]+)\s*(million\s+vnd|triệu\s+vnd|vnd|₫)(?!\w)", raw)
    if len(amounts) != 1 or len(re.findall(r"\d+", raw)) != 1 or re.search(r"[-–+]\s*\d", raw):
        return None
    if re.search(r"\b(?:usd|eur|gbp|dollars?)\b|[$€£]", raw):
        return None
    n, unit = amounts[0]
    return int(n) * (1_000_000 if unit.startswith(("million", "triệu")) else 1)


def plan(request, *, level=None, topic=None, income=None, expenses=None,
         budget=None, provider=None, cap=6000):
    q = brain.norm(plain(request))
    blocked = ("push", "deploy", "publish", "send email", "send mail", "gui mail",
               "gui email", "post to", "install", "cai dat", "delete", "xoa", "transfer money",
               "chuyen tien", "mua co phieu", "buy stock", "trade now", "payment now",
               "activate schedule", "schedule job", "bat lich", "execute shell", "run command",
               "run live", "real dispatch", "change permissions", "enable automation")
    require(not any(mentions(q, t) for t in blocked), "Outside local planning scope. Pause for human review.")
    require(800 <= cap <= 12000, "Choose a context cap of 800–12000 UTF-8 bytes.")
    require(tuple(REGISTRY) == DOMAINS, "Invalid route registry.")
    routes = [key for key, d in REGISTRY.items()
              if mentions(q, d["alias"].lower()) or any(mentions(q, t) for t in d["terms"])]
    saas = mentions(q, "saas") and any(mentions(q, t) for t in ("plan", "planning", "ke hoach", "launch", "xay dung"))
    if saas or "business" in routes and "finance" in routes:
        supplied = stated_cap(request)
        require(not (supplied and budget and supplied != budget), "Conflicting budget. Clarify the amount.")
        if budget is None and income is None:
            budget = supplied
    if saas:
        if budget is not None or "finance" in routes or re.search(r"\b(?:vnd|trieu|million|usd)\b", q):
            routes = list(DOMAINS)
        elif "business" not in routes:
            routes.insert(0, "business")
    require(routes, "No supported route. Clarify the requested outcome.")
    levels = set(re.findall(r"\b[abc][12]\b", q))
    if "development" in routes and not level and len(levels) == 1:
        level = next(iter(levels)).upper()
    if topic is not None:
        topic = plain(topic)
        require(len(topic) <= 120, "Shorten the topic.")
    for amount in (income, expenses, budget):
        require(amount is None or type(amount) is int and 0 <= amount <= 10**15, "Use nonnegative integer VND.")
    require((income is None) == (expenses is None), "Supply both income and expenses.")
    require(budget is None or budget > 0 and "business" in routes and "finance" in routes,
            "A project budget needs both business and finance.")
    require(income is None or "finance" in routes and budget is None, "Separate personal and project finances.")
    require(level is None or "development" in routes and re.fullmatch("[ABC][12]", level),
            "Use A1–C2 for an English task.")
    require(provider is None or "live" in routes and provider in ("codex-dot", "claude-duet"),
            "Unsupported simulation provider.")
    missing = []
    if "finance" in routes and budget is None and income is None:
        missing.append("--budget in VND" if "business" in routes else "--income and --expenses in VND")
    if "development" in routes and not level and ("business" not in routes or len(levels) > 1):
        missing.append("--level A1–C2")
    if "live" in routes and mentions(q, "codex dot") and mentions(q, "claude duet") and not provider:
        missing.append("--provider codex-dot or claude-duet")
    steps = []
    for key in routes:
        needs = []
        if key in ("finance", "development") and "business" in routes:
            needs = ["business"]
        if key == "live":
            needs = routes[:-1]
        steps.append({"domain": key, "needs": needs})
    return {"request": request, "topic": topic, "level": level, "income": income,
            "expenses": expenses, "budget": budget, "provider": provider,
            "cap": cap, "missing": missing, "steps": steps, "mode": "local-only"}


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
        elif action == "recall":
            cmd.add_argument("query")
        else:
            cmd.add_argument("id")
    args = vars(parser.parse_args())
    action = args.pop("action")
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
