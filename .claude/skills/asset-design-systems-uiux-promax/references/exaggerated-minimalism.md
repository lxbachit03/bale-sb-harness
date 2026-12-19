# Exaggerated Minimalism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 47 (`exaggerated-minimalism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #27 (CSV row 47) · General · status `active` · era 2020s Modern · complexity Low. Aliases: none. [UUPM]
- Keywords: Bold minimalism, oversized typography, high contrast, negative space, loud minimal, statement design. [UUPM]
- Effects and motion: font-size: clamp(3rem 10vw 12rem), font-weight: 900, letter-spacing: -0.05em, massive whitespace. [UUPM]
- Best for: Fashion, architecture, portfolios, agency landing pages, luxury brands, editorial. [UUPM]
- Not for: E-commerce catalogs, dashboards, forms, data-heavy, elderly users, complex apps. [UUPM]
- Variants: [Bold Typography (Mobile Poster)](bold-typography-mobile-poster.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #FF3B30; --color-link: #E91C18; --color-focus: #FF3B30;
  --color-primary: #FF3B30; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 2px; --radius-control: 2px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `brutal`.
- Source colours [UUPM]: primary #000000 (Black), #FFFFFF (White), single vibrant accent only; secondary Minimal - single accent color, no secondary colors, extreme restraint.
- Source variables [UUPM]: `--type-giant: clamp(3rem, 10vw, 12rem), --type-weight: 900, --spacing-huge: 8rem, --color-primary: #000000, --color-bg: #FFFFFF, --accent: single color only`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, custom; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 4.52:1; primary label on primary 5.55:1; focus ring on paper 3.55:1; control edge on paper 4.88:1. `--color-accent` on paper is 3.55:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Typography oversized,
- [UUPM] White space extreme,
- [UUPM] Black/white dominant,
- [UUPM] Single accent only,
- [UUPM] Elements minimal,
- [UUPM] Statement clear
- [UUPM] Avoid it for: E-commerce catalogs, dashboards, forms, data-heavy, elderly users, complex apps.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with exaggerated minimalism. Use: oversized typography (clamp 3rem-12rem), extreme negative space, black/white primary, single accent color only, bold statements, minimal elements, dramatic contrast.
- [UUPM] CSS: font-size: clamp(3rem, 10vw, 12rem), font-weight: 900, letter-spacing: -0.05em, color: #000 or #FFF, padding: 8rem+, single accent, no decorations

## Choose when / avoid when
- Choose: Fashion, architecture, portfolios, agency landing pages, luxury brands, editorial.
- Avoid: E-commerce catalogs, dashboards, forms, data-heavy, elderly users, complex apps.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Exaggerated Minimalism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
