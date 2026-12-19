# Memphis Design (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 44 (`memphis-design`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #25 (CSV row 44) · General · status `active` · era 1980s Postmodern · complexity Medium. Aliases: none. [UUPM]
- Keywords: 80s, geometric, playful, postmodern, shapes, patterns, squiggles, triangles, neon, abstract, bold. [UUPM]
- Effects and motion: transform: rotate(), clip-path: polygon(), mix-blend-mode, repeating patterns, bold shapes. [UUPM]
- Best for: Creative agencies, music sites, youth brands, event promotion, artistic portfolios, entertainment. [UUPM]
- Not for: Corporate finance, healthcare, legal, elderly users, conservative brands. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAF7; --color-surface: #EDEDEA; --color-ink: #141414; --color-muted: #6A6A69;
  --color-rule: #D0D0CE; --color-edge: #888887;
  --color-accent: #FF71CE; --color-link: #C33898; --color-focus: #E65AB7;
  --color-primary: #FF71CE; --color-on-primary: #0B0B0B;
  --font-display: "Nunito", system-ui, sans-serif; --font-body: "Nunito", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `brutal`; type family: `playful`.
- Source colours [UUPM]: primary #FF71CE (Hot Pink), #FFCE5C (Yellow), #86CCCA (Teal), #6A7BB4 (Blue Purple); secondary Complementary geometric colors, pattern fills, contrasting accent shapes.
- Source variables [UUPM]: `--memphis-pink: #FF71CE, --memphis-yellow: #FFCE5C, --memphis-teal: #86CCCA, --memphis-purple: #6A7BB4, --pattern-size: 20px, --shape-rotation: 15deg`.
- Fonts [DERIVED]: Nunito, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.62:1; ink on surface 15.71:1; muted on paper 5.18:1; link on paper 4.63:1; primary label on primary 7.97:1; focus ring on paper 3.08:1; control edge on paper 3.39:1. `--color-accent` on paper is 2.36:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Geometric shapes visible,
- [UUPM] Colors bold/clashing,
- [UUPM] Patterns present,
- [UUPM] Layout asymmetric,
- [UUPM] Playful decorations,
- [UUPM] 80s vibe achieved
- [UUPM] Avoid it for: Corporate finance, healthcare, legal, elderly users, conservative brands.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Memphis style interface. Use: bold geometric shapes (triangles, squiggles, circles), bright clashing colors, 80s postmodern aesthetic, playful patterns, dotted textures, asymmetric layouts, decorative elements.
- [UUPM] CSS: clip-path: polygon() for shapes, background: repeating patterns, transform: rotate() for tilted elements, mix-blend-mode for overlays, border: dashed/dotted patterns, bold sans-serif

## Choose when / avoid when
- Choose: Creative agencies, music sites, youth brands, event promotion, artistic portfolios, entertainment.
- Avoid: Corporate finance, healthcare, legal, elderly users, conservative brands.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Memphis Design</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
