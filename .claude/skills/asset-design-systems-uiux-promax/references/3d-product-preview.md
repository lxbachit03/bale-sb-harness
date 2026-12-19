# 3D Product Preview (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 64 (`3d-product-preview`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #41 (CSV row 64) · General · status `active` · era 2025+ E-commerce 3D · complexity High. Aliases: none. [UUPM]
- Keywords: 360 product view, rotatable, zoomable, touch-to-spin, AR preview, product configurator, interactive 3D model. [UUPM]
- Effects and motion: Drag-to-rotate, pinch-to-zoom, spin animation, AR placement, material switching, smooth orbit controls. [UUPM]
- Best for: E-commerce, furniture, fashion, automotive, electronics, jewelry, product configurators. [UUPM]
- Not for: Content-heavy sites, blogs, dashboards, low-bandwidth, accessibility-critical. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F1F1F1; --color-ink: #141414; --color-muted: #6C6C6C;
  --color-rule: #D4D4D4; --color-edge: #8B8B8B;
  --color-accent: #3B82F6; --color-link: #2B72E5; --color-focus: #3B82F6;
  --color-primary: #3B82F6; --color-on-primary: #0B0B0B;
  --font-display: "Space Grotesk", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `future`.
- Source colours [UUPM]: primary Product-dependent, neutral backgrounds: Soft Grey #E8E8E8, Pure White #FFFFFF; secondary Shadow gradients, reflection planes, environment lighting colors, accent highlights.
- Source variables [UUPM]: `--canvas-bg: #F5F5F5, --hotspot-color: #3B82F6, --loading-spinner: primary, --rotation-speed: 0.5, --zoom-min: 0.5, --zoom-max: 2`.
- Fonts [DERIVED]: Inter, Space Grotesk, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode conditional, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile conditional; performance `cost:high|drivers:animation,large-images`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: threejs, model-viewer, spline; conversion ✓ Very High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 18.42:1; ink on surface 16.31:1; muted on paper 5.25:1; link on paper 4.52:1; primary label on primary 5.35:1; focus ring on paper 3.68:1; control edge on paper 3.41:1. `--color-accent` on paper is 3.68:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] 3D model loads fast,
- [UUPM] Rotation smooth,
- [UUPM] Zoom works (pinch/scroll),
- [UUPM] AR button functional,
- [UUPM] Colors switchable,
- [UUPM] Mobile touch works
- [UUPM] Avoid it for: Content-heavy sites, blogs, dashboards, low-bandwidth, accessibility-critical.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a 3D product preview interface. Use: 360° rotation, drag-to-spin, pinch-to-zoom, AR preview button, material/color switcher, hotspot annotations, orbit controls, product configurator, smooth rendering.
- [UUPM] CSS: Three.js or model-viewer, OrbitControls, touch events for rotation, WebXR for AR, canvas with WebGL, loading placeholder, LOD for performance, environment lighting

## Choose when / avoid when
- Choose: E-commerce, furniture, fashion, automotive, electronics, jewelry, product configurators.
- Avoid: Content-heavy sites, blogs, dashboards, low-bandwidth, accessibility-critical.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">3D Product Preview</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
