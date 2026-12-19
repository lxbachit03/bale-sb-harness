# Neubrutalism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 38 (`neubrutalism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #19 (CSV row 38) · General · status `active` · era 2020s Modern · complexity Low. Aliases: none. [UUPM]
- Keywords: Bold borders, black outlines, primary colors, thick shadows, no gradients, flat colors, 45° shadows, playful, Gen Z. [UUPM]
- Effects and motion: box-shadow: 4px 4px 0 #000, border: 3px solid #000, no gradients, sharp corners (0px), bold typography. [UUPM]
- Best for: Gen Z brands, startups, creative agencies, Figma-style apps, Notion-style interfaces, tech blogs. [UUPM]
- Not for: Luxury brands, finance, healthcare, conservative industries (too playful). [UUPM]
- Variants: [Neo Brutalism (Mobile)](neo-brutalism-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFEB3B; --color-surface: #EEDC36; --color-ink: #000000; --color-muted: #4D460B;
  --color-rule: #CABA2D; --color-edge: #716815;
  --color-accent: #FF5252; --color-link: #CC1527; --color-focus: #F04346;
  --color-primary: #FF5252; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `brutal`; type family: `brutal`.
- Source colours [UUPM]: primary #FFEB3B (Yellow), #FF5252 (Red), #2196F3 (Blue), #000000 (Black borders); secondary Limited accent colors, high contrast combinations, no gradients allowed.
- Source variables [UUPM]: `--border-width: 3px, --shadow-offset: 4px, --shadow-color: #000, --colors: high saturation, --font: bold sans`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, bootstrap; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border: 3px solid var(--color-ink); border-radius: var(--radius-card); box-shadow: 6px 6px 0 var(--color-ink); }
.btn { border: 3px solid var(--color-ink); box-shadow: 4px 4px 0 var(--color-ink); }
.btn:hover { transform: translate(-2px, -2px); box-shadow: 6px 6px 0 var(--color-ink); } .btn:active { transform: translate(2px, 2px); box-shadow: 2px 2px 0 var(--color-ink); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.20:1; ink on surface 14.93:1; muted on paper 7.83:1; link on paper 4.64:1; primary label on primary 6.17:1; focus ring on paper 3.07:1; control edge on paper 4.66:1. `--color-accent` on paper is 2.61:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Hard borders (2-4px),
- [UUPM] Hard offset shadows,
- [UUPM] High saturation colors,
- [UUPM] Bold typography,
- [UUPM] No blurs/gradients,
- [UUPM] Distinctive 'ugly-cute' look
- [UUPM] Avoid it for: Luxury brands, finance, healthcare, conservative industries (too playful).

## Prompt and CSS keywords
- [UUPM] Prompt: Design a neubrutalist interface. Use: high contrast, hard black borders (3px+), bright pop colors, no blur, sharp or slightly rounded corners, bold typography, hard shadows (offset 4px 4px), raw aesthetic but functional.
- [UUPM] CSS: border: 3px solid black, box-shadow: 5px 5px 0px black, colors: #FFDB58 #FF6B6B #4ECDC4, font-weight: 700, no gradients

## Choose when / avoid when
- Choose: Gen Z brands, startups, creative agencies, Figma-style apps, Notion-style interfaces, tech blogs.
- Avoid: Luxury brands, finance, healthcare, conservative industries (too playful).

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Neubrutalism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
