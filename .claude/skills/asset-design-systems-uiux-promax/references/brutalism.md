# Brutalism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 4 (`brutalism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #4 (CSV row 4) · General · status `active` · era 1950s Brutalist · complexity Low. Aliases: none. [UUPM]
- Keywords: Raw, unpolished, stark, high contrast, plain text, default fonts, visible borders, asymmetric, anti-design. [UUPM]
- Effects and motion: No smooth transitions (instant), sharp corners (0px), bold typography (700+), visible grid, large blocks. [UUPM]
- Best for: Design portfolios, artistic projects, counter-culture brands, editorial/media sites, tech blogs. [UUPM]
- Not for: Corporate environments, conservative industries, critical accessibility, customer-facing professional. [UUPM]
- Variants: [Kinetic Brutalism (Mobile)](kinetic-brutalism-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #FF0000; --color-link: #EC0000; --color-focus: #FF0000;
  --color-primary: #FF0000; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `brutal`; type family: `brutal`.
- Source colours [UUPM]: primary Primary: Red #FF0000, Blue #0000FF, Yellow #FFFF00, Black #000000, White #FFFFFF; secondary Limited: Neon Green #00FF00, Hot Pink #FF00FF, minimal secondary.
- Source variables [UUPM]: `--border-radius: 0px, --transition-duration: 0s, --font-weight: 700-900, --colors: primary only, --border-style: visible, --grid-visible: true`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile conditional; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, bootstrap; conversion ✗ Low. [UUPM]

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
.surface { background: var(--color-surface); border: 3px solid var(--color-ink); border-radius: var(--radius-card); box-shadow: 6px 6px 0 var(--color-ink); }
.btn { border: 3px solid var(--color-ink); box-shadow: 4px 4px 0 var(--color-ink); }
.btn:hover { transform: translate(-2px, -2px); box-shadow: 6px 6px 0 var(--color-ink); } .btn:active { transform: translate(2px, 2px); box-shadow: 2px 2px 0 var(--color-ink); }
.btn, .btn:hover, .btn:active { transition: none; transform: none; }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 4.60:1; primary label on primary 4.92:1; focus ring on paper 4.00:1; control edge on paper 4.88:1. `--color-accent` on paper is 4.00:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] No border-radius (0px),
- [UUPM] No transitions (instant),
- [UUPM] Bold typography (700+),
- [UUPM] Pure primary colors used,
- [UUPM] Visible grid/borders,
- [UUPM] Asymmetric layout intentional
- [UUPM] Avoid it for: Corporate environments, conservative industries, critical accessibility, customer-facing professional.

## Prompt and CSS keywords
- [UUPM] Prompt: Create a brutalist design with raw, unpolished, stark aesthetic. Use pure primary colors (red, blue, yellow), black & white, no smooth transitions (instant), sharp corners, bold large typography, visible grid lines, default system fonts, intentional 'broken' design elements.
- [UUPM] CSS: border-radius: 0px, transition: none or 0s, font-family: system-ui or monospace, font-weight: 700+, border: visible 2-4px, colors: #FF0000, #0000FF, #FFFF00, #000000, #FFFFFF

## Choose when / avoid when
- Choose: Design portfolios, artistic projects, counter-culture brands, editorial/media sites, tech blogs.
- Avoid: Corporate environments, conservative industries, critical accessibility, customer-facing professional.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Brutalism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
