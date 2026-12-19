"""Replay the frozen C# captures and submitted models. No agent calls."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from score import assess, cases, grade
from source import PIN, TARGET, apply, digest, extract
from trial import observe, save, solve

EVIDENCE = HERE / "evidence"


def read(path):
    return json.loads(path.read_bytes())


def require(condition, label):
    if not condition:
        raise ValueError(label)


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode()


def check_lock(out):
    lock = read(HERE / "lock.json")
    require(lock["ygz"] == PIN, "source pin")
    for name, expected in lock["inputs"].items():
        require(digest((HERE / name).read_bytes()) == expected, name)
    dataset = cases()
    save(out / "corpus.json", dataset)
    require(digest((out / "corpus.json").read_bytes()) == lock["corpus"], "corpus")
    require(digest((EVIDENCE / "draw.json").read_bytes()) == lock["draw"], "draw")
    return dataset


def statuses(outputs):
    return {name: re.findall(r"^(sat|unsat|unknown)$", output, re.M)
            for name, output in outputs.items()}


def contrast(scores, draw):
    pairs = {}
    for pair, bit in draw.items():
        solver, ordinary = pair[bit], pair[1 - bit]

        def diff(stage):
            return (scores[f"{solver}-{stage}"]["passed"]
                    - scores[f"{ordinary}-{stage}"]["passed"])

        pairs[pair] = {"solver": solver, "ordinary": ordinary,
                       "draft_gap": diff("draft"), "final_gap": diff("final"),
                       "difference_of_changes": diff("final") - diff("draft")}
    return pairs


def run(ygz, feed, solvers, out):
    out.mkdir(parents=True, exist_ok=False)
    dataset = check_lock(out)
    root = out / "ygz"
    extract(ygz, root)
    original = (root / TARGET).read_bytes()
    results = {"families": Counter(group for group, _ in dataset), "scores": {}, "solvers": {}}
    candidates = {"baseline": None, "control": read(EVIDENCE / "control.json")}
    draw = read(EVIDENCE / "draw.json")
    reviews = read(EVIDENCE / "receipts.json")
    batches = read(EVIDENCE / "probes.json")
    # Exploratory only. Which observed inputs also expose the faulty control?
    observed = [batch for group in batches.values() for batch in group]
    for pair, bit in draw.items():
        for worker in pair:
            for stage in ("draft", "final"):
                candidates[f"{worker}-{stage}"] = reviews[worker][stage]
            if worker == pair[bit]:
                path = EVIDENCE / f"{worker}.smt2"
                copy = out / path.name
                shutil.copyfile(path, copy)
                raw = solve(solvers, copy)
                save(out / f"{worker}-solvers.json", raw)
                current = statuses(raw)
                require(current == statuses(read(EVIDENCE / f"{worker}-solvers.json")), worker)
                results["solvers"][worker] = current
    for key, submission in candidates.items():
        (root / TARGET).write_bytes(original)
        if submission:
            apply(root, EVIDENCE / submission["patch"])
            require(digest((root / TARGET).read_bytes()) == submission["lf_sha256"], key)
        extra = observed if key in ("baseline", "control") else batches[key]
        if key not in ("baseline", "control"):
            require(len(extra) == submission["batches"], key)
        inputs = [case for _, case in dataset]
        for batch in extra:
            inputs.extend(batch["cases"])
        capture = observe(root, out / "build", feed, inputs)
        rows = capture[:len(dataset)]
        offset = len(dataset)
        for batch in batches.get(key, []):
            end = offset + len(batch["cases"])
            if batch["source"] == submission["source_sha256"]:
                require(digest(canonical(capture[offset:end])) == batch["sha256"], key + " probe")
            offset = end
        if key == "baseline":
            baseline = rows
            old_probes = capture[len(dataset):]
            libs = read(out / "build/Shared/obj/project.assets.json")["libraries"]
            packages = {name: props["sha512"] for name, props in libs.items()}
            require(digest(canonical(packages)) == read(EVIDENCE / "environment.json")["dependency_hash"],
                    "Shared package set")
        if key == "control":
            actual = iter(capture[len(dataset):])
            original_probes = iter(old_probes)
            results["exploratory"] = {}
            for name, group in batches.items():
                problems = [assess(case, next(actual), next(original_probes))
                            for batch in group for case in batch["cases"]]
                results["exploratory"][name] = {"inputs": len(problems),
                                                "expose_control": sum(map(bool, problems))}
        (out / f"{key}.json").write_bytes(canonical(rows))
        score = grade(dataset, rows, baseline)
        score["capture_sha256"] = digest(canonical(rows))
        results["scores"][key] = score
        print(f"{key} {score['passed']}/{score['total']}", flush=True)
    results["pairs"] = contrast(results["scores"], draw)
    save(out / "results.json", results)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("ygz", "feed", "solvers", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    scores = run(**{k: v.resolve() for k, v in vars(args).items()})
    require(scores == read(EVIDENCE / "results.json"), "recorded outcomes differ")
    print("Reproduced captures, scores and solver verdicts.")
