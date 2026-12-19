# HUD / Sci-Fi FUI (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 51 (`hud-sci-fi-fui`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #30 (CSV row 51) · General · status `active` · era 2010s Sci-Fi · complexity High. Aliases: HUD, FUI, Sci-Fi HUD, HUD/Sci-Fi FUI, Holographic / HUD, Holographic/HUD. [UUPM]
- Keywords: Futuristic, technical, wireframe, neon, data, transparency, iron man, sci-fi, interface. [UUPM]
- Effects and motion: Glow effects, scanning animations, ticker text, blinking markers, fine line drawing. [UUPM]
- Best for: Sci-fi games, space tech, cybersecurity, movie props, immersive dashboards. [UUPM]
- Not for: Standard corporate, reading heavy content, accessible public services. [UUPM]
- Variants: [Terminal CLI (Mobile)](terminal-cli-mobile.md), [Cyberpunk Mobile HUD](cyberpunk-mobile-hud.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #000A14; --color-surface: #00131D; --color-ink: #00FFFF; --color-muted: #008C92;
  --color-rule: #002933; --color-edge: #006C73;
  --color-accent: #0080FF; --color-link: #0080FF; --color-focus: #0080FF;
  --color-primary: #0080FF; --color-on-primary: #0B0B0B;
  --font-display: "JetBrains Mono", ui-monospace, monospace; --font-body: "JetBrains Mono", ui-monospace, monospace; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: 0;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glow`; type family: `terminal`.
- Source colours [UUPM]: primary Neon Cyan #00FFFF, Holographic Blue #0080FF, Alert Red #FF0000; secondary Transparent Black, Grid Lines #333333.
- Source variables [UUPM]: `--hud-color: #00FFFF, --bg-color: rgba(0,10,20,0.9), --line-width: 1px, --glow: 0 0 5px, --font: monospace`.
- Fonts [DERIVED]: JetBrains Mono, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the dark one. [UUPM]
- Mobile conditional; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `caveats`. [UUPM]
- Frameworks: react, canvas; conversion ✗ Low. [UUPM]

## Component recipes

```css
h1, h2, h3 { font-weight: var(--display-weight); }
.stage { background: var(--color-paper); }
.btn { min-height: 48px; padding: 0 var(--space-lg); border: 1px solid transparent; border-radius: var(--radius-control); font-weight: 600; cursor: pointer; transition: transform var(--dur-micro) var(--ease-out), background-color var(--dur-short) var(--ease-out); }
.btn--primary { background: var(--color-primary); color: var(--color-on-primary); }
.btn--ghost { background: transparent; color: var(--color-ink); border-color: var(--color-edge); }
.btn:hover { transform: translateY(-1px); } .btn:active { transform: translateY(0); }
.btn:disabled { opacity: 0.55; cursor: not-allowed; }
.field { min-height: 48px; padding: 0 var(--space-md); border: 1px solid var(--color-edge); border-radius: var(--radius-control); background: var(--color-paper); color: var(--color-ink); }
.tag { display: inline-block; padding: 2px var(--space-xs); border: 1px solid var(--color-rule); border-radius: var(--radius-control); font-size: var(--text-sm); color: var(--color-muted); }
a { color: var(--color-link); }
.fig { font-family: var(--font-figures); font-variant-numeric: tabular-nums; }
.surface { background: var(--color-surface); border: 1px solid color-mix(in oklab, var(--color-accent) 45%, transparent); border-radius: var(--radius-card); box-shadow: 0 0 0 1px color-mix(in oklab, var(--color-accent) 20%, transparent), 0 0 24px -6px color-mix(in oklab, var(--color-accent) 55%, transparent); }
.glow { text-shadow: 0 0 12px color-mix(in oklab, var(--color-accent) 70%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.90:1; ink on surface 15.08:1; muted on paper 4.90:1; link on paper 5.25:1; primary label on primary 5.18:1; focus ring on paper 5.25:1; control edge on paper 3.22:1. `--color-accent` on paper is 5.25:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Fine lines 1px,
- [UUPM] Neon glow text/borders,
- [UUPM] Monospaced font,
- [UUPM] Dark/Transparent BG,
- [UUPM] Decorative tech markers,
- [UUPM] Holographic feel
- [UUPM] Avoid it for: Standard corporate, reading heavy content, accessible public services.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a futuristic HUD (Heads Up Display) or FUI. Use: thin lines (1px), neon cyan/blue on black, technical markers, decorative brackets, data visualization, monospaced tech fonts, glowing elements, transparency.
- [UUPM] CSS: border: 1px solid rgba(0,255,255,0.5), color: #00FFFF, background: transparent or rgba(0,0,0,0.8), font-family: monospace, text-shadow: 0 0 5px cyan

## Choose when / avoid when
- Choose: Sci-fi games, space tech, cybersecurity, movie props, immersive dashboards.
- Avoid: Standard corporate, reading heavy content, accessible public services.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">HUD / Sci-Fi FUI</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
