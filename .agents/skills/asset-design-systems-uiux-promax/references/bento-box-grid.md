# Bento Box Grid (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 39 (`bento-box-grid`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #20 (CSV row 39) · General · status `active` · era 2020s Apple · complexity Low. Aliases: Bento Grids, Masonry Grid. [UUPM]
- Keywords: Modular cards, asymmetric grid, varied sizes, Apple-style, dashboard tiles, negative space, clean hierarchy, cards. [UUPM]
- Effects and motion: grid-template with varied spans, rounded-xl (16px), subtle shadows, hover scale (1.02), smooth transitions. [UUPM]
- Best for: Dashboards, product pages, portfolios, Apple-style marketing, feature showcases, SaaS. [UUPM]
- Not for: Dense data tables, text-heavy content, real-time monitoring. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F5F7; --color-surface: #FFFFFF; --color-ink: #141414; --color-muted: #686869;
  --color-rule: #CCCCCE; --color-edge: #868687;
  --color-accent: #0071E3; --color-link: #006BDC; --color-focus: #0071E3;
  --color-primary: #0071E3; --color-on-primary: #FFFFFF;
  --font-display: system-ui, -apple-system, "Segoe UI", sans-serif; --font-body: system-ui, -apple-system, "Segoe UI", sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 24px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `apple`.
- Source colours [UUPM]: primary Neutral base + brand accent, #FFFFFF, #F5F5F5, brand primary; secondary Subtle gradients, shadow variations, accent highlights for interactive cards.
- Source variables [UUPM]: `--grid-gap: 16px, --card-radius: 24px, --card-bg: #FFFFFF, --page-bg: #F5F5F7, --shadow: 0 4px 6px rgba(0,0,0,0.05), --hover-scale: 1.02`.
- Fonts [DERIVED]: the platform's system face; no web font is linked.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css-grid; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.92:1; ink on surface 18.42:1; muted on paper 5.11:1; link on paper 4.66:1; primary label on primary 4.70:1; focus ring on paper 4.31:1; control edge on paper 3.34:1. `--color-accent` on paper is 4.31:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Grid responsive (4→2→1 cols),
- [UUPM] Card spans varied,
- [UUPM] Rounded corners consistent,
- [UUPM] Shadows subtle,
- [UUPM] Content fits cards,
- [UUPM] Hover scale (1.02)
- [UUPM] Avoid it for: Dense data tables, text-heavy content, real-time monitoring.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Bento Box grid layout. Use: modular cards with varied sizes (1x1, 2x1, 2x2), Apple-style aesthetic, rounded corners (16-24px), soft shadows, clean hierarchy, asymmetric grid, neutral backgrounds (#F5F5F7), hover effects.
- [UUPM] CSS: display: grid, grid-template-columns: repeat(4, 1fr), grid-auto-rows: 200px, gap: 16px, border-radius: 24px, background: #FFFFFF, box-shadow: 0 4px 6px rgba(0,0,0,0.05)

## Choose when / avoid when
- Choose: Dashboards, product pages, portfolios, Apple-style marketing, feature showcases, SaaS.
- Avoid: Dense data tables, text-heavy content, real-time monitoring.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html

<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Bento Box Grid</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
