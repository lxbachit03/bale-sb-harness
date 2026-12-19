"""Compare an extracted receiver with the real epoch.py CLI in disposable ledgers."""
import argparse
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import random
import sqlite3
import subprocess
import sys
import tempfile

PAIRS = 50


# Each tuple is one command for adapter.ml. Labels use dense positive codes.
# The original Lean replay had four prechecks and thirteen submissions.
def lean_history():
    a = (1, 1, 1, 1, 1, 1)
    b = (1, 2, 2, 1, 1, 1)
    c = (1, 3, 1, 3, 1, 1)
    d = (1, 4, 2, 3, 1, 1)
    grant = (1, 1, 1)
    return [
        grant, (4, 1, 1), (5, *a), (4, 2, 2), (5, *b),
        (6, *a, 1), (6, *a, 1), (6, 1, 2, 1, 1, 1, 1, 2),
        (2,), (6, *b, 3), grant, (6, *b, 3), (6, 1, 2, 2, 2, 1, 1, 4),
        (2,), grant, (6, *b, 3), (4, 3, 1), (5, *c), (4, 4, 2), (5, *d),
        (6, 1, 4, 2, 1, 1, 1, 5), (6, 1, 4, 2, 3, 1, 2, 6),
        (6, 1, 4, 2, 3, 2, 1, 7), (6, *d, 8), (3,), (6, *c, 9),
        grant, (6, *c, 9)
    ]


def history(seed):
    rng = random.Random(seed // 2)
    # Paired traces vary only the ordering of two independent submissions.
    pair = [(6, 1, i, i, 1, 1, 1, i) for i in (1, 2)]
    if seed % 2:
        pair.reverse()
    commands = [(1, 1, 1), (4, 1, 1), (4, 2, 2), *pair,
                (4, 3, 1), (4, 4, 1), (2,), (1, 1, 1),
                (6, 1, 3, 1, 2, 1, 1, 3)]
    for i in range(5, 10):
        who = rng.randint(1, 3)
        a, t = rng.randint(1, 2), rng.randint(1, 2)
        e = i - 2
        q = (1, i, who, e, a, t)
        wrong = list(q)
        pos = rng.randrange(len(q))
        wrong[pos] += 20
        commands.extend([(1, a, t), (4, i, who), (5, *q), (6, *wrong, i),
                         (6, *q, i), (6, *q, i + 1)])
    return commands + [(3,), (1, 1, 1), (4, 10, 1), (6, *q, 11)]


def regrant_history(with_revoke):
    # Keep A unanswered until B has been issued to the same worker.
    grant = (1, 1, 1)
    late = (6, 1, 1, 1, 1, 1, 1, 1)
    fresh = (6, 1, 2, 1, 2, 1, 1, 2)
    return [grant, (4, 1, 1)] + ([(2,)] if with_revoke else []) + [
        grant, (4, 2, 1), (4, 3, 1), late,
        (6, 1, 1, 1, 2, 1, 1, 1),  # same old ID with a relabeled epoch
        fresh, fresh, (4, 4, 1)
    ]


def histories():
    traces = [lean_history()] + [history(seed) for seed in range(2 * PAIRS)]
    return traces + [regrant_history(True), regrant_history(False)]


def invoke(epoch, db, task, *fields):
    # Run the original argument parser, transaction and commit for every command.
    prior = sys.argv
    sys.argv = [epoch.__file__, str(db), str(task), *map(str, fields)]
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = epoch.main()
    finally:
        sys.argv = prior
    answer = json.loads(out.getvalue())
    if code not in (0, 1):
        raise RuntimeError(answer)
    return code == 0, answer


def snapshot(db, ids):
    with contextlib.closing(sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)) as conn:
        task, state, version, act, dst = conn.execute("SELECT * FROM authority").fetchone()
        values = [int(task), ["inactive", "active", "revoked", "closed"].index(state),
                  version, int(act or 0), int(dst or 0)]
        keys = {uid: k for k, uid in ids.items()}
        for uid, w, e, a, t, result in conn.execute("SELECT * FROM orders ORDER BY rowid"):
            values.extend([keys[uid], int(w), e, int(a), int(t), int(result or 0)])
        return values


def execute(epoch, db, ids, event):
    kind, *fields = event
    if kind < 4:
        ok, _ = invoke(epoch, db, 1, ["", "grant", "revoke", "close"][kind], *fields)
    elif kind == 4:
        k, who = fields
        if k in ids:
            raise ValueError("use fresh ID codes for the UUID-issuing CLI")
        ok, result = invoke(epoch, db, 1, "issue", who)
        if ok:
            ids[k] = result["order"]["id"]
    else:
        job, k, worker, *rest = fields
        ok, _ = invoke(epoch, db, job, "check" if kind == 5 else "submit",
                       worker, ids.get(k, "absent"), *rest)
    return [int(ok), *snapshot(db, ids)]


def compare(epoch, program, traces, log):
    stream = "".join("0\n" + "".join(" ".join(map(str, e)) + "\n" for e in trace)
                     for trace in traces)
    run = subprocess.run([program], input=stream.encode("ascii"), capture_output=True,
                         timeout=60, check=True)
    lines = iter(run.stdout.decode("ascii").splitlines())
    accepted = total = 0
    previous = None
    with tempfile.TemporaryDirectory() as folder:
        for index, events in enumerate(traces):
            db = Path(folder) / f"{index}.db"
            invoke(epoch, db, 1, "init")
            ids = {}
            for step, event in enumerate(events, 1):
                expected = list(map(int, next(lines, "").split()))
                actual = execute(epoch, db, ids, event)
                if expected != actual:
                    raise ValueError((index, step, event, expected, actual))
                if 1 <= index <= 2 * PAIRS and step == 5:
                    if index % 2 == 0 and actual != previous:
                        raise ValueError(("submission order changed state", index))
                    previous = actual
                if log:
                    print(json.dumps([index, step, event, actual]), file=log)
                accepted += actual[0]
                total += 1
    if next(lines, None) is not None:
        raise ValueError("extra extracted output")
    print(f"{len(traces)} histories, {total} matching steps, "
          f"{accepted} accepted, {total-accepted} denied")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("epoch", type=Path, help="path to the original epoch.py")
    parser.add_argument("receiver", type=Path, help="compiled OCaml replay program")
    parser.add_argument("--log", type=Path, help="fresh path for matched transitions")
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("epoch", args.epoch.resolve())
    epoch = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(epoch)
    with args.log.open("x") if args.log else contextlib.nullcontext() as log:
        compare(epoch, args.receiver.resolve(), histories(), log)
