# Pixel Art (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 52 (`pixel-art`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #31 (CSV row 52) · General · status `active` · era 1980s Arcade · complexity Medium. Aliases: none. [UUPM]
- Keywords: Retro, 8-bit, 16-bit, gaming, blocky, nostalgic, pixelated, arcade. [UUPM]
- Effects and motion: Frame-by-frame sprite animation, blinking cursor, instant transitions, marquee text. [UUPM]
- Best for: Indie games, retro tools, creative portfolios, nostalgia marketing, Web3/NFT. [UUPM]
- Not for: Professional corporate, modern SaaS, high-res photography sites. [UUPM]

## Tokens

```css
:root {
  --color-paper: #1D1D2B; --color-surface: #262634; --color-ink: #F4F4F4; --color-muted: #919299;
  --color-rule: #3A3A47; --color-edge: #75757F;
  --color-accent: #FFCC00; --color-link: #FFCC00; --color-focus: #FFCC00;
  --color-primary: #FFCC00; --color-on-primary: #0B0B0B;
  --font-display: "VT323", ui-monospace, monospace; --font-body: "JetBrains Mono", ui-monospace, monospace; --font-figures: var(--font-body);
  --display-weight: 400; --tracking-display: 0;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `pixel`; type family: `pixel`.
- Source colours [UUPM]: primary Primary colors (NES Palette), brights, limited palette; secondary Black outlines, shading via dithering or block colors.
- Source variables [UUPM]: `--pixel-size: 4px, --font: pixel font, --border-style: pixel-shadow, --anti-alias: none`.
- Fonts [DERIVED]: JetBrains Mono, VT323, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=VT323:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the dark one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: custom, canvas; conversion ◐ Medium. [UUPM]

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
.surface { background: var(--color-surface); border-radius: 0; box-shadow: 0 0 0 4px var(--color-ink), 4px 4px 0 4px var(--color-accent); image-rendering: pixelated; }
.btn { border-radius: 0; box-shadow: 0 0 0 3px var(--color-ink); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.12:1; ink on surface 13.55:1; muted on paper 5.37:1; link on paper 11.00:1; primary label on primary 13.02:1; focus ring on paper 11.00:1; control edge on paper 3.65:1. `--color-accent` on paper is 11.00:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Pixelated fonts loaded,
- [UUPM] Images sharp (no blur),
- [UUPM] CSS box-shadow for pixel borders,
- [UUPM] Retro palette,
- [UUPM] Blocky layout
- [UUPM] Avoid it for: Professional corporate, modern SaaS, high-res photography sites.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a pixel art inspired interface. Use: pixelated fonts, 8-bit or 16-bit aesthetic, sharp edges (image-rendering: pixelated), limited color palette, blocky UI elements, retro gaming feel.
- [UUPM] CSS: font-family: 'Press Start 2P', image-rendering: pixelated, box-shadow: 4px 0 0 #000 (pixel border), no anti-aliasing

## Choose when / avoid when
- Choose: Indie games, retro tools, creative portfolios, nostalgia marketing, Web3/NFT.
- Avoid: Professional corporate, modern SaaS, high-res photography sites.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=VT323:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Pixel Art</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
