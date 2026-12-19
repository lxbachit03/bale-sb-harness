# Anti-Polish / Raw Aesthetic (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 59 (`anti-polish-raw-aesthetic`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #36 (CSV row 59) · General · status `active` · era 2025+ Anti-Digital · complexity Low. Aliases: Anti-Polish Raw. [UUPM]
- Keywords: Hand-drawn, collage, scanned textures, unfinished, imperfect, authentic, human, sketch, raw marks, creative process. [UUPM]
- Effects and motion: No smooth transitions, hand-drawn animations, paper texture overlays, jitter effects, sketch reveal. [UUPM]
- Best for: Creative portfolios, artist sites, indie brands, handmade products, authentic storytelling, editorial. [UUPM]
- Not for: Corporate enterprise, fintech, healthcare, government, polished SaaS. [UUPM]
- Variants: [Sketch Hand-Drawn (Mobile)](sketch-hand-drawn-mobile.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAF8; --color-surface: #EDEDEB; --color-ink: #1A1A1A; --color-muted: #6F6F6E;
  --color-rule: #D2D2D0; --color-edge: #8C8C8B;
  --color-accent: #C4A77D; --color-link: #896E45; --color-focus: #A78B62;
  --color-primary: #C4A77D; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `brutal`; type family: `brutal`.
- Source colours [UUPM]: primary Paper White #FAFAF8, Pencil Grey #4A4A4A, Marker Black #1A1A1A, Kraft Brown #C4A77D; secondary Watercolor washes, pencil shading, ink splatters, tape textures, aged paper tones.
- Source variables [UUPM]: `--paper-bg: #FAFAF8, --pencil-color: #4A4A4A, --marker-black: #1A1A1A, --kraft-brown: #C4A77D, --sketch-rotation: random(-3deg, 3deg), --texture-opacity: 0.3`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: css, svg; conversion ✓ High. [UUPM]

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
.btn, .btn:hover, .btn:active { transition: none; transform: none; }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.65:1; ink on surface 14.85:1; muted on paper 4.81:1; link on paper 4.59:1; primary label on primary 8.60:1; focus ring on paper 3.09:1; control edge on paper 3.22:1. `--color-accent` on paper is 2.19:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Textures loaded,
- [UUPM] Hand-drawn elements present,
- [UUPM] Imperfections intentional,
- [UUPM] Authentic feel achieved,
- [UUPM] Performance ok with textures,
- [UUPM] Accessibility maintained
- [UUPM] Avoid it for: Corporate enterprise, fintech, healthcare, government, polished SaaS.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with anti-polish raw aesthetic. Use: hand-drawn elements, scanned textures, unfinished look, paper/pencil textures, collage style, authentic imperfection, sketch marks, tape/sticker overlays, human touch.
- [UUPM] CSS: background: url(paper-texture.png), filter: grayscale() contrast(), border: hand-drawn SVG, transform: rotate(small random), no smooth transitions, sketch-style fonts, opacity variations

## Choose when / avoid when
- Choose: Creative portfolios, artist sites, indie brands, handmade products, authentic storytelling, editorial.
- Avoid: Corporate enterprise, fintech, healthcare, government, polished SaaS.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Anti-Polish / Raw Aesthetic</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
