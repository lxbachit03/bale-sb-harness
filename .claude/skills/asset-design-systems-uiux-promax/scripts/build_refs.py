#!/usr/bin/env python3
"""Regenerate the references of the asset-design-systems-uiux-promax skill.

Maintenance only: a build never runs this file. It reads UI UX Pro Max's
styles.csv and writes one reference per active or supplemental style plus
references/catalog.md, next to this script's skill folder.

Usage:
  python -I build_refs.py STYLES_CSV --commit SHA --date YYYY-MM-DD

Source text is tagged [UUPM]. Token blocks, font picks, recipes and previews are
[DERIVED]: the source has a few hex colours per style, no fonts and no recipes.
Contrast is measured with contrast.py and adjusted until each pair meets its bar.
Exit 0 on success, 2 on bad input.
"""
import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
REFS = os.path.join(SKILL, "references")
sys.path.insert(0, HERE)
import contrast as cx  # noqa: E402

TYPE_ORDER = ["General", "Mobile", "BI/Analytics", "Platform/System", "Platform/Material"]
GF = "https://fonts.googleapis.com/css2?family="

# Font families [DERIVED]; every Google family here has the vietnamese subset
# (fonts.google.com/metadata/fonts, read 2026-11-28).
FONTS = {
    "default": ("Be Vietnam Pro", 700, "Be Vietnam Pro", None),
    "swiss": ("Inter", 700, "Inter", None),
    "editorial": ("Playfair Display", 700, "Noto Serif", None),
    "brutal": ("Archivo", 800, "Archivo", None),
    "playful": ("Nunito", 800, "Nunito", None),
    "future": ("Space Grotesk", 700, "Inter", None),
    "terminal": ("JetBrains Mono", 700, "JetBrains Mono", None),
    "pixel": ("VT323", 400, "JetBrains Mono", None),
    "access": ("Lexend", 700, "Lexend", None),
    "organic": ("Fraunces", 600, "Be Vietnam Pro", None),
    "data": ("IBM Plex Sans", 600, "IBM Plex Sans", "IBM Plex Mono"),
    "material": ("Roboto", 700, "Roboto", None),
    "spectrum": ("Source Sans 3", 700, "Source Sans 3", None),
    "fluent": ("Segoe UI Variable", 600, "Segoe UI Variable", None),
    "apple": ("system-ui", 700, "system-ui", None),
}
FONT_RULES = [  # first match on id + category + keywords wins
    ("apple", r"apple|ios native|human interface|visionos|swiftui|liquid glass"),
    ("fluent", r"fluent"),
    ("material", r"material design|material you|md3|material 3"),
    ("spectrum", r"spectrum"),
    ("pixel", r"pixel|8-bit|retro game"),
    ("terminal", r"terminal|cli|hud|cyber|hacker|matrix|sci-fi|fui"),
    ("access", r"accessib|inclusive"),
    ("brutal", r"brutal|bold typography|poster|kinetic|exaggerated|anti-polish|raw"),
    ("editorial", r"editorial|magazine|academ|scholar|luxury|art deco|vintage|classic|newspaper|serif"),
    ("playful", r"clay|playful|kids|toy|cute|memphis|bubbl"),
    ("future", r"futur|vapor|synth|aurora|space|y2k|holograph|3d|chromatic|neon|gradient mesh"),
    ("organic", r"organic|nature|biophil|earth|natural"),
    ("data", r"dashboard|analytics|data|bi/|chart|monitor|financial|sales"),
    ("swiss", r"swiss|minimal|enterprise|corporate|polaris|saas|bento|flat"),
]
EFFECT_RULES = [
    ("glass", r"glass|frosted|translucen"),
    ("neumorph", r"neumorph"),
    ("clay", r"clay"),
    ("brutal", r"brutal"),
    ("pixel", r"pixel"),
    ("skeuo", r"skeuomorph"),
    ("glow", r"neon|cyber|hud|retro-futur|vapor|synth|chromatic|terminal|glow"),
    ("flat", r"\bflat\b"),
]

