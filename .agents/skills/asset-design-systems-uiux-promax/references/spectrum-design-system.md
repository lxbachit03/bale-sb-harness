# Adobe Spectrum (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 88 (`spectrum-design-system`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #77 (CSV row 88) · Platform/System · status `active` · era Adobe Spectrum · complexity Medium. Aliases: Spectrum, Adobe Spectrum Design System. [UUPM]
- Keywords: adobe spectrum, creative tools, enterprise, content creation, tokenized, cross-platform. [UUPM]
- Effects and motion: Layered depth and restrained professional motion. [UUPM]
- Best for: Creative tools, media workflows, document products, and Adobe-adjacent enterprise software. [UUPM]
- Not for: Consumer brands that do not need dense professional-tool conventions. [UUPM]
- Variants: [Spectrum 2](spectrum-2.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F2F2F2; --color-ink: #222222; --color-muted: #767676;
  --color-rule: #D7D7D7; --color-edge: #939393;
  --color-accent: #1473E6; --color-link: #1473E6; --color-focus: #1473E6;
  --color-primary: #1473E6; --color-on-primary: #FFFFFF;
  --font-display: "Source Sans 3", system-ui, sans-serif; --font-body: "Source Sans 3", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `spectrum`.
- Source colours [UUPM]: primary Spectrum semantic colors with product-specific accents; secondary System semantic tokens; product brand accents.
- Source variables [UUPM]: `--color-primary, --color-surface, --color-on-surface, --radius-control, --motion-duration, --focus-ring`.
- Fonts [DERIVED]: Source Sans 3, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: spectrum-web-components, react-spectrum; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.91:1; ink on surface 14.21:1; muted on paper 4.54:1; link on paper 4.54:1; primary label on primary 4.54:1; focus ring on paper 4.54:1; control edge on paper 3.07:1. `--color-accent` on paper is 4.54:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Use official tokens and components; preserve platform conventions; test keyboard, contrast, zoom, motion preferences, and responsive behavior
- [UUPM] Avoid it for: Consumer brands that do not need dense professional-tool conventions.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an Adobe Spectrum professional tool with tokenized color, precise hierarchy, dense but legible controls, strong focus states, and cross-platform component consistency.
- [UUPM] CSS: design tokens, semantic color, component states, focus-visible, reduced motion

## Choose when / avoid when
- Choose: Creative tools, media workflows, document products, and Adobe-adjacent enterprise software.
- Avoid: Consumer brands that do not need dense professional-tool conventions.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Adobe Spectrum</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
