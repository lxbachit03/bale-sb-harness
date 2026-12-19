# Neumorphism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 2 (`neumorphism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #2 (CSV row 2) · General · status `active` · era 2020s Modern · complexity Medium. Aliases: none. [UUPM]
- Keywords: Soft UI, embossed, debossed, convex, concave, light source, subtle depth, rounded (12-16px), monochromatic. [UUPM]
- Effects and motion: Soft box-shadow (multiple: -5px -5px 15px, 5px 5px 15px), smooth press (150ms), inner subtle shadow. [UUPM]
- Best for: Health/wellness apps, meditation platforms, fitness trackers, minimal interaction UIs. [UUPM]
- Not for: Complex apps, critical accessibility, data-heavy dashboards, high-contrast required. [UUPM]
- Variants: [Neumorphism (Mobile)](neumorphism-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F5F5; --color-surface: #E8E8E8; --color-ink: #141414; --color-muted: #686868;
  --color-rule: #CCCCCC; --color-edge: #868686;
  --color-accent: #C8E0F4; --color-link: #5E7385; --color-focus: #788EA0;
  --color-primary: #C8E0F4; --color-on-primary: #0B0B0B;
  --font-display: "Be Vietnam Pro", system-ui, sans-serif; --font-body: "Be Vietnam Pro", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 14px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `neumorph`; type family: `default`.
- Source colours [UUPM]: primary Light pastels: Soft Blue #C8E0F4, Soft Pink #F5E0E8, Soft Grey #E8E8E8; secondary Tints/shades (±30%), gradient subtlety, color harmony.
- Source variables [UUPM]: `--border-radius: 14px, --shadow-soft-1: -5px -5px 15px, --shadow-soft-2: 5px 5px 15px, --color-light: #F5F5F5, --color-primary: single pastel`.
- Fonts [DERIVED]: Be Vietnam Pro, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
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
.surface { background: var(--color-paper); border-radius: var(--radius-card); box-shadow: 8px 8px 16px color-mix(in oklab, var(--color-ink) 16%, transparent), -8px -8px 16px color-mix(in oklab, white 70%, transparent); }
.field { box-shadow: inset 3px 3px 6px color-mix(in oklab, var(--color-ink) 14%, transparent), inset -3px -3px 6px color-mix(in oklab, white 70%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.90:1; ink on surface 15.04:1; muted on paper 5.11:1; link on paper 4.51:1; primary label on primary 14.46:1; focus ring on paper 3.12:1; control edge on paper 3.34:1. `--color-accent` on paper is 1.25:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Rounded corners 12-16px consistent,
- [UUPM] Multiple shadow layers (2-3),
- [UUPM] Pastel color verified,
- [UUPM] Monochromatic palette checked,
- [UUPM] Press animation smooth 150ms
- [UUPM] Avoid it for: Complex apps, critical accessibility, data-heavy dashboards, high-contrast required.

## Prompt and CSS keywords
- [UUPM] Prompt: Create a neumorphic UI with soft 3D effects. Use light pastels, rounded corners (12-16px), subtle soft shadows (multiple layers), no hard lines, monochromatic color scheme with light/dark variations. Embossed/debossed effect on interactive elements.
- [UUPM] CSS: border-radius: 12-16px, box-shadow: -5px -5px 15px rgba(0,0,0,0.1), 5px 5px 15px rgba(255,255,255,0.8), background: linear-gradient(145deg, color1, color2), transform: scale on press

## Choose when / avoid when
- Choose: Health/wellness apps, meditation platforms, fitness trackers, minimal interaction UIs.
- Avoid: Complex apps, critical accessibility, data-heavy dashboards, high-contrast required.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Neumorphism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
