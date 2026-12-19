# Shopify Polaris (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 87 (`shopify-polaris`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #76 (CSV row 87) · Platform/System · status `active` · era Shopify Polaris, current · complexity Medium. Aliases: Polaris, Polaris Web Components. [UUPM]
- Keywords: shopify polaris, merchant admin, commerce, checkout, web components, app home. [UUPM]
- Effects and motion: Purposeful admin feedback and restrained transitions. [UUPM]
- Best for: Shopify admin apps, merchant tools, checkout, customer accounts, POS, and extensions. [UUPM]
- Not for: Generic marketing sites or products outside Shopify surfaces. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F1F1F1; --color-surface: #E6E6E6; --color-ink: #303030; --color-muted: #6C6C6C;
  --color-rule: #CFCFCF; --color-edge: #8B8B8B;
  --color-accent: #008060; --color-link: #007D5D; --color-focus: #008060;
  --color-primary: #008060; --color-on-primary: #FFFFFF;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `swiss`.
- Source colours [UUPM]: primary Shopify admin semantic tokens and merchant brand accents; secondary System semantic tokens; product brand accents.
- Source variables [UUPM]: `--color-primary, --color-surface, --color-on-surface, --radius-control, --motion-duration, --focus-ring`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 11.69:1; ink on surface 10.57:1; muted on paper 4.65:1; link on paper 4.54:1; primary label on primary 4.93:1; focus ring on paper 4.37:1; control edge on paper 3.02:1. `--color-accent` on paper is 4.37:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Use official tokens and components; preserve platform conventions; test keyboard, contrast, zoom, motion preferences, and responsive behavior
- [UUPM] Avoid it for: Generic marketing sites or products outside Shopify surfaces.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Shopify Polaris merchant workflow using official web components, admin-native hierarchy, clear actions, semantic status feedback, and consistent commerce patterns. Keep scope tied to Shopify surfaces.
- [UUPM] CSS: design tokens, semantic color, component states, focus-visible, reduced motion

## Choose when / avoid when
- Choose: Shopify admin apps, merchant tools, checkout, customer accounts, POS, and extensions.
- Avoid: Generic marketing sites or products outside Shopify surfaces.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Shopify Polaris</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
