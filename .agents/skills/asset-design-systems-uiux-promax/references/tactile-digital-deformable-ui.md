# Tactile Digital / Deformable UI (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 60 (`tactile-digital-deformable-ui`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #37 (CSV row 60) · General · status `active` · era 2025+ Tactile Era · complexity Medium. Aliases: none. [UUPM]
- Keywords: Jelly buttons, chrome, clay, squishy, deformable, bouncy, physical, tactile feedback, press response. [UUPM]
- Effects and motion: Press deformation (scale + squish), bounce-back (cubic-bezier), material response, haptic-like feedback, spring physics. [UUPM]
- Best for: Modern mobile apps, playful brands, entertainment, gaming UI, consumer products, interactive demos. [UUPM]
- Not for: Enterprise software, data dashboards, accessibility-critical, professional tools. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAF7; --color-surface: #EDEDEA; --color-ink: #141414; --color-muted: #6A6A69;
  --color-rule: #D0D0CE; --color-edge: #888887;
  --color-accent: #FF9ECD; --color-link: #AE5582; --color-focus: #CF73A1;
  --color-primary: #FF9ECD; --color-on-primary: #0B0B0B;
  --font-display: "Nunito", system-ui, sans-serif; --font-body: "Nunito", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 24px; --radius-control: 16px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `clay`; type family: `playful`.
- Source colours [UUPM]: primary Gradient metallics, Chrome Silver #C0C0C0, Jelly Pink #FF9ECD, Soft Blue #87CEEB; secondary Glossy highlights, shadow depth, reflection effects, material-specific colors.
- Source variables [UUPM]: `--press-scale: 0.95, --bounce-duration: 400ms, --spring-stiffness: 300, --spring-damping: 20, --material-glossy: linear-gradient(135deg, white 0%, transparent 60%), --depth-shadow: 0 10px 30px rgba(0,0,0,0.2)`.
- Fonts [DERIVED]: Nunito, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: framer-motion, react-spring, gsap; conversion ✓ Very High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.62:1; ink on surface 15.71:1; muted on paper 5.18:1; link on paper 4.54:1; primary label on primary 10.33:1; focus ring on paper 3.03:1; control edge on paper 3.39:1. `--color-accent` on paper is 1.82:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Press effect visible,
- [UUPM] Bounce-back smooth,
- [UUPM] Material feels tactile,
- [UUPM] Spring physics tuned,
- [UUPM] Mobile touch responsive,
- [UUPM] Reduced motion option
- [UUPM] Avoid it for: Enterprise software, data dashboards, accessibility-critical, professional tools.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a tactile deformable interface. Use: jelly/squishy buttons, press deformation effect, bounce-back animations, chrome/clay materials, spring physics, haptic-like feedback, material response, 3D depth on interaction.
- [UUPM] CSS: transform: scale(0.95) on active, animation: bounce (cubic-bezier(0.34, 1.56, 0.64, 1)), box-shadow: inset for press, filter: brightness on press, spring physics (react-spring/framer-motion)

## Choose when / avoid when
- Choose: Modern mobile apps, playful brands, entertainment, gaming UI, consumer products, interactive demos.
- Avoid: Enterprise software, data dashboards, accessibility-critical, professional tools.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Tactile Digital / Deformable UI</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
