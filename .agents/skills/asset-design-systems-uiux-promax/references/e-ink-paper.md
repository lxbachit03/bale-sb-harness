# E-Ink / Paper (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 56 (`e-ink-paper`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #33 (CSV row 56) · General · status `active` · era 2020s Digital Well-being · complexity Low. Aliases: E-Ink Paper, E-Ink/Paper. [UUPM]
- Keywords: Paper-like, matte, high contrast, texture, reading, calm, slow tech, monochrome. [UUPM]
- Effects and motion: No motion blur, distinct page turns, grain/noise texture, sharp transitions (no fade). [UUPM]
- Best for: Reading apps, digital newspapers, minimal journals, distraction-free writing, slow-living brands. [UUPM]
- Not for: Gaming, video platforms, high-energy marketing, dark mode dependent apps. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FDFBF7; --color-surface: #F0EEEA; --color-ink: #1A1A1A; --color-muted: #706F6D;
  --color-rule: #D4D2CF; --color-edge: #8D8C8A;
  --color-accent: #4A4A4A; --color-link: #4A4A4A; --color-focus: #4A4A4A;
  --color-primary: #4A4A4A; --color-on-primary: #FFFFFF;
  --font-display: "Playfair Display", Georgia, serif; --font-body: "Noto Serif", Georgia, serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 2px; --radius-control: 2px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `editorial`.
- Source colours [UUPM]: primary Off-White #FDFBF7, Paper White #F5F5F5, Ink Black #1A1A1A; secondary Pencil Grey #4A4A4A, Highlighter Yellow #FFFF00 (accent).
- Source variables [UUPM]: `--paper-bg: #FDFBF7, --ink-color: #1A1A1A, --pencil-grey: #4A4A4A, --border-color: #E0E0E0, --font-reading: Georgia, --transition: none`.
- Fonts [DERIVED]: Noto Serif, Playfair Display, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode not-recommended, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: tailwind, css; conversion ✓ Medium. [UUPM]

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
.btn, .btn:hover, .btn:active { transition: none; transform: none; }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.84:1; ink on surface 15.02:1; muted on paper 4.86:1; link on paper 8.57:1; primary label on primary 8.86:1; focus ring on paper 8.57:1; control edge on paper 3.25:1. `--color-accent` on paper is 8.57:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Paper background color,
- [UUPM] High contrast text,
- [UUPM] No animations,
- [UUPM] Reading optimized,
- [UUPM] Distraction-free,
- [UUPM] Print-friendly
- [UUPM] Avoid it for: Gaming, video platforms, high-energy marketing, dark mode dependent apps.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an e-ink/paper style interface. Use: high contrast black on off-white, paper texture, no animations (instant transitions), reading-focused, minimal UI chrome, distraction-free, calm aesthetic, monochrome.
- [UUPM] CSS: background: #FDFBF7 (paper white), color: #1A1A1A, transition: none, font-family: serif for reading, no gradients, border: 1px solid #E0E0E0, texture overlay (noise)

## Choose when / avoid when
- Choose: Reading apps, digital newspapers, minimal journals, distraction-free writing, slow-living brands.
- Avoid: Gaming, video platforms, high-energy marketing, dark mode dependent apps.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">E-Ink / Paper</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
