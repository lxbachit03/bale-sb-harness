# Parallax Storytelling (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 49 (`parallax-storytelling`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #29 (CSV row 49) · General · status `active` · era 2020s Modern · complexity High. Aliases: Parallax. [UUPM]
- Keywords: Scroll-driven, narrative, layered scrolling, immersive, progressive disclosure, cinematic, scroll-triggered. [UUPM]
- Effects and motion: transform: translateY(scroll), position: fixed/sticky, perspective: 1px, scroll-triggered animations. [UUPM]
- Best for: Brand storytelling, product launches, case studies, portfolios, annual reports, marketing campaigns. [UUPM]
- Not for: E-commerce, dashboards, mobile-first, SEO-critical, accessibility-required. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F6F1E9; --color-surface: #EAE5DD; --color-ink: #1E1B16; --color-muted: #706C66;
  --color-rule: #CFCAC3; --color-edge: #8C8881;
  --color-accent: #2F6B4F; --color-link: #2F6B4F; --color-focus: #2F6B4F;
  --color-primary: #2F6B4F; --color-on-primary: #FFFFFF;
  --font-display: "Playfair Display", Georgia, serif; --font-body: "Noto Serif", Georgia, serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `editorial`.
- Source colours [UUPM]: primary Story-dependent, often gradients and natural colors, section-specific palettes; secondary Section transition colors, depth layer colors, narrative mood colors.
- Source variables [UUPM]: `--parallax-speed-bg: 0.3, --parallax-speed-mid: 0.6, --parallax-speed-fg: 1, --section-height: 100vh, --transition-duration: 600ms, --perspective: 1px`.
- Fonts [DERIVED]: Noto Serif, Playfair Display, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile not-recommended; performance `cost:high|drivers:animation,large-images`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `caveats`. [UUPM]
- Frameworks: custom, locomotive-scroll; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 15.26:1; ink on surface 13.69:1; muted on paper 4.64:1; link on paper 5.60:1; primary label on primary 6.29:1; focus ring on paper 5.60:1; control edge on paper 3.14:1. `--color-accent` on paper is 5.60:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Layers parallax smoothly,
- [UUPM] Story flows naturally,
- [UUPM] Mobile alternative provided,
- [UUPM] Performance optimized,
- [UUPM] Skip option available,
- [UUPM] Reduced motion fallback
- [UUPM] Avoid it for: E-commerce, dashboards, mobile-first, SEO-critical, accessibility-required.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a parallax storytelling page. Use: scroll-driven narrative, layered backgrounds (3-5 layers), fixed/sticky sections, cinematic transitions, progressive disclosure, full-screen chapters, depth perception.
- [UUPM] CSS: position: fixed/sticky, transform: translateY(calc()), perspective: 1px, z-index layering, scroll-snap-type, Intersection Observer for triggers, will-change: transform

## Choose when / avoid when
- Choose: Brand storytelling, product launches, case studies, portfolios, annual reports, marketing campaigns.
- Avoid: E-commerce, dashboards, mobile-first, SEO-critical, accessibility-required.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Parallax Storytelling</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
