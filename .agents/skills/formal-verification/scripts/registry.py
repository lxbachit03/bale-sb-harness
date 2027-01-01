"""Inspect the registry, capture a verifier run or record reviewed evidence."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
PROJECT = "formal-verification"
BASE = "docs-harness/formal-verification"
PRIVATE = BASE + "/local"
FILES = ("registry.json", "evidence.json")
EXIT = {"CURRENT": 0, "STALE": 1, "INCONCLUSIVE": 2}
VERDICTS = ("PASS", "FAIL", "INCONCLUSIVE")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def local(root, name):
    require(isinstance(name, str) and name.strip() and not name.startswith("@")
            and not any(c in name for c in "\\:\0")
            and not {"", ".", ".."}.intersection(name.split("/")), f"invalid repository path: {name!r}")
    path = (root / name).resolve()
    require(path.is_relative_to(root), f"path outside repository: {name}")
    return path


def git(root, *args):
    proc = subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                          capture_output=True, timeout=15)
    require(proc.returncode in (0, 1), proc.stderr.decode("utf-8", "replace").strip() or "Git failed")
    return proc


def base_checkout(root):
    # The improvement index exists only in the base, including offline replay exports.
    if not (root / "harness-improvements/README.md").is_file() or (root / "docs-harness/.base-revision").exists():
        return False
    return not (root / ".git").exists() or git(
        root, "ls-files", "--error-unmatch", "--", "docs-harness/INDEX.md",
        "harness-improvements/README.md").returncode == 0


def location(root):
    if base_checkout(root):
        return BASE
    # An incomplete local pair must never fall back to another catalog.
    for name in (PRIVATE, PROJECT):
        folder = root / name
        if folder.is_symlink() or folder.exists():
            require(folder.resolve() == folder and folder.is_dir(), f"invalid registry directory: {name}")
            return name
    legacy = any((root / BASE / name).exists() for name in FILES)
    hint = f" Review {BASE}/ before --init legacy. Do not import base pilots." if legacy else ""
    raise ValueError(f"No personal registry in {PRIVATE}/. Use --init empty for a new project.{hint}")


def load(root, folder, filename, field):
    path = local(root, f"{folder}/{filename}")
    require(path == root / folder / filename, f"expected a regular file at {folder}/{filename}")
    data = json.loads(path.read_text(encoding="utf-8-sig"),
                      object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == {"version", field}
            and type(data["version"]) is int and data["version"] == 1
            and isinstance(data[field], dict), f"invalid {filename} or unsupported version")
    return data[field]


def identifiers(keys):
    return all(re.fullmatch("[a-z][a-z0-9-]*", key) for key in keys)


def string_list(items):
    return (isinstance(items, list) and all(isinstance(p, str) and p.strip() for p in items)
            and len(set(items)) == len(items))


def valid_controls(controls, inputs):
    """A control is one wrong edit that the verifier must refuse with the expected text."""
    return (isinstance(controls, dict) and controls and identifiers(controls)
            and all(isinstance(c, dict) and {"file", "find", "replace", "expect"} <= set(c)
                    <= {"file", "find", "replace", "expect", "with", "property"}
                    and all(isinstance(v, str) for v in c.values())
                    and all(v.strip() for k, v in c.items() if k != "replace")
                    and c["find"] != c["replace"] and c.get("with", inputs[0]) in inputs
                    for c in controls.values()))


def specifications(models):
    require(identifiers(models), "invalid model ID")
    for model_id, model in models.items():
        require(isinstance(model, dict) and set(model) == {"name", "sources", "checks"}
                and isinstance(model["name"], str) and model["name"].strip()
                and model["sources"] and string_list(model["sources"]), f"invalid model: {model_id}")
        checks = model["checks"]
        require(isinstance(checks, dict) and checks and identifiers(checks),
                f"invalid checks: {model_id}")
        graph = {}
        for key, check in checks.items():
            label = f"{model_id}.{key}"
            require(isinstance(check, dict) and set(check) - {"requires", "controls"} ==
                    {"skill", "claim", "inputs", "record"}
                    and all(isinstance(check[k], str) and check[k].strip()
                            for k in ("skill", "claim", "record"))
                    and identifiers([check["skill"]]) and check["inputs"]
                    and string_list(check["inputs"]), f"invalid check: {label}")
            require("controls" not in check or valid_controls(check["controls"], check["inputs"]),
                    f"invalid controls: {label}")
            deps = check.get("requires", [])
            require(string_list(deps) and set(deps) <= checks.keys(),
                    f"invalid prerequisites: {label}")
            graph[key] = deps
        for key in TopologicalSorter(graph).static_order():
            yield model_id, key, checks[key]


def digest(obj):
    data = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def report_digest(root, folder, selected, rows):
    # Bind temporary project baselines to this checkout. Committed evidence stays portable.
    payload = [selected, rows]
    if folder != BASE:
        payload.append(root.as_posix())
    if folder == PRIVATE:
        payload.append(folder)
    return digest(payload)


def fingerprint(root, name):
    try:
        path = local(root, name)
        # Match the Z3 convention across Windows and Unix checkouts.
        text = path.read_text(encoding="utf-8-sig")
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return None, None
    except (OSError, UnicodeError) as exc:
        return None, str(exc)
    return hashlib.sha256(text.encode("utf-8")).hexdigest(), None


def validate_result(label, saved):
    require(isinstance(saved, dict) and set(saved) - {"run"} == {"revision", "verdict", "sha256"}
            and isinstance(saved["revision"], str) and re.fullmatch("[0-9a-f]{40}", saved["revision"])
            and saved["verdict"] in VERDICTS
            and isinstance(saved["sha256"], dict) and "@definition" in saved["sha256"]
            and all(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
                    for value in saved["sha256"].values()), f"invalid evidence: {label}")
    if "run" in saved:
        run = saved["run"]
        require(isinstance(run, dict) and set(run) == {"runner", "exit", "receipts", "checksum"}
                and isinstance(run["runner"], str) and run["runner"].endswith(".py")
                and run["runner"] in saved["sha256"]
                and type(run["exit"]) is int
                and (saved["verdict"] == "INCONCLUSIVE" or run["exit"] == VERDICTS.index(saved["verdict"]))
                and run["receipts"] and string_list(run["receipts"])
                and all(re.fullmatch("[0-9a-f]{64}", h) for h in run["receipts"])
                and run["checksum"] == snapshot_digest(label, saved), f"invalid captured evidence: {label}")


def snapshot_digest(label, saved):
    run = {k: v for k, v in saved["run"].items() if k != "checksum"}
    return digest([label, saved["revision"], saved["verdict"], saved["sha256"], run])


def inspect(root, selected=None, *, folder=None, evidence=None):
    folder = folder or location(root)
    models = load(root, folder, FILES[0], "models")
    if evidence is None:
        evidence = load(root, folder, FILES[1], "checks")
    require(models or folder != BASE, "expected at least one named model")
    specs = list(specifications(models))
    unknown = evidence.keys() - {f"{m}.{k}" for m, k, _ in specs}
    require(not unknown, f"unregistered evidence: {sorted(unknown)}")
    require(selected is None or selected in models, f"unknown model: {selected}")
    for label, saved in evidence.items():
        validate_result(label, saved)

    reports, cache = {}, {}
    for model_id, key, check in specs:
        if selected and model_id != selected:
            continue
        label = f"{model_id}.{key}"
        saved = evidence.get(label, {})
        sources = models[model_id]["sources"]
        observed = {"@definition": digest([label, sources, check])}
        reasons, unreadable = [], {}
        status = "CURRENT"
        for name in [*sources, *check["inputs"], check["record"]]:
            if name not in cache:
                cache[name] = fingerprint(root, name)
            observed[name], error = cache[name]
            if error:
                unreadable[name] = error
                status = "INCONCLUSIVE"
        for dep in check.get("requires", []):
            parent = f"{model_id}.{dep}"
            # Bind the comparison to the exact prerequisite result, even after a rerun.
            observed["@" + parent] = digest(evidence[parent]) if parent in evidence else None
            state = reports[parent]["status"]
            if state != "CURRENT":
                reasons.append(f"{parent} is {state}")
                status = max(status, state, key=EXIT.get)

        expected = saved.get("sha256", {})
        if not saved:
            reasons.append("no recorded evidence")
            status = "INCONCLUSIVE"
        for name in sorted(observed.keys() | expected.keys()):
            if name not in observed:
                reasons.append(f"removed from definition: {name}")
            elif name in unreadable:
                reasons.append(f"cannot read {name}: {unreadable[name]}")
            elif observed[name] is None:
                reasons.append(f"missing: {name}")
            elif saved and name not in expected:
                reasons.append(f"new input: {name}")
            elif saved and observed[name] != expected[name]:
                reasons.append(f"changed: {name}")
        if reasons and status == "CURRENT":
            status = "STALE"
        reports[label] = {
            "id": label, "model": models[model_id]["name"], "skill": check["skill"],
            "claim": check["claim"], "record": check["record"], "status": status,
            "revision": saved.get("revision"), "verdict": saved.get("verdict"),
            "reasons": reasons, "observed_sha256": observed,
            "evidence_sha256": digest(saved) if saved else None,
            "controls": len(check.get("controls", {})),
        }
        if "run" in saved:
            reports[label]["run"] = saved["run"]
    overall = max((r["status"] for r in reports.values()), key=EXIT.get, default="INCONCLUSIVE")
    rows = list(reports.values())
    return {"status": overall, "checks": rows, "model_filter": selected, "registry_dir": folder,
            "report_sha256": report_digest(root, folder, selected, rows)}


def compare(root, baseline, result):
    # A baseline is disposable working-tree evidence, never the saved verdict.
    prior = json.loads(baseline.read_bytes(), object_pairs_hook=unique)
    require(isinstance(prior, dict) and isinstance(prior.get("checks"), list)
            and prior.get("registry_dir", BASE) == result["registry_dir"]
            and (prior["checks"] or result["registry_dir"] != BASE)
            and prior.get("model_filter") == result["model_filter"]
            and prior.get("report_sha256") == report_digest(
                root, result["registry_dir"], result["model_filter"], prior["checks"]),
            "expected an intact registry --json report for the same checkout and model filter")
    previous = unique((r["id"], r) for r in prior["checks"])
    impact = {}
    # inspect() emits prerequisites first. A changed stale input must also
    # reach replay even if the saved result and both freshness labels stayed put.
    for row in result["checks"]:
        label = row["id"]
        old = previous.pop(label, None)
        if old is None:
            reasons = ["added check"]
        else:
            before, after = old["observed_sha256"], row["observed_sha256"]
            reasons = [name for name in sorted(before.keys() | after.keys())
                       if name not in before or name not in after or before[name] != after[name]]
            if old["verdict"] != row["verdict"]:
                reasons.append("recorded verdict: %s -> %s" %
                               (old["verdict"] or "none", row["verdict"] or "none"))
            elif old["evidence_sha256"] != row["evidence_sha256"]:
                reasons.append("recorded evidence changed")
        for name in row["observed_sha256"]:
            if name.startswith("@") and name[1:] in impact and name not in reasons:
                reasons.append(name)
        if old and old["status"] != row["status"] and not reasons:
            reasons.append("freshness changed")
        if reasons:
            impact[label] = {"before": old["status"] if old else None,
                             "after": row["status"], "reasons": reasons}
    for label, old in previous.items():
        impact[label] = {"before": old["status"], "after": None, "reasons": ["removed check"]}
    return impact


def run_context(root, label):
    """Bind one run to this checkout, its inputs and the entire prerequisite chain."""
    folder = location(root)
    require(folder != PROJECT, "review --init from-root before recording private evidence")
    require((root / ".git").exists(), "capture and recording require a Git checkout with a commit")
    revision = git(root, "rev-parse", "--verify", "HEAD^{commit}").stdout.decode().strip()
    require(re.fullmatch("[0-9a-f]{40}", revision), "expected a full Git commit ID")
    report = inspect(root)
    rows = {r["id"]: r for r in report["checks"]}
    require(label in rows, f"unknown check: {label}")
    row = rows[label]
    record = row["record"]
    if folder == PRIVATE:
        require(record.startswith(PRIVATE + "/"), "consumer evidence record must be in private storage")
        require(not git(root, "ls-files", "--cached", "--others", "--exclude-standard", "--", PRIVATE).stdout
                and git(root, "check-ignore", "-q", "--", PRIVATE + "/evidence.json").returncode == 0,
                "review tracked or exposed private files before recording")

    pending, seen = [label], set()
    while pending:
        child = pending.pop()
        for name in rows[child]["observed_sha256"]:
            if name.startswith("@") and name != "@definition" and name not in seen:
                parent = rows[name[1:]]
                require(parent["status"] == "CURRENT" and parent["verdict"] == "PASS",
                        f"prerequisite {name[1:]} must be CURRENT with recorded PASS")
                seen.add(name)
                pending.append(name[1:])

    model_id, key = label.split(".")
    model = load(root, folder, FILES[0], "models")[model_id]
    check = model["checks"][key]
    require(record not in model["sources"] + check["inputs"], "keep the review record separate from run inputs")
    for name, sha in row["observed_sha256"].items():
        if name.startswith("@"):
            continue
        path = local(root, name)
        require(path == root / name and not path.is_symlink(), f"redirected input: {name}")
        require(path not in (root / folder / f for f in FILES),
                f"registry file cannot certify itself: {name}")
        if name == record and not path.exists():
            continue  # A new note may be authored after capture.
        require(sha and path.is_file(), f"missing or unreadable input: {name}")

    context = {"root": root.as_posix(), "registry_dir": folder, "id": label,
               "revision": revision, "claim": row["claim"], "record": record,
               "observed_sha256": row["observed_sha256"], "prior": row["evidence_sha256"]}
    return context, check, report


def verifier(root, check, command):
    """The operator supplies the runner explicitly. Catalog data never supplies argv."""
    require(isinstance(command, list) and command and all(isinstance(a, str) for a in command),
            "supply the reviewed Python runner and its arguments after --")
    name = command[0]
    require(name.endswith(".py") and name in check["inputs"], "runner must be a declared Python input")
    path = local(root, name)
    require(path == root / name and path.is_file() and path != Path(__file__).resolve(),
            f"invalid verifier: {name}")
    return path


def applicable(check, command):
    """A control bound to one input runs only with a command that uses that input."""
    return {k: c for k, c in check.get("controls", {}).items() if c.get("with", command[0]) in command}


def run_controls(root, label, check, command):
    """Repeat the command on copies, first unchanged and then with each wrong edit."""
    controls = applicable(check, command)
    if not controls:
        return {}
    require(not any(Path(a).is_absolute() and Path(a).resolve().is_relative_to(root) for a in command),
            "use repository-relative paths, so that controls run on the copy")
    model = load(root, location(root), FILES[0], "models")[label.split(".")[0]]
    names, pending = set(model["sources"]), [label.split(".")[1]]
    while pending:
        item = model["checks"][pending.pop()]
        names.update(item["inputs"])
        pending.extend(item.get("requires", []))
    texts = {name: local(root, name).read_text(encoding="utf-8-sig") for name in sorted(names)}
    for key, control in controls.items():
        require(control["file"] in texts and control["file"] != command[0],
                f"control {key} must edit a declared input other than the runner")
        require(texts[control["file"]].count(control["find"]) == 1,
                f"control {key}: the text to replace must occur exactly once in {control['file']}")

    def attempt(control):
        with tempfile.TemporaryDirectory(prefix="control-") as folder:
            for name, text in texts.items():
                if control and name == control["file"]:
                    text = text.replace(control["find"], control["replace"])
                path = Path(folder) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")
            return subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", command[0], *command[1:]],
                                  cwd=folder, capture_output=True)

    clean = attempt(None)
    clean_text = (clean.stdout + clean.stderr).decode("utf-8", "replace")
    require(clean.returncode == 0, "the unchanged copy must pass before its controls count: " + clean_text[-600:])
    for key, control in controls.items():
        require(control["expect"] not in clean_text,
                f"control {key}: the unchanged run prints the expected text too, name the failure exactly")
    with ThreadPoolExecutor(4) as pool:
        runs = dict(zip(controls, pool.map(attempt, controls.values())))
    results = {}
    for key, proc in runs.items():
        text = (proc.stdout + proc.stderr).decode("utf-8", "replace")
        results[key] = {"exit": proc.returncode, "output": text[-4000:],
                        "caught": proc.returncode == 1 and controls[key]["expect"] in text}
    return results


def control_gaps(run, check):
    """Name each missed control and each TLC property that no control makes fail."""
    controls = check.get("controls")
    if not controls:
        return []
    results = run.get("controls", {})
    gaps = [f"control {key} was not caught" for key in applicable(check, run["command"])
            if not results.get(key, {}).get("caught")]
    if check["skill"] == "tla-workflows" and Path(run["command"][0]).name == "tlc.py":
        try:
            names = json.loads(run["stdout"]).get("properties", [])
        except (ValueError, AttributeError):
            names = []
        named = {word for c in controls.values()
                 for word in re.findall(r"[\w!]+", c["expect"]) + [c.get("property")]}
        gaps += [f"property {name} has no control" for name in names if name not in named]
    return gaps


def capture(root, label, command, output):
    require(not output.exists() and not output.is_symlink() and output.parent.is_dir(),
            "choose a new run file in an existing directory")
    context, check, _ = run_context(root, label)
    dest = output.resolve()
    if dest.is_relative_to(root):
        require(context["registry_dir"] == PRIVATE and dest.is_relative_to(root / PRIVATE / "records")
                and dest == output.absolute()
                and git(root, "check-ignore", "-q", "--", dest.relative_to(root).as_posix()).returncode == 0,
                "save the run outside the checkout or in ignored private records/")
    path = verifier(root, check, command)
    proc = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(path), *command[1:]],
                          cwd=root, capture_output=True)
    controls = run_controls(root, label, check, command) if proc.returncode == 0 else {}
    require(context == run_context(root, label)[0],
            "verification inputs or prior evidence changed during the run, capture again")
    run = {"context": context, "command": command, "exit": proc.returncode,
           "finished": datetime.now(timezone.utc).isoformat(),
           "stdout": proc.stdout.decode("utf-8", "replace"),
           "stderr": proc.stderr.decode("utf-8", "replace")}
    if controls:
        run["controls"] = controls
    with output.open("x", encoding="utf-8") as stream:
        json.dump({"run": run, "sha256": digest(run)}, stream, ensure_ascii=False, indent=2)
    return run, check


def read_capture(path):
    data = json.loads(path.read_bytes(), object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == {"run", "sha256"}
            and isinstance(data["run"], dict) and digest(data["run"]) == data["sha256"],
            "expected an intact --capture file, not a status report")
    run = data["run"]
    require(set(run) - {"controls"} == {"context", "command", "exit", "finished", "stdout", "stderr"}
            and isinstance(run["context"], dict) and isinstance(run["context"].get("id"), str)
            and type(run["exit"]) is int and all(isinstance(run[k], str) for k in ("stdout", "stderr", "finished"))
            and isinstance(run.get("controls", {}), dict)
            and all(isinstance(c, dict) for c in run.get("controls", {}).values()),
            "invalid captured run")
    return run


def supported_verdict(run, check):
    """Upper bound on the verdict an operator may select after reviewing this run."""
    verdict = verifier_verdict(run, check)
    return "INCONCLUSIVE" if verdict == "PASS" and control_gaps(run, check) else verdict


def verifier_verdict(run, check):
    code, output = run["exit"], run["stdout"].strip()
    if code not in (0, 1) or not output:
        return "INCONCLUSIVE"
    runner, *args = run["command"]
    name, skill = Path(runner).name, check["skill"]
    if "--help" in args or "-h" in args:
        return "INCONCLUSIVE"
    diagnostics = run["stderr"].strip()
    if skill == "rocq-proofs" and name == "verify.py":
        # rocq check -o sends its normal context summary to stderr on Rocq 9.2.
        if diagnostics:
            lines = [s.strip() for s in diagnostics.splitlines() if s.strip()]
            if ("--kernel" not in args or lines[:2] != ["CONTEXT SUMMARY", "==============="]
                    or "* Axioms: <none>" not in lines
                    or not all(s in ("* Theory: Set is predicative", "* Theory: Rewrite rules are not allowed")
                               or re.fullmatch(r"\* [^:]+: <none>", s) for s in lines[2:])):
                return "INCONCLUSIVE"
        files = [a for a in args if a.endswith(".v")]
        if code == 0 and files and set(files) <= set(check["inputs"]) and "Closed under the global context" in output:
            return "PASS"
        return "INCONCLUSIVE"
    if diagnostics:
        return "INCONCLUSIVE"
    if skill == "lean-proofs" and name == "audit.py":
        if code == 0 and args and args[0] in check["inputs"] and re.search(r"^checked \S+ ", output, re.M):
            return "PASS"
        return "INCONCLUSIVE"

    try:
        result = json.loads(output, object_pairs_hook=unique)
    except ValueError:
        return "INCONCLUSIVE"
    if not isinstance(result, dict):
        return "INCONCLUSIVE"
    if skill == "z3-constraints" and name == "run_smt.py":
        if not args or args[0] not in check["inputs"]:
            return "INCONCLUSIVE"
        model = run["context"]["observed_sha256"].get(args[0])
        if not model or model != result.get("model_sha256") or not result.get("solvers"):
            return "INCONCLUSIVE"
        statuses = ("match", "mismatch")
    elif skill == "z3-constraints" and name == "check.py":
        # A filtered query or hypothetical policy must not certify the whole model.
        model = (Path(runner).parent.parent / "assets/permissions.json").as_posix()
        if args.count("--model") > 1 or args[-1:] == ["--model"]:
            return "INCONCLUSIVE"
        if "--model" in args:
            model = args[args.index("--model") + 1]
        flags = {"--model", "--no-gaps", "--z3", "--cvc5", "--timeout", "--out"}
        if (model not in check["inputs"] or any(a.startswith("-") and a not in flags for a in args)
                or not result.get("results") or result.get("when")):
            return "INCONCLUSIVE"
        statuses = ("no_conflict", "gap" if result.get("status") == "gap" else "conflict")
    elif skill == "tla-workflows" and name == "tlc.py":
        files = [a for a in args if a.endswith((".tla", ".cfg"))]
        if (args.count("--spec") != 1 or args.count("--cfg") != 1
                or any(a.startswith("-") and a not in {"--spec", "--cfg", "--module", "--java",
                                                        "--jar", "--timeout", "--out"} for a in args)
                or not files or not set(files) <= set(check["inputs"]) or not result.get("inputs_sha256")):
            return "INCONCLUSIVE"
        statuses = ("completed", "violation")
    else:
        if (result.get("id") == run["context"]["id"] and result.get("evidence")
                and result.get("verdict") == VERDICTS[code]):
            return result["verdict"]
        return "INCONCLUSIVE"
    return VERDICTS[code] if result.get("status") == statuses[code] else "INCONCLUSIVE"


def validate_capture(root, run, verdict, context, check):
    prior = run["context"]
    verifier(root, check, run["command"])
    record = context["record"]
    hashes = context["observed_sha256"]
    captured = prior.get("observed_sha256")
    require(isinstance(captured, dict), "missing captured fingerprints")
    before = dict(captured)
    if record in before and before[record] is None:
        before[record] = hashes[record]  # First record, authored after the verifier ran.
    changed = sorted(k for k in before.keys() | hashes.keys() if before.get(k) != hashes.get(k))
    require(not changed, f"inputs changed after capture: {changed}")
    require(set(prior) == set(context)
            and {**prior, "observed_sha256": hashes, "prior": context["prior"]} == context,
            "different checkout, registry, revision or claim, capture again")
    allowed = supported_verdict(run, check)
    require(verdict == "INCONCLUSIVE" or verdict == allowed,
            f"run supports {allowed}, cannot record {verdict}")


def proposed_result(root, runs, verdict, context, check):
    label, record = context["id"], context["record"]
    hashes = context["observed_sha256"]
    note = local(root, record).read_text(encoding="utf-8-sig").strip() if hashes[record] else ""
    require(note, f"finalize the evidence record first: {record}")
    for run in runs:
        validate_capture(root, run, verdict, context, check)
    runner, code = runs[0]["command"][0], runs[0]["exit"]
    require(all(r["command"][0] == runner and r["exit"] == code for r in runs),
            "combine only runs of the same verifier with the same exit code")
    if verdict == "PASS":
        unused = check.get("controls", {}).keys() - {k for r in runs for k in r.get("controls", {})}
        require(not unused, f"record these controls' runs together with this one: {sorted(unused)}")
    receipts = sorted(digest(r) for r in runs)
    require(len(set(receipts)) == len(receipts), "duplicate capture")
    if note.startswith("{"):
        try:
            data = json.loads(note)
        except ValueError:
            data = None
        if isinstance(data, dict) and "run" in data and "sha256" in data:
            require(receipts == [digest(read_capture(local(root, record)))],
                    "the registered receipt belongs to a different run")
    saved = {"revision": context["revision"], "verdict": verdict, "sha256": hashes,
             "run": {"runner": runner, "exit": code, "receipts": receipts}}
    saved["run"]["checksum"] = snapshot_digest(label, saved)
    validate_result(label, saved)
    require(all(r["context"]["prior"] == context["prior"] for r in runs) or digest(saved) == context["prior"],
            "another result has been recorded for this check, capture again")
    return saved


def record_run(root, runs, verdict, write):
    label = runs[0]["context"]["id"]
    context, check, before = run_context(root, label)
    folder = context["registry_dir"]
    dest = root / folder / FILES[1]
    original = dest.read_bytes()
    saved = proposed_result(root, runs, verdict, context, check)
    entries = load(root, folder, FILES[1], "checks")
    entries[label] = saved
    after = inspect(root, evidence=entries)
    rows = {row["id"]: row for row in after["checks"]}
    require(rows[label]["status"] == "CURRENT", "proposed result no longer matches current files")
    affected = [r["id"] for r in before["checks"] if r["id"] != label and rows[r["id"]] != r]
    unchanged = digest(saved) == context["prior"]
    action = "unchanged" if unchanged else "preview"
    if write and not unchanged:
        # Only the owner of this exclusive sibling file may publish or remove it.
        lock = dest.with_name(dest.name + ".lock")
        stream = lock.open("xb")
        try:
            with stream:
                content = json.dumps({"version": 1, "checks": entries}, ensure_ascii=False, indent=2)
                stream.write((content + "\n").encode("utf-8"))
                stream.flush()
                os.fsync(stream.fileno())
            require(run_context(root, label)[0] == context and dest.read_bytes() == original,
                    "registry changed during recording, review the new state")
            os.replace(lock, dest)
        except BaseException:
            lock.unlink(missing_ok=True)
            raise
        action = "recorded"
    previous = next(r for r in before["checks"] if r["id"] == label)
    return {"action": action, "id": label, "registry_dir": folder, "result": saved, "record": context["record"],
            "previous": {"status": previous["status"], "verdict": previous["verdict"]},
            "affected": affected, "freshness": after["status"]}


def import_files(root, source):
    """Copy reviewed consumer data. Moving inputs invalidates the old fingerprints."""
    report = inspect(root, folder=source)
    require(all(not row["id"].startswith(("worker-authority.", "harness-permissions."))
                for row in report["checks"]), "base pilot checks found; do not import them")
    origin = root / source
    files = {}
    for path in origin.rglob("*"):
        name = path.relative_to(origin).as_posix()
        require(not path.is_symlink() and path.resolve() == path and path.name.casefold() != ".git",
                f"review redirected or nested Git path: {path}")
        if path.is_dir() or name.casefold() == ".gitignore" or (source == BASE and name == "README.md"):
            continue
        require(path.is_file(), f"expected regular file: {path}")
        files[name] = path.read_bytes()

    def relocate(name):
        if name.startswith(source + "/"):
            suffix = name[len(source) + 1:]
            require(suffix in files, f"review missing or reserved input before migration: {name}")
            return PRIVATE + "/" + suffix
        return name

    catalog = json.loads(files[FILES[0]])
    for model in catalog["models"].values():
        model["sources"] = [relocate(p) for p in model["sources"]]
        for check in model["checks"].values():
            check["inputs"] = [relocate(p) for p in check["inputs"]]
            check["record"] = relocate(check["record"])
            for control in check.get("controls", {}).values():
                control.update({k: relocate(control[k]) for k in ("file", "with") if k in control})
    # Keep evidence.json byte-identical. Never certify the new paths here.
    files[FILES[0]] = (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode()
    return files


def initialize(root, mode):
    require((root / ".git").exists() and not base_checkout(root),
            "initialize only at the root of a consumer Git checkout")
    folder = root / PRIVATE
    require(folder.resolve() == folder and not folder.is_symlink() and not folder.exists(),
            f"preserve existing or redirected {PRIVATE}/; review or restore it instead")
    require(not git(root, "ls-files", "--", PRIVATE).stdout,
            "personal path already tracked; review the Git index before initialization")
    if mode == "empty":
        require(not (root / PROJECT).exists() and not (root / PROJECT).is_symlink()
                and not git(root, "ls-files", "--", PROJECT).stdout,
                f"review {PROJECT}/ first; use --init from-root for an existing project")
        files = {FILES[0]: b'{"version":1,"models":{}}\n', FILES[1]: b'{"version":1,"checks":{}}\n'}
    else:
        files = import_files(root, PROJECT if mode == "from-root" else BASE)

    files.setdefault("README.md", b"# Personal verification\n\nKeep a private backup outside this checkout.\n")
    files.setdefault("models/README.md", b"# Local models\n\nDeclare inputs in the personal registry.\n")
    files.setdefault("records/README.md", b"# Local records\n\nKeep commands, results, limits and observations here.\n")
    folder.mkdir(parents=True)
    # This rule also ignores itself, without editing project or user Git settings.
    with (folder / ".gitignore").open("xb") as out:
        out.write(b"*\n")
    for name in (".gitignore", *FILES):
        require(git(root, "check-ignore", "-q", "--", PRIVATE + "/" + name).returncode == 0,
                f"personal path is visible to Git: {PRIVATE}/{name}")
    for name, data in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(data)
    print(f"Created {PRIVATE}/. No files staged. Run harness-check --formal and keep a private backup.")
    if mode != "empty":
        print("Originals preserved. Review relocated inputs and stale evidence before reuse.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", type=Path, default=ROOT, help="checkout root (defaults to this skill's repo)")
    parser.add_argument("--model", help="one model ID, e.g. worker-authority")
    parser.add_argument("--baseline", type=Path, help="compare with a pre-edit --json report")
    parser.add_argument("--json", action="store_true", help="include observed SHA-256 values")
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--init", choices=["empty", "from-root", "legacy"],
                         help="initialize private data, optionally copying the root or older docs-harness store")
    actions.add_argument("--capture", metavar="MODEL.CHECK",
                         help="capture a reviewed run with --out FILE -- runner.py [arguments]")
    actions.add_argument("--record", type=Path, nargs="+", metavar="FILE",
                         help="preview reviewed captures of one check, or save with --write")
    parser.add_argument("--out", type=Path, help="new capture file in scratch or private records/")
    parser.add_argument("--verdict", choices=VERDICTS, help="reviewed interpretation for --record")
    parser.add_argument("--write", action="store_true", help="publish only the selected --record result")
    parser.add_argument("command", nargs="*", help="explicit registered Python verifier and arguments after --")
    args = parser.parse_args()
    if (args.init or args.capture or args.record) and (args.model or args.baseline):
        parser.error("--model and --baseline are for inspection only")
    if args.init and args.json:
        parser.error("--init is separate from inspection")
    if args.capture is not None:
        if (not args.capture or not args.out or not args.command or "--" not in sys.argv[1:]
                or args.command != sys.argv[sys.argv.index("--") + 1:]):
            parser.error("--capture needs a check ID, --out FILE and -- runner.py [arguments]")
    elif args.command or args.out:
        parser.error("--out and a verifier command require --capture")
    if args.record and not args.verdict:
        parser.error("--record requires a reviewed --verdict")
    if not args.record and (args.verdict or args.write):
        parser.error("--verdict and --write require --record FILE")
    try:
        root = args.root.resolve()
        if args.init:
            initialize(root, args.init)
            return 0
        if args.capture:
            run, check = capture(root, args.capture, args.command, args.out)
            supported = supported_verdict(run, check)
            if args.json:
                print(json.dumps({"id": args.capture, "file": str(args.out), "exit": run["exit"],
                                  "supported": supported, "gaps": control_gaps(run, check)}))
            else:
                print(f"Captured {args.capture} (exit {run['exit']}) in {args.out}")
                for key, result in run.get("controls", {}).items():
                    print(f"  {'caught' if result['caught'] else 'MISSED'}  {key} (exit {result['exit']})")
                for gap in control_gaps(run, check):
                    print(f"  - {gap}")
                print(f"Review {supported} against the registered claim. Registry unchanged.")
            return VERDICTS.index(supported)
        if args.record:
            info = record_run(root, [read_capture(p) for p in args.record], args.verdict, args.write)
            if args.json:
                print(json.dumps(info, indent=2))
            else:
                print(f"{info['action']}: {info['id']} {args.verdict} in {info['registry_dir']}/evidence.json")
                print(f"Previous: {info['previous']['status']} {info['previous']['verdict'] or 'none'} | {info['record']}")
                print(f"Working tree based on {info['result']['revision']} | {len(info['result']['sha256'])} hashes")
                print("Affected dependents:", ", ".join(info["affected"]) or "none")
                state = "Proposed registry freshness" if info["action"] == "preview" else "Registry freshness"
                print(state + ":", info["freshness"])
            return 0
        result = inspect(root, args.model)
        if args.baseline:
            result["impact"] = compare(root, args.baseline, result)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        if args.capture or args.record:
            if args.json:
                print(json.dumps({"status": "INCONCLUSIVE", "error": str(exc)}))
            else:
                print(f"Evidence operation refused: {exc}")
            return 2
        result = {"status": "INCONCLUSIVE", "error": str(exc), "checks": []}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if "error" in result:
            print(result["error"])
        else:
            print(f"Registry: {result['registry_dir']}/")
            if result["registry_dir"] == PROJECT:
                print("Previous root location. Review --init from-root for a private copy.")
            if not result["checks"]:
                print("No project models registered. No verification coverage.")
        for row in result["checks"]:
            print(f"{row['status']}  {row['id']}  {row['skill']}")
            print(f"  {row['claim']}")
            if row["revision"]:
                source = "working tree based on" if "run" in row else "at"
                print(f"  Recorded {row['verdict']} {source} {row['revision'][:12]} in {row['record']}")
            if not row["controls"]:
                print("  No controls: this check has not been shown to fail.")
            for reason in row["reasons"]:
                print(f"  - {reason}")
        if "impact" in result:
            print(f"Changed since baseline: {len(result['impact'])}")
            for label, diff in result["impact"].items():
                print(f"  {label}  {diff['before'] or 'absent'} -> {diff['after'] or 'absent'}")
                for reason in diff["reasons"]:
                    print(f"    - {reason}")
        print(f"Freshness: {result['status']} | checks: {len(result['checks'])}")
    return EXIT[result["status"]]


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
