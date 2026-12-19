# Gen Z Chaos / Maximalism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 57 (`gen-z-chaos-maximalism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #34 (CSV row 57) · General · status `active` · era 2023+ Internet Core · complexity High. Aliases: Gen Z Chaos. [UUPM]
- Keywords: Chaos, clutter, stickers, raw, collage, mixed media, loud, internet culture, ironic. [UUPM]
- Effects and motion: Marquee scrolls, jitter, sticker layering, GIF overload, random placement, drag-and-drop. [UUPM]
- Best for: Gen Z lifestyle brands, music artists, creative portfolios, viral marketing, fashion. [UUPM]
- Not for: Corporate, government, healthcare, banking, serious tools. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFF00; --color-surface: #F1F212; --color-ink: #141414; --color-muted: #6C6C2A;
  --color-rule: #D4D422; --color-edge: #8B8B2C;
  --color-accent: #FF00FF; --color-link: #C500C8; --color-focus: #FB00FC;
  --color-primary: #FF00FF; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `brutal`; type family: `brutal`.
- Source colours [UUPM]: primary Clashing Brights: #FF00FF, #00FF00, #FFFF00, #0000FF; secondary Gradients, rainbow, glitch, noise, heavily saturated mix.
- Source variables [UUPM]: `--chaos-pink: #FF00FF, --chaos-green: #00FF00, --chaos-yellow: #FFFF00, --chaos-blue: #0000FF, --jitter-amount: 5deg, --saturate: 150%`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile conditional; performance `cost:high|drivers:animation,large-images`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: css-in-js; conversion ✓ High (Viral). [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.16:1; ink on surface 15.31:1; muted on paper 5.12:1; link on paper 4.65:1; primary label on primary 6.28:1; focus ring on paper 3.01:1; control edge on paper 3.36:1. `--color-accent` on paper is 2.92:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Colors clash intentionally,
- [UUPM] Stickers/overlays present,
- [UUPM] Layout chaotic but usable,
- [UUPM] GIFs optimized,
- [UUPM] Mobile scrollable,
- [UUPM] Performance acceptable
- [UUPM] Avoid it for: Corporate, government, healthcare, banking, serious tools.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Gen Z chaos maximalist interface. Use: clashing bright colors, sticker overlays, collage aesthetic, raw/unpolished feel, mixed media, ironic elements, loud typography, GIF-heavy, internet culture references.
- [UUPM] CSS: mix-blend-mode: multiply/screen, transform: rotate(random), animation: jitter, marquee text, position: absolute for scattered elements, filter: saturate(150%), z-index chaos

## Choose when / avoid when
- Choose: Gen Z lifestyle brands, music artists, creative portfolios, viral marketing, fashion.
- Avoid: Corporate, government, healthcare, banking, serious tools.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Gen Z Chaos / Maximalism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
