# Liquid Glass (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 14 (`liquid-glass`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #80 (CSV row 14) · Platform/Material · status `active` · era Apple platforms, 2025 · complexity High. Aliases: Apple Liquid Glass. [UUPM]
- Keywords: dynamic material, optical glass, translucency, lensing, refraction, fluid morphing, system navigation. [UUPM]
- Effects and motion: Lensing and refraction, adaptive translucency, and fluid morph transitions aligned to Apple platform behavior. [UUPM]
- Best for: Apple-platform navigation, controls, and system-aligned app chrome. [UUPM]
- Not for: content layers, dense reading surfaces, or custom effects without accessibility fallbacks. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F2F5FA; --color-surface: #E5E8EE; --color-ink: #0F1724; --color-muted: #5C626D;
  --color-rule: #C9CDD4; --color-edge: #828892;
  --color-accent: #0A84FF; --color-link: #006AE3; --color-focus: #0A84FF;
  --color-primary: #0A84FF; --color-on-primary: #0B0B0B;
  --font-display: system-ui, -apple-system, "Segoe UI", sans-serif; --font-body: system-ui, -apple-system, "Segoe UI", sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 20px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
  --blur: 16px;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glass`; type family: `apple`.
- Source colours [UUPM]: primary Adaptive translucent material derived from surrounding content; use color judiciously; secondary Semantic content and system tint colors; preserve legibility and hierarchy.
- Source variables [UUPM]: `--material-role: navigation-controls, --translucency: adaptive, --tint: semantic, --reduced-transparency-fallback: opaque, --motion: platform-aligned`.
- Fonts [DERIVED]: the platform's system face; no web font is linked.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: swiftui, uikit, appkit; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on glass over the accent glow 13.21:1; muted on glass over the accent glow 4.51:1; ink on paper 16.45:1; ink on surface 14.64:1; muted on paper 5.61:1; link on paper 4.61:1; primary label on primary 5.40:1; focus ring on paper 3.34:1; control edge on paper 3.26:1. `--color-accent` on paper is 3.34:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Use for navigation and controls,
- [UUPM] Keep content on a separate layer,
- [UUPM] Apply color judiciously,
- [UUPM] Test reduced transparency,
- [UUPM] Test reduced motion,
- [UUPM] Verify text and control contrast
- [UUPM] Avoid it for: content layers, dense reading surfaces, or custom effects without accessibility fallbacks.

## Prompt and CSS keywords
- [UUPM] Prompt: Apply Apple Liquid Glass sparingly to navigation and controls. Use dynamic translucent material, lensing, and fluid transitions while keeping content clear. Respect reduced transparency and reduced motion settings.
- [UUPM] CSS: platform material, adaptive translucency, lensing, refraction, reduced transparency, reduced motion

## Choose when / avoid when
- Choose: Apple-platform navigation, controls, and system-aligned app chrome.
- Avoid: content layers, dense reading surfaces, or custom effects without accessibility fallbacks.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html

<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Liquid Glass</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
