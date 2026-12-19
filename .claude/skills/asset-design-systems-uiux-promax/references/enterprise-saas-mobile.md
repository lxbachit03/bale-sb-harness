# Enterprise SaaS (Mobile) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 83 (`enterprise-saas-mobile`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #62 (CSV row 83) · Mobile · status `supplemental` · era Enterprise/SaaS · complexity High. Aliases: none. [UUPM]
- Keywords: enterprise, saas, b2b, professional, indigo, violet, gradient, polished, trustworthy, clean, approachable, spring, haptic. [UUPM]
- Effects and motion: Indigo→Violet gradient primary CTAs + active tab highlights, colored card shadows rgba(79,70,229,0.08), pill buttons or 12pt radius, full-width CTA at screen bottom, spring press scale 0.97, floating label inputs with animated focus border, skeletal loading pulses (Indigo/Slate tint), Bottom Sheets with drag dismiss, swipe-to-action list cards, scroll-linked title collapse. [UUPM]
- Best for: B2B backend management, productivity tools, government and finance mobile apps, SaaS companion apps, enterprise dashboards. [UUPM]
- Not for: Pure consumer entertainment, Gen-Z youth apps, gaming UI, ultra-minimal editorial. [UUPM]
- Variant of [Soft UI Evolution](soft-ui-evolution.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F8FAFC; --color-surface: #EBEDF0; --color-ink: #0F172A; --color-muted: #666D7C;
  --color-rule: #CDD1D7; --color-edge: #848B97;
  --color-accent: #4F46E5; --color-link: #4F46E5; --color-focus: #4F46E5;
  --color-primary: #4F46E5; --color-on-primary: #FFFFFF;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 16px; --radius-control: 12px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `swiss`.
- Source colours [UUPM]: primary Indigo #4F46E5, Violet #7C3AED; secondary Slate 50 #F8FAFC, White #FFFFFF, Slate 900 #0F172A, Slate 500 #64748B, Emerald #10B981, Slate 200 #E2E8F0.
- Source variables [UUPM]: `--bg: #F8FAFC, --surface: #FFFFFF, --text: #0F172A, --muted: #64748B, --primary: #4F46E5, --secondary: #7C3AED, --success: #10B981, --border: #E2E8F0, --radius-card: 16px, --radius-pill: 999px, --radius-input: 8px, --shadow-card: rgba(79,70,229,0.08), --font: Plus Jakarta Sans`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: react-native, react-native-reanimated, nativewind; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.06:1; ink on surface 15.22:1; muted on paper 4.96:1; link on paper 6.01:1; primary label on primary 6.29:1; focus ring on paper 6.01:1; control edge on paper 3.28:1. `--color-accent` on paper is 6.01:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Background #F8FAFC applied,
- [UUPM] Indigo→Violet gradient on primary CTA,
- [UUPM] Colored card shadows (not gray),
- [UUPM] Plus Jakarta Sans typography,
- [UUPM] Floating label inputs with Indigo focus,
- [UUPM] Scale 0.97 press with haptic Medium,
- [UUPM] Bottom Tab Navigation implemented,
- [UUPM] Safe Area strict compliance,
- [UUPM] Skeletal loading placeholders,
- [UUPM] Reduced Motion fallback
- [UUPM] Avoid it for: Pure consumer entertainment, Gen-Z youth apps, gaming UI, ultra-minimal editorial.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Enterprise SaaS (Mobile) mobile interface using enterprise, saas, b2b, professional, indigo, violet, gradient, polished. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: backgroundColor: '#F8FAFC', surfaceBg: '#FFFFFF', textPrimary: '#0F172A', textMuted: '#64748B', primary: '#4F46E5', secondary: '#7C3AED', success: '#10B981', border: '#E2E8F0', radiusCard: 16, radiusButton: 999, radiusInput: 8, shadowCard: 'rgba(79,70,229,0.08)', gradientPrimary: ['#4F46E5', '#7C3AED'], screenPadding: 20

## Choose when / avoid when
- Choose: B2B backend management, productivity tools, government and finance mobile apps, SaaS companion apps, enterprise dashboards.
- Avoid: Pure consumer entertainment, Gen-Z youth apps, gaming UI, ultra-minimal editorial.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
