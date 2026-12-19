# Vibrant & Block-based (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 6 (`vibrant-and-block-based`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #6 (CSV row 6) · General · status `active` · era 2020s Modern · complexity Medium. Aliases: Vibrant & Block. [UUPM]
- Keywords: Bold, energetic, playful, block layout, geometric shapes, high color contrast, duotone, modern, energetic. [UUPM]
- Effects and motion: Large sections (48px+ gaps), animated patterns, bold hover (color shift), scroll-snap, large type (32px+), 200-300ms. [UUPM]
- Best for: Startups, creative agencies, gaming, social media, youth-focused, entertainment, consumer. [UUPM]
- Not for: Financial institutions, healthcare, formal business, government, conservative, elderly. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F1F1F1; --color-ink: #141414; --color-muted: #6C6C6C;
  --color-rule: #D4D4D4; --color-edge: #8B8B8B;
  --color-accent: #BF00FF; --color-link: #BF00FF; --color-focus: #BF00FF;
  --color-primary: #BF00FF; --color-on-primary: #FFFFFF;
  --font-display: "Nunito", system-ui, sans-serif; --font-body: "Nunito", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `playful`.
- Source colours [UUPM]: primary Neon Green #39FF14, Electric Purple #BF00FF, Vivid Pink #FF1493, Bright Cyan #00FFFF, Sunburst #FFAA00; secondary Complementary: Orange #FF7F00, Shocking Pink #FF006E, Lime #CCFF00, triadic schemes.
- Source variables [UUPM]: `--block-gap: 48px, --typography-size: 32px+, --color-palette: 4-6 vibrant colors, --animation: continuous pattern, --contrast-ratio: 7:1+`.
- Fonts [DERIVED]: Nunito, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, chakra, styled-components; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 18.42:1; ink on surface 16.31:1; muted on paper 5.25:1; link on paper 4.51:1; primary label on primary 4.51:1; focus ring on paper 4.51:1; control edge on paper 3.41:1. `--color-accent` on paper is 4.51:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Block layout with 48px+ gaps,
- [UUPM] Large typography 32px+,
- [UUPM] 4-6 vibrant colors max,
- [UUPM] Animated patterns active,
- [UUPM] Scroll-snap enabled,
- [UUPM] High contrast verified (7:1+)
- [UUPM] Avoid it for: Financial institutions, healthcare, formal business, government, conservative, elderly.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an energetic, vibrant interface with bold block layouts, geometric shapes, high color contrast, large typography (32px+), animated background patterns, duotone effects. Perfect for startups and youth-focused apps. Use 4-6 contrasting colors from complementary/triadic schemes.
- [UUPM] CSS: display: flex/grid with large gaps (48px+), font-size: 32px+, background: animated patterns (CSS), color: neon/vibrant colors, animation: continuous pattern movement

## Choose when / avoid when
- Choose: Startups, creative agencies, gaming, social media, youth-focused, entertainment, consumer.
- Avoid: Financial institutions, healthcare, formal business, government, conservative, elderly.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Vibrant &amp; Block-based</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