# Palettes for the styles whose source row has no hex colour [DERIVED]:
# (paper, ink, accent, dark?) chosen from the row's own colour words.
NO_HEX = {
    "accessible-and-ethical": ("#FFFFFF", "#111111", "#0B57D0", False),
    "flat-design": ("#FFFFFF", "#1F2933", "#E74C3C", False),
    "skeuomorphism": ("#F3E9DC", "#2B1D12", "#8B5A2B", False),
    "liquid-glass": ("#F2F5FA", "#0F1724", "#0A84FF", False),
    "inclusive-design": ("#FFFFFF", "#111111", "#6A1B9A", False),
    "drill-down-analytics": ("#F7F9FC", "#14202E", "#2563EB", False),
    "kinetic-typography": ("#0E0E10", "#F7F7F2", "#FF5A1F", True),
    "parallax-storytelling": ("#F6F1E9", "#1E1B16", "#2F6B4F", False),
    "pixel-art": ("#1D1D2B", "#F4F4F4", "#FFCC00", True),
    "interactive-cursor-design": ("#FAFAF9", "#121212", "#7C3AED", False),
    "fluent-2": ("#FFFFFF", "#242424", "#0F6CBD", False),
    "shopify-polaris": ("#F1F1F1", "#303030", "#008060", False),
    "spectrum-design-system": ("#FFFFFF", "#222222", "#1473E6", False),
    "spectrum-2": ("#FFFFFF", "#1F1F1F", "#3B63FB", False),
    "apple-native-experience": ("#F2F2F7", "#000000", "#007AFF", False),
}

# Review corrections [DERIVED], from four agy review workers (2026-11-28) checked
# against the source rows: style id -> font, effect, palette (paper, ink, accent),
# surface, radius (card, control), still (no transitions). They win over the rules.
OVERRIDES = {
    'minimalism-and-swiss-style': {'font': 'swiss'},
    'neumorphism': {'font': 'default'},
    'brutalism': {'palette': ('#FFFFFF', '#000000', '#FF0000'), 'still': True},
    '3d-and-hyperrealism': {'palette': ('#001F3F', '#C0C0C0', '#FFD700')},
    'vibrant-and-block-based': {'palette': ('#FFFFFF', '#141414', '#BF00FF')},
    'dark-mode-oled': {'effect': 'glow', 'surface': '#121212'},
    'aurora-ui': {'effect': 'glass', 'palette': ('#FAFAF7', '#141414', '#FF1493')},
    'retro-futurism': {'effect': 'glow'},
    'skeuomorphism': {'font': 'apple'},
    'motion-driven': {'palette': ('#FAFAF7', '#141414', '#22C55E')},
    'micro-interactions': {'palette': ('#FAFAF7', '#141414', '#22C55E')},
    'zero-interface': {'palette': ('#FAFAFA', '#141414', '#22C55E')},
    'bento-box-grid': {'palette': ('#F5F5F7', '#141414', '#0071E3'), 'surface': '#FFFFFF'},
    'y2k-aesthetic': {'font': 'future', 'palette': ('#C0C0C0', '#141414', '#FF69B4')},
    'memphis-design': {'effect': 'brutal'},
    'dimensional-layering': {'font': 'swiss', 'palette': ('#F5F5F5', '#141414', '#2563EB')},
    'exaggerated-minimalism': {'effect': 'flat', 'palette': ('#FFFFFF', '#000000', '#FF3B30')},
    'parallax-storytelling': {'font': 'editorial'},
    'hud-sci-fi-fui': {'palette': ('#000A14', '#00FFFF', '#0080FF')},
    'spatial-ui-visionos': {'font': 'apple', 'palette': ('#F5F5F7', '#141414', '#007AFF')},
    'e-ink-paper': {'font': 'editorial', 'effect': 'flat', 'palette': ('#FDFBF7', '#1A1A1A', '#4A4A4A'), 'still': True},
    'gen-z-chaos-maximalism': {'effect': 'brutal'},
    'biomimetic-organic-2-0': {'effect': 'glass', 'palette': ('#001E3C', '#00FFFF', '#00FF41')},
    'anti-polish-raw-aesthetic': {'effect': 'brutal', 'still': True},
    'nature-distilled': {'font': 'organic'},
    'interactive-cursor-design': {'font': 'future'},
    'voice-first-multimodal': {'font': 'access', 'palette': ('#FAFAFA', '#141414', '#9B8FBB')},
    'editorial-grid-magazine': {'palette': ('#FFFFFF', '#000000', '#000000')},
    'vaporwave': {'palette': ('#0B0B0F', '#F3E8FF', '#FF71CE')},
    'swiss-modernism-2-0': {'effect': 'flat', 'palette': ('#FFFFFF', '#000000', '#000000'), 'radius': (0, 0)},
    'gradient-mesh-aurora-evolved': {'effect': 'glass', 'palette': ('#FFFFFF', '#141414', '#FF00FF')},
    'chromatic-aberration-rgb-split': {'palette': ('#000000', '#00FF00', '#FF0000'), 'surface': '#0D0D0D'},
    'bauhaus': {'effect': 'brutal'},
    'material-you-md3-mobile': {'palette': ('#FFFBFE', '#1C1B1F', '#6750A4'), 'radius': (24, 999)},
    'minimalist-monochrome': {'font': 'editorial', 'effect': 'flat', 'palette': ('#FFFFFF', '#000000', '#000000')},
    'modern-dark-cinema-mobile': {'font': 'swiss'},
    'terminal-cli-mobile': {'palette': ('#050505', '#33FF00', '#33FF00')},
    'kinetic-brutalism-mobile': {'effect': 'flat', 'radius': (0, 0)},
    'flat-design-mobile-touch-first': {'font': 'swiss', 'palette': ('#FFFFFF', '#111827', '#3B82F6')},
    'bold-typography-mobile-poster': {'font': 'editorial', 'effect': 'flat', 'radius': (0, 0)},
    'academia-scholarly-mobile': {'palette': ('#1C1714', '#E8DFD4', '#C9A962')},
    'bitcoin-defi-mobile': {'palette': ('#030304', '#FFFFFF', '#F7931A'), 'surface': '#0F1115', 'radius': (16, 999)},
    'sketch-hand-drawn-mobile': {'font': 'playful', 'effect': 'brutal'},
    'neumorphism-mobile': {'font': 'swiss'},
    'data-dense-dashboard': {'font': 'data', 'palette': ('#F5F5F5', '#333333', '#2563EB')},
    'heat-map-and-heatmap-style': {'font': 'data'},
    'executive-dashboard': {'palette': ('#FFFFFF', '#141414', '#2563EB')},
    'real-time-monitoring': {'palette': ('#FAFAF7', '#141414', '#22C55E')},
    'comparative-analysis-dashboard': {'palette': ('#FAFAF7', '#141414', '#2563EB')},
    'financial-dashboard': {'palette': ('#F3F4F6', '#141414', '#003366')},
    'sales-intelligence-dashboard': {'palette': ('#FAFAF7', '#141414', '#2563EB')},
    'liquid-glass': {'font': 'apple'},
}

