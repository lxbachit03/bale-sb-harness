# Biomimetic / Organic 2.0 (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 58 (`biomimetic-organic-2-0`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #35 (CSV row 58) · General · status `active` · era 2024+ Generative · complexity High. Aliases: Biomimetic/Organic 2.0. [UUPM]
- Keywords: Nature-inspired, cellular, fluid, breathing, generative, algorithms, life-like. [UUPM]
- Effects and motion: Breathing animations, fluid morphing, generative growth, physics-based movement. [UUPM]
- Best for: Sustainability tech, biotech, advanced health, meditation, generative art platforms. [UUPM]
- Not for: Standard SaaS, data grids, strict corporate, accounting. [UUPM]

## Tokens

```css
:root {
  --color-paper: #001E3C; --color-surface: #002845; --color-ink: #00FFFF; --color-muted: #43BCCB;
  --color-rule: #003D58; --color-edge: #007B8F;
  --color-accent: #00FF41; --color-link: #00FF41; --color-focus: #00FF41;
  --color-primary: #00FF41; --color-on-primary: #0B0B0B;
  --font-display: "Fraunces", Georgia, serif; --font-body: "Be Vietnam Pro", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 20px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
  --blur: 20px;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glass`; type family: `organic`.
- Source colours [UUPM]: primary Cellular Pink #FF9999, Chlorophyll Green #00FF41, Bioluminescent Blue; secondary Deep Ocean #001E3C, Coral #FF7F50, Organic gradients.
- Source variables [UUPM]: `--cellular-pink: #FF9999, --chlorophyll: #00FF41, --bioluminescent: #00FFFF, --breathing-duration: 4s, --morph-ease: cubic-bezier(0.4, 0, 0.2, 1), --organic-blur: 20px`.
- Fonts [DERIVED]: Be Vietnam Pro, Fraunces, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the dark one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: canvas, webgl; conversion ✓ High. [UUPM]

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
.stage { background: radial-gradient(60% 70% at 15% 20%, color-mix(in oklab, var(--color-accent) 55%, transparent), transparent 70%), radial-gradient(50% 60% at 90% 80%, color-mix(in oklab, var(--color-link) 45%, transparent), transparent 70%), var(--color-paper); }
.surface { background: color-mix(in oklab, var(--color-paper) 62%, transparent); border: 1px solid color-mix(in oklab, var(--color-ink) 14%, transparent); border-radius: var(--radius-card); backdrop-filter: blur(var(--blur)) saturate(140%); -webkit-backdrop-filter: blur(var(--blur)) saturate(140%); box-shadow: var(--shadow-card); }
@supports not (backdrop-filter: blur(1px)) { .surface { background: var(--color-surface); } }
@media (prefers-reduced-transparency: reduce) { .surface { background: var(--color-surface); backdrop-filter: none; } }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on glass over the accent glow 8.17:1; muted on glass over the accent glow 4.54:1; ink on paper 13.39:1; ink on surface 12.05:1; muted on paper 7.43:1; link on paper 12.29:1; primary label on primary 14.42:1; focus ring on paper 12.29:1; control edge on paper 3.38:1. `--color-accent` on paper is 12.29:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Organic shapes present,
- [UUPM] Animations feel alive,
- [UUPM] Generative elements,
- [UUPM] Performance monitored,
- [UUPM] Mobile fallback,
- [UUPM] Accessibility alt content
- [UUPM] Avoid it for: Standard SaaS, data grids, strict corporate, accounting.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a biomimetic organic interface. Use: cellular/fluid shapes, breathing animations, generative patterns, bioluminescent colors, physics-based movement, nature algorithms, life-like elements, flowing gradients.
- [UUPM] CSS: SVG morphing (SMIL or GSAP), canvas for generative, animation: breathing (scale pulse), filter: blur for organic, clip-path for cellular, WebGL for advanced, physics libraries

## Choose when / avoid when
- Choose: Sustainability tech, biotech, advanced health, meditation, generative art platforms.
- Avoid: Standard SaaS, data grids, strict corporate, accounting.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Biomimetic / Organic 2.0</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
