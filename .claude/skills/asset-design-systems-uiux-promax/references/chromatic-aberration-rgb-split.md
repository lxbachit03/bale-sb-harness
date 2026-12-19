# Chromatic Aberration / RGB Split (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 67 (`chromatic-aberration-rgb-split`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #47 (CSV row 67) · General · status `supplemental` · era 2020s Retro-Tech · complexity Medium. Aliases: none. [UUPM]
- Keywords: RGB split, color fringing, glitch, retro tech, VHS, analog error, distortion, lens effect. [UUPM]
- Effects and motion: RGB offset animation, glitch timing, scan line movement, noise flicker, distortion on hover. [UUPM]
- Best for: Music platforms, gaming, tech brands, creative portfolios, nightlife, entertainment, video platforms. [UUPM]
- Not for: Corporate, healthcare, finance, accessibility-critical, elderly users. [UUPM]
- Variant of [Retro-Futurism](retro-futurism.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #000000; --color-surface: #0D0D0D; --color-ink: #00FF00; --color-muted: #20891C;
  --color-rule: #000D00; --color-edge: #1F691C;
  --color-accent: #FF0000; --color-link: #FF0000; --color-focus: #FF0000;
  --color-primary: #FF0000; --color-on-primary: #0B0B0B;
  --font-display: "Space Grotesk", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glow`; type family: `future`.
- Source colours [UUPM]: primary Offset RGB: Red #FF0000, Green #00FF00, Blue #0000FF, Black #000000; secondary Neon accents, scan lines, noise overlays, error colors.
- Source variables [UUPM]: `--rgb-offset: 2px, --red-channel: #FF0000, --green-channel: #00FF00, --blue-channel: #0000FF, --glitch-duration: 0.3s, --scanline-opacity: 0.1`.
- Fonts [DERIVED]: Inter, Space Grotesk, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode dark; this token block is the dark one. [UUPM]
- Mobile conditional; performance `cost:low|drivers:none`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: custom, gsap; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border: 1px solid color-mix(in oklab, var(--color-accent) 45%, transparent); border-radius: var(--radius-card); box-shadow: 0 0 0 1px color-mix(in oklab, var(--color-accent) 20%, transparent), 0 0 24px -6px color-mix(in oklab, var(--color-accent) 55%, transparent); }
.glow { text-shadow: 0 0 12px color-mix(in oklab, var(--color-accent) 70%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.30:1; ink on surface 14.16:1; muted on paper 4.66:1; link on paper 5.25:1; primary label on primary 4.92:1; focus ring on paper 5.25:1; control edge on paper 3.10:1. `--color-accent` on paper is 5.25:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] RGB split visible,
- [UUPM] Glitch effect controlled,
- [UUPM] Scan lines subtle,
- [UUPM] Performance ok,
- [UUPM] Readability maintained,
- [UUPM] Reduced motion option
- [UUPM] Avoid it for: Corporate, healthcare, finance, accessibility-critical, elderly users.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with chromatic aberration RGB split effect. Use: color channel offset (R/G/B), glitch aesthetic, retro tech feel, VHS error look, lens distortion, scan lines, noise overlay, analog imperfection.
- [UUPM] CSS: filter: drop-shadow with offset colors, text-shadow: RGB offset (-2px 0 red, 2px 0 cyan), animation: glitch (random offset), ::before for scanlines, mix-blend-mode: screen for overlays

## Choose when / avoid when
- Choose: Music platforms, gaming, tech brands, creative portfolios, nightlife, entertainment, video platforms.
- Avoid: Corporate, healthcare, finance, accessibility-critical, elderly users.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Chromatic Aberration / RGB Split</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
