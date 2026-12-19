# Fluent 2 (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 86 (`fluent-2`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #75 (CSV row 86) · Platform/System · status `active` · era Microsoft Fluent 2, current · complexity Medium. Aliases: Fluent UI, Microsoft Fluent 2. [UUPM]
- Keywords: fluent 2, microsoft, enterprise, calm, rounded, tokenized, cross-platform, copilot. [UUPM]
- Effects and motion: Subtle depth, calm transitions, platform-adaptive motion. [UUPM]
- Best for: Microsoft 365, Windows, Copilot, and enterprise line-of-business tools. [UUPM]
- Not for: Products that should not inherit Microsoft platform conventions. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F3F3F3; --color-ink: #242424; --color-muted: #757575;
  --color-rule: #D8D8D8; --color-edge: #949494;
  --color-accent: #0F6CBD; --color-link: #0F6CBD; --color-focus: #0F6CBD;
  --color-primary: #0F6CBD; --color-on-primary: #FFFFFF;
  --font-display: "Segoe UI Variable", "Segoe UI", Inter, system-ui, sans-serif; --font-body: "Segoe UI Variable", "Segoe UI", Inter, system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `fluent`.
- Source colours [UUPM]: primary Fluent neutral palette with brand and status tokens; secondary System semantic tokens; product brand accents.
- Source variables [UUPM]: `--color-primary, --color-surface, --color-on-surface, --radius-control, --motion-duration, --focus-ring`.
- Fonts [DERIVED]: Segoe UI Variable where the OS has it, Inter (Google Fonts, vietnamese) otherwise; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: custom; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.52:1; ink on surface 13.99:1; muted on paper 4.61:1; link on paper 5.38:1; primary label on primary 5.38:1; focus ring on paper 5.38:1; control edge on paper 3.03:1. `--color-accent` on paper is 5.38:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Use official tokens and components; preserve platform conventions; test keyboard, contrast, zoom, motion preferences, and responsive behavior
- [UUPM] Avoid it for: Products that should not inherit Microsoft platform conventions.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Fluent 2 product surface using calm hierarchy, standardized corners, semantic tokens, subtle depth, and platform-aware components. Preserve Microsoft interaction patterns and accessible focus states.
- [UUPM] CSS: design tokens, semantic color, component states, focus-visible, reduced motion

## Choose when / avoid when
- Choose: Microsoft 365, Windows, Copilot, and enterprise line-of-business tools.
- Avoid: Products that should not inherit Microsoft platform conventions.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Fluent 2</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
