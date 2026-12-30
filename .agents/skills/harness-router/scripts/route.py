"""Read-only source discovery and routing. Never execute a source workflow."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
GUIDE = Path("docs-harness/harness-routing")
SKILL = re.compile(r"[a-z0-9][a-z0-9-]*")
ERRORS = (ValueError, OSError, RuntimeError, subprocess.SubprocessError)


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate registry field")
    return data


def registry(root):
    data = json.loads((root / GUIDE / "registry.yaml").read_text("utf-8-sig"),
                      object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {"roots", "sources"}:
        raise ValueError("expected roots and sources")
    for key in data:
        if not isinstance(data[key], list) or not data[key]:
            raise ValueError("empty or invalid " + key)
    roots = set()
    for path in data["roots"]:
        if not isinstance(path, str) or not path.strip():
            raise ValueError("invalid discovery directory")
        base = Path(os.path.abspath(root / path))
        if base == base.parent or base in roots or not allowed(root, base):
            raise ValueError("unsafe or duplicate discovery directory: " + path)
        roots.add(base)
    sources = {}
    for item in data["sources"]:
        if (not isinstance(item, dict) or set(item) != {"alias", "path", "title", "origin", "domain"}
                or not all(isinstance(v, str) and v.strip() for v in item.values())):
            raise ValueError("invalid source fields")
        alias = item["alias"]
        if not re.fullmatch("[A-Z][A-Z0-9_-]*", alias) or alias in sources:
            raise ValueError("invalid or duplicate alias " + alias)
        if any(Path(item["path"]) == Path(x["path"]) for x in sources.values()):
            raise ValueError("duplicate source path")
        if Path(os.path.abspath(root / item["path"])).parent not in roots:
            raise ValueError("source path outside configured roots: " + alias)
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", item["origin"]):
            raise ValueError("invalid GitHub identity: " + alias)
        sources[alias] = item
    return data["roots"], sources


def inside(path, base):
    return path == base or base in path.parents


def allowed(root, path):
    vault = root / "harness-vault"
    domain = vault / "10 - Harnesses"
    if path == path.parent or (inside(path, root) and not inside(path, domain)):
        return False
    return not inside(path, vault) or inside(path, domain)


def directories(root, names):
    for name in names:
        base = Path(os.path.abspath(root / name))
        if base.resolve() != base:
            raise ValueError("approve the real search directory instead of its link: " + name)
        if allowed(root, base) and base.is_dir():
            yield base


def candidates(root, names):
    bases = list(directories(root, names))
    seen = set()
    for base in bases:
        for entry in sorted(base.iterdir()):
            try:
                path = entry.resolve(strict=True)
                if (path in seen or not allowed(root, path)
                        or not any(path.parent == b for b in bases)):
                    continue
                seen.add(path)
                if path.is_dir() and resource(path, "AGENTS.md").is_file() and resource(
                        path, "docs-harness/INDEX.md").is_file():
                    yield path
            except ERRORS:
                continue


def resource(base, name):
    candidate = Path(os.path.abspath(base / name))
    if not inside(candidate, base):
        raise ValueError("resource leaves source: " + str(name))
    path = candidate.resolve(strict=True)
    if not inside(path, base):
        raise ValueError("resource leaves source: " + str(name))
    return path


def git(path, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    options = ["--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false"]
    if args[0] == "status":
        # A clean filter may run a program even on a read-only status request.
        keys = git(path, "config", "--name-only", "--list").splitlines()
        for key in keys:
            if key.startswith("filter.") and key.endswith((".clean", ".process", ".required")):
                options.extend(["-c", key + ("=false" if key.endswith(".required") else "=")])
    return subprocess.run(["git", *options, *args], cwd=path,
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          check=True, timeout=20, env=env).stdout.strip()


def identify(path, item):
    if Path(git(path, "rev-parse", "--show-toplevel")).resolve() != path:
        raise ValueError("not the source repository root")
    remote = git(path, "config", "--local", "--get", "remote.origin.url")
    remote = remote.removesuffix("/").removesuffix(".git")
    if remote not in ("https://github.com/" + item["origin"], "git@github.com:" + item["origin"],
                      "ssh://git@github.com/" + item["origin"]):
        raise ValueError("origin changed, confirm identity")
    title = resource(path, "README.md").read_text("utf-8-sig").split("\n")[0]
    if title.strip() != "# " + item["title"]:
        raise ValueError("README identity mismatch")
    for name in ("AGENTS.md", "docs-harness/INDEX.md"):
        if not resource(path, name).read_text("utf-8-sig").strip():
            raise ValueError("empty " + name)
    if item["domain"] != "general":
        contract = json.loads(resource(path, "docs-harness/BALE.json").read_text("utf-8-sig"))
        if not isinstance(contract, dict) or contract.get("domain") != item["domain"]:
            raise ValueError("domain mismatch")
    return path


def locate(root, names, item):
    configured = Path(os.path.abspath(root / item["path"]))
    path = configured.resolve()
    bases = list(directories(root, names))
    if not allowed(root, path) or (path != configured and path.parent not in bases):
        raise ValueError("outside approved search directories, confirmation required")
    if path.exists():
        if path.parent not in bases:
            raise ValueError("outside approved search directories, confirmation required")
        return identify(path, item)
    matches = []
    for candidate in candidates(root, names):
        if candidate.name not in (item["alias"], item["origin"].split("/")[-1], path.name):
            continue
        try:
            matches.append(identify(candidate, item))
        except ERRORS:
            continue
    if len(matches) != 1:
        raise ValueError("missing or ambiguous source, confirm location")
    raise ValueError("candidate at %s, confirm before first use at this location" % matches[0])


def snapshot(path):
    status = git(path, "status", "--porcelain=v1", "-uall", "--ignore-submodules=all")
    return {"path": str(path), "revision": git(path, "rev-parse", "HEAD"),
            "branch": git(path, "rev-parse", "--abbrev-ref", "HEAD"),
            "dirty": bool(status), "status_hash": hashlib.sha256(status.encode()).hexdigest()}


def skill_info(path, name):
    if not SKILL.fullmatch(name):
        raise ValueError("invalid skill name")
    file = resource(path, ".agents/skills/" + name + "/SKILL.md")
    raw = file.read_bytes()
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    front = text.split("\n---", 1)
    if (not text.startswith("---\n") or len(front) != 2
            or not re.search(r"(?m)^name:\s*['\"]?" + re.escape(name) + r"['\"]?\s*$", front[0])):
        raise ValueError("skill identity mismatch: " + name)
    links = set()
    text = re.sub(r"(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", text)
    for href in re.findall(r"\]\(([^)\n]+)\)", text):
        target = unquote(href.split("#")[0].strip("<>"))
        if not target or re.match(r"^[a-zA-Z]+:", target):
            continue
        links.add(str(resource(path, file.parent / target)))
    return {"skill": str(file), "sha256": hashlib.sha256(raw).hexdigest(),
            "local_references": sorted(links)}


def inspect_source(root, names, sources, request, deep=False):
    alias, sep, skill = request.partition("/")
    alias = alias.upper()
    if alias not in sources:
        raise ValueError("unregistered alias, ask before use")
    item = sources[alias]
    path = locate(root, names, item)
    result = snapshot(path)
    result.update(alias=alias, mode="skill" if sep else "session",
                  entry=[str(resource(path, n)) for n in ("AGENTS.md", "docs-harness/INDEX.md")])
    if item["domain"] != "general":
        result["contract"] = str(resource(path, "docs-harness/BALE.json"))
    if sep:
        result.update(skill_info(path, skill))
    if deep:
        skills = resource(path, ".agents/skills")
        result["skills"] = []
        issues = []
        for child in sorted(skills.iterdir()):
            if not SKILL.fullmatch(child.name):
                continue
            try:
                if not resource(path, child).is_dir():
                    continue
                # BASE distributes Motion Studio setup separately from the optional skill.
                if (child.name == "motion-studio"
                        and {item.name for item in child.iterdir()} == {"setup"}
                        and resource(path, child / "setup/README.md").is_file()
                        and resource(path, child / "setup/install.ps1").is_file()):
                    continue
                skill_info(path, child.name)
                result["skills"].append(child.name)
            except (ERRORS + (KeyError, TypeError, AttributeError)) as exc:
                issues.append(str(exc))
        if issues or not result["skills"]:
            raise ValueError("; ".join(issues) or "empty skill catalog")
    return result


def validate(root, quick=False):
    names, sources = registry(root)
    index = (root / "docs-harness/INDEX.md").read_text("utf-8")
    for target in ("harness-routing/README.md", "harness-routing/registry.yaml",
                   "../.agents/skills/harness-router/SKILL.md"):
        if "](" + target + ")" not in index:
            raise ValueError("missing router link: " + target)
    if not quick:
        for name in ("README.md", "registry.yaml"):
            resource(root, GUIDE / name)
        for host in (".agents", ".claude"):
            for file in ("SKILL.md", "scripts/route.py"):
                resource(root, host + "/skills/harness-router/" + file)
    return names, sources


"""Read-only PPH resolver. No target execution or discovery by scanning."""
import json, os, sys
from pathlib import Path

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def resolve(home, alias, standalone=False):
    home=Path(home).resolve()
    local=home/"workspace.local.yaml"
    cfg=read(local) if local.is_file() else {}
    def path(key, default):
        ref=cfg.get(key) or os.environ.get(key+"_ROOT") or default
        return (home/ref).resolve(strict=True)
    if standalone:
        root=path("BALESBH","../../harness-repos/bale-sb-harness")
    else:
        root=home
    sbh=root/"harness-vault/10 - Harnesses/SBH"
    if read(sbh/"docs-harness/BALE.json").get("harness")!="Self-Business Harness":
        raise ValueError("Invalid SBH")
    reg=read(sbh/"docs-harness/project-registry.yaml")["PPH"]
    if alias.casefold().removesuffix(" engineering") not in [t.casefold() for t in reg["aliases"]]:
        raise ValueError("Unknown project")
    target=home if standalone else path("PPH",reg["relative_to_balesbh"])
    c=read(target/"docs-harness/BALE.json")
    if (c["id"],c["business"],c["project"],c["harness"],c["version"])!=("PPH","BIZ-002","PRJ-001","Printing Platform Harness",reg["version"]):
        raise ValueError("Unexpected project identity or version")
    project=(sbh/reg["workspace"]).resolve(strict=True)
    if not project.is_relative_to(sbh.resolve()) or "harness: PPH" not in (project/"repository.yaml").read_text(encoding="utf8").splitlines():
        raise ValueError("Invalid workspace")
    dest=sbh if standalone else target
    for name in ("AGENTS.md","docs-harness/INDEX.md"):
        if not (dest/name).is_file() or not (dest/name).resolve().is_relative_to(dest.resolve()):
            raise ValueError("Missing or unsafe entry")
    return dict(alias="SBH" if standalone else "PPH",path=str(dest),project=str(project),version=reg["version"],entry=["AGENTS.md","docs-harness/INDEX.md"],access="read only, no implicit edits")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--discover", action="store_true")
    mode.add_argument("--deep", action="store_true")
    mode.add_argument("--find", metavar="SKILL")
    parser.add_argument("targets", nargs="*", help="ALIAS or ALIAS/skill")
    args = parser.parse_args()
    if args.targets and (args.discover or args.find):
        parser.error("discovery and lookup do not take targets")
    names, sources = registry(ROOT)
    if args.discover:
        print(json.dumps([str(p) for p in candidates(ROOT, names)], indent=2))
        return 0
    found = False
    if args.find is not None:
        if not SKILL.fullmatch(args.find):
            parser.error("invalid skill name")
        if (ROOT / ".agents/skills" / args.find / "SKILL.md").is_file():
            print(json.dumps({"alias": "LOCAL", **skill_info(ROOT, args.find)}))
            found = True
    targets = args.targets or list(sources)
    failed = False
    for target in targets:
        try:
            if target.casefold().removesuffix(" engineering") in ("pph","printing website","printing platform"):
                if args.find:
                    raise ValueError("Lookup is limited to vault sources")
                locate(ROOT,names,sources["SBH"])
                print(json.dumps(resolve(ROOT,target)))
                found=True
                continue
            if args.find:
                path = locate(ROOT, names, sources[target])
                try:
                    resource(path, ".agents/skills/" + args.find + "/SKILL.md")
                except FileNotFoundError:
                    continue
                target += "/" + args.find
            print(json.dumps(inspect_source(ROOT, names, sources, target, args.deep)))
            found = True
        except (ERRORS + (KeyError, TypeError, AttributeError)) as exc:
            print(json.dumps({"unavailable": target, "reason": str(exc)}))
            failed = True
    if args.find and not found:
        print(json.dumps({"unavailable": args.find, "reason": "no verified match"}))
    return int(failed or not found)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ERRORS + (KeyError, TypeError, AttributeError)) as exc:
        sys.exit(str(exc))
