# Editorial Grid / Magazine (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 66 (`editorial-grid-magazine`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #42 (CSV row 66) · General · status `active` · era 2020s Editorial Digital · complexity Low. Aliases: Editorial Grid. [UUPM]
- Keywords: Magazine layout, asymmetric grid, editorial typography, pull quotes, drop caps, column layout, print-inspired. [UUPM]
- Effects and motion: Smooth scroll, reveal on scroll, parallax images, text animations, page-flip transitions. [UUPM]
- Best for: News sites, blogs, magazines, editorial content, long-form articles, journalism, publishing. [UUPM]
- Not for: Dashboards, apps, e-commerce catalogs, real-time data, short-form content. [UUPM]
- Variants: [Academia (Scholarly Mobile)](academia-scholarly-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #000000; --color-link: #000000; --color-focus: #000000;
  --color-primary: #000000; --color-on-primary: #FFFFFF;
  --font-display: "Playfair Display", Georgia, serif; --font-body: "Noto Serif", Georgia, serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `editorial`.
- Source colours [UUPM]: primary High contrast: Black #000000, White #FFFFFF, accent brand color; secondary Muted supporting, pull quote highlights, byline colors, section dividers.
- Source variables [UUPM]: `--grid-cols: asymmetric, --body-font: Georgia/Merriweather, --heading-font: bold sans, --drop-cap-size: 4em, --pull-quote-size: 1.5em, --column-gap: 2rem`.
- Fonts [DERIVED]: Noto Serif, Playfair Display, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `caveats`. [UUPM]
- Frameworks: css-grid, tailwind; conversion ✓ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 21.00:1; primary label on primary 21.00:1; focus ring on paper 21.00:1; control edge on paper 4.88:1. `--color-accent` on paper is 21.00:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Grid asymmetric,
- [UUPM] Typography editorial,
- [UUPM] Pull quotes styled,
- [UUPM] Drop caps present,
- [UUPM] Images large/impactful,
- [UUPM] Mobile reflows well
- [UUPM] Avoid it for: Dashboards, apps, e-commerce catalogs, real-time data, short-form content.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an editorial magazine layout. Use: asymmetric grid, pull quotes, drop caps, multi-column text, large imagery, bylines, section dividers, print-inspired typography, article hierarchy, white space balance.
- [UUPM] CSS: display: grid with named areas, column-count for text, ::first-letter for drop caps, blockquote styling, figure/figcaption, gap variations, font: serif for body, variable widths

## Choose when / avoid when
- Choose: News sites, blogs, magazines, editorial content, long-form articles, journalism, publishing.
- Avoid: Dashboards, apps, e-commerce catalogs, real-time data, short-form content.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Editorial Grid / Magazine</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
