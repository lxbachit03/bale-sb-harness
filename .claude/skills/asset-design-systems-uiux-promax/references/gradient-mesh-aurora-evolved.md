# Gradient Mesh / Aurora Evolved (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 65 (`gradient-mesh-aurora-evolved`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #46 (CSV row 65) · General · status `supplemental` · era 2025+ Gradient Evolution · complexity Medium. Aliases: none. [UUPM]
- Keywords: Complex gradients, mesh gradients, multi-color blend, aurora effect, flowing colors, iridescent, holographic, prismatic. [UUPM]
- Effects and motion: CSS mesh-gradient (experimental), SVG gradients, canvas gradients, smooth color morphing, flowing animation. [UUPM]
- Best for: Hero sections, backgrounds, creative brands, music platforms, fashion, lifestyle, premium products. [UUPM]
- Not for: Data interfaces, text-heavy content, accessibility-critical, conservative brands. [UUPM]
- Variant of [Aurora UI](aurora-ui.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F1F1F1; --color-ink: #141414; --color-muted: #666666;
  --color-rule: #D4D4D4; --color-edge: #8B8B8B;
  --color-accent: #FF00FF; --color-link: #D000D2; --color-focus: #FF00FF;
  --color-primary: #FF00FF; --color-on-primary: #0B0B0B;
  --font-display: "Space Grotesk", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 20px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
  --blur: 16px;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glass`; type family: `future`.
- Source colours [UUPM]: primary Multi-stop gradients: Cyan #00FFFF, Magenta #FF00FF, Yellow #FFFF00, Blue #0066FF, Green #00FF66; secondary Complementary mesh points, smooth color transitions, iridescent overlays, chromatic shifts.
- Source variables [UUPM]: `--mesh-color-1: #00FFFF, --mesh-color-2: #FF00FF, --mesh-color-3: #FFFF00, --mesh-color-4: #00FF66, --flow-duration: 10s, --shimmer-intensity: 0.3`.
- Fonts [DERIVED]: Inter, Space Grotesk, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: css, svg, canvas; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on glass over the accent glow 14.76:1; muted on glass over the accent glow 4.60:1; ink on paper 18.42:1; ink on surface 16.31:1; muted on paper 5.74:1; link on paper 4.55:1; primary label on primary 6.28:1; focus ring on paper 3.14:1; control edge on paper 3.41:1. `--color-accent` on paper is 3.14:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Mesh gradient visible,
- [UUPM] Colors flow smoothly,
- [UUPM] Aurora effect achieved,
- [UUPM] Performance acceptable,
- [UUPM] Text remains readable,
- [UUPM] Mobile renders ok
- [UUPM] Avoid it for: Data interfaces, text-heavy content, accessibility-critical, conservative brands.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with gradient mesh aurora effect. Use: multi-color mesh gradients, flowing color transitions, aurora/northern lights feel, iridescent overlays, holographic shimmer, prismatic effects, smooth color morphing.
- [UUPM] CSS: background: conic-gradient or mesh (SVG), animation: gradient flow (background-position), filter: hue-rotate for shimmer, mix-blend-mode: screen, canvas for complex mesh, multiple gradient layers

## Choose when / avoid when
- Choose: Hero sections, backgrounds, creative brands, music platforms, fashion, lifestyle, premium products.
- Avoid: Data interfaces, text-heavy content, accessibility-critical, conservative brands.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Gradient Mesh / Aurora Evolved</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
