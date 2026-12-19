# Spatial UI (VisionOS) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 55 (`spatial-ui-visionos`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #32 (CSV row 55) · General · status `active` · era 2024 Spatial Era · complexity High. Aliases: Spatial UI. [UUPM]
- Keywords: Glass, depth, immersion, spatial, translucent, gaze, gesture, apple, vision-pro. [UUPM]
- Effects and motion: Parallax depth, dynamic lighting response, gaze-hover effects, smooth scale on focus. [UUPM]
- Best for: Spatial computing apps, VR/AR interfaces, immersive media, futuristic dashboards. [UUPM]
- Not for: Text-heavy documents, high-contrast requirements, non-3D capable devices. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F5F7; --color-surface: #E8E8EA; --color-ink: #141414; --color-muted: #606060;
  --color-rule: #CCCCCE; --color-edge: #868687;
  --color-accent: #007AFF; --color-link: #006AED; --color-focus: #007AFF;
  --color-primary: #007AFF; --color-on-primary: #0B0B0B;
  --font-display: system-ui, -apple-system, "Segoe UI", sans-serif; --font-body: system-ui, -apple-system, "Segoe UI", sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 24px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
  --blur: 40px;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glass`; type family: `apple`.
- Source colours [UUPM]: primary Frosted Glass #FFFFFF (15-30% opacity), System White; secondary Vibrant system colors for active states, deep shadows for depth.
- Source variables [UUPM]: `--glass-bg: rgba(255,255,255,0.2), --glass-blur: 40px, --glass-saturate: 180%, --window-radius: 24px, --depth-shadow: 0 8px 32px rgba(0,0,0,0.1), --focus-scale: 1.02`.
- Fonts [DERIVED]: the platform's system face; no web font is linked.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: swiftui, custom; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on glass over the accent glow 13.36:1; muted on glass over the accent glow 4.56:1; ink on paper 16.92:1; ink on surface 15.06:1; muted on paper 5.78:1; link on paper 4.50:1; primary label on primary 4.90:1; focus ring on paper 3.69:1; control edge on paper 3.34:1. `--color-accent` on paper is 3.69:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Glass effect visible,
- [UUPM] Depth layers clear,
- [UUPM] Hover states defined,
- [UUPM] Colors vibrant on active,
- [UUPM] Floating feel achieved,
- [UUPM] Contrast maintained
- [UUPM] Avoid it for: Text-heavy documents, high-contrast requirements, non-3D capable devices.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a VisionOS-style spatial interface. Use: frosted glass panels, depth layers, translucent backgrounds (15-30% opacity), vibrant colors for active states, gaze-hover effects, floating windows, immersive feel.
- [UUPM] CSS: backdrop-filter: blur(40px) saturate(180%), background: rgba(255,255,255,0.2), border-radius: 24px, box-shadow: 0 8px 32px rgba(0,0,0,0.1), transform: scale on focus, depth via shadows

## Choose when / avoid when
- Choose: Spatial computing apps, VR/AR interfaces, immersive media, futuristic dashboards.
- Avoid: Text-heavy documents, high-contrast requirements, non-3D capable devices.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html

<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Spatial UI (VisionOS)</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
