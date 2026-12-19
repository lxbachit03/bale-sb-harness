# Flat Design (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 12 (`flat-design`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #12 (CSV row 12) · General · status `active` · era 2010s Modern · complexity Low. Aliases: none. [UUPM]
- Keywords: 2D, minimalist, bold colors, no shadows, clean lines, simple shapes, typography-focused, modern, icon-heavy. [UUPM]
- Effects and motion: No gradients/shadows, simple hover (color/opacity shift), fast loading, clean transitions (150-200ms ease), minimal icons. [UUPM]
- Best for: Web apps, mobile apps, cross-platform, startup MVPs, user-friendly, SaaS, dashboards, corporate. [UUPM]
- Not for: Complex 3D, premium/luxury, artistic portfolios, immersive experiences, high-detail. [UUPM]
- Variants: [Flat Design Mobile (Touch-First)](flat-design-mobile-touch-first.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F2F3F4; --color-ink: #1F2933; --color-muted: #6E757C;
  --color-rule: #D7D9DB; --color-edge: #8F949A;
  --color-accent: #E74C3C; --color-link: #D53A2C; --color-focus: #E74C3C;
  --color-primary: #E74C3C; --color-on-primary: #0B0B0B;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 2px; --radius-control: 2px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `swiss`.
- Source colours [UUPM]: primary Solid bright: Red, Orange, Blue, Green, limited palette (4-6 max); secondary Complementary colors, muted secondaries, high saturation, clean accents.
- Source variables [UUPM]: `--shadow: none, --color-palette: 4-6 solid, --border-radius: 2px, --gradient: none, --icons: simplified SVG, --animation: minimal 150-200ms`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, bootstrap, mui; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 14.76:1; ink on surface 13.28:1; muted on paper 4.67:1; link on paper 4.70:1; primary label on primary 5.15:1; focus ring on paper 3.82:1; control edge on paper 3.06:1. `--color-accent` on paper is 3.82:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] No shadows/gradients,
- [UUPM] 4-6 solid colors max,
- [UUPM] Clean lines consistent,
- [UUPM] Simple shapes used,
- [UUPM] Icon-heavy layout,
- [UUPM] High saturation colors,
- [UUPM] Fast loading verified
- [UUPM] Avoid it for: Complex 3D, premium/luxury, artistic portfolios, immersive experiences, high-detail.

## Prompt and CSS keywords
- [UUPM] Prompt: Create a flat, 2D interface with bold colors, no shadows/gradients, clean lines, simple geometric shapes, icon-heavy, typography-focused, minimal ornamentation. Use 4-6 solid, bright colors in a limited palette with high saturation.
- [UUPM] CSS: box-shadow: none, background: solid color, border-radius: 0-4px, color: solid (no gradients), fill: solid, stroke: 1-2px, font: bold sans-serif, icons: simplified SVG

## Choose when / avoid when
- Choose: Web apps, mobile apps, cross-platform, startup MVPs, user-friendly, SaaS, dashboards, corporate.
- Avoid: Complex 3D, premium/luxury, artistic portfolios, immersive experiences, high-detail.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Flat Design</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
