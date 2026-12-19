# Micro-interactions (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 16 (`micro-interactions`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #15 (CSV row 16) · General · status `active` · era 2020s Modern · complexity Medium. Aliases: none. [UUPM]
- Keywords: Small animations, gesture-based, tactile feedback, subtle animations, contextual interactions, responsive. [UUPM]
- Effects and motion: Small hover (50-100ms), loading spinners, success/error state anim, gesture-triggered (swipe/pinch), haptic. [UUPM]
- Best for: Mobile apps, touchscreen UIs, productivity tools, user-friendly, consumer apps, interactive components. [UUPM]
- Not for: Desktop-only, critical performance, accessibility-first (alternatives needed). [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAF7; --color-surface: #EDEDEA; --color-ink: #141414; --color-muted: #6A6A69;
  --color-rule: #D0D0CE; --color-edge: #888887;
  --color-accent: #22C55E; --color-link: #00851C; --color-focus: #00A842;
  --color-primary: #22C55E; --color-on-primary: #0B0B0B;
  --font-display: "Be Vietnam Pro", system-ui, sans-serif; --font-body: "Be Vietnam Pro", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `default`.
- Source colours [UUPM]: primary Subtle color shifts (10-20%), feedback: Green #22C55E, Red #EF4444, Amber #F59E0B; secondary Accent feedback, neutral supporting, clear action indicators.
- Source variables [UUPM]: `--micro-animation-duration: 50-100ms, --gesture-responsive: true, --haptic-feedback: true, --loading-animation: smooth, --state-feedback: success+error`.
- Fonts [DERIVED]: Be Vietnam Pro, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: framer-motion, react-spring; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.62:1; ink on surface 15.71:1; muted on paper 5.18:1; link on paper 4.59:1; primary label on primary 8.64:1; focus ring on paper 3.01:1; control edge on paper 3.39:1. `--color-accent` on paper is 2.18:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Micro-animations 50-100ms,
- [UUPM] Gesture-responsive,
- [UUPM] Tactile feedback visual/haptic,
- [UUPM] Loading spinners smooth,
- [UUPM] Success/error states clear,
- [UUPM] Hover effects subtle
- [UUPM] Avoid it for: Desktop-only, critical performance, accessibility-first (alternatives needed).

## Prompt and CSS keywords
- [UUPM] Prompt: Design with delightful micro-interactions: small 50-100ms animations, gesture-based responses, tactile feedback, loading spinners, success/error states, subtle hover effects, haptic feedback triggers for mobile. Focus on responsive, contextual interactions.
- [UUPM] CSS: animation: short 50-100ms, transition: hover states, @media (hover: hover) for desktop, :active for press, haptic-feedback CSS/API, loading animation smooth loop

## Choose when / avoid when
- Choose: Mobile apps, touchscreen UIs, productivity tools, user-friendly, consumer apps, interactive components.
- Avoid: Desktop-only, critical performance, accessibility-first (alternatives needed).

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Micro-interactions</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
