# Organic Biophilic (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 42 (`organic-biophilic`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #23 (CSV row 42) · General · status `active` · era 2020s Sustainable · complexity Low. Aliases: none. [UUPM]
- Keywords: Nature, organic shapes, green, sustainable, rounded, flowing, wellness, earthy, natural textures. [UUPM]
- Effects and motion: Rounded corners (16-24px), organic curves (border-radius variations), natural shadows, flowing SVG shapes. [UUPM]
- Best for: Wellness apps, sustainability brands, eco products, health apps, meditation, organic food brands. [UUPM]
- Not for: Tech-focused products, gaming, industrial, urban brands. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F5DC; --color-surface: #E8E8D1; --color-ink: #141414; --color-muted: #68685F;
  --color-rule: #CCCCB8; --color-edge: #86867A;
  --color-accent: #228B22; --color-link: #0C7F10; --color-focus: #228B22;
  --color-primary: #0C7F10; --color-on-primary: #FFFFFF;
  --font-display: "Fraunces", Georgia, serif; --font-body: "Be Vietnam Pro", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 24px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `organic`.
- Source colours [UUPM]: primary #228B22 (Forest Green), #8B4513 (Earth Brown), #87CEEB (Sky Blue), #F5F5DC (Beige); secondary Natural gradients, earth tones, sky blues, organic textures, wood/stone colors.
- Source variables [UUPM]: `--forest-green: #228B22, --earth-brown: #8B4513, --sky-blue: #87CEEB, --cream-bg: #F5F5DC, --organic-radius: 24px, --shadow-soft: 0 8px 32px rgba(0,0,0,0.08)`.
- Fonts [DERIVED]: Be Vietnam Pro, Fraunces, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] no black or white label reaches 4.5:1 on the accent; the primary button uses --color-link as its fill.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.65:1; ink on surface 14.82:1; muted on paper 5.08:1; link on paper 4.68:1; primary label on primary 5.17:1; focus ring on paper 3.97:1; control edge on paper 3.33:1. `--color-accent` on paper is 3.97:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Earth tones dominant,
- [UUPM] Organic curves present,
- [UUPM] Natural textures subtle,
- [UUPM] Green accents,
- [UUPM] Rounded everywhere,
- [UUPM] Calming feel
- [UUPM] Avoid it for: Tech-focused products, gaming, industrial, urban brands.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a biophilic organic interface. Use: nature-inspired colors (greens, browns), organic curved shapes, rounded corners (16-24px), natural textures (wood, stone), flowing SVG elements, wellness aesthetic, earthy palette.
- [UUPM] CSS: border-radius: 16-24px (varied), background: earth tones, SVG organic shapes (blob), box-shadow: natural soft, color: #228B22 #8B4513 #87CEEB, texture overlays (subtle)

## Choose when / avoid when
- Choose: Wellness apps, sustainability brands, eco products, health apps, meditation, organic food brands.
- Avoid: Tech-focused products, gaming, industrial, urban brands.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Organic Biophilic</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
