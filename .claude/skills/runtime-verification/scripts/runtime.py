"""Compare declared runtime observations. Only an explicit check -- <argv> runs a probe."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import sys

ROOT = Path.cwd().resolve()
STORE = "docs-harness/runtime-verification/local"
EXIT = {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 2}
CHANNELS = {"metadata", "execution"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON field")
    return result


def encode(value):
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def decode(raw):
    data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    require(isinstance(data, dict), "expected a JSON object")
    encode(data)  # Reject non-finite numbers, including exponents overflowing float.
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def local(name):
    require(isinstance(name, str) and not re.search(r'[\\:*?"<>|\x00-\x1f]', name),
            "use a relative path with forward slashes")
    path = ROOT
    for part in name.split("/"):
        require(part and part.casefold() != ".git" and not part.endswith((".", " "))
                and not re.fullmatch(r"(?i:con|prn|aux|nul|com[1-9]|lpt[1-9])", part.split(".")[0]),
                "invalid path component")
        path /= part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not (
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT),
                f"redirected path: {name}")
    require(path.resolve() == path, "expected a path in this checkout")
    return path


def read(name):
    path = local(name)
    require(path.is_file(), f"missing file: {name}")
    return path.read_bytes()


def git(*args):
    proc = subprocess.run(["git", "--no-optional-locks", *args], capture_output=True, timeout=15)
    require(proc.returncode == 0, "cannot confirm Git root or local ignore rule")
    return proc.stdout


def private(create=False):
    folder = local(STORE)
    require((ROOT / ".git").exists() and not git("rev-parse", "--show-prefix").strip(), "run at the Git root")
    require(not git("ls-files", "--cached", "--", STORE), f"tracked files in {STORE}")
    if create:
        folder.mkdir(parents=True, exist_ok=False)
        with (folder / ".gitignore").open("xb") as stream:
            stream.write(b"*\n")
    require(read(STORE + "/.gitignore").splitlines() == [b"*"], "check the local ignore rule")
    require(not git("ls-files", "--others", "--exclude-standard", "--", STORE),
            f"files visible to Git in {STORE}")
    if create:
        git("check-ignore", "-q", "--", STORE + "/README.md")
        with (folder / "README.md").open("xb") as stream:
            stream.write(b"# Private runtime evidence\n\nKeep cases and observations here. "
                         b"See the [shared guide](../README.md) for storage and replay.\n")
    return folder


def destination(name):
    require(re.fullmatch("[a-z0-9][a-z0-9_-]{0,63}", name), "use a short lowercase run ID")
    private()
    relative = f"{STORE}/run-{name}.json"
    git("check-ignore", "-q", "--", relative)
    return local(relative)


def plain(value):
    return isinstance(value, str) and bool(value.strip())


def validate(spec):
    keys = {"version", "claim", "target", "inputs", "max_age_seconds", "expect"}
    expect = spec.get("expect")
    require(isinstance(expect, dict) and expect and expect.keys() <= CHANNELS,
            "expect metadata, execution or both")
    if "metadata" in expect:
        keys.add("metadata")
        require(plain(spec.get("metadata")), "specify a metadata file")
    require(spec.keys() == keys and type(spec["version"]) is int and spec["version"] == 1,
            "expected case v1 fields: " + ", ".join(sorted(keys)))
    require(plain(spec["claim"]) and plain(spec["target"]), "specify claim and target")
    files = spec["inputs"]
    require(isinstance(files, list) and files and all(map(plain, files))
            and len(files) == len(set(files)), "list distinct input files")
    require(type(spec["max_age_seconds"]) is int and spec["max_age_seconds"] > 0, "set a positive lifetime")
    facts = {}
    for fields in expect.values():
        require(isinstance(fields, dict) and fields, "each source needs expected fields")
        for key, value in fields.items():
            require(plain(key) and not isinstance(value, (dict, list)), "use named scalar observations")
            require(key not in facts or encode(facts[key]) == encode(value), f"inconsistent expectation: {key}")
            facts[key] = value
    return set(facts)


def instant(text):
    require(plain(text), "missing observation timestamp")
    stamp = datetime.fromisoformat(text[:-1] + "+00:00" if text.endswith("Z") else text)
    require(stamp.utcoffset() is not None, "observation time needs a UTC offset")
    return stamp


def now():
    return datetime.now(timezone.utc).isoformat()


def select(raw, spec, fields, at=None):
    data = decode(raw)
    require(data.get("target") == spec["target"], "different target")
    observed = data.get("observed")
    require(isinstance(observed, dict), "expected observed object")
    timestamp = data.get("captured_at", at)
    instant(timestamp)
    values = {k: v for k, v in observed.items() if k in fields}
    require(all(not isinstance(v, (list, dict)) for v in values.values()), "project observations to scalars")
    return {"captured_at": timestamp, "observed": values, "sha256": digest(raw)}


def judge(run, when):
    spec = run["spec"]
    validate(spec)
    gaps = list(run["gaps"])
    failures, seen = [], {}
    for source, expected in spec["expect"].items():
        sample = run["sources"].get(source)
        if not sample:
            if not any(item.startswith(source + ":") for item in gaps):
                gaps.append(f"{source}: unavailable")
            continue
        age = (instant(when) - instant(sample["captured_at"])).total_seconds()
        if not 0 <= age <= spec["max_age_seconds"]:
            gaps.append(f"{source}: expired or future observation")
        values = sample["observed"]
        for k, v in values.items():
            if k in seen and encode(seen[k]) != encode(v):
                gaps.append(f"conflict: {k}")
            seen[k] = v
        for k, v in expected.items():
            if k not in values:
                gaps.append(f"{source}: missing {k}")
            elif encode(values[k]) != encode(v):
                failures.append(f"{source}.{k}")
    verdict = "INCONCLUSIVE" if gaps else "FAIL" if failures else "PASS"
    return {"verdict": verdict, "gaps": gaps, "mismatches": failures}

def fingerprint(name):
    return digest(read(name))


def drift(run, when):
    changes = []
    for name, old in run["inputs"].items():
        try:
            if fingerprint(name) == old:
                continue
        except (OSError, ValueError):
            pass
        changes.append(name)
    if run["runner"] != digest(Path(__file__).read_bytes()):
        changes.append("runtime.py")
    for label, stamp in [("run", run["at"])] + [
            (name, data["captured_at"]) for name, data in run["sources"].items()]:
        if not 0 <= (instant(when) - instant(stamp)).total_seconds() <= run["spec"]["max_age_seconds"]:
            changes.append(f"{label} outside lifetime")
    return changes


def summarize(run, changes):
    result = judge(run, run["at"])
    spec = run["spec"]
    return dict(result, claim=spec["claim"], target=spec["target"], at=run["at"],
                expected=spec["expect"], observed={k: v["observed"] for k, v in run["sources"].items()},
                recorded=result["verdict"], freshness="STALE" if changes else "CURRENT",
                changed=changes, verdict="INCONCLUSIVE" if changes else result["verdict"])


def check(args, command):
    out = destination(args.save) if args.save else None
    require(not out or not out.exists(), "choose a new run ID")
    raw = read(args.case)
    spec = decode(raw)
    fields = validate(spec)
    require(not command or "execution" in spec["expect"], "metadata case cannot run a command")
    names = [args.case] + spec["inputs"]
    if "metadata" in spec:
        names.append(spec["metadata"])
    inputs = {name: fingerprint(name) for name in names}
    require(inputs[args.case] == digest(raw), "case changed during inspection")
    sources, gaps = {}, []
    run = dict(version=1, id=args.save, case=args.case, spec=spec, runner=digest(Path(__file__).read_bytes()),
               inputs=inputs, sources=sources, gaps=gaps)
    if "metadata" in spec:
        raw = read(spec["metadata"])
        require(digest(raw) == inputs[spec["metadata"]], "metadata changed during inspection")
        try:
            sources["metadata"] = select(raw, spec, fields)
        except ValueError as exc:
            gaps.append(f"metadata: {exc}")
    if command:
        run["command_sha256"] = digest(encode(command))
        try:
            proc = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, timeout=args.timeout, shell=False)
            run["exit"] = proc.returncode
            if proc.returncode:
                gaps.append(f"execution: process exit {proc.returncode}")
            else:
                sources["execution"] = select(proc.stdout, spec, fields, now())
        except subprocess.TimeoutExpired:
            gaps.append("execution: timed out")
        except OSError:
            gaps.append("execution: cannot start program")
        except ValueError as exc:
            gaps.append(f"execution: {exc}")
    run["at"] = now()
    changed = drift(run, run["at"])
    require(not any(name in inputs or name == "runtime.py" for name in changed),
            "inputs changed during check: " + ", ".join(changed))
    result = summarize(run, changed)
    if out:
        require(destination(args.save) == out, "storage changed")
        with out.open("xb") as stream:
            stream.write(encode({"run": run, "sha256": digest(encode(run))}) + b"\n")
        result["saved"] = args.save
    else:
        del result["recorded"]
    return result


def replay(name):
    path = destination(name)
    envelope = decode(read(path.relative_to(ROOT).as_posix()))
    run = envelope["run"]
    require(digest(encode(run)) == envelope["sha256"] and run["version"] == 1, "invalid evidence checksum or version")
    require(run["id"] == name, "evidence belongs to a different run")
    return summarize(run, drift(run, now()))


def main(argv):
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = cli.add_subparsers(dest="action", required=True)
    sub.add_parser("init", help="create the ignored local store once")
    verify = sub.add_parser("check", help="check CASE [--save ID] [--timeout SECONDS] [-- PROGRAM ARGS...]",
                            allow_abbrev=False)
    verify.add_argument("case", help="repository-relative JSON case")
    verify.add_argument("--save", metavar="ID")
    verify.add_argument("--timeout", type=int, default=60)
    sub.add_parser("replay", help="re-evaluate stored observations offline").add_argument("id")
    split = argv.index("--") if "--" in argv else len(argv)
    args = cli.parse_args(argv[:split])
    command = argv[split + 1:]
    if split < len(argv) and (args.action != "check" or not command):
        cli.error("only check accepts -- PROGRAM ARGS...")
    try:
        if args.action == "init":
            private(create=True)
            print(json.dumps({"initialized": STORE}))
            return 0
        if args.action == "check":
            require(args.timeout > 0, "set a positive timeout")
            result = check(args, command)
        else:
            result = replay(args.id)
    except (ValueError, KeyError, TypeError, OverflowError, OSError, RuntimeError, AttributeError,
            subprocess.SubprocessError) as exc:
        result = {"verdict": "INCONCLUSIVE", "gaps": [str(exc)]}
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return EXIT[result["verdict"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