PAPER_KEYS = ("bg", "background", "bg-base", "bg-black", "bg-void", "bg-dark", "color-bg", "bg-primary")
INK_KEYS = ("fg", "foreground", "text", "text-primary", "color-text", "fg-primary", "on-surface")
MUTED_KEYS = ("muted-fg", "fg-muted", "text-secondary", "muted-foreground", "secondary-text")
ACCENT_KEYS = ("accent", "primary", "accent-color", "color-primary", "brand", "accent-primary", "neon-green")


# ---- colour helpers -------------------------------------------------------

def rgb(hexstr):
    return cx.parse(hexstr)[:3] + (1.0,)


def to_lab(c):
    return cx._oklab_from_lin(*(cx.channel(v) for v in c[:3]))


def from_lab(L, a, b):
    lin = cx._clip(cx._lin_from_oklab(L, a, b))
    return tuple(cx._byte(v) for v in lin) + (1.0,)


def hx(c):
    return cx.hex_of(c).upper()


def chroma(c):
    _, a, b = to_lab(c)
    return math.hypot(a, b)


def L(c):
    return to_lab(c)[0]


def mix(c1, c2, t):
    a, b = to_lab(c1), to_lab(c2)
    return from_lab(*(a[i] + (b[i] - a[i]) * t for i in range(3)))


def ratio(fg, bg):
    return cx.ratio(fg, bg)


def push(fg, bg, bar):
    """Move fg's lightness away from bg until the pair meets bar."""
    Lf, a, b = to_lab(fg)
    step = -0.01 if L(bg) > 0.5 else 0.01
    for _ in range(100):
        if ratio(fg, bg) >= bar:
            return fg
        Lf = min(1.0, max(0.0, Lf + step))
        fg = from_lab(Lf, a, b)
    return fg


def best_on(bg):
    black, white = rgb("#0B0B0B"), rgb("#FFFFFF")
    return black if ratio(black, bg) >= ratio(white, bg) else white


# ---- source parsing -------------------------------------------------------

HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
VAR = re.compile(r"--([a-z0-9-]+)\s*:\s*([^,]+)", re.I)


def var_map(text):
    out = {}
    for name, value in VAR.findall(text or ""):
        out[name.lower()] = value.strip()
    return out


def var_hex(vars_, keys):
    for k in keys:
        v = vars_.get(k)
        if v:
            m = HEX.search(v)
            if m:
                return rgb(m.group(0))
    return None


