# Claymorphism (Mobile) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 82 (`claymorphism-mobile`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #61 (CSV row 82) · Mobile · status `supplemental` · era Consumer/Education · complexity High. Aliases: none. [UUPM]
- Keywords: claymorphism, clay, 3d, soft, bubbly, candy, playful, rounded, squish, tactile, inflate, silicone, haptic, spring. [UUPM]
- Effects and motion: Multi-layer shadow stacks (nested View) to simulate clay depth, LinearGradient #A78BFA→#7C3AED buttons, borderRadius 40–50 outer / 32 cards / 20 buttons, Reanimated spring squish (scale 0.92 on press), BlurView glass-clay hybrid cards, floating blobs with slow ±20px drift, Haptics Light on every press. [UUPM]
- Best for: Children education apps, teen social products, crypto gamification, creative tools, brand mascot-led apps. [UUPM]
- Not for: Serious enterprise, high-density data, editorial reading apps, fintech trust signals. [UUPM]
- Variant of [Claymorphism](claymorphism.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F4F1FA; --color-surface: #E9E6EF; --color-ink: #332F3A; --color-muted: #6F6B76;
  --color-rule: #D2CFD8; --color-edge: #8E8A95;
  --color-accent: #7C3AED; --color-link: #7C3AED; --color-focus: #7C3AED;
  --color-primary: #7C3AED; --color-on-primary: #FFFFFF;
  --font-display: "Nunito", system-ui, sans-serif; --font-body: "Nunito", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 50px; --radius-control: 16px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `clay`; type family: `playful`.
- Source colours [UUPM]: primary Vivid Violet #7C3AED, Hot Pink #DB2777; secondary Canvas #F4F1FA, Soft Charcoal #332F3A, Emerald #10B981, Amber #F59E0B, Lavender-Gray #635F69.
- Source variables [UUPM]: `--bg: #F4F1FA, --card-bg: rgba(255,255,255,0.7), --text: #332F3A, --muted: #635F69, --accent: #7C3AED, --accent2: #DB2777, --success: #10B981, --warning: #F59E0B, --radius-outer: 50px, --radius-card: 32px, --radius-button: 20px, --font-heading: Nunito Black, --font-body: DM Sans`.
- Fonts [DERIVED]: Nunito, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:high|drivers:animation,large-images`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: react-native, react-native-reanimated, expo; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border-radius: var(--radius-card); box-shadow: 0 14px 28px -12px color-mix(in oklab, var(--color-ink) 30%, transparent), inset 0 -6px 0 color-mix(in oklab, var(--color-ink) 8%, transparent), inset 0 4px 0 color-mix(in oklab, white 55%, transparent); }
.btn { box-shadow: inset 0 -4px 0 color-mix(in oklab, black 18%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 11.69:1; ink on surface 10.59:1; muted on paper 4.66:1; link on paper 5.10:1; primary label on primary 5.70:1; focus ring on paper 5.10:1; control edge on paper 3.02:1. `--color-accent` on paper is 5.10:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Background uses #F4F1FA (no pure white),
- [UUPM] Multi-layer clay shadow stack applied,
- [UUPM] Cards use blurred glass-clay hybrid,
- [UUPM] Buttons squish to scale 0.92 on press,
- [UUPM] Spring physics on all interactions,
- [UUPM] Nunito Black for headings,
- [UUPM] Background blobs drifting,
- [UUPM] Haptics on every press,
- [UUPM] Nested border radius (card 32, inner 24),
- [UUPM] Bento layout with hero span
- [UUPM] Avoid it for: Serious enterprise, high-density data, editorial reading apps, fintech trust signals.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Claymorphism (Mobile) mobile interface using claymorphism, clay, 3d, soft, bubbly, candy, playful, rounded. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: backgroundColor: '#F4F1FA', cardBg: 'rgba(255,255,255,0.7)', textPrimary: '#332F3A', textMuted: '#635F69', accentPrimary: '#7C3AED', accentSecondary: '#DB2777', success: '#10B981', warning: '#F59E0B', radiusOuter: 50, radiusCard: 32, radiusButton: 20, shadowStack: 'nested View', gradientButton: ['#A78BFA', '#7C3AED'], springDamping: 10

## Choose when / avoid when
- Choose: Children education apps, teen social products, crypto gamification, creative tools, brand mascot-led apps.
- Avoid: Serious enterprise, high-density data, editorial reading apps, fintech trust signals.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
