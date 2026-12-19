# Nature Distilled (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 61 (`nature-distilled`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #38 (CSV row 61) · General · status `active` · era 2025+ Handmade Warmth · complexity Low. Aliases: none. [UUPM]
- Keywords: Muted earthy, skin tones, wood, soil, sand, terracotta, warmth, organic materials, handmade warmth. [UUPM]
- Effects and motion: Subtle parallax, natural easing (ease-out), texture overlays, grain effects, soft shadows. [UUPM]
- Best for: Wellness brands, sustainable products, artisan goods, organic food, spa/beauty, home decor. [UUPM]
- Not for: Tech startups, gaming, nightlife, corporate finance, high-energy brands. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F0E1; --color-surface: #E8E3D5; --color-ink: #141414; --color-muted: #686761;
  --color-rule: #CCC8BC; --color-edge: #86837C;
  --color-accent: #B5651D; --color-link: #A55600; --color-focus: #B5651D;
  --color-primary: #B5651D; --color-on-primary: #0B0B0B;
  --font-display: "Fraunces", Georgia, serif; --font-body: "Be Vietnam Pro", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `organic`.
- Source colours [UUPM]: primary Terracotta #C67B5C, Sand Beige #D4C4A8, Warm Clay #B5651D, Soft Cream #F5F0E1; secondary Earth Brown #8B4513, Olive Green #6B7B3C, Warm Stone #9C8B7A, muted gradients.
- Source variables [UUPM]: `--terracotta: #C67B5C, --sand-beige: #D4C4A8, --warm-clay: #B5651D, --soft-cream: #F5F0E1, --olive-green: #6B7B3C, --grain-opacity: 0.1`.
- Fonts [DERIVED]: Be Vietnam Pro, Fraunces, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.17:1; ink on surface 14.37:1; muted on paper 4.98:1; link on paper 4.69:1; primary label on primary 4.54:1; focus ring on paper 3.81:1; control edge on paper 3.32:1. `--color-accent` on paper is 3.81:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Earth tones dominant,
- [UUPM] Warm feel achieved,
- [UUPM] Textures subtle,
- [UUPM] Handmade quality,
- [UUPM] Sustainable messaging,
- [UUPM] Calming aesthetic
- [UUPM] Avoid it for: Tech startups, gaming, nightlife, corporate finance, high-energy brands.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with nature distilled aesthetic. Use: muted earthy colors (terracotta, sand, olive), organic materials feel, warm tones, handmade warmth, natural textures, artisan quality, sustainable vibe, soft gradients.
- [UUPM] CSS: background: warm earth tones, color: #C67B5C #D4C4A8 #6B7B3C, border-radius: organic (varied), box-shadow: soft natural, texture overlays (grain), font: humanist sans-serif

## Choose when / avoid when
- Choose: Wellness brands, sustainable products, artisan goods, organic food, spa/beauty, home decor.
- Avoid: Tech startups, gaming, nightlife, corporate finance, high-energy brands.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Nature Distilled</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