def px(vars_, keys, default):
    for k, v in vars_.items():
        if any(key in k for key in keys):
            m = re.search(r"(\d+(?:\.\d+)?)px", v)
            if m:
                return int(float(m.group(1)))
    return default


def classify(rules, text, default):
    for name, pattern in rules:
        if re.search(pattern, text):
            return name
    return default


# ---- palette --------------------------------------------------------------

SEMANTIC = re.compile(r"error|status|alert|loss|negative|warning|danger|critical|rank|gauge|track|speaking|success|positive")


def palette(row):
    sid = row["Style ID"]
    vars_ = var_map(row["Design System Variables"])
    dark = row["Preferred Mode"] == "dark" or row["Light Mode ✓"] == "not-recommended"
    notes = []
    fixed = OVERRIDES.get(sid, {}).get("palette")
    if fixed:
        paper, ink, accent = (rgb(h) for h in fixed)
        dark = L(paper) < 0.5
        notes.append("paper, ink and accent were reassigned in review from the source colours")
    elif sid in NO_HEX:
        p, i, a, dark = NO_HEX[sid]
        paper, ink, accent = rgb(p), rgb(i), rgb(a)
        notes.append("the source row lists no hex colour; paper, ink and accent are chosen here from its colour words")
    else:
        semantic = {m.lower() for k, v in vars_.items() if SEMANTIC.search(k) for m in HEX.findall(v)}
        found = [rgb(h) for h in HEX.findall(" ".join(
            row[k] for k in ("Primary Colors", "Secondary Colors", "Design System Variables")))
                 if h.lower() not in semantic]
        paper = var_hex(vars_, PAPER_KEYS)
        ink = var_hex(vars_, INK_KEYS)
        accent = var_hex(vars_, ACCENT_KEYS)
        lights = sorted(found, key=L, reverse=True)
        darks = sorted(found, key=L)
        if paper is None:
            if dark:
                paper = darks[0] if L(darks[0]) < 0.25 else rgb("#0B0B0F")
            else:
                paper = lights[0] if L(lights[0]) > 0.9 else rgb("#FAFAF7")
        dark = L(paper) < 0.5
        if ink is None:
            pool = lights if dark else darks
            ink = pool[0] if (L(pool[0]) > 0.85 if dark else L(pool[0]) < 0.3) else rgb("#F2F2F2" if dark else "#141414")
        if accent is None:
            rest = [c for c in found if ratio(c, paper) > 1.2 and ratio(c, ink) > 1.2]
            accent = max(rest, key=chroma) if rest else (max(found, key=chroma) if found else rgb("#2563EB"))
    if ratio(ink, paper) < 7:
        ink = push(ink, paper, 7)
        notes.append("ink moved to reach 7:1 on paper")
    muted = var_hex(vars_, MUTED_KEYS) if sid not in NO_HEX and not fixed else None
    if muted is None or ratio(muted, paper) < 1.5:
        muted = mix(ink, paper, 0.42)
    muted = push(muted, paper, 4.5)
    surface = rgb(OVERRIDES[sid]["surface"]) if OVERRIDES.get(sid, {}).get("surface") else mix(paper, ink, 0.05)
    rule = mix(paper, ink, 0.16)
    edge = push(mix(paper, ink, 0.45), paper, 3)
    accent_ink = best_on(accent)
    link = push(accent, paper, 4.5)
    focus = push(accent, paper, 3)
    if ratio(accent_ink, accent) < 4.5:
        notes.append("no black or white label reaches 4.5:1 on the accent; the primary button uses --color-link as its fill")
    return {
        "dark": dark, "paper": paper, "surface": surface, "ink": ink, "muted": muted,
        "rule": rule, "edge": edge, "accent": accent, "accent_ink": accent_ink,
        "link": link, "focus": focus, "notes": notes,
    }


# ---- recipes --------------------------------------------------------------

