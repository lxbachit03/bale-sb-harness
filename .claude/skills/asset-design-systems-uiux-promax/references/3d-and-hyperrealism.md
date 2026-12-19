# 3D & Hyperrealism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 5 (`3d-and-hyperrealism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #5 (CSV row 5) · General · status `active` · era 2020s Modern · complexity High. Aliases: none. [UUPM]
- Keywords: Depth, realistic textures, 3D models, spatial navigation, tactile, skeuomorphic elements, rich detail, immersive. [UUPM]
- Effects and motion: WebGL/Three.js 3D, realistic shadows (layers), physics lighting, parallax (3-5 layers), smooth 3D (300-400ms). [UUPM]
- Best for: Gaming, product showcase, immersive experiences, high-end e-commerce, architectural viz, VR/AR. [UUPM]
- Not for: Low-end mobile, performance-limited, critical accessibility, data tables/forms. [UUPM]

## Tokens

```css
:root {
  --color-paper: #001F3F; --color-surface: #082645; --color-ink: #C0C0C0; --color-muted: #7A8798;
  --color-rule: #1D3753; --color-edge: #5A6C81;
  --color-accent: #FFD700; --color-link: #FFD700; --color-focus: #FFD700;
  --color-primary: #FFD700; --color-on-primary: #0B0B0B;
  --font-display: "Space Grotesk", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `skeuo`; type family: `future`.
- Source colours [UUPM]: primary Deep Navy #001F3F, Forest Green #228B22, Burgundy #800020, Gold #FFD700, Silver #C0C0C0; secondary Complex gradients (5-10 stops), realistic lighting, shadow variations (20-40% darker).
- Source variables [UUPM]: `--perspective: 1000px, --parallax-layers: 5, --lighting-intensity: realistic, --shadow-depth: 20-40%, --animation-duration: 300-400ms`.
- Fonts [DERIVED]: Inter, Space Grotesk, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode conditional, dark mode conditional, preferred mode auto; this token block is the dark one. [UUPM]
- Mobile not-recommended; performance `cost:high|drivers:animation,large-images`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: threejs, react-three-fiber, custom; conversion ◐ Medium. [UUPM]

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
.surface { background: linear-gradient(180deg, color-mix(in oklab, var(--color-surface) 92%, white), var(--color-surface)); border: 1px solid var(--color-rule); border-radius: var(--radius-card); box-shadow: inset 0 1px 0 color-mix(in oklab, white 60%, transparent), 0 1px 2px color-mix(in oklab, black 20%, transparent), 0 8px 18px -8px color-mix(in oklab, black 35%, transparent); }
.btn--primary { background: linear-gradient(180deg, color-mix(in oklab, var(--color-link) 82%, white), var(--color-link)); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 9.10:1; ink on surface 8.40:1; muted on paper 4.53:1; link on paper 11.81:1; primary label on primary 14.03:1; focus ring on paper 11.81:1; control edge on paper 3.07:1. `--color-accent` on paper is 11.81:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] WebGL/Three.js integrated,
- [UUPM] 3D models loaded,
- [UUPM] Parallax 3-5 layers,
- [UUPM] Realistic lighting verified,
- [UUPM] Complex shadows rendered,
- [UUPM] Physics animation smooth 300-400ms
- [UUPM] Avoid it for: Low-end mobile, performance-limited, critical accessibility, data tables/forms.

## Prompt and CSS keywords
- [UUPM] Prompt: Build an immersive 3D interface using realistic textures, 3D models (Three.js/Babylon.js), complex shadows, realistic lighting, parallax scrolling (3-5 layers), physics-based motion. Include skeuomorphic elements with tactile detail.
- [UUPM] CSS: transform: translate3d, perspective: 1000px, WebGL canvas, Three.js/Babylon.js library, box-shadow: complex multi-layer, background: complex gradients, filter: drop-shadow()

## Choose when / avoid when
- Choose: Gaming, product showcase, immersive experiences, high-end e-commerce, architectural viz, VR/AR.
- Avoid: Low-end mobile, performance-limited, critical accessibility, data tables/forms.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">3D &amp; Hyperrealism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
