# Minimalism & Swiss Style (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 1 (`minimalism-and-swiss-style`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #1 (CSV row 1) · General · status `active` · era 1950s Swiss · complexity Low. Aliases: Minimal, Minimalism, Minimalism (Frame). [UUPM]
- Keywords: Clean, simple, spacious, functional, white space, high contrast, geometric, sans-serif, grid-based, essential. [UUPM]
- Effects and motion: Subtle hover (200-250ms), smooth transitions, sharp shadows if any, clear type hierarchy, fast loading. [UUPM]
- Best for: Enterprise apps, dashboards, documentation sites, SaaS platforms, professional tools. [UUPM]
- Not for: Creative portfolios, entertainment, playful brands, artistic experiments. [UUPM]
- Variants: [Swiss Modernism 2.0](swiss-modernism-2-0.md), [Minimalist Monochrome](minimalist-monochrome.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #B38B6D; --color-link: #946D50; --color-focus: #B38B6D;
  --color-primary: #B38B6D; --color-on-primary: #0B0B0B;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `swiss`.
- Source colours [UUPM]: primary Monochromatic, Black #000000, White #FFFFFF; secondary Neutral (Beige #F5F1E8, Grey #808080, Taupe #B38B6D), Primary accent.
- Source variables [UUPM]: `--spacing: 2rem, --border-radius: 0px, --font-weight: 400-700, --shadow: none, --accent-color: single primary only`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, bootstrap, mui; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 4.60:1; primary label on primary 6.40:1; focus ring on paper 3.07:1; control edge on paper 4.88:1. `--color-accent` on paper is 3.07:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Grid-based layout 12-16 columns,
- [UUPM] Typography hierarchy clear,
- [UUPM] No unnecessary decorations,
- [UUPM] text contrast measured against the chosen project target,
- [UUPM] Mobile responsive grid
- [UUPM] Avoid it for: Creative portfolios, entertainment, playful brands, artistic experiments.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a minimalist landing page. Use: white space, geometric layouts, sans-serif fonts, high contrast, grid-based structure, essential elements only. Avoid shadows and gradients. Focus on clarity and functionality.
- [UUPM] CSS: display: grid, gap: 2rem, font-family: sans-serif, color: #000 or #FFF, max-width: 1200px, clean borders, no box-shadow unless necessary

## Choose when / avoid when
- Choose: Enterprise apps, dashboards, documentation sites, SaaS platforms, professional tools.
- Avoid: Creative portfolios, entertainment, playful brands, artistic experiments.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Minimalism &amp; Swiss Style</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