RECIPES = {
    "default": """.surface { background: var(--color-surface); border: var(--rule-hair) solid var(--color-rule); border-radius: var(--radius-card); box-shadow: var(--shadow-card); }""",
    "flat": """.surface { background: var(--color-surface); border-radius: var(--radius-card); }""",
    "glass": """.stage { background: radial-gradient(60% 70% at 15% 20%, color-mix(in oklab, var(--color-accent) 55%, transparent), transparent 70%), radial-gradient(50% 60% at 90% 80%, color-mix(in oklab, var(--color-link) 45%, transparent), transparent 70%), var(--color-paper); }
.surface { background: color-mix(in oklab, var(--color-paper) 62%, transparent); border: 1px solid color-mix(in oklab, var(--color-ink) 14%, transparent); border-radius: var(--radius-card); backdrop-filter: blur(var(--blur)) saturate(140%); -webkit-backdrop-filter: blur(var(--blur)) saturate(140%); box-shadow: var(--shadow-card); }
@supports not (backdrop-filter: blur(1px)) { .surface { background: var(--color-surface); } }
@media (prefers-reduced-transparency: reduce) { .surface { background: var(--color-surface); backdrop-filter: none; } }""",
    "neumorph": """.surface { background: var(--color-paper); border-radius: var(--radius-card); box-shadow: 8px 8px 16px color-mix(in oklab, var(--color-ink) 16%, transparent), -8px -8px 16px color-mix(in oklab, white 70%, transparent); }
.field { box-shadow: inset 3px 3px 6px color-mix(in oklab, var(--color-ink) 14%, transparent), inset -3px -3px 6px color-mix(in oklab, white 70%, transparent); }""",
    "clay": """.surface { background: var(--color-surface); border-radius: var(--radius-card); box-shadow: 0 14px 28px -12px color-mix(in oklab, var(--color-ink) 30%, transparent), inset 0 -6px 0 color-mix(in oklab, var(--color-ink) 8%, transparent), inset 0 4px 0 color-mix(in oklab, white 55%, transparent); }
.btn { box-shadow: inset 0 -4px 0 color-mix(in oklab, black 18%, transparent); }""",
    "brutal": """.surface { background: var(--color-surface); border: 3px solid var(--color-ink); border-radius: var(--radius-card); box-shadow: 6px 6px 0 var(--color-ink); }
.btn { border: 3px solid var(--color-ink); box-shadow: 4px 4px 0 var(--color-ink); }
.btn:hover { transform: translate(-2px, -2px); box-shadow: 6px 6px 0 var(--color-ink); } .btn:active { transform: translate(2px, 2px); box-shadow: 2px 2px 0 var(--color-ink); }""",
    "glow": """.surface { background: var(--color-surface); border: 1px solid color-mix(in oklab, var(--color-accent) 45%, transparent); border-radius: var(--radius-card); box-shadow: 0 0 0 1px color-mix(in oklab, var(--color-accent) 20%, transparent), 0 0 24px -6px color-mix(in oklab, var(--color-accent) 55%, transparent); }
.glow { text-shadow: 0 0 12px color-mix(in oklab, var(--color-accent) 70%, transparent); }""",
    "skeuo": """.surface { background: linear-gradient(180deg, color-mix(in oklab, var(--color-surface) 92%, white), var(--color-surface)); border: 1px solid var(--color-rule); border-radius: var(--radius-card); box-shadow: inset 0 1px 0 color-mix(in oklab, white 60%, transparent), 0 1px 2px color-mix(in oklab, black 20%, transparent), 0 8px 18px -8px color-mix(in oklab, black 35%, transparent); }
.btn--primary { background: linear-gradient(180deg, color-mix(in oklab, var(--color-link) 82%, white), var(--color-link)); }""",
    "pixel": """.surface { background: var(--color-surface); border-radius: 0; box-shadow: 0 0 0 4px var(--color-ink), 4px 4px 0 4px var(--color-accent); image-rendering: pixelated; }
.btn { border-radius: 0; box-shadow: 0 0 0 3px var(--color-ink); }""",
}

BASE_RECIPE = """h1, h2, h3 { font-weight: var(--display-weight); }
.stage { background: var(--color-paper); }
.btn { min-height: 48px; padding: 0 var(--space-lg); border: 1px solid transparent; border-radius: var(--radius-control); font-weight: 600; cursor: pointer; transition: transform var(--dur-micro) var(--ease-out), background-color var(--dur-short) var(--ease-out); }
.btn--primary { background: var(--color-primary); color: var(--color-on-primary); }
.btn--ghost { background: transparent; color: var(--color-ink); border-color: var(--color-edge); }
.btn:hover { transform: translateY(-1px); } .btn:active { transform: translateY(0); }
.btn:disabled { opacity: 0.55; cursor: not-allowed; }
.field { min-height: 48px; padding: 0 var(--space-md); border: 1px solid var(--color-edge); border-radius: var(--radius-control); background: var(--color-paper); color: var(--color-ink); }
.tag { display: inline-block; padding: 2px var(--space-xs); border: 1px solid var(--color-rule); border-radius: var(--radius-control); font-size: var(--text-sm); color: var(--color-muted); }
a { color: var(--color-link); }
.fig { font-family: var(--font-figures); font-variant-numeric: tabular-nums; }"""


