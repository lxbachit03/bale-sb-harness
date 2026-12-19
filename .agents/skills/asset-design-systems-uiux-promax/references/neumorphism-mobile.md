# Neumorphism (Mobile) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 85 (`neumorphism-mobile`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #64 (CSV row 85) · Mobile · status `supplemental` · era Tools/Lifestyle · complexity Medium. Aliases: none. [UUPM]
- Keywords: neumorphism, soft ui, dual shadow, extruded, inset, clay surface, monochromatic, cool grey, haptic, ceramic, physical, depth. [UUPM]
- Effects and motion: Full-screen #E0E5EC base, dual-layer shadow via nested View (light top-left + dark bottom-right), extruded convex resting state, inset concave pressed/input state, Reanimated scale 0.97 on press, shadow opacity interpolates 1→0.4 on press, Haptics Light on every interaction, 8pt grid, no blur shadows (no shadowRadius blend), nested depth (extruded card contains inset icon slot). [UUPM]
- Best for: Minimal hardware controls, smart home apps, aesthetic utility tools, health monitors, brand showcase pages. [UUPM]
- Not for: High-density data, bright multi-color apps, apps needing strong visual hierarchy via color, dark-mode-only products. [UUPM]
- Variant of [Neumorphism](neumorphism.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #E0E5EC; --color-surface: #D7DCE4; --color-ink: #3D4852; --color-muted: #5D666E;
  --color-rule: #C4CAD2; --color-edge: #7A838B;
  --color-accent: #6C63FF; --color-link: #5A4BE6; --color-focus: #6C63FF;
  --color-primary: #6C63FF; --color-on-primary: #0B0B0B;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 32px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `neumorph`; type family: `swiss`.
- Source colours [UUPM]: primary Accent Violet #6C63FF, Clay Base #E0E5EC; secondary Text Dark #3D4852, Text Muted #6B7280, Shadow Light rgba(255,255,255,0.6), Shadow Dark rgba(163,177,198,0.7), Inset Background #D1D9E6.
- Source variables [UUPM]: `--bg: #E0E5EC, --text: #3D4852, --muted: #6B7280, --accent: #6C63FF, --shadow-light: rgba(255,255,255,0.6), --shadow-dark: rgba(163,177,198,0.7), --inset-bg: #D1D9E6, --radius-card: 32px, --radius-button: 16px, --font: Plus Jakarta Sans or System`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode not-recommended, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: react-native, react-native-shadow-2, react-native-reanimated; conversion ✗ Low-Conversion. [UUPM]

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
.surface { background: var(--color-paper); border-radius: var(--radius-card); box-shadow: 8px 8px 16px color-mix(in oklab, var(--color-ink) 16%, transparent), -8px -8px 16px color-mix(in oklab, white 70%, transparent); }
.field { box-shadow: inset 3px 3px 6px color-mix(in oklab, var(--color-ink) 14%, transparent), inset -3px -3px 6px color-mix(in oklab, white 70%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 7.38:1; ink on surface 6.78:1; muted on paper 4.62:1; link on paper 4.63:1; primary label on primary 4.56:1; focus ring on paper 3.41:1; control edge on paper 3.05:1. `--color-accent` on paper is 3.41:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Single #E0E5EC base applied across all screens,
- [UUPM] Dual shadow (light+dark) implemented via nested View,
- [UUPM] Extruded resting state on cards/buttons,
- [UUPM] Inset concave state on inputs,
- [UUPM] Scale 0.97 press + shadow opacity interpolation,
- [UUPM] Haptics Light on all presses,
- [UUPM] No black shadows or white backgrounds,
- [UUPM] Nested depth pattern (extruded→inset),
- [UUPM] Accent #6C63FF on active/focus only,
- [UUPM] 8pt grid spacing
- [UUPM] Avoid it for: High-density data, bright multi-color apps, apps needing strong visual hierarchy via color, dark-mode-only products.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Neumorphism (Mobile) mobile interface using neumorphism, soft ui, dual shadow, extruded, inset, clay surface, monochromatic, cool grey. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: backgroundColor: '#E0E5EC', textPrimary: '#3D4852', textMuted: '#6B7280', accent: '#6C63FF', shadowLight: 'rgba(255,255,255,0.6)', shadowDark: 'rgba(163,177,198,0.7)', insetBg: '#D1D9E6', radiusCard: 32, radiusButton: 16, radiusPill: 999, shadowOffset: 6, shadowRadius: 10

## Choose when / avoid when
- Choose: Minimal hardware controls, smart home apps, aesthetic utility tools, health monitors, brand showcase pages.
- Avoid: High-density data, bright multi-color apps, apps needing strong visual hierarchy via color, dark-mode-only products.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
