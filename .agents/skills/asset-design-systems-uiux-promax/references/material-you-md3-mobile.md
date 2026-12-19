# Material 3 Expressive (Mobile) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 76 (`material-you-md3-mobile`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #49 (CSV row 76) · Mobile · status `active` · era Google Material Design 3 · complexity Medium. Aliases: Material You, Material You (MD3 Mobile), MD3 Mobile, M3 Expressive, Material Design 3 Expressive. [UUPM]
- Keywords: material 3 expressive, vibrant color, spring motion, adaptive components, flexible typography, contrasting shapes, android. [UUPM]
- Effects and motion: Tonal elevation (overlay colors instead of strong shadows), pill-shaped buttons and chips (borderRadius 999), emphasized easing Easing.bezier(0.2,0,0,1), state layers (pressed overlays 10–15% opacity), Reanimated-filled label float for inputs, HapticFeedback on FAB/toggles. [UUPM]
- Best for: Android, Wear OS, and Pixel-aligned products using Material 3 components. [UUPM]
- Not for: Ultra-minimal brutalist brands, terminal/hacker aesthetics, monochrome editorial apps. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFBFE; --color-surface: #F2EEF1; --color-ink: #1C1B1F; --color-muted: #727074;
  --color-rule: #D6D3D6; --color-edge: #908D91;
  --color-accent: #6750A4; --color-link: #6750A4; --color-focus: #6750A4;
  --color-primary: #6750A4; --color-on-primary: #FFFFFF;
  --font-display: "Roboto", system-ui, sans-serif; --font-body: "Roboto", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 24px; --radius-control: 999px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `material`.
- Source colours [UUPM]: primary Primary Violet #6750A4, Secondary Container #E8DEF8, Tertiary #7D5260; secondary Surface #FFFBFE, On Surface #1C1B1F, Surface Container #F3EDF7, Outline #79747E.
- Source variables [UUPM]: `--md3-bg: #FFFBFE, --md3-on-surface: #1C1B1F, --md3-primary: #6750A4, --md3-on-primary: #FFFFFF, --md3-secondary-container: #E8DEF8, --md3-on-secondary-container: #1D192B, --md3-tertiary: #7D5260, --md3-surface-container: #F3EDF7, --md3-outline: #79747E, --radius-pill: 999px, --easing-emphasized: cubic-bezier(0.2,0,0,1)`.
- Fonts [DERIVED]: Roboto, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: material-3, jetpack-compose, android-views, flutter; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.71:1; ink on surface 14.91:1; muted on paper 4.78:1; link on paper 6.28:1; primary label on primary 6.44:1; focus ring on paper 6.28:1; control edge on paper 3.20:1. `--color-accent` on paper is 6.28:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] MD3 color tokens applied (background/surface/container),
- [UUPM] All CTAs are pill-shaped,
- [UUPM] State-layer overlays instead of opacity 0.5 hacks,
- [UUPM] Emphasized easing used for all animations,
- [UUPM] Floating label inputs implemented,
- [UUPM] FAB uses tertiary color with correct elevation,
- [UUPM] Safe areas respected for organic shapes,
- [UUPM] No pure white background,
- [UUPM] No harsh box-shadows (ambient only)
- [UUPM] Avoid it for: Ultra-minimal brutalist brands, terminal/hacker aesthetics, monochrome editorial apps.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Material 3 Expressive mobile interface with vibrant semantic color, contrasting shapes, flexible typography, adaptive components, spring motion, and reduced-motion alternatives.
- [UUPM] CSS: borderRadius: 999 (buttons/chips), containerRadius: 16–28, backgroundColor: '#FFFBFE', colorPrimary: '#6750A4', colorSecondaryContainer: '#E8DEF8', colorSurfaceContainer: '#F3EDF7', outlineColor: '#79747E', Pressable state-layer overlay (opacity 0.1–0.15), Easing.bezier(0.2,0,0,1), HapticFeedback.impactMedium on FAB, floating label using Reanimated translateY/scale

## Choose when / avoid when
- Choose: Android, Wear OS, and Pixel-aligned products using Material 3 components.
- Avoid: Ultra-minimal brutalist brands, terminal/hacker aesthetics, monochrome editorial apps.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
