"""Read-only intent selection and local planning."""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SYSTEM = HERE / "harness-vault" / "09 - System"
if str(SYSTEM) not in sys.path:
    sys.path.insert(0, str(SYSTEM))

import brain

REGISTRY = json.loads((SYSTEM / "bale_registry.json").read_text("utf8"))
DOMAINS = ("business", "development", "finance", "live")
ACTIONS = ("route", "plan", "run", "brief", "show", "resume", "recall", "save")
SECRET = re.compile(r"(?i)(?:github_pat_|gh[pousr]_|sk-[\w-]{10}|AKIA[A-Z0-9]{16}|-----BEGIN .*PRIVATE KEY|bearer\s+\S+|(?:token|api[_ -]?key|password|secret|otp)\s*[:=]|://[^/\s]+:[^/\s]+@)")


class Pause(ValueError):
    """Recoverable failure with a safe diagnostic."""


class UnknownRoute(Pause):
    """No matching domain."""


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


def checked_query(request):
    q = brain.norm(plain(request))
    blocked = ("push", "deploy", "publish", "send email", "send mail", "gui mail",
               "gui email", "post to", "install", "cai dat", "delete", "xoa", "transfer money",
               "chuyen tien", "mua co phieu", "buy stock", "trade now", "payment now",
               "activate schedule", "schedule job", "bat lich", "execute shell", "run command",
               "run live", "real dispatch", "change permissions", "enable automation")
    require(not any(mentions(q, t) for t in blocked), "Outside local planning scope. Pause for human review.")
    return q


def plan(request, *, level=None, topic=None, income=None, expenses=None,
         budget=None, provider=None, cap=6000):
    q = checked_query(request)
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
    if not routes:
        raise UnknownRoute("No supported route. Clarify the requested outcome.")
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



PERSONAL = {
    "find": ("find", "search", "look up", "tra cuu", "tim ghi chu", "tim trong", "tim note", "show my notes", "tim lai"),
    "morning": ("morning", "buoi sang", "dau ngay"),
    "inbox": ("inbox", "hop thu den"),
    "evening": ("end of day review", "evening", "cuoi ngay", "buoi toi"),
    "learn": ("review knowledge", "learning review", "learning digest", "tong ket hoc tap", "on lai kien thuc"),
    "week": ("weekly review", "week review", "tong ket tuan", "review tuan"),
    "month": ("monthly review", "month review", "tong ket thang", "review thang"),
    "journal": ("journal", "nhat ky", "daily note"),
    "capture": ("capture", "ghi lai", "luu y tuong", "save note", "tao ghi chu"),
    "check": ("check vault", "vault check", "kiem tra vault", "broken links"),
}


def route(request):
    """Return hints only. Never open notes, a job database or a domain."""
    q = checked_query(request)

    def matches(words):
        return any(mentions(q, word) for word in words)

    vault_only = matches(("vault only", "chi dung vault", "chi trong vault", "only in vault"))

    def hint(target, **extra):
        return {"target": target, "mode": "preview", "vault_only": vault_only, **extra}

    if matches(("khong dung", "ngoai tru", "without", "exclude", "do not", "don't", "don t")):
        return hint("clarify")
    if matches(PERSONAL["check"]):
        return hint("check")
    if matches(PERSONAL["find"]):
        return hint("find")
    if matches(("git submodule", "clone", "unit tests", "refactor", "balesbh")):
        return hint("maintenance")
    intents = [key for key, terms in PERSONAL.items() if matches(terms)]
    if q == "learn":
        return hint("learn")
    if len(intents) > 1:
        return hint("clarify")
    if intents:
        return hint(intents[0])
    if vault_only:
        return hint("find")
    try:
        proposal = plan(request)
    except UnknownRoute:
        return hint("clarify")
    return hint("plan", domains=[REGISTRY[s["domain"]]["alias"] for s in proposal["steps"]],
                missing=proposal["missing"])
