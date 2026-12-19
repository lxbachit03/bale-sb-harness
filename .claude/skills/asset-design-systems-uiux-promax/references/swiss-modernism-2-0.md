# Swiss Modernism 2.0 (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 50 (`swiss-modernism-2-0`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #45 (CSV row 50) · General · status `supplemental` · era 1950s Swiss + 2020s · complexity Low. Aliases: Swiss Modernism. [UUPM]
- Keywords: Grid system, Helvetica, modular, asymmetric, international style, rational, clean, mathematical spacing. [UUPM]
- Effects and motion: display: grid, grid-template-columns: repeat(12 1fr), gap: 1rem, mathematical ratios, clear hierarchy. [UUPM]
- Best for: Corporate sites, architecture, editorial, SaaS, museums, professional services, documentation. [UUPM]
- Not for: Playful brands, children's sites, entertainment, gaming, emotional storytelling. [UUPM]
- Variant of [Minimalism & Swiss Style](minimalism-and-swiss-style.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #000000; --color-link: #000000; --color-focus: #000000;
  --color-primary: #000000; --color-on-primary: #FFFFFF;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `swiss`.
- Source colours [UUPM]: primary #000000, #FFFFFF, #F5F5F5, single vibrant accent only; secondary Minimal secondary, accent for emphasis only, no gradients.
- Source variables [UUPM]: `--grid-columns: 12, --grid-gap: 1rem, --base-unit: 8px, --font-primary: Inter, --color-text: #000000, --color-bg: #FFFFFF, --accent: single vibrant`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, bootstrap, foundation; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border-radius: var(--radius-card); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 21.00:1; primary label on primary 21.00:1; focus ring on paper 21.00:1; control edge on paper 4.88:1. `--color-accent` on paper is 21.00:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] 12-column grid strict,
- [UUPM] Spacing mathematical,
- [UUPM] Typography hierarchy clear,
- [UUPM] Single accent only,
- [UUPM] No decorations,
- [UUPM] High contrast verified
- [UUPM] Avoid it for: Playful brands, children's sites, entertainment, gaming, emotional storytelling.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with Swiss Modernism 2.0. Use: strict grid system (12 columns), Helvetica/Inter fonts, mathematical spacing, asymmetric balance, high contrast, minimal decoration, clean hierarchy, single accent color.
- [UUPM] CSS: display: grid, grid-template-columns: repeat(12, 1fr), gap: 1rem (8px base unit), font-family: Inter/Helvetica, font-weight: 400-700, color: #000/#FFF, single accent

## Choose when / avoid when
- Choose: Corporate sites, architecture, editorial, SaaS, museums, professional services, documentation.
- Avoid: Playful brands, children's sites, entertainment, gaming, emotional storytelling.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Swiss Modernism 2.0</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
