"""Validate a lesson-path lesson-data.json, check its citations, and build the page.

Usage:
  python -I build_page.py <lesson-data.json> [--root <source folder>] [--out <page.html>]

--root is the local source the citations point into; every `path:line` or
`path:start-end` citation must name a file under it and a line range inside that
file. URL citations (http/https) are counted as unchecked. Without --root no
citation is checked. Exit 0 prints the page path; exit 1 lists every problem.
"""
import argparse
import html
import io
import json
import os
import re
import subprocess
import sys

LENSES = ["purpose", "boundary", "parts", "flow", "feedback", "leverage"]
CITE = re.compile(r"^(?P<path>[^:]+?)(?::(?P<a>\d+)(?:-(?P<b>\d+))?)?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "lesson-page.html")


def text(v):
    return isinstance(v, str) and v.strip() != ""


class Checker:
    def __init__(self, root):
        self.root = root
        self.errors = []
        self.checked = 0
        self.unchecked = 0
        self.lines = {}

    def err(self, where, msg):
        self.errors.append("%s: %s" % (where, msg))

    def need(self, obj, key, where):
        if not isinstance(obj, dict) or not text(obj.get(key)):
            self.err(where, "missing text field '%s'" % key)

    def cite(self, src, where):
        if not text(src):
            self.err(where, "missing citation 'src'")
            return
        if src.startswith(("http://", "https://")):
            self.unchecked += 1
            return
        m = CITE.match(src.strip())
        if not m:
            self.err(where, "citation '%s' is not path:line or path:start-end" % src)
            return
        if self.root is None:
            self.unchecked += 1
            return
        path = os.path.join(self.root, m.group("path"))
        if not os.path.isfile(path):
            self.err(where, "citation file not found: %s" % m.group("path"))
            return
        if path not in self.lines:
            with io.open(path, encoding="utf-8", errors="replace") as f:
                self.lines[path] = sum(1 for _ in f)
        n = self.lines[path]
        a = int(m.group("a") or 1)
        b = int(m.group("b") or a)
        if not (1 <= a <= b <= n):
            self.err(where, "citation %s is outside the file (1-%d)" % (src, n))
            return
        self.checked += 1


def validate(d, c):
    if not isinstance(d, dict):
        c.err("root", "lesson data must be a JSON object")
        return
    for k in ("title", "heading", "lead", "subject"):
        c.need(d, k, "root")
    if not (isinstance(d.get("slug"), str) and SLUG.match(d["slug"])):
        c.err("root", "slug must be lowercase kebab-case")
    c.need(d.get("source"), "label", "source")

    s1 = d.get("station1") or {}
    lf, sk = s1.get("learn_first"), s1.get("skip")
    if not (isinstance(lf, list) and 2 <= len(lf) <= 5 and all(text(x) for x in lf)):
        c.err("station1", "learn_first needs 2-5 items")
    if not (isinstance(sk, list) and sk and all(text(x) for x in sk)):
        c.err("station1", "skip needs at least 1 item")
    c.need(s1, "exercise", "station1")

    l1 = d.get("level1")
    if not isinstance(l1, list) or not l1:
        c.err("level1", "needs a list of questions")
        l1 = []
    seen = {}
    for i, it in enumerate(l1):
        w = "level1[%d]" % i
        lens = it.get("lens") if isinstance(it, dict) else None
        if lens not in LENSES:
            c.err(w, "lens must be one of %s" % ", ".join(LENSES))
        else:
            seen[lens] = seen.get(lens, 0) + 1
        for k in ("keyline", "analogy", "scenario", "question", "fallback"):
            c.need(it, k, w)
        if isinstance(it, dict) and "visual" in it:
            v = it["visual"]
            if not isinstance(v, dict) or v.get("kind") not in ("flow", "compare", "simulate", "packet-journey"):
                c.err(w + ".visual", "expected flow, compare, simulate or packet-journey")
            else:
                c.need(v, "caption", w + ".visual")
                rows = v.get("items")
                sizes = (10,) if v["kind"] == "packet-journey" else range(2, 7)
                if not (isinstance(rows, list) and len(rows) in sizes
                        and all(isinstance(r, list) and len(r) == 2 and all(map(text, r)) for r in rows)
                        and len({r[0].strip() for r in rows}) == len(rows)):
                    c.err(w + ".visual", "need 10 (packet-journey) or 2-6 (other kinds) distinct labels paired with explanations")
        pts = it.get("points") if isinstance(it, dict) else None
        if not (isinstance(pts, list) and 2 <= len(pts) <= 4):
            c.err(w, "points needs 2-4 key points")
            pts = pts if isinstance(pts, list) else []
        for j, p in enumerate(pts):
            c.need(p, "t", "%s.points[%d]" % (w, j))
            c.cite(p.get("src") if isinstance(p, dict) else None, "%s.points[%d]" % (w, j))
    for lens in LENSES:
        n = seen.get(lens, 0)
        if not 1 <= n <= 3:
            c.err("level1", "lens '%s' has %d questions; needs 1-3" % (lens, n))

    l2 = d.get("level2")
    if not (isinstance(l2, list) and 5 <= len(l2) <= 10):
        c.err("level2", "needs 5-10 questions")
        l2 = l2 if isinstance(l2, list) else []
    for i, q in enumerate(l2):
        w = "level2[%d]" % i
        c.need(q, "q", w)
        c.cite(q.get("src") if isinstance(q, dict) else None, w)
        opts = q.get("opts") if isinstance(q, dict) else None
        right = q.get("right") if isinstance(q, dict) else None
        if not (isinstance(opts, list) and len(opts) == 4):
            c.err(w, "opts needs exactly 4 [text, gap] pairs")
            continue
        if not (isinstance(right, int) and 0 <= right <= 3):
            c.err(w, "right must be 0-3")
            right = -1
        for j, o in enumerate(opts):
            if not (isinstance(o, list) and len(o) == 2 and text(o[0])):
                c.err("%s.opts[%d]" % (w, j), "must be [text, gap] with text")
            elif j != right and not text(o[1]):
                c.err("%s.opts[%d]" % (w, j), "a wrong option needs its gap: the missing foundation it reveals")

    plan = d.get("plan") or {}
    for k in ("context", "goal", "time", "known"):
        c.need(plan, k, "plan")
    sample = plan.get("sample")
    if not (isinstance(sample, list) and len(sample) == 7):
        c.err("plan", "sample needs exactly 7 days")
        sample = sample if isinstance(sample, list) else []
    for i, day in enumerate(sample):
        for k in ("task", "criterion", "avoid"):
            c.need(day, k, "plan.sample[%d]" % i)


def render_illustrated(page, questions):
    # Only trusted template markup and numeric counts reach the kit.
    adapter = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_lesson.mjs")
    counts = [sum(q["lens"] == lens for q in questions) for lens in LENSES]
    result = subprocess.run(
        ["node", adapter], input=json.dumps({"page": page, "counts": counts}),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8", check=False)
    if result.returncode or not result.stdout.strip():
        raise RuntimeError(result.stderr.strip() or "empty Visual Explainer output")
    return result.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data")
    ap.add_argument("--root", help="local source folder the citations point into")
    ap.add_argument("--out", help="output page (default: <data folder>/<slug>.html)")
    ap.add_argument("--require-visual", action="store_true", help="require an illustrated Level 1 answer")
    a = ap.parse_args()

    with io.open(a.data, encoding="utf-8") as f:
        try:
            d = json.load(f)
        except ValueError as e:
            print("FAIL: %s is not valid JSON: %s" % (a.data, e))
            return 1
    c = Checker(os.path.abspath(a.root) if a.root else None)
    validate(d, c)
    illustrated = not c.errors and any("visual" in q for q in d["level1"])
    if a.require_visual and not illustrated and not c.errors:
        c.err("level1", "add at least one visual")
    if c.errors:
        print("FAIL: %d problem(s)" % len(c.errors))
        for e in c.errors:
            print("  - " + e)
        return 1

    with io.open(TEMPLATE, encoding="utf-8") as f:
        page = f.read()
    # Preserve byte-identical legacy pages without shipping unused controls.
    page = re.sub(r"/\*visual:start\*/\n(.*?)/\*visual:end\*/\n",
                  lambda m: m[1] if illustrated else "", page, flags=re.S)
    if illustrated:
        try:
            page = render_illustrated(page, d["level1"])
        except (OSError, RuntimeError) as e:
            print("FAIL: Visual Explainer requires Node.js and its local kit: %s" % e)
            return 1
    data = json.dumps(d, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    page = page.replace("__LESSON_DATA__", data, 1).replace("__TITLE__", html.escape(d["title"]), 1)
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.data)), d["slug"] + ".html")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("OK: level1=%d level2=%d citations checked=%d unchecked=%d" % (len(d["level1"]), len(d["level2"]), c.checked, c.unchecked))
    print("PAGE: " + out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
