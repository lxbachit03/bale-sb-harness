"""Run a bounded TLC model in a fresh folder and retain the inputs and evidence."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

# TLC 2.19 -tool messages (tlc2.output.EC). Evaluation errors also use exits 12/13.
VIOLATIONS = {2107, 2108, 2110, 2112, 2114, 2116}
TRACE = {2216, 2217, 2218, 2122}
CLAIMS = {"INVARIANT", "INVARIANTS", "PROPERTY", "PROPERTIES"}
KEYWORDS = CLAIMS | {"CONSTANT", "CONSTANTS", "CONSTRAINT", "CONSTRAINTS", "ACTION_CONSTRAINT",
                     "ACTION_CONSTRAINTS", "INIT", "NEXT", "VIEW", "ALIAS", "SYMMETRY", "SPECIFICATION",
                     "POSTCONDITION", "CHECK_DEADLOCK", "TYPE", "TYPE_CONSTRAINT"}
REPORT = re.compile(r"^@!@!@STARTMSG (\d+):(\d+) @!@!@\n(.*?)^@!@!@ENDMSG \1 @!@!@$", re.M | re.S)


def properties(cfg):
    """List the invariants and properties that a configuration names, without comments."""
    names, section = [], None
    for word in re.findall(r"[\w!]+", re.sub(r"\(\*.*?\*\)|\\\*[^\n]*", " ", cfg, flags=re.S)):
        if word in KEYWORDS:
            section = word
        elif section in CLAIMS:
            names.append(word)
    return names


def vacuous(result):
    """Say why a clean finish is no evidence, or return None."""
    if not result["properties"]:
        return "The configuration names no INVARIANT or PROPERTY, so no requirement was checked."
    if result["initial"] is None:
        return "TLC did not report its initial states, so reachability is unknown."
    if result["distinct"] <= result["initial"]:
        return ("No step reached a state beyond the initial ones. Check the action guards and "
                "constraints; the properties saw initial states only.")
    return None


def parse(log, code):
    messages = [(int(k), int(level), body.strip()) for k, level, body in REPORT.findall(log)]
    text = {k: body for k, _, body in messages}
    trace = [body for k, _, body in messages if k in TRACE]
    errors = [body for _, level, body in messages if level in (1, 2)]
    violation = next((body for k, _, body in messages if k in VIOLATIONS), None)
    stats = re.search(r"([\d,]+) states generated, ([\d,]+) distinct states found, "
                      r"([\d,]+) states left on queue", text.get(2199, ""))
    result = {"status": "inconclusive", "tlc_exit": code, "version": text.get(2262),
              "diagnostics": errors, "trace": trace}
    if stats:
        result.update(zip(("generated", "distinct", "remaining"),
                          (int(s.replace(",", "")) for s in stats.groups())))
    initial = re.search(r"([\d,]+) distinct state|with ([\d,]+) of them distinct", text.get(2190) or text.get(2191, ""))
    result["initial"] = int((initial[1] or initial[2]).replace(",", "")) if initial else None
    if violation and code in (11, 12, 13):
        result.update(status="violation", property_failure=violation)
    elif (code == 0 and 2193 in text and not errors and not violation and not trace
          and stats and result["remaining"] == 0 and result["distinct"] > 0):
        result["status"] = "completed"
    return result


def run(args, folder):
    if not args.jar or not args.jar.is_file():
        raise ValueError("Supply an existing --jar or set TLA2TOOLS_JAR.")
    jar = args.jar.resolve()
    if args.cfg.suffix != ".cfg" or any(p.suffix != ".tla" for p in [args.spec, *args.module]):
        raise ValueError("Expected .tla modules and a .cfg configuration.")
    inputs = [jar]
    for source in [args.cfg, args.spec, *args.module]:
        dest = folder / source.name
        if dest.exists():
            raise ValueError(f"Duplicate input {source.name}")
        shutil.copyfile(source, dest)
        inputs.append(dest)
    # Keep TLC output, extracted standard modules and statistics preferences local.
    prefs = folder / ".tlaplus"
    prefs.mkdir()
    (prefs / "esc.txt").write_text("NO_STATISTICS\n", encoding="ascii")
    command = [args.java, "-Xmx768m", "-XX:+UseParallelGC", "-Dfile.encoding=UTF-8",
               f"-Duser.home={folder}", f"-Djava.io.tmpdir={folder}",
               "-Dtlc2.tool.fp.FPSet.impl=tlc2.tool.fp.MemFPSet",
               "-cp", str(jar), "tlc2.TLC", "-tool", "-workers", "1", "-fp", "0",
               "-config", args.cfg.name, args.spec.stem]
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
    log = folder / "tlc.stdout"
    with log.open("wb") as stdout, (folder / "tlc.stderr").open("wb") as stderr:
        process = subprocess.run(command, cwd=folder, stdout=stdout, stderr=stderr,
                                 timeout=args.timeout, check=False)
    result = parse(log.read_text(encoding="utf-8", errors="replace"), process.returncode)
    result["properties"] = properties(
        (folder / args.cfg.name).read_text(encoding="utf-8-sig", errors="replace"))
    if result["status"] == "completed":
        reason = vacuous(result)
        if reason:
            result.update(status="inconclusive", reason=reason)
    return dict(result, inputs_sha256=hashes, command=command)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--cfg", type=Path, required=True)
    parser.add_argument("--module", action="append", type=Path, default=[],
                        help="additional local .tla dependency, repeat as needed")
    parser.add_argument("--java", default="java")
    parser.add_argument("--jar", type=Path, default=os.getenv("TLA2TOOLS_JAR"))
    parser.add_argument("--timeout", type=int, default=90, help="seconds")
    parser.add_argument("--out", type=Path, help="new evidence directory, defaults to temporary")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")
    try:
        if args.out:
            folder = args.out.resolve()
            folder.mkdir(parents=True, exist_ok=False)
        else:
            folder = Path(tempfile.mkdtemp(prefix="tlc-")).resolve()
    except OSError as exc:
        parser.error(str(exc))
    try:
        result = run(args, folder)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        result = {"status": "inconclusive", "reason": str(exc)}
    result["directory"] = str(folder)
    (folder / "summary.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k not in ("trace", "command")}))
    return {"completed": 0, "violation": 1, "inconclusive": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