def tokens(row, pal, fam, effect):
    vars_ = var_map(row["Design System Variables"])
    over = OVERRIDES.get(row["Style ID"], {})
    radius = px(vars_, ("radius",), {"brutal": 0, "pixel": 0, "clay": 24, "neumorph": 16, "glass": 20, "flat": 2}.get(effect, 10))
    blur = px(vars_, ("blur",), 16)
    shadow = "none" if re.search(r"--shadow\s*:\s*none", row["Design System Variables"]) or effect == "flat" else \
        "0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent)"
    disp, weight, body, figs = FONTS[fam]

    def stack(name, mono=False):
        if name == "system-ui":
            return 'system-ui, -apple-system, "Segoe UI", sans-serif'
        if name == "Segoe UI Variable":
            return '"Segoe UI Variable", "Segoe UI", Inter, system-ui, sans-serif'
        tail = "ui-monospace, monospace" if mono or "Mono" in name or name == "VT323" else (
            "Georgia, serif" if name in ("Playfair Display", "Noto Serif", "Fraunces") else "system-ui, sans-serif")
        return '"%s", %s' % (name, tail)

    primary = pal["accent"] if ratio(pal["accent_ink"], pal["accent"]) >= 4.5 else pal["link"]
    on_primary = best_on(primary)
    lines = [
        "--color-paper: %s; --color-surface: %s; --color-ink: %s; --color-muted: %s;" % tuple(hx(pal[k]) for k in ("paper", "surface", "ink", "muted")),
        "--color-rule: %s; --color-edge: %s;" % (hx(pal["rule"]), hx(pal["edge"])),
        "--color-accent: %s; --color-link: %s; --color-focus: %s;" % (hx(pal["accent"]), hx(pal["link"]), hx(pal["focus"])),
        "--color-primary: %s; --color-on-primary: %s;" % (hx(primary), hx(on_primary)),
        "--font-display: %s; --font-body: %s; --font-figures: %s;" % (stack(disp), stack(body), stack(figs, True) if figs else "var(--font-body)"),
        "--display-weight: %d; --tracking-display: %s;" % (weight, "0" if fam in ("pixel", "terminal") else "-0.02em"),
        "--radius-card: %dpx; --radius-control: %dpx; --rule-hair: 1px;" % (tuple(over["radius"]) if "radius" in over else (radius, min(radius, 12) if effect != "clay" else 16)),
        "--shadow-card: %s;" % shadow,
    ]
    if effect == "glass":
        lines.append("--blur: %dpx;" % blur)
    block = ":root {\n" + "\n".join("  " + l for l in lines) + "\n}"
    fonts = sorted({n for n in (disp, body, figs) if n and n not in ("system-ui", "Segoe UI Variable")} |
                   ({"Inter"} if fam == "fluent" else set()))
    link = "".join('<link href="%s%s:wght@400;600;%d&display=swap" rel="stylesheet">'
                   % (GF, f.replace(" ", "+"), weight if f == disp and weight not in (400, 600) else 700) for f in fonts)
    return block, link, primary, on_primary, fonts


# ---- writing --------------------------------------------------------------

def tag_list(text):
    return ", ".join(x.strip() for x in re.split(r"[|,]", text) if x.strip())


def preview(row, link):
    kind = row["Type"]
    name = row["Style Category"]
    if kind == "Mobile":
        body = ('<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start">'
                '<h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p>'
                '<div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div>'
                '<input class="field" placeholder="Add a task" aria-label="Add a task">'
                '<button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>')
    elif kind == "BI/Analytics":
        body = ('<main class="stage" style="min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start">'
                '<h1 style="font-size:2rem">Weekly overview</h1>'
                '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-sm)">'
                '<div class="surface" style="padding:var(--space-md)"><span class="tag">Orders</span><div class="fig" style="font-size:1.75rem">1,284</div></div>'
                '<div class="surface" style="padding:var(--space-md)"><span class="tag">Returns</span><div class="fig" style="font-size:1.75rem">3.1%</div></div></div>'
                '<div class="surface" style="padding:var(--space-md)"><table style="width:100%;border-collapse:collapse"><tr><th align=left>Region</th><th align=right>Value</th></tr>'
                '<tr><td>North</td><td align=right class="fig">412</td></tr><tr><td>South</td><td align=right class="fig">388</td></tr></table></div>'
                '<div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Export</button><button class="btn btn--ghost">Filter</button></div></main>')
    else:
        body = ('<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start">'
                '<h1 style="font-size:clamp(2rem,7vw,3rem)">%s</h1><p class="lead">A short line about the product.</p>'
                '<div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div>'
                '<div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div>'
                '<input class="field" placeholder="Email" aria-label="Email"></main>') % html_escape(name)
    return link + "\n" + body


