# Spectrum 2 (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 89 (`spectrum-2`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #79 (CSV row 89) · Platform/System · status `supplemental` · era Adobe Spectrum 2, 2023+ · complexity Medium. Aliases: Adobe Spectrum 2, S2. [UUPM]
- Keywords: spectrum 2, adobe, expressive, approachable, adaptive, inclusive, creative tools. [UUPM]
- Effects and motion: Updated depth, expressive illustration, adaptive motion. [UUPM]
- Best for: New Adobe-style creative and document surfaces adopting Spectrum 2. [UUPM]
- Not for: Products not aligned with Adobe professional workflows. [UUPM]
- Variant of [Adobe Spectrum](spectrum-design-system.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F2F2F2; --color-ink: #1F1F1F; --color-muted: #747474;
  --color-rule: #D7D7D7; --color-edge: #919191;
  --color-accent: #3B63FB; --color-link: #3B63FB; --color-focus: #3B63FB;
  --color-primary: #3B63FB; --color-on-primary: #FFFFFF;
  --font-display: "Source Sans 3", system-ui, sans-serif; --font-body: "Source Sans 3", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `spectrum`.
- Source colours [UUPM]: primary Spectrum 2 semantic themes with updated contrast and personalization; secondary System semantic tokens; product brand accents.
- Source variables [UUPM]: `--color-primary, --color-surface, --color-on-surface, --radius-control, --motion-duration, --focus-ring`.
- Fonts [DERIVED]: Source Sans 3, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: custom, spectrum-web-components; conversion ◐ Medium. [UUPM]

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
.surface { background: var(--color-surface); border: var(--rule-hair) solid var(--color-rule); border-radius: var(--radius-card); box-shadow: var(--shadow-card); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.48:1; ink on surface 14.72:1; muted on paper 4.67:1; link on paper 4.81:1; primary label on primary 4.81:1; focus ring on paper 4.81:1; control edge on paper 3.15:1. `--color-accent` on paper is 4.81:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Use official tokens and components; preserve platform conventions; test keyboard, contrast, zoom, motion preferences, and responsive behavior
- [UUPM] Avoid it for: Products not aligned with Adobe professional workflows.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Spectrum 2 professional surface with updated typography, approachable icons, layered depth, adaptive themes, and expressive but controlled visuals. Follow official Spectrum 2 tokens and component guidance.
- [UUPM] CSS: design tokens, semantic color, component states, focus-visible, reduced motion

## Choose when / avoid when
- Choose: New Adobe-style creative and document surfaces adopting Spectrum 2.
- Avoid: Products not aligned with Adobe professional workflows.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Spectrum 2</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
