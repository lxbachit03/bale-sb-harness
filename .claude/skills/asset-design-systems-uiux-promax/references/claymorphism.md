# Claymorphism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 9 (`claymorphism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #9 (CSV row 9) · General · status `active` · era 2020s Modern · complexity Medium. Aliases: Claymorphism (for patients). [UUPM]
- Keywords: Soft 3D, chunky, playful, toy-like, bubbly, thick borders (3-4px), double shadows, rounded (16-24px). [UUPM]
- Effects and motion: Inner+outer shadows (subtle, no hard lines), soft press (200ms ease-out), fluffy elements, smooth transitions. [UUPM]
- Best for: Educational apps, children's apps, SaaS platforms, creative tools, fun-focused, onboarding, casual games. [UUPM]
- Not for: Formal corporate, professional services, data-critical, serious/medical, legal apps, finance. [UUPM]
- Variants: [Claymorphism (Mobile)](claymorphism-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #E6E6FA; --color-surface: #DADAED; --color-ink: #141414; --color-muted: #63636A;
  --color-rule: #C0C0D0; --color-edge: #7E7F88;
  --color-accent: #FDBCB4; --color-link: #915852; --color-focus: #B1756E;
  --color-primary: #FDBCB4; --color-on-primary: #0B0B0B;
  --font-display: "Nunito", system-ui, sans-serif; --font-body: "Nunito", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 20px; --radius-control: 16px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `clay`; type family: `playful`.
- Source colours [UUPM]: primary Pastel: Soft Peach #FDBCB4, Baby Blue #ADD8E6, Mint #98FF98, Lilac #E6E6FA, light BG; secondary Soft gradients (pastel-to-pastel), light/dark variations (20-30%), gradient subtle.
- Source variables [UUPM]: `--border-radius: 20px, --border-width: 3-4px, --shadow-inner: inset -2px -2px 8px, --shadow-outer: 4px 4px 8px, --color-palette: pastels, --animation: bounce`.
- Fonts [DERIVED]: Nunito, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css-in-js; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border-radius: var(--radius-card); box-shadow: 0 14px 28px -12px color-mix(in oklab, var(--color-ink) 30%, transparent), inset 0 -6px 0 color-mix(in oklab, var(--color-ink) 8%, transparent), inset 0 4px 0 color-mix(in oklab, white 55%, transparent); }
.btn { box-shadow: inset 0 -4px 0 color-mix(in oklab, black 18%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 14.97:1; ink on surface 13.36:1; muted on paper 4.84:1; link on paper 4.58:1; primary label on primary 12.21:1; focus ring on paper 3.03:1; control edge on paper 3.23:1. `--color-accent` on paper is 1.31:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Border-radius 16-24px,
- [UUPM] Thick borders 3-4px,
- [UUPM] Double shadows (inner+outer),
- [UUPM] Pastel colors used,
- [UUPM] Soft bounce animations,
- [UUPM] Playful interactions
- [UUPM] Avoid it for: Formal corporate, professional services, data-critical, serious/medical, legal apps, finance.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a playful, toy-like interface with soft 3D, chunky elements, bubbly aesthetic, rounded edges (16-24px), thick borders (3-4px), double shadows (inner + outer), pastel colors, smooth animations. Perfect for children's apps and creative tools.
- [UUPM] CSS: border-radius: 16-24px, border: 3-4px solid, box-shadow: inset -2px -2px 8px, 4px 4px 8px, background: pastel-gradient, animation: soft bounce (cubic-bezier 0.34, 1.56)

## Choose when / avoid when
- Choose: Educational apps, children's apps, SaaS platforms, creative tools, fun-focused, onboarding, casual games.
- Avoid: Formal corporate, professional services, data-critical, serious/medical, legal apps, finance.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Claymorphism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
