# Retro-Futurism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 11 (`retro-futurism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #11 (CSV row 11) · General · status `active` · era 1980s Retro · complexity Medium. Aliases: none. [UUPM]
- Keywords: Vintage sci-fi, 80s aesthetic, neon glow, geometric patterns, CRT scanlines, pixel art, cyberpunk, synthwave. [UUPM]
- Effects and motion: CRT scanlines (::before overlay), neon glow (text-shadow+box-shadow), glitch effects (skew/offset keyframes). [UUPM]
- Best for: Gaming, entertainment, music platforms, tech brands, artistic projects, nostalgic, cyberpunk. [UUPM]
- Not for: Conservative industries, critical accessibility, professional/corporate, elderly, legal/finance. [UUPM]
- Variants: [Vaporwave](vaporwave.md), [Chromatic Aberration / RGB Split](chromatic-aberration-rgb-split.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #000000; --color-surface: #000000; --color-ink: #00FFFF; --color-muted: #178383;
  --color-rule: #000D0D; --color-edge: #196363;
  --color-accent: #FF10F0; --color-link: #FF10F0; --color-focus: #FF10F0;
  --color-primary: #FF10F0; --color-on-primary: #0B0B0B;
  --font-display: "VT323", ui-monospace, monospace; --font-body: "JetBrains Mono", ui-monospace, monospace; --font-figures: var(--font-body);
  --display-weight: 400; --tracking-display: 0;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glow`; type family: `pixel`.
- Source colours [UUPM]: primary Neon Blue #0080FF, Hot Pink #FF006E, Cyan #00FFFF, Deep Black #1A1A2E, Purple #5D34D0; secondary Metallic Silver #C0C0C0, Gold #FFD700, duotone, 80s Pink #FF10F0, neon accents.
- Source variables [UUPM]: `--neon-colors: #0080FF #FF006E #00FFFF, --background: #000000, --font-family: monospace, --effect: glitch+glow, --scanline-opacity: 0.3, --crt-effect: true`.
- Fonts [DERIVED]: JetBrains Mono, VT323, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=VT323:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode dark; this token block is the dark one. [UUPM]
- Mobile conditional; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css-in-js; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.75:1; ink on surface 16.75:1; muted on paper 4.61:1; link on paper 6.58:1; primary label on primary 6.17:1; focus ring on paper 6.58:1; control edge on paper 3.01:1. `--color-accent` on paper is 6.58:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Neon colors used,
- [UUPM] CRT scanlines effect,
- [UUPM] Glitch animations active,
- [UUPM] Monospace font,
- [UUPM] Deep black background,
- [UUPM] Glow effects applied,
- [UUPM] 80s patterns present
- [UUPM] Avoid it for: Conservative industries, critical accessibility, professional/corporate, elderly, legal/finance.

## Prompt and CSS keywords
- [UUPM] Prompt: Build a retro-futuristic (cyberpunk/vaporwave) interface with neon colors (blue, pink, cyan), deep black background, 80s aesthetic, CRT scanlines, glitch effects, neon glow text/borders, monospace fonts, geometric patterns. Use neon text-shadow and animated glitch effects.
- [UUPM] CSS: color: neon colors (#0080FF, #FF006E, #00FFFF), text-shadow: 0 0 10px neon, background: #000 or #1A1A2E, font-family: monospace, animation: glitch (skew+offset), filter: hue-rotate

## Choose when / avoid when
- Choose: Gaming, entertainment, music platforms, tech brands, artistic projects, nostalgic, cyberpunk.
- Avoid: Conservative industries, critical accessibility, professional/corporate, elderly, legal/finance.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=VT323:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Retro-Futurism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