def html_escape(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def guard(pal, primary, on_primary, effect):
    p = pal
    extra = []
    if effect == "glass":
        # worst case: the glass fill (62% paper) over the stage's accent glow at full strength
        under = mix(p["accent"], p["paper"], 0.45)
        glass = mix(under, p["paper"], 0.62)
        extra = [("ink on glass over the accent glow", p["ink"], glass, 4.5),
                 ("muted on glass over the accent glow", p["muted"], glass, 4.5)]
    pairs = extra + [
        ("ink on paper", p["ink"], p["paper"], 4.5),
        ("ink on surface", p["ink"], p["surface"], 4.5),
        ("muted on paper", p["muted"], p["paper"], 4.5),
        ("link on paper", p["link"], p["paper"], 4.5),
        ("primary label on primary", on_primary, primary, 4.5),
        ("focus ring on paper", p["focus"], p["paper"], 3),
        ("control edge on paper", p["edge"], p["paper"], 3),
    ]
    out = ["%s %.2f:1" % (n, ratio(a, b)) for n, a, b, _ in pairs]
    bad = [n for n, a, b, bar in pairs if ratio(a, b) < bar]
    acc = ratio(p["accent"], p["paper"])
    tail = ("`--color-accent` on paper is %.2f:1%s." % (acc, ": decoration, glows and fills only, never text" if acc < 4.5 else ", text-safe"))
    return "; ".join(out) + ". " + tail + (" Below bar: " + ", ".join(bad) + "." if bad else ""), bad


def write_ref(row, num, children, parent_row, commit, date):
    sid = row["Style ID"]
    text = " ".join([sid, row["Style Category"].lower(), row["Keywords"].lower(), row["Type"].lower()])
    over = OVERRIDES.get(sid, {})
    fam = over.get("font") or classify(FONT_RULES, text, "default")
    effect = over.get("effect") or classify(EFFECT_RULES, text, "default")
    pal = palette(row)
    if effect == "glass":
        glass = mix(mix(pal["accent"], pal["paper"], 0.45), pal["paper"], 0.62)
        pal["muted"] = push(pal["muted"], glass, 4.5)
        pal["ink"] = push(pal["ink"], glass, 4.5)
    block, link, primary, on_primary, fonts = tokens(row, pal, fam, effect)
    gtext, bad = guard(pal, primary, on_primary, effect)
    recipe = BASE_RECIPE + "\n" + RECIPES.get(effect, RECIPES["default"])
    if over.get("still") or re.search(r"transition[a-z-]*\s*:\s*(none|0s)", row["Design System Variables"], re.I):
        recipe += "\n.btn, .btn:hover, .btn:active { transition: none; transform: none; }"
    if re.search(r"--shadow\s*:\s*none", row["Design System Variables"]) and effect in ("brutal", "pixel"):
        recipe = recipe.replace("6px 6px 0 var(--color-ink)", "none").replace("4px 4px 0 var(--color-ink)", "none")
    status = row["Status"]
    rel = ""
    if parent_row is not None:
        rel = "- Variant of [%s](%s.md): read it for the family; this file holds what differs. [UUPM]\n" % (
            parent_row["Style Category"], parent_row["Style ID"])
    if children:
        rel += "- Variants: " + ", ".join("[%s](%s.md)" % (c["Style Category"], c["Style ID"]) for c in children) + ". [UUPM]\n"
    font_note = ("Fonts [DERIVED]: %s, all on Google Fonts with the vietnamese subset; link: `%s`."
                 % (", ".join(fonts) or "system faces", link) if fonts else
                 "Fonts [DERIVED]: the platform's system face; no web font is linked.")
    if fam == "fluent":
        font_note = ("Fonts [DERIVED]: Segoe UI Variable where the OS has it, Inter (Google Fonts, vietnamese) otherwise; link: `%s`." % link)
    notes = "".join("- [DERIVED] %s.\n" % n for n in pal["notes"])
    checklist = "\n".join("- [UUPM] %s" % x.strip().lstrip("☐").strip() for x in row["Implementation Checklist"].split("☐") if x.strip(" ,"))
    md = f"""# {row['Style Category']} (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row {row['No']} (`{sid}`), commit {commit[:7]}, MIT · [DERIVED] computed or chosen here. Read {date}.

## Identity
- Catalogue #{num} (CSV row {row['No']}) · {row['Type']} · status `{status}` · era {row['Era/Origin'] or 'not given'} · complexity {row['Complexity']}. Aliases: {tag_list(row['Aliases']) or 'none'}. [UUPM]
- Keywords: {row['Keywords']}. [UUPM]
- Effects and motion: {row['Effects & Animation']}. [UUPM]
- Best for: {row['Best For']}. [UUPM]
- Not for: {row['Do Not Use For']}. [UUPM]
{rel}
## Tokens

```css
{block}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `{effect}`; type family: `{fam}`.
- Source colours [UUPM]: primary {row['Primary Colors']}; secondary {row['Secondary Colors']}.
- Source variables [UUPM]: `{row['Design System Variables']}`.
- {font_note}
{notes}- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode {row['Light Mode ✓']}, dark mode {row['Dark Mode ✓']}, preferred mode {row['Preferred Mode']}; this token block is the {'dark' if pal['dark'] else 'light'} one. [UUPM]
- Mobile {row['Mobile-Friendly']}; performance `{row['Performance']}`; accessibility `{row['Accessibility']}`; RTL `{row['rtl_level']}`. [UUPM]
- Frameworks: {tag_list(row['Framework Compatibility'])}; conversion {row['Conversion-Focused']}. [UUPM]

## Component recipes

```css
{recipe}
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: {gtext}
- [UUPM] Accessibility requires: {row['Accessibility'].split('requires:')[-1].replace(',', ', ')}.
{checklist}
- [UUPM] Avoid it for: {row['Do Not Use For']}.

## Prompt and CSS keywords
- [UUPM] Prompt: {row['AI Prompt Keywords']}
- [UUPM] CSS: {row['CSS/Technical Keywords']}

## Choose when / avoid when
- Choose: {row['Best For']}.
- Avoid: {row['Do Not Use For']}.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
{preview(row, link)}
```
"""
    with open(os.path.join(REFS, sid + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    return {"num": num, "row": row, "bad": bad, "fam": fam, "effect": effect, "dark": pal["dark"]}


def short(text, n):
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


def main(argv):
    args = list(argv)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    path, commit, date = args[0], "unknown", "unknown"
    if "--commit" in args:
        commit = args[args.index("--commit") + 1]
    if "--date" in args:
        date = args[args.index("--date") + 1]
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["Status"] in ("active", "supplemental")]
    if not rows:
        print("no active or supplemental rows in %s" % path, file=sys.stderr)
        return 2
    byid = {r["Style ID"]: r for r in rows}
    rows.sort(key=lambda r: (TYPE_ORDER.index(r["Type"]) if r["Type"] in TYPE_ORDER else 99,
                             r["Status"] != "active", int(r["No"])))
    os.makedirs(REFS, exist_ok=True)
    results = []
    for num, row in enumerate(rows, 1):
        kids = [r for r in rows if r["Parent Style ID"] == row["Style ID"]]
        parent = byid.get(row["Parent Style ID"]) if row["Parent Style ID"] else None
        results.append(write_ref(row, num, kids, parent, commit, date))
    lines = ["# Catalogue (UI UX Pro Max styles)", "",
             "One row per style: %d active and %d supplemental rows of `styles.csv` at commit %s, read %s. "
             "Feel is the first keywords, Best for is shortened; the reference holds the full text. "
             "Generated by `scripts/build_refs.py`; edit the generator, not this table." % (
                 sum(r["Status"] == "active" for r in rows), sum(r["Status"] == "supplemental" for r in rows), commit[:7], date), ""]
    current = None
    for res in results:
        r = res["row"]
        if r["Type"] != current:
            current = r["Type"]
            lines += ["", "## " + current, "", "| # | Style | Status | Mode | Feel | Best for | Reference |", "|---|---|---|---|---|---|---|"]
        feel = short(", ".join(k.strip() for k in r["Keywords"].split(",")[:4]), 60)
        lines.append("| %d | %s | %s | %s | %s | %s | [%s](%s.md) |" % (
            res["num"], r["Style Category"], r["Status"], "dark" if res["dark"] else "light",
            feel, short(r["Best For"], 70), r["Style ID"], r["Style ID"]))
    with open(os.path.join(REFS, "catalog.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    bad = [(res["num"], res["row"]["Style ID"], res["bad"]) for res in results if res["bad"]]
    print("wrote %d references and catalog.md; pairs below bar: %d" % (len(results), len(bad)))
    for item in bad:
        print("  %d %s: %s" % item)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
